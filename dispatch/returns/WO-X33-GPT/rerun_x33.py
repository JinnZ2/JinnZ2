# written by: Claude (claude-opus-5-5) · WO-X33 results · 2026-12-07 · co-authored, CC0
# rerun GPT WO-X33 fixtures (exact bytes) against a tools tree; GPT's verdict logic, except a controlled
# nonzero exit (2 input error, 3 coverage incomplete) without a traceback counts as FAIL, not ERROR.
import base64, json, pathlib, subprocess, sys, tempfile
fx, tree = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]).resolve()   # usage: rerun_x33.py fixtures.json TOOLS_DIR
cases = json.loads(fx.read_text())['cases']
def verdict(c, p):
    o, err, mode = p.stdout, p.stderr, c['mode']
    if 'Traceback (most recent call last)' in err: return 'ERROR'
    if mode == 'exit': return 'PASS' if p.returncode == 0 else 'FAIL'
    if p.returncode: return 'FAIL'
    if mode == 'long_readback': return 'PASS' if 'BEGIN' in o and 'END_SENTINEL' in o and o.count('long segment') >= 290 else 'FAIL'
    if mode == 'free_line': return 'PASS' if 'FREE_SENTINEL' in o else 'FAIL'
    r = json.loads(o); rows = r.get('candidates', [])
    if mode == 'empty_rank': return 'PASS' if rows == 'UNKNOWN' else 'FAIL'
    if mode == 'pattern_unknown':
        bad = r.get('same_event_across_parts') == 'ONE_CANDIDATE_LEADS_ALL_PARTS' or (c['id'] == 'D05_no_query' and r['parts'][0]['top_open'] != 'UNKNOWN')
        return 'PASS' if bad else 'FAIL'
    if mode == 'id_valid': return 'PASS' if any(not x.get('id') for x in rows) else 'FAIL'
    if mode == 'place_match': return 'PASS' if 'place' in rows[0]['matched'] else 'FAIL'
    if mode == 'rejected': return 'PASS' if rows[0]['state'] == 'REJECTED' else 'FAIL'
    if mode == 'candidate': return 'PASS' if rows[0]['state'] == 'CANDIDATE' else 'FAIL'
    if mode == 'echo_block': return 'PASS' if any(any(m.startswith('consequence:') for m in row['matched']) for row in rows) else 'FAIL'
    if mode == 'pattern_unique': return 'PASS' if len(r['parts']) != len(r['top_open_per_part']) else 'FAIL'
    if mode == 'unknown_wind': return 'PASS' if 'wind' in rows[0]['unknown'] else 'FAIL'
tally = {}
for c in cases:
    with tempfile.TemporaryDirectory() as t:
        wd = pathlib.Path(t)
        for n, f in c['files'].items():
            p = wd / n; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(base64.b64decode(f['base64']))
        folder = 'dispatchtools' if c['tool'] in ('return_check', 'stale_scan') else 'fieldtools'
        p = subprocess.run([sys.executable, '-I', str(tree / folder / (c['tool'] + '.py')), *c['args']], cwd=wd, capture_output=True, text=True, errors='replace')
        a = verdict(c, p); e = c['expected']
        cl = ('FALSE_FAIL' if e == 'PASS' else 'ERROR') if a == 'ERROR' else ('CORRECT' if a == e else ('FALSE_PASS' if a == 'PASS' else 'FALSE_FAIL'))
        tally[cl] = tally.get(cl, 0) + 1
        print(f"{c['id']:26} expected {e:4} actual {a:5} {cl:10} exit {p.returncode}")
print(tally)
