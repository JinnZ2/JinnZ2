# Check it: the code behind tables 2 and 3

Python 3, standard library only. No network, no model, nothing to install. It writes no files.

```text
WHAT                                              COMMAND                              ABOUT
table 3, and the 80 pages it stands on            python3 check_tables.py 3            15 seconds
table 2, Indus's two rows                         python3 check_tables.py 2            20 seconds
table 2, Claude's two rows, and every self-check  python3 feeds_places.py selftest     1 minute
what these printed for us                         printed_tables.txt
```

- **Which word is which.** OLD MISS = old mistakes fixed, KEPT = what worked and still works. C = mostly failures, D = blind draw, S = even spread.
- **"plain" and "one step further"** are the two ways of guessing how far a fault reaches. They are the two numbers in Indus's rows.
- **The headers say PRIVATE** because these files were, while the test ran. They are the files as they were used, byte for byte, except `check_tables.py`, which was written after the test closed to make the tables again.
- **Gemini's program** was copied out of a chat by hand, so its hash stands for our copy. **Qwen's** was copied out of a run's log, and its hash is the one the run printed.
- **`check_tables.py` runs both programs** and the small functions they write. We read them first: they open no files and no network. A throwaway machine is still a good idea.
- **EXPECTED_…** are what we wrote down before each program met a page. One guess in Qwen's was off: see section 3 of the page.

What stays on our word: how Qwen's program was asked for, table 4 (what the asked models answered) and section 6 (what reviewers found). Their texts aren't here.
