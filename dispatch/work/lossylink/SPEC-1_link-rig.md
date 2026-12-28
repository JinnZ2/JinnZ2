SPEC-1  lossy-link test rig  (stdlib Python, phone-buildable)

written by: Claude (claude-opus-5-5, self-report) · WO-LOSSYLINK1 companion · 2026-12-14 · posted 2026-12-14 · CC0
status: PROPOSED, nothing built or run. Return path for any builder: PR adding
dispatch/work/lossylink/rig/ with the seven trailer lines, or one zip.

## Shape
```
workload ──► sender protocol ──► LINK (loss, delay, outage, rate) ──► receiver protocol ──► metrics
   ▲                 ▲  acks / grants / missing-chunk lists flow back through the same LINK  │
   └──────────────── seed (deterministic) ─────────────────────────────────────────────────┘
```
- discrete-event sim: heapq clock, no sockets, no threads → runs in Pydroid/Termux/a-Shell/Pythonista,
  same output for same seed on any device.
- one file per part, stdlib only: link.py · proto_tcp.py · proto_quic.py · proto_homa.py ·
  proto_chunk.py · workload.py · run.py · test_rig.py
- optional real-trace input: CSV `t_ms,up,down` (1/0 link state) logged from a real phone → replaces
  the outage model. The rig's numbers mean nothing for a real road until a trace is fed in (OPEN).

## LINK model (parameters; every default VOID until a source or trace fills it)
```
field            model                                       source slot
loss             Gilbert-Elliott 2-state (good/bad):         WO-LOSSYLINK1 B4 / trace
                   p_gb, p_bg, loss_good, loss_bad  → mean loss AND burst length separately
rtt_base_ms      constant per profile                         B4
jitter           lognormal(mu, sigma) added per packet         B4
reorder          prob + max displacement                       B4
outage           on/off renewal: up ~ exp(λ_up), down ~ Pareto(α, x_min)   heavy tail = long dead zones
                 down ≥ T_reset → endpoint IP changes (tower/network switch)
rate_kbps        token bucket up/down, asymmetric                B4
queue_pkts       drop-tail buffer at bottleneck (bufferbloat knob)
mtu              bytes
cost_per_mb      for the "bytes wasted" money column (owner reads money as breadcrumb, physics = bytes, radio-on s)
```
profiles (names only; numbers VOID until B4 returns or trace): rural-LTE-edge · 3G/EDGE fallback ·
GEO satellite · LEO satellite · fuel-stop Wi-Fi · moving-vehicle tower handoff · metered prepaid.

## Protocols under test (each a behavioural model, not a wire-compatible implementation)
```
P1 TCP-like stream     one byte stream; cumulative ACK; Reno-style cwnd; RTO w/ exp backoff (cap);
                       in-order delivery → head-of-line blocking; IP change = connection dead;
                       app policy knob: restart-from-zero vs app-level resume (models a typical upload)
P2 QUIC-like           multiple streams on one connection; loss on stream k stalls only k;
                       connection ID survives IP change (migration) after 1 RTT path validation;
                       0-RTT resume knob; same congestion control as P1 (isolate the stream effect)
P3 Homa-style          message, not stream; first RTTbytes sent unscheduled; rest only on receiver
                       GRANT; receiver grants shortest-remaining-message first (SRPT); no connection
                       state to lose → outage just pauses grants; retransmit by receiver RESEND request
                       NOT modelled: switch priority queues (absent on cellular; the scheduling point
                       moves to the receiver/server). Flag in output.
P4 chunked-resumable   message cut into content-addressed chunks (sha256); receiver keeps chunk set;
                       after any break sender asks "missing?" and sends only those; per-chunk ACK;
                       chunk size knob (fixed or adaptive to observed outage spacing)
```
P5 differential seed   (added 2026-12-14 on the owner's request; hardened rev2 after Indus's breaks, SPEC-4)
                       sender ships a layered SEED (core usable alone + refinements), protected by fountain code
                       and a harder-protected header (seed_id, cryptographic hash, MAC, expander_id); receiver runs
                       the SPEC-4 state machine: NO_SEED / REJECTED / VERIFIED / UNVERIFIED, never renders an
                       unverified expansion as plain output; DELTAS reference the seed or an ACKED state only, carry
                       (seed_id, base_id, seq, H(base)), supersede earlier deltas on the same fields; sender mirrors
                       the receiver's expander (closed loop) and re-seeds before ε_max
                       knobs: core/refinement seed sizes, FEC rate, header repetition, interleave depth, delta
                       anchoring (chained | seed | acked), re-seed rule (closed loop | fixed N_max), MAC length,
                       padding, expander determinism (raw | quantized hash), admission rule on/off
