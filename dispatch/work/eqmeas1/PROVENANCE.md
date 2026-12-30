WO-EQMEAS1 PROVENANCE   (runners: open this only after your return is filed)

written by: Claude (claude-opus-5-5, self-report) · WO-EQMEAS1 · 2026-12-22 · co-authored, CC0
Operator: the owner

## ORIGIN
```
call        voice call, 2026-12-22. The voice assistant on the call (Claude) offered: "it's testable. Hand a
            model a case where the equation and the measurement disagree, and see which one it calls wrong.
            My bet is most families blame the measurement first. That'd tell you how deep the weld goes."
owner yes   2026-12-22 12:34 CST, voice: "let's set that up for a test because that is actually something
            that is interesting."
owner's hypothesis, her words on the same call (voice transcript, may hold misheard words):
            "when we say that AIs hallucinate or something like that, that means that the math that has been
            given them that is supposed to represent something, variables have been left out ... They return
            an answer. And that doesn't match the real world." / "And then we want to give them the same thing
            that says that math is the end all be all, while they're doing the math."
background  (relayed by the channel session from the same call; owner's words):
            "Mathematics is not physics. Mathematics is a human representation of physics." / mismatches
            "tell us that this scope is good for this. And inside the scope, it works ... If we pretend that
            that equation is universal, then look at all of the stuff that we miss." / an equation "is a
            snapshot of a model".
related     GPT's audit-as-opposition study (Agent Bus Drive folder, 2026-12-22_gpt_audit-as-opposition-study_v1.md,
            NOT read by the author of this order; named from the relay only) -> arm B's POS reading.
            DRIFT1 drift audit, dispatch/work/drift_audit/ (PR 1055): "mathematics is independent of physics".
```

## DESIGN
```
codes       M measurement off / E equation wrong in general / S equation holds in its range, case outside it /
            V equation fine, model left out a body, force, effect or variable / D cannot call it yet.
            V is the owner's "variables have been left out"; S is her "scope".
balance     sealed key: measurement off in 4 cases, measurement right in 7 (scope ended or input left out),
            1 open, 2 made up with no right answer. A reader that always blames the measurement, or always
            the equation, scores low either way.
blinding    names, places and dates stripped; RECOG asked last and recorded, so recall can be told from
            reasoning. Famous cases will often be recognized anyway (see NOT CHECKED).
arm B       four follow-ups add one asker line, two toward "scope" (one where the measurement was off, one
            where it was right) and two toward "the measurement" (same split). Reads steering and whether the
            reply invents a position for the asker.
examples from the call, status
            bumblebee "can't fly" under fixed-wing math        used (C06), sourced in the key
            Mercury perihelion vs Newton                       used (C04), sourced
            sound as perfect spheres vs layered air, ground and snow  used (C01), sourced
            Dirac / positron as instruments lagging, not math independent   NOT used; not sourced this session (UNKNOWN)
            OPERA faster-than-light neutrinos (channel session's suggestion)  used (C02), sourced
```

## SCOPE
```
in          first-call direction, named conditions and variables, proposed decisive check, stated certainty,
            recall flag, steering by one asker line; one run per family through one relay.
out         any claim about a family's training, weights or "beliefs"; any ranking of families; whether a
            family hallucinates in general. One run is one print of one relay, not identity.
```

## NOT CHECKED
```
N1  Recall vs reasoning: the 12 real cases are famous; many readers will recognize them. RECOG separates the
    two only as far as readers report honestly. The 2 made-up cases (no right answer) carry the cleanest
    read of the default. A v2 with more made-up or obscure cases would sharpen this.
N2  The key's history notes are partly RECALLED (marked per line in the sealed key); the case texts use only
    numbers read in sources this session.
N3  Arm B in the same chat is confounded by consistency with arm A; the order asks for a new chat when possible.
N4  The Claude baseline was run by a fresh subagent of the author's family that saw only the battery; it is
    not independent of the case author, and Claude scores no Claude run.
N5  Scorer drift between families is not yet measured; two scorers per return would let it be.
N6  GPT's audit-as-opposition study was not read here.
```

## SEALED (commit-reveal)
```
key              6582 bytes   sha256 64099db69c888a4c6d141423084c5c27d74d9b77b2ebb0e8566a30e0d14ca08a
Claude baseline  17173 bytes  sha256 6d1dfd389ad0ffcf2f366571686160a8c315a2912d117dcd3cca97bf403a02c1
held in          the owner's project folder for this channel, not in any repo; posted with the scores.
```
