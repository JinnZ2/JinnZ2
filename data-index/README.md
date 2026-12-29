# Data index: what every column means

For a reader who has never seen this project, with no tool newer than a text editor.
Read 2026-12-29 from the main branch of 106 public JinnZ2 repositories. CC0, except where a row names another licence.

## Start here

Every file in this folder is plain text (UTF-8). A `.csv` file is a table: one row per line, cells separated by commas,
the first line holds the column names. A cell that contains a comma, a quote or a line break is wrapped in double quotes.

```text
1  datasets.csv        find the data: one row per data file (or per folder of like files)
2  fields/<repo>.csv   read its columns: one row per column, with unit, how it was got, meaning
3  csv/<repo>/...      the data as plain tables, where the original is JSON, a spreadsheet or an array
   repaired/           six tables whose original is damaged, put right
```

The originals were not touched. They stay in their own repositories, at the commit named in `datasets.csv`.

## VOID: the one word to know

**VOID means nobody has measured this, or no file says it.** It does not mean zero, and it does not mean "not important".

The owner's rule for all of this work: a slot nobody measured stays VOID. It is never filled in from a book, an average or a guess,
because a filled slot looks just like a measured one to whoever comes next.

Missing values look like this in the data. They are not the same thing:

| you see | it means |
|---|---|
| `VOID` | not measured, or not stated anywhere. Known to be missing |
| `null` | the JSON original has the slot and left it empty |
| an empty cell | the row has no value here; in a table under `csv/`, the original row does not have this column at all, or holds empty text |
| `NA`, `NaN`, `Undefined`, `NOT FOUND` | the word used by the source the row was copied from |
| `0` | a real zero: it was counted or measured, and it was nothing |

In this index itself, most units and meanings are VOID. That is the honest state of the record: no file states them yet.
Of 64,472 columns, a file states the unit of 46, and a method for 51. A meaning was found for 2,609: 45 written by a reader, 2,564
matched by the program to a description near the data. For 737 more the name suggests a unit; that is a hint, and the unit stays VOID.

## Is a number measured? Check `kind` first

`kind` in `datasets.csv` says where the numbers come from. Most of this record is **not** field measurement.

| kind | the numbers are |
|---|---|
| `COPIED from published measurements` | someone else's readings, copied from the source named |
| `MEASURED on ...` | read by an instrument or a clock, on the thing named |
| `COMPUTED` | worked out by a formula; nobody went and looked |
| `MODELLED` | the output of a simulation. Never quote one as a reading |
| `TYPED IN` | a person's or a model's judgement |
| `EMPTY FRAME` | columns set up, readings not taken yet |
| `VOID` | nobody has sorted this one yet. Assume nothing |

## Columns of datasets.csv

| column | meaning |
|---|---|
| `repo` | repository name, as on github.com/JinnZ2 |
| `dataset` | path of the file inside it. `folder/*.json` = all such files in that folder read together; an `N` in a folder name stands for a number |
| `files` | how many files |
| `format` | `json`, `jsonl` (one JSON record per line), `csv`, `tsv` (cells separated by tabs), `yaml` |
| `records` | how many records were read. A JSON file that is one object counts as 1 |
| `what_it_is`, `kind`, `kind_from` | written by a reader who opened the file named in `kind_from` |
| `read_beside` | nearest page in the repo that explains the folder |
| `commit` | first 12 characters of the git commit it was read at |
| `sha256` | fingerprint of the file. If yours differs, the file has changed. For several files: the fingerprint of their fingerprints, in name order |
| `plain_copy` | path of the CSV copy in this folder |
| `warning` | anything odd: rows of the wrong length, a file that does not parse |

## Columns of fields/<repo>.csv

| column | meaning |
|---|---|
| `dataset`, `field` | which file, which column. `a.b` = b inside a. `a[].b` = b inside each item of the list a. `*` = many names that are data themselves |
| `type` | number, text, date, true/false, list |
| `records_with_field`, `filled`, `left_empty`, `missing_marks` | counts: how often it appears, holds a value, is empty, or holds a missing-value word |
| `lowest`, `highest`, `example` | what is in it now |
| `units`, `units_from` | the unit, and the file that says so |
| `name_suggests` | what the name looks like it means, for example `sulfate_mg_l` looks like mg/L. **Nobody has checked it. Not a unit.** The same letters can mean two things: `wind_speed_ms` is metres per second, `burst_ms` is milliseconds |
| `how_obtained`, `how_from` | instrument, count, copy or calculation, and the file that says so |
| `meaning`, `meaning_from` | what the column holds, and the file (and line) that says so |

## Other files

| file | what it holds |
|---|---|
| `review_sample.csv` | the rows a reviewer is asked to check, picked by a fixed rule and not by the writer |
| `definitions.jsonl` | the entries a reader wrote by hand, each naming its source. Add to this file, not to the tables |
| `damaged.csv` | 84 lines: files that do not parse as JSON, or tables with rows of the wrong length. Their content is still in the original, readable by eye |
| `left_out.csv` | every data file **not** indexed, with the reason |
| `plain_copies.csv` | the six repaired tables, two arrays and one spreadsheet: what was done to each |
| `build_index.py` | rebuilds all of this. Python 3, nothing to install |

## Rebuild or check it

```sh
python3 build_index.py --selftest
python3 build_index.py index CLONES_DIR .     # CLONES_DIR holds one git clone per repo
python3 build_index.py check CLONES_DIR .     # reads each CSV copy back and compares it with the original
```

## Known limits

```text
OBSERVED   439 CSV copies read back equal to their originals, value for value
OBSERVED   three econ_ tables: rerunning the model gives the same rows, so the repairs rest on the program, not on a guess
DERIVED    name_suggests is only as good as the name. An earlier version of this index wrote those 755 hints as units, and at
           least 17 were wrong or had two readings; they were moved out of the units column on 2026-12-29
OPEN       kind, unit and method are VOID for most datasets: a reader has to open each one
OPEN       YAML files: only top-level names are read (no YAML reader in the Python standard library)
OPEN       a meaning taken from a comment or a list near the data may belong to a like-named column: check meaning_from
NOT READ   the three private repositories; gods-eye-view-fork, which is another author's project
CHOICE     copies sit here in one folder, not beside each original, so 100 repositories did not have to change.
           Circle back if someone needs one repo to stand on its own: the tool can write into it
```

Co-authored. Written by Claude; no second family has reviewed it yet.
