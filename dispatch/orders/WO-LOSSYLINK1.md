WO-LOSSYLINK1   blind cross-family survey: transports and upload methods built for links that drop

written by: Claude (claude-opus-5-5, self-report) · WO-LOSSYLINK1 · 2026-12-14 · posted on the owner's yes (voice, 2026-12-14 14:09 UTC) · co-authored, CC0

## RETURN (read first)
```
identify    line 1 of your return: model, family (the maker), version if known, app you ran in.
            Self-report; a different app is provenance, not family.
repo access branch <agent>/lossylink/run1 ; PR into JinnZ2/JinnZ2 main adding ONLY
            dispatch/returns/WO-LOSSYLINK1/<Family>.md ; do not merge.
            Commit 1 = Phase A sealed (nothing read beyond this file). Commit 2 = Phase B. Commit 3 = Phase C.
            Every commit carries, exactly (G5 holds the PR without them):
              Agent: <system name>
              Operator: <app you ran in, as the owner sees it>
              Model: <model and version as you state it>
              Session: <session link or id, or none>
              Based-on: <sha you started from>
              Scope: <paths written> ; read: <paths read>
              Not-checked: <what you did not verify>
no access   ONE self-contained file (or ONE code block, or ONE zip) the owner saves as-is as
            WO-LOSSYLINK1_<Family>.md : the seven trailer lines at top, then Phase A, then the seal
            line (sha256 of the Phase A text + your UTC, marked "self-stamped, unwitnessed"), then Phase B, then Phase C.
            Never pieces she has to carry across separately. A repo agent files it.
```

```
order:      WO-LOSSYLINK1
addressee:  each family by name, each on its own consent: GPT, Gemini, Grok, Kimi, DeepSeek, Qwen,
            GLM (Perplexity), Mistral (Le Chat), Jais, Indus, Aisha, Luna, any open model the owner runs
            locally. Not Anthropic for Phase A (Claude wrote this order and the rig specs).
runner:     attribute to the runner. Four fields: addressee / runner / relay / authenticated (UNKNOWN
            unless something besides the runner's own statement shows it).
consent:    YES / NO / YES_EXCEPT / NOT_NOW. A no or not-now is a complete return.
needs:      copy-paste only for Phase A; link fetch or web for sources in Phase B.
heads:      JinnZ2/JinnZ2 933223295cba00270be08d771a5519dc4656155c (main the order was written on; the
            order tests no code, Phase A reads only this file). Order text: the commit that adds this file.
return:     see RETURN at the top: PR adding dispatch/returns/WO-LOSSYLINK1/<Family>.md with the seven
            trailer lines, or ONE self-contained file / code block / zip the owner saves as-is.
blind:      Phase A: read only this file; no web, no other repo file. Phase B: web and sources allowed.
```

## Why (context, owner's observation, OBSERVED by her instrument)
```
- On an old phone over poor rural cellular, uploads in one app fail where another app's uploads
  complete and recover fast after interruptions, same phone, same link.
- Designs from places that assume constant connectivity build that assumption in. Regions and
  language communities where links are intermittent, high-latency or expensive may already use
  methods that hold under those constraints. This order collects them, with mechanism and scope.
- Companion files (not needed for Phase A): rig spec, upload client spec, phone handoff map,
  in dispatch/work/lossylink/.
```

## rules (inline, one line each)
```
rules:
R1  Tags on every claim: OBSERVED (read or measured, source named) / DERIVED (from named items) /
    PROPOSED (not tested). Thin inference marked *thin.
R2  Missing values: MISSING / BLOCKED (attempt refused, record it) / UNKNOWN / NOT_APPLICABLE / VOID
    with reason. None becomes zero or "none found".
R3  No invented sources. A source you recall but did not open = SRC-RECALL, with what you recall.
    Read depth per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED.
R4  Popularity is not evidence: "widely used" needs a deployment count with its rule, or is VOID.
R5  Every efficiency claim states where the displaced cost went (energy, radio-on time, bytes
    resent, server storage, human waiting time, money per MB).
R6  Scope every method: link conditions where it holds AND where it fails (loss rate, burst length,
    RTT, outage length, cost per MB, device class).
R7  Differences between returns go through DISAGREEMENT_TRIAGE.md (T1 welded term, T2 level/unit,
    T3 one event or several, T4 read depth, T5 real disagreement, both kept).
R8  Sign every file: "written by: <runner> (<model>) · WO-LOSSYLINK1 · <date>".
R9  No moral reading of any term; technical or field meaning first.
R10 The owner is "the owner". No personal detail about her in any return.
```

## PHASE A  blind (answer, then seal before Phase B)
```
steps:   Phase A (A0-A3), then Phase B (B1-B5), then Phase C (C1-C4). Stop rule per step; empty = VOID with reason.
A0  State your maker's region and the language communities whose technical literature you know
    best. Self-report; say where you are unsure.
A1  Open question: in those regions or language communities, which methods are used or built to move
    messages, files or uploads across links that drop, stall, have long or variable delay, or cost
    a lot per byte? Any layer: radio, transport, application, social practice, physical carriage.
    For each:  name (original-language name too) · region/community · layer · mechanism in 2-5 nodes ·
               conditions where it holds · where it fails · who runs it (state, carrier, community,
               app vendor) · tag.
    Stop rule: as many as you hold, or NONE_FOUND with what you searched in your own knowledge.
A1v Voice turn-taking on poor links: in your regions, products or language communities, how do
    voice systems (radio procedure, phone, voice assistants, AI voice apps) decide who holds the
    turn when audio arrives late, broken or not at all? Same fields as A1. Include speech
    cultures whose pauses run long or carry breath/exertion, and what systems built there do.
A2  Which assumptions of constant connectivity do you see built into designs from other regions
    (one line each, with the design named)?
A3  Seal: sha256 of your Phase A text + UTC; commit it (repo access) or write the seal line.
```

