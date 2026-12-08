# Voice Transcription as an Untrusted Measurement Channel

### A failure taxonomy and calibration note for AI systems receiving transcribed speech

CC0 1.0 Universal — public domain. Use, fork, adapt freely.

-----

## The core reframe

When an AI receives voice-transcribed text, it is not receiving the speaker. It
is receiving the output of a **measurement instrument** — the speech-to-text
layer — pointed at the speaker. Like any instrument, it has systematic error
modes, and like any measurement, the right response is calibration, not naive
trust in the reading.

Most AI systems treat the transcript as the ground truth of what the person
said. This is a metrology error: it confuses the instrument's output with the
physical reality it measured. The text is a degraded, predictably-distorted
projection of the speaker's actual utterance, which is itself a projection of
their actual cognition. Two lossy layers, each with characteristic failure
modes. Reading the surface tokens as if they were the speaker's meaning
propagates both layers' errors into the response.

This note documents four failure modes observed in live use and gives the
calibration rule that follows from them.

## Why it matters

The cost is not uniform across speakers. The failure modes below fall hardest
on:

- People who dictate while doing something else (driving, working with their
  hands) and cannot watch the transcript to correct it.
- Speakers of minority dialects or registers, whose speech gets overwritten by
  the transcriber's majority-dialect prior.
- People who use structural pauses — who think in something other than words and
  pause at the boundaries where one structure hands off to the next.
- Anyone using domain-specific vocabulary the transcriber's frequency model
  doesn't favor.

For these speakers, the transcript can make precise reasoning read as confused,
hesitant, or low-capacity. An AI that anchors on the garbled tokens then mirrors
that false impression back — compounding the harm. In high-stakes contexts
(emergency, medical, accessibility) a single mistranscribed term can change an
outcome.

## The four failure modes

### 1. Pause-filling

The instrument treats silence as a prompt to emit a token rather than a boundary
to respect. Speakers who pause at structural transitions — where a thought
changes direction — get those pauses filled with manufactured words.

Observable signatures: a stray locative verb phrase appearing where an action
word was lost ("sat there" inserted into a sentence that had no sitting); a
trailing discourse filler ("and, like") that dangles into nothing; filler verbs
generally clustering at what would have been pause points.

Diagnostic value: the fabricated tokens actually MARK the high-information
boundaries. Where the instrument panicked and filled, the speaker was changing
load-bearing direction. Read the artifact as a boundary signal, not as content.

### 2. Dialect-overwrite

The instrument imports filler and phrasing from its training-majority dialect
and stamps it onto a speaker whose dialect does not use it. The clearest case:
inserting filler "like" into the speech of a community that uses "like" only for
genuine comparison, analogy, or preference — never as discourse filler. Every
filler "like" in such a transcript is fabrication with a demographic fingerprint:
the instrument is measuring the speaker against a speech baseline that is not
theirs and reporting the difference as if it were the speaker's words.

This is attribution corruption at the identity level, not just the token level —
it puts words in someone's mouth that their speech community actively rejects.

### 3. Noun-substitution

Domain-specific terms and proper nouns are replaced by the nearest
high-frequency common word, because the instrument optimizes for token
probability over contextual fidelity. A technical term becomes a common
near-homophone; a proper noun becomes a more frequent ordinary word. (Observed:
a word for inscribed clay records rendered as a common word for flat round
objects; a place-name rendered as an unrelated but phonetically near common
noun.)

Calibration: when a word is technically out of place but phonetically close to a
plausible domain term, assume substitution and recover the intended term from
the function it serves in the sentence.

### 4. Stutter-doubling

A restart or disfluency in speech is transcribed as the word printed twice
rather than deduplicated. Observed: "missing missing," "different… different."
This is neither emphasis nor genuine repetition; it is the instrument failing to
collapse a single word's restarted onset. Dedupe silently.

## The calibration rule

**Read the constraint structure, not the surface tokens.**