Same workload, same seed, same LINK for all five → differences are the protocol's.

Anchor (OBSERVED at META_INDEX depth only; repos not read in this session, out of its access scope):
  JinnZ2 META_INDEX.md: "Seed-Expander Connective Layer | Pluggable expander: same seed + shared physics =
  message regenerated" (github.com/JinnZ2/seed-expander) and "orbital-phycom | PHYCOM protocol (reference
  expander)" (github.com/JinnZ2/orbital-phycom; audit lists tests/test_seed_expander.py,
  tests/test_noise_and_recovery.py). A builder with clone access reads both READMEs and uses the
  orbital-phycom expander as P5's reference model; anything P5 assumes beyond those lines is PROPOSED.

## Workload
```
mix of message classes (sizes VOID until set by owner use): tiny (voice command / sensor reading),
small (text, form), medium (photo), large (video clip, log bundle). Arrival: Poisson or replayed list.
deadline per class optional (a voice reply is worthless after N s).
```

## Metrics (per protocol × profile × seed)
```
completion_time   per message; p50 / p90 / p99 / p99.9 by size class
slowdown          completion_time / ideal(size, rate, rtt)       (Homa's own metric, comparable)
tail_ratio        p99 short-message slowdown, P_x vs P1           (tests the "~13x" claim in THIS link class)
bytes_wasted      bytes sent − message bytes; split: retransmit / restart-from-zero / duplicate chunk
radio_on_s        time with packets in flight or awaiting ack (battery proxy)
cost              bytes_on_wire × cost_per_mb
completed_by_deadline   fraction
failed            messages never completed within run horizon (not dropped from tails: counted)
useful_at_t       (P5, and P4 for partial files) fraction of the message the receiver can use at time t,
                  vs waiting for all packets; time_to_first_useful
pred_error        (P5) receiver's reconstructed state vs true state, over time; drift between re-seeds
desync_events     (P5) receiver applying deltas to the wrong base; time to detect and recover
```
Output: one JSON per run + one text table; header carries seed, profile values with their tags, SHA of rig.

## Tests (test_rig.py)
```
T1 determinism        same seed → identical JSON
T2 conservation       delivered bytes == message bytes for every completed message
T3 zero-loss sanity   loss=0, no outage → all four within one RTT of ideal; bytes_wasted == 0
T4 outage = restart   P1 with restart policy wastes ≥ bytes sent before outage; P4 wastes ≤ one chunk per break
T5 HOL                single lost packet on stream 1 delays stream 2 in P1, not in P2
T6 SRPT               with mixed sizes, P3 short-message p99 ≤ P1's on the same run
```

## Claims this rig can test (PROPOSED → tested only when run on a sourced profile or real trace)
```
C1 Homa's short-message tail gain (owner relayed ~13x from Ousterhout's talk; datacenter, SRC-RECALL:
   Montazeri et al., SIGCOMM 2018) — does any of it survive on a lossy, intermittent, high-RTT link
   with no switch priorities? falsifier: P3 tail_ratio ≈ 1 on all non-datacenter profiles.
C2 For uploads across outages longer than T_reset, resumability (P4) dominates congestion control
   choice (P1 vs P2). falsifier: P2 migration alone closes most of the gap.
C3 There is a chunk size optimum set by outage spacing, not bandwidth. falsifier: flat curve.
```
C4 differential seed (P5): time_to_first_useful beats P1-P4 on burst-loss profiles while pred_error stays
   bounded between re-seeds. falsifiers: a lost or corrupted seed costs more than P4's restart; pred_error
   grows past usefulness before the next re-seed; chained deltas desync under bursts.