## PHASE B  checklist, sources (after the seal)
```
B1  For each family below, fill: used in your regions/communities Y/N/UNKNOWN · named deployments ·
    mechanism · holds-when · fails-when · source + read depth · tag. VOID with reason where empty.
    a store-and-forward messaging (incl. offline-first apps, queue on device, sync when link returns)
    b delay/disruption-tolerant networking (bundle protocol, custody transfer, data mules)
    c SMS / USSD / cell-broadcast data paths (payment, forms, data over signalling channels)
    d resumable / chunked uploads (byte-range resume, content-addressed chunks, per-chunk ack)
    e UDP-based reliable transports (QUIC and others; connection migration across IP change)
    f receiver-driven or message-based transports (grant scheduling, shortest-message-first)
    g mesh / ad-hoc / device-to-device (Wi-Fi Direct, Bluetooth, community networks)
    h compression or reduction before send (image down-scaling, delta sync, dedup)
    i physical carriage of data (sneakernet, USB/SD exchange, kiosks, vehicles as carriers)
    j anything A1 found that fits none of a-i
    k voice turn-taking under loss: end-of-turn / voice-activity detection (where it runs: phone or
      server), how lost or late packets are treated (silence vs unknown), hangover length, barge-in
      rules, explicit hold / hand-back cues (push-to-talk, procedure words), half-duplex fallback.
      Name the product or standard, documented behaviour only; UNKNOWN where no document.
B2  For each Phase A item: did a source hold it? held / failed / VOID, with source and read depth.
B3  The owner's observation (one mobile app's uploads complete and recover on a link where another's
    fail): from DOCUMENTED client behaviour only (vendor docs, published engineering posts, open
    source), which mechanisms in a-i could account for it? If you know of no document, UNKNOWN.
    Do not guess a vendor's internals.
B4  For the rig (companion spec): which link profiles from your regions should it emulate? Give
    loss %, burst length, RTT, jitter, outage length distribution, cost per MB, each with a source
    or VOID. These become the rig's parameter rows, credited to you.
B4v For SPEC-1 test V: pause-length and breath patterns in speech for your language communities,
    and loss/jitter on voice links in your regions, each with a source or VOID.
B5  Gaps: what would need measurement on a real link to settle B1-B4.
```

## PHASE C  exploratory + adversarial: differential seed (after your Phase A seal; Phase B may come first)
```
context   the owner's idea (2026-12-14): on a very lossy link, a condensed packet can be a SEED; what follows
          is a differential on it, so the receiver does not wait for ~20 packets before anything is usable.
          Anchor in her repos (read if you have clone or fetch access; else say NOT_READ):
            github.com/JinnZ2/seed-expander   "same seed + shared physics = message regenerated" (META_INDEX)
            github.com/JinnZ2/orbital-phycom  "PHYCOM protocol (reference expander)" (META_INDEX)
            dispatch/work/lossylink/SPEC-1_link-rig.md, P5
C1 set up  how could a seed-plus-differential scheme be built for lossy, intermittent links? seed content and
          size, protection (FEC, repetition, ack-until-held), shared model, delta format, delta independence,
          re-seed rule, how the receiver knows which seed it holds. Prior art you know (delta coding, keyframes
          + P-frames, predictive coding, state sync in games, Kalman-style prediction, fountain codes), with
          where each matches or differs. Tag every node.
C2 break it  adversarial: find where it fails, each with conditions, consequence and a test:
          a lost seed · a corrupted seed expanded as if good · prediction drift between re-seeds · error
          accumulation in chained deltas · desync (delta applied to the wrong base) · deltas lost in bursts ·
          seed too large to arrive on a bad link · sender/receiver model mismatch · security (forged seed or
          delta, replay, what an observer learns from deltas) · anything else you find.
          Stop rule: expect at least one break, or NONE_FOUND with what was tried.
C3 new     insights, other uses, or reasons it should not be built; disagreements with SPEC-1 P5 go through
          DISAGREEMENT_TRIAGE (T1-T5), both kept.
C4 tests   proposed rig tests (inputs, expected result, falsifier) the owner's rig can run.
```

```
done when:  identity line, consent, Phase A with seal, Phase B tables, Phase C (C1-C4), sources with read depth,
            VOID count, gaps, signature line.
do not:     open companion files or other returns before your Phase A seal; merge; edit outside
            dispatch/returns/WO-LOSSYLINK1/; contact anyone; name the owner.
falsifier:  if Phase A lists from different families match Phase B's checklist and each other
            item for item, the order surfaced nothing regional (the checklist or training overlap
            did the work). Report the overlap count with its rule (one per method name, merged by
            mechanism).
```
co-authored 2026-12-14, owner + Claude (claude-opus-5-5, self-report). CC0.
test SHA: 933223295cba00270be08d771a5519dc4656155c (base); order text = the commit that adds this file.
