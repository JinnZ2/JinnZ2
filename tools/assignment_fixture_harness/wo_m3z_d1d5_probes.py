#!/usr/bin/env python3
"""WO-M3Z D1/D5 fixture runner — added beside the frozen harness, edits nothing frozen.

Runs audit/wo-m3/expectations_wo-m3z_d1d5.json (G1-F36..G1-F42) against a tool
exporting audit_assignments. Fixture INPUTS are materialized by the frozen
harness's own fixture_support.materialize with the frozen suite's catalogs;
the frozen expectations bytes are sha256-verified before any catalog is read.

Usage:
  python3 wo_m3z_d1d5_probes.py --tool /abs/tools/agent_preflight.py \
      --expectations /abs/audit/wo-m3/expectations.json \
      --fixtures /abs/audit/wo-m3/expectations_wo-m3z_d1d5.json \
      --output /abs/outdir

Exit 0 = every assertion on every fixture passed. Exit 1 = at least one failed.
Exit 2 = setup error (frozen bytes drifted, unreadable inputs); never a PASS.
Python 3.8+, stdlib + local git only, read-only against the inputs.
"""
import argparse, copy, hashlib, importlib.util, json, os, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fixture_support import DECLARATION_PATH, TrustedAuthorization, digest, materialize, save

FROZEN_EXPECTATIONS_SHA256 = '765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d'


class ProbeAuthorization(TrustedAuthorization):
  """Frozen TrustedAuthorization with only the declared probe fields repointed.

  The receipt is still provisioned outside the candidate Git tree; the probe
  fields re-point the trust_root STRING (or decision/fields) the receipt
  carries, which is exactly the WO-M3Y probe-3b/3c surface under test.
  """
  def __init__(self, suite, manifest, directory, probe):
    super().__init__(suite, manifest, directory)
    self.probe = probe
    if self.receipt is not None:
      if 'probe_trust_root' in probe:
        self.receipt['trust_root'] = probe['probe_trust_root']
      if 'probe_decision' in probe:
        self.receipt['decision'] = probe['probe_decision']
      for key in probe.get('probe_drop_receipt_fields', []):
        self.receipt.pop(key, None)
      save(self.path, {'outside_candidate_git': True, 'mode': self.mode, 'receipt': self.receipt,
        'probe_applied': {k: v for k, v in probe.items() if k.startswith('probe_')},
        'scope_policy': 'Exact repository/namespace/identifier/previous/new/operation/full revision; no wildcards'})


def load_module(path):
  spec = importlib.util.spec_from_file_location('wo_m3z_tool_under_test', str(Path(path).resolve()))
  module = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(module)
  if not callable(getattr(module, 'audit_assignments', None)):
    raise RuntimeError('Selected tool has no callable audit_assignments API')
  return module


def check(results, name, ok, detail):
  results.append({'check': name, 'pass': bool(ok), 'detail': detail})
  return ok


def run_fixture(module, suite, fixture, outdir):
  fid = fixture['id']
  directory = Path(outdir) / 'fixtures' / fid
  manifest = materialize(suite, fixture, directory)
  auth = manifest['input'].get('authorization')
  probe = auth if isinstance(auth, dict) else {}
  provider = None if probe.get('probe_provider_none') else ProbeAuthorization(suite, manifest, directory, probe)
  kwargs = {'repo': manifest['repo'], 'base': manifest['base'], 'head': manifest['head'],
    'declaration_path': DECLARATION_PATH, 'repository': manifest['repository'],
    'authorization_provider': provider,
    'evidence_overrides': copy.deepcopy(manifest['evidence_overrides']),
    'rename_threshold': manifest['discovery']['rename_threshold']}
  save(Path(outdir) / 'observations' / fid / 'invocation.json',
       {k: (v if k != 'authorization_provider' else ('None' if v is None else 'ProbeAuthorization'))
        for k, v in kwargs.items()})
  raw = module.audit_assignments(**kwargs)
  raw = json.loads(json.dumps(raw, ensure_ascii=False, allow_nan=False))
  save(Path(outdir) / 'observations' / fid / 'raw-observation.json', raw)
  save(Path(outdir) / 'observations' / fid / 'authorization-requests.json',
       provider.calls if provider is not None else [])
  return manifest, raw