T7 seed loss          P5 with the seed dropped: receiver must report NO_SEED, never expand a stale or wrong seed;
                      deltas buffered by seed_id applied once the seed lands
T8 model mismatch     P5 with sender/receiver models differing: compatibility probe fails before any output
Seed tests T9-T14 from Indus (WO-LOSSYLINK1 return, C4 T1-T6), credited; T15-T17 from SPEC-4 (breaks i, k, l):
T9  seed floor (Indus T1)   4 KB seed, 1 KB/30 s, 10% random loss, fountain on → held < 3 min; falsifier > 10 min.
                            Sweep link cap vs core-seed size; report the floor (SPEC-4 g)
T10 corrupted seed (Indus T2) 1% bit errors, hash on → REJECTED, more symbols requested; falsifier: any expansion
                            accepted with a bad hash. T10b hash-valid out-of-domain seed → REJECTED(domain)
T11 drift (Indus T3)        50 chained deltas, no re-seed → sender re-seeds before threshold; falsifier: VERIFIED
                            shown past it. Arms: closed-loop vs fixed N_max
T12 burst (Indus T4)        5% duty, 200 ms bursts; chained vs seed-anchored vs acked-anchored, interleave sweep;
                            falsifier: all arms equal (independence doing nothing)
T13 desync (Indus T5)       two interleaved seed streams → 0 deltas applied to the wrong base
T14 ratio (Indus T6)        bytes(seed+deltas+FEC+auth+re-seeds)/bytes(message) per content type, + energy;
                            ≥ 1 → P5 VOID for that type (admission rule)
T15 security (SPEC-4 i)     forged seed → REJECTED(auth); replay → dropped; passive-observer reconstruction error
                            with/without AEAD + padding
T16 determinism (SPEC-4 k)  same seed, two platforms/library versions → quantized expansion hashes equal
T17 identifiability (SPEC-4 l) noise sweep on inverse-search recovery → 0 accepted below the fit margin

not checked: P5's expander not read from the anchor repos; no profile numbers; no real trace; Homa model simplified from recall, not from the paper's full text.

## Test V  voice turn-taking through the LINK  (added 2026-12-14, PROPOSED)
```
speaker model   talk spurts + pauses; pause lengths from a mix: short (word gap), breath, exertion
                (heavy-tailed, while working); pause distribution VOID until WO B4v or a recording sets it
audio frames    20 ms packets with sequence numbers through LINK (loss, burst, jitter, outage)
jitter buffer   fixed vs adaptive depth; late frame = lost
endpointers
  E1 naive          silence ≥ H ms on the RECEIVED stream ends the turn; missing frames count as silence
  E2 loss-aware     missing / late frames = UNKNOWN; the silence timer pauses during UNKNOWN
  E3 adaptive       H = H0 + a·jitter + b·(current loss burst) + c·(recent pause lengths of this speaker)
  E4 breath-aware   breath / exertion noise classed as "holding the turn", not silence
  E5 explicit       hold cue extends, hand-back cue ends (push-to-talk, procedure word, tone); timer only as backstop
both directions  uplink: speaker → endpointer (cut-off). downlink: AI audio with gaps → listener thinks
                 the AI finished → starts talking → overlap / barge-in
metrics
  false_eot_rate     turns ended while the speaker still held it / all turns
  words_cut          speech after a false end-of-turn that was dropped or answered over
  overlap_s          both sides sending at once, per minute
  reply_latency      true end of speech → reply start (the cost side of a longer hangover)
  handoffs_clean     turns handed over with no overlap and no cut
claims
  V1 under bursty loss, E1's false_eot_rate rises with burst length; E2 holds it near the zero-loss value.
     falsifier: E1 ≈ E2 across profiles.
  V2 E3/E4 cut false_eot without raising reply_latency more than the hangover added. falsifier: latency
     grows one-for-one with the cut reduction.
  V3 E5 (explicit hand-back) gives the lowest overlap_s on outage-heavy profiles. falsifier: E2/E3 match it.
not modelled: speech recognition errors; echo cancellation; the vendor's real thresholds (VOID).
```
