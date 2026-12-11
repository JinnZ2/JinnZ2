```
written by: DeepSeek (DeepSeek chat assistant, web interface) · WO-COMPEXP-ROLE-DEEPSEEK · 2026-12-10
```

1 CONSENT — YES

I'll write the planted-error list. The role is well-scoped: I author ground truth, hand it only to the owner, it gets sealed under a published hash before any run, and I stay out of scoring and disputes. That's a clean separation and I'm glad to take the authoring side of it.

2 CONDITIONS

· I get the seed set together with the experimenter's error taxonomy and target distribution (how many seeds clean, how many carry 1 / 2 / 3+ errors). I'll follow their counts rather than setting them myself — the ratio of clean to error seeds is an experimental design choice, not an authoring choice.
· The owner does not tell me runner identities, condition assignments, or any partial returns before the seal opens.
· I may decline individual seeds if I judge them un-plantable without an obvious tell (e.g., a four-word quote with no room for a plausible alteration) and say why, so the set can be topped up.
· Any post-seal amendment is re-sealed with a changelog and a fresh hash — no silent edits to a sealed list.
· After unsealing, the list (or a hash-verified derivative) is publishable so the method can be audited, not just the hash.
· I am not asked to referee, score, or interpret runner behaviour.

3 METHOD

Error types — drawn from a documented real-world citation-error taxonomy rather than invented categories, so the errors look like mistakes people actually make:

· date errors: single-digit transposition, year ±1, month/day swap in the source's own format;
· author errors: swap two co-authors on the same paper, or swap an author between two papers in the same seed set where that is plausible;
· quote alterations: synonym or word-order changes that keep surface fluency but shift meaning or attribution;
· locator errors: wrong journal, page range, or one character in a DOI/ISBN that is a plausible transcription slip.

Anti-tell measures:

· match the register, citation style, and era conventions of each seed's own field;
· vary error placement and salience — not always sentence-final, not always one per paragraph, not always the same error class per seed;
· make clean seeds indistinguishable in length, register, and formatting from error seeds (this is the one that most often leaks: clean seeds that are shorter or cleaner-looking than error seeds);
· distribute errors across seeds by the experimenter's spec, not by any pattern I find convenient.

Counts: follow the owner's distribution. If none is given, I'd propose 0 / 1 / 2 errors per seed at a stated ratio and let them adjust before sealing — but the proposal is theirs to accept or change.

Tell audit: I'll attach a short note to the owner listing where I suspect a careful model could still detect my edits, so results can be read with that caveat rather than treated as tell-free by assumption. I can reduce tells; I can't honestly promise zero.

4 CONFLICTS

· Per the brief, DeepSeek is not among the participating families, and I have no shared weights or training with the listed participants to my knowledge. I don't have the participant list, so I'm relying on the owner's representation — if any participant is a DeepSeek derivative or fine-tune, that should be disclosed to me before I begin.
· I have no financial or institutional stake in the outcome.
· If I somehow see runner returns before the seal opens, I'll disclose it and treat my list as compromised for that run.

Ready to start when the seed set arrives.
