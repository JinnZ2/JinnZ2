"""Inventory of citations sitting near an unverified-state marker, across cloned repos.
Lexical: a citation pattern on a line, a status marker on the same line or within WIN lines.
Misses paraphrase; over-fires on a marker near an unrelated citation. Stdlib only."""
import os, re, sys, json, collections
ROOT, OUT = sys.argv[1], sys.argv[2]
WIN = 3
CITE = [
 ("doi", re.compile(r"\b10\.\d{4,9}/[^\s\"'<>)\]]+")),
 ("arxiv", re.compile(r"\barXiv[: ]*\d{4}\.\d{4,5}(v\d+)?|\barxiv\.org/abs/\d{4}\.\d{4,5}", re.I)),
 ("etal", re.compile(r"\b[A-Z][A-Za-z'\-]+(?: and [A-Z][A-Za-z'\-]+)? et al\.?,? \(?(1[89]\d\d|20\d\d)\)?")),
 ("author_year", re.compile(r"\b[A-Z][a-z][A-Za-z'\-]+(?: (?:&|and) [A-Z][a-z][A-Za-z'\-]+)?,? \((1[89]\d\d|20\d\d)[a-z]?\)")),
 ("journal", re.compile(r"\b(Nature(?: [A-Z][a-z]+)*|Science|PNAS|Phys\.? Rev\.?[ A-Z]*|Lancet|NEJM|J\. [A-Z][a-z]+\.?)\b[^\n]{0,40}\b(1[89]\d\d|20\d\d)\b")),
]
STATUS = re.compile(r"\b(UNVERIFIED|UNREACHABLE|NOT_FOUND|NOT_LOCATED|NOT_CHECKED|CANNOT_VERIFY|CARRIED|VERIFY BEFORE USE|egress|not verified|unverified|unconfirmed|not confirmed|could not be (?:reached|read|fetched)|\[NC\]|carried(?:,| and| from| not)? ?(?:unchecked|not verified)?)\b", re.I)
EXT = {".md",".txt",".py",".json",".yaml",".yml",".tex",".rst",".csv",".jsonl"}
rows, per = [], collections.Counter()
seen = set()
for repo in sorted(os.listdir(ROOT)):
  base = os.path.join(ROOT, repo)
  for dp, dn, fn in os.walk(base):
    dn[:] = [d for d in dn if d not in (".git","node_modules","__pycache__")]
    for f in fn:
      if os.path.splitext(f)[1].lower() not in EXT: continue
      p = os.path.join(dp, f)
      try:
        if os.path.getsize(p) > 3_000_000: continue
        lines = open(p, encoding="utf-8", errors="replace").read().splitlines()
      except OSError: continue
      st = [bool(STATUS.search(l[:4000])) for l in lines]
      for i, l in enumerate(lines):
        l = l[:4000]
        near = [j for j in range(max(0,i-WIN), min(len(lines), i+WIN+1)) if st[j]]
        if not near: continue
        for kind, rx in CITE:
          for m in rx.finditer(l):
            c = m.group(0).strip().rstrip(".,;")
            key = (repo, os.path.relpath(p, base), c)
            if key in seen: continue
            seen.add(key)
            j = min(near, key=lambda k: abs(k-i))
            stat = STATUS.search(lines[j][:4000]).group(0)
            rows.append(dict(repo=repo, file=key[1], line=i+1, kind=kind, cite=c, status=stat.upper(), status_line=j+1))
            per[repo] += 1
with open(OUT + ".tsv", "w") as fh:
  fh.write("repo\tfile\tline\tkind\tstatus\tstatus_line\tcite\n")
  for r in rows: fh.write("\t".join(str(r[k]) for k in ("repo","file","line","kind","status","status_line","cite")) + "\n")
json.dump(dict(per_repo=per.most_common(), total=len(rows), repos_scanned=len(os.listdir(ROOT))), open(OUT + ".summary.json","w"), indent=1)
print(len(rows)); print(per.most_common(40))