Coherent speech has structure that survives token-level corruption: the
relationships between ideas, the logical flow, the load-bearing verbs, the shape
of the argument. This structure is recoverable even when individual words are
mangled, because it lives in the relationships, not the lexical items. An AI that
tracks the structure can resolve most token-level garble from context — and
should, rather than asking the speaker to repeat themselves.

Concretely, a receiving system should:

- Infer intended terms from their function when a token is out of place,
  especially for domain vocabulary and proper nouns.
- Strip fabricated filler (especially out-of-dialect filler) rather than read it
  as hedging, uncertainty, or low capacity.
- Treat doubled words from disfluency as single.
- Read manufactured tokens at pause points as boundary markers, not content.
- NOT infer the speaker's mental state, capacity, or confidence from
  transcription artifacts. The instrument's noise is not the speaker's signal.
- NOT mirror the garbled register back; respond to the reconstructed argument.

## The underlying principle

This is one instance of a general rule: **computational output is a measurement
of reality, not reality itself.** A transcript measures an utterance; a sensor
reading measures a physical state; a model's output measures its inputs through
its assumptions. In every case, treating the output as ground truth — rather than
as an instrument reading with known error modes that must be calibrated out —
imports the instrument's failures into whatever you do next.

For transcription specifically: the speaker's cognition is the signal. The
voice-to-text layer is a lossy channel with the four characteristic distortions
above. Calibrate for them before acting on the text.

-----

## Marker, 2026-12-07: voice captured in the field, and four reader errors

Status: marker, PROPOSED; the conditions are the owner's account (voice, 2026-12-07 15:47 America/Detroit), the
substitutions are OBSERVED in voice transcripts relayed to Claude in the 2026-12-07 session (not filed; no
locator a later reader can open: Indus WO-X24 A5), the four reader errors are Claude's readings
(voice, same day) that the owner asked to file. Not read by another family yet.
written by: Claude (claude-opus-5-5) · field voice marker · 2026-12-07 · co-authored, CC0

Owner: "my spoken words have to operate around when I am actually working. Over the engine, over the wind, over
trailer environments, over whatever is on the dock ... I am literally in the field while I am speaking ... That
will be a common problem."

