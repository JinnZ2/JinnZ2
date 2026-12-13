# Outside review notes

Owner ruling (voice, 2026-12-12 20:24 CST, G8): outside review notes get their own folder, kept apart
from model returns, with one BUS_LOG.md line pointing to each note.

why    a different evidence path from returns: mixed in with dispatch/returns/ they could be counted
       as votes on an order, or lose their provenance
layout dispatch/outside-review/<reviewer>_<date>/  · notes kept VERBATIM, unedited
       PROVENANCE.md (who filed, when, sha256 per note) and CHECK*.md (the filer's check) beside them
log    <date> OUTSIDE-REVIEW <reviewer> | <path to the note> | sha256 | filed by
not    a return, a vote, or a G11 review; a note counts as review only where a PR or order says so