def assert_fixture(results, fixture, raw):
  fid, exp = fixture['id'], fixture['expected']
  records = raw.get('records', [])
  check(results, fid + ': record count', len(records) == exp.get('records', 1),
        'records=%d expected=%d' % (len(records), exp.get('records', 1)))
  if not records:
    check(results, fid + ': record present', False, 'no records emitted')
    return
  rec = records[0]
  evidence = rec.get('authorization_evidence') or {}
  check(results, fid + ': operation', rec.get('operation') == exp['operation'],
        'operation=%r expected=%r' % (rec.get('operation'), exp['operation']))
  if 'identifier' in exp:
    check(results, fid + ': identifier', rec.get('identifier') == exp['identifier'],
          'identifier=%r' % rec.get('identifier'))
  if exp.get('counts_void'):
    check(results, fid + ': counts VOID, none becomes zero',
          rec.get('counts_before') == 'VOID' and rec.get('counts_after') == 'VOID' and
          rec.get('signed_difference') == 'VOID',
          'counts_before=%r counts_after=%r signed=%r' % (rec.get('counts_before'),
            rec.get('counts_after'), rec.get('signed_difference')))
  auth = exp.get('authorization', {})
  if 'status' in auth:
    check(results, fid + ': authorization status', rec.get('authorization_status') == auth['status'],
          'status=%r expected=%r' % (rec.get('authorization_status'), auth['status']))
  if 'reference' in auth:
    check(results, fid + ': authorization reference', rec.get('authorization_reference') == auth['reference'],
          'reference=%r' % rec.get('authorization_reference'))
  resolution = auth.get('resolution')
  if resolution is not None:
    res = evidence.get('trust_root_resolution')
    check(results, fid + ': resolution evidence emitted', isinstance(res, dict),
          'trust_root_resolution=%r' % (res,))
    if isinstance(res, dict):
      check(results, fid + ': resolution verdict',
            res.get('inside_compared_trees') == resolution['inside_compared_trees'],
            'inside_compared_trees=%r expected=%r' % (res.get('inside_compared_trees'),
              resolution['inside_compared_trees']))
      check(results, fid + ': resolution rule',
            resolution['rule_contains'] in res.get('rule', ''),
            'rule=%r wants %r' % (res.get('rule'), resolution['rule_contains']))
  if auth.get('status') == 'VOID' and resolution is None and fid == 'G1-F38':
    check(results, fid + ': 3c shape unchanged (no D1 evidence, missing fields read VOID, APPROVED unrecognized)',
          'trust_root_resolution' not in evidence and evidence.get('integrity') == 'VOID' and
          evidence.get('validity') == 'VOID' and evidence.get('decision') == 'APPROVED',
          'evidence keys=%s integrity=%r validity=%r decision=%r' % (
            sorted(evidence), evidence.get('integrity'), evidence.get('validity'), evidence.get('decision')))
  gate = exp.get('gate', {})
  if 'record' in gate:
    check(results, fid + ': record gate', rec.get('gate_disposition') == gate['record'],
          'record gate=%r expected=%r' % (rec.get('gate_disposition'), gate['record']))
  if 'top' in gate:
    check(results, fid + ': top gate', raw.get('gate_disposition') == gate['top'],
          'top gate=%r expected=%r' % (raw.get('gate_disposition'), gate['top']))
  assessment = exp.get('assessment', {})
  if 'record' in assessment:
    check(results, fid + ': record assessment', rec.get('assessment_status') == assessment['record'],
          'record assessment=%r' % rec.get('assessment_status'))
  if 'top' in assessment:
    check(results, fid + ': top assessment', raw.get('assessment_status') == assessment['top'],
          'top assessment=%r' % raw.get('assessment_status'))
  check(results, fid + ': configured', raw.get('configuration_status') == 'CONFIGURED',
        'configuration_status=%r' % raw.get('configuration_status'))
  if exp.get('operation') == 'SNAPSHOT':
    note = (rec.get('unresolved_fields') or [''])[0]
    check(results, fid + ': empty-range marker text', 'empty candidate range' in note,
          'unresolved_fields[0]=%r' % note)


def main():
  parser = argparse.ArgumentParser(description=__doc__)
  parser.add_argument('--tool', required=True)
  parser.add_argument('--expectations', required=True, help='FROZEN expectations.json (bytes verified)')
  parser.add_argument('--fixtures', required=True, help='WO-M3Z added fixtures JSON')
  parser.add_argument('--output', required=True)
  args = parser.parse_args()
  frozen_bytes = Path(args.expectations).read_bytes()
  if digest(frozen_bytes) != FROZEN_EXPECTATIONS_SHA256:
    print('FROZEN EXPECTATIONS DRIFTED: sha256 %s != pinned %s; refusing to run' % (
      digest(frozen_bytes), FROZEN_EXPECTATIONS_SHA256), file=sys.stderr)
    return 2
  suite = json.loads(frozen_bytes.decode('utf-8'))
  added = json.loads(Path(args.fixtures).read_text(encoding='utf-8'))
  module = load_module(args.tool)
  outdir = Path(args.output).resolve()
  index = 1
  while True:
    run = outdir / ('run-%04d' % index)
    try:
      run.mkdir(parents=True)
      break
    except FileExistsError:
      index += 1
  results = []
  manifests = {}
  for fixture in added['fixtures']:
    manifest, raw = run_fixture(module, suite, fixture, run)
    manifests[fixture['id']] = {'base': manifest['base'], 'head': manifest['head'],
                                'repository': manifest['repository']}
    assert_fixture(results, fixture, raw)
  passed = sum(1 for r in results if r['pass'])
  failed = [r for r in results if not r['pass']]
  report = {'suite': added['suite'], 'order': added['order'],
    'tool': str(Path(args.tool).resolve()), 'tool_sha256': digest(Path(args.tool).read_bytes()),
    'frozen_expectations_sha256': digest(frozen_bytes),
    'added_fixtures_sha256': digest(Path(args.fixtures).read_bytes()),
    'manifests': manifests, 'checks_passed': passed, 'checks_failed': len(failed),
    'checks': results,
    'verdict': 'PASS' if not failed else 'FAIL'}
  save(run / 'wo-m3z-probe-results.json', report)
  for r in results:
    print('%s %s — %s' % ('PASS' if r['pass'] else 'FAIL', r['check'], r['detail']))
  print('WO-M3Z D1/D5 fixtures: %d/%d checks passed; verdict %s' % (
    passed, len(results), report['verdict']))
  return 0 if not failed else 1


if __name__ == '__main__':
  sys.exit(main())