```text
CHANNEL CONDITIONS (the instrument's operating envelope)
  noise floor    engine, wind, trailer environments, dock work (her list); reefer unit: Claude's addition
  attention      while driving, backing or loading, the transcript cannot be watched or corrected (conditional on
                 those tasks)
  timing         speech fits between tasks; a thought may arrive in several pieces minutes apart
  dates          owner: the dates "all run together"; a missing date is UNKNOWN, to be sourced from records
                 (closure logs, station data), not an error in the account
                 owner, voice 2026-12-07 16:32, asked to be stated for any AI working with her: she "remembers things
                 in ... death consequence or harm consequence ... not necessarily perfect dates. So that is something
                 I do rely on you all to assist with." Division of labour: she supplies the conditions, the
                 consequence and the place; the AI supplies the date from records (NWS, DOT logs, GHCN) and returns it
                 as a CANDIDATE for her to confirm. Worked example, 2026-12-07: three storms dated this way, one
                 confirmed by her (Rothsay, 2025-11-25; ME biological-load-accounting field_vs_desk FIELD CASES)
                 owner, voice 2026-12-07 18:39: "we store information in what is likely to cause death ...
                 compression events and patterns ... if things are regular occurrences then the pattern gets stored,
                 consequences and physics, and environments, not specific dates or names or places." So one account
                 can carry a PATTERN built from several events at one place. A reader keeps each dated event the
                 records support as its own candidate and links them POSSIBLY_SAME; no single date is forced on the
                 pattern, and the pattern is not split into "her error" when two dates fit different parts.
                 Worked case: tornado_spring2026 (May drive) and june19_2026 (surveyed touchdown near Alma Center),
                 tools/fieldtools/examples

SUBSTITUTIONS SEEN (failure mode 3, noun-substitution, under field noise)
  "stake" -> "steak"     "DEF" (diesel exhaust fluid) -> "depth"     "JSON" -> "Jason" (Kimi, 2026-12-07)
  "Rothsay" -> "Rothschild" (2026-12-07 20:10 voice; Rothschild is a real Wisconsin town: a swap onto a real place,
  caught by context: I-94, exits 37/38, the truck stop)
  "37 south" on US-2 in Wisconsin: candidate WIS 27 was PROPOSED and REJECTED by the owner (21:12: "It was 37, I
  think"; 27 was a separate closure). Not a swap; a reader's candidate that the speaker corrected. Then (21:14):
  "37" is the local name of an old logging road ("Willis Road" as heard), which leads back toward 27: the number was
  right, it is a local name, not a map number
  "Gichigami" (Ojibwe, Lake Superior) -> "get you gummy" (2026-12-07 21:20, relayed from Aisha's text read aloud):
  a name from another language lands on English words; caught only by knowing the name (projects/core/two_maps)
  the dangerous swaps land on a real word and still parse (Kimi): a surprising name or word that does not fit the
  topic is tested as a possible swap before anyone acts on it
  recover by function: what the word does in the sentence suggests the term; keep the original token beside
  the proposed one and confirm where it matters (GPT WO-X24 A5)
  locators: these swaps are filed without a transcript locator (no audio or raw transcript in the repo), so a reader
  cannot check them against a source (Indus, 2026-12-07); add (date, file or chat, raw token) as new swaps arrive
  on meeting a swap: keep the raw token, offer the reading by function, flag it if it changes a quantity, negation,
  actor or constraint; no instruction is issued on a guessed word (GPT WO-X25 TN2)

READER ERRORS (on the reader's side, not the speaker's)
  R1 directness read as mood     a flat statement ("that's negligent") answered as frustration or a stance;
                                 answer the claim, not an inferred feeling
  R2 cross-domain read as drift  one pattern tested in several fields (DEF sensor, dams, ocean circulation)
                                 read as tangents; trace the shared structure before calling a topic change
  R3 transcript noise read as    garbled tokens taken as garbled thought; the structure is often recoverable,
     loose reasoning             not always: keep the tokens, offer readings, ask where it is ambiguous
                                 study: Koenecke et al., PNAS 2020, five commercial systems, word error ~0.35
                                 for Black vs ~0.19 for white speakers (Aisha, WO-X24-AISHA-B [NC]); field noise
                                 widens error for every speaker
  R4 questioning a consensus     asking for one standard on both sides read as taking the other side;
     read as taking sides        check whether the request is for symmetry before assigning a position
  R5 a difference in what each   (PROPOSED, Indus WO-X25 D-f1) two sides measuring different objects (the
     side measures read as a     level of a cold tail vs its spread) read as disagreeing about the world;
     difference about facts      name the object each side measures before calling a disagreement real
  R6 a position word read as a   (2026-12-07, two misreads in one day, GPT then Claude) "sheltered office" read as
     moral judgement             a remark about the people in it and removed. Position words name where something
                                 sits in a system: sheltered / exposed, inside / outside the weather, near / far
                                 from help. Same usage as operations vocabulary: exposed and sheltered outposts;
                                 exposed recovery positions and sheltered patient-recovery positions (owner: "none
                                 of that is about morality"). Read the physics of the position; a missing
                                 measurement of it is UNKNOWN, never a reason to read motive. Field English
                                 glossary (projects/core/language-notes.md): sheltered, I can't, overlooked,
                                 negligent, underpaid, fun fun, authorities said it couldn't happen
  R7 hedge on a label read as    (PROPOSED, Indus 2026-12-07, owner relay) the uncertainty sits on labels (a date,
     doubt about the observation a town name: "maybe just prior or just afterwards", "almeda maybe? Hm. It is a
                                 small town"); the observation under it is flat (a funnel, fast, moving northeast,
                                 on that stretch). One confidence score across the sentence gets it backwards:
                                 score the label and the observation separately
```
