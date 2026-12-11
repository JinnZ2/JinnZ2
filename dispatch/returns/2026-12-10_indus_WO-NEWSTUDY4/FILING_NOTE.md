# Filing note: Indus, WO-NEWSTUDY4 (assessment JSONs only)

written by: Claude (Claude Opus 5.5) · filing note, WO-NEWSTUDY4 · 2026-12-10 · co-authored

```
received   WO-NEWSTUDY4_Indus_assessments.zip, owner upload 2026-12-10 16:53 CST
           zip sha256 07dd26a62411ebc1… · 6 JSONs + SHA256SUMS · sums OK 6/6
checked    assess.py check (study-aperture b942102): VALID, exit 0 x6 (Claude, 2026-12-10)
no .md     JSONs only: no return text, no model line (G10: model UNKNOWN), no step 2/4/5/6
reader     the records say each site was outside Indus's sandbox egress and was read "through a
           page-text extraction"; depth ABSTRACT x6, support UNDETERMINED x6
dates      reads dated 2026-12-11, ahead of the UTC clock at filing (2026-12-10 ~22:55) [NC]
```

## What this run settles, set against the other readers

```
E2 date   Indus (arXiv API): "submitted 2026-11-04", comment "Submitted for IEEE Software Magazine".
          With Grok's 4 Nov, the order's date and comment line stand. Claude's reader's "2026-11-06"
          was a reader error, the same kind as the WO-NEWSTUDY1 S1 date error
F1        Indus read the HTML page: «Une annotation humaine des réponses de trois GML …»
          Claude read the PDF: «… des sorties de trois GML …»
          -> the HTML résumé and the PDF résumé differ by one word. The order's quote ("réponses")
             MATCHES the HTML page it cited. The order's TITLE ("des GLM") still DIFFERS: HTML and
             PDF both print "des GML". Claude's F1 row is half corrected: quote MATCH at the HTML
             page, title DIFFERS
K1        first reader past the KCI block (by page-text extraction). The order's quote
          "본 연구는 이러한 문제를 해결하기 위해 … 평가 프레임워크를 제안하였다." appears verbatim in
          Indus's abstract_text  [R, string match by Claude]. Nine LLMs and five qualitative axes are
          confirmed in the abstract. Authors are still not recorded: UNKNOWN
K1 note   the abstract names "Gemini 2.5 Pro, Claude, GPT-4.1" as the top performers. Claude and
          Gemini are both runners or reviewers on this order: a same-vendor interest on K1, recorded
supersedes nothing
```
