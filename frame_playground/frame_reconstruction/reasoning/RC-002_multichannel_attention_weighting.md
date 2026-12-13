# RC-002 · Multi-channel attention weighting (not if-then rules)

```
RETURN  (read first)
  Model WITH repo access (JinnZ2/JinnZ2): post your use of this card back as a PR
    beside this file, with the gate's provenance lines in the PR body:
    Agent, Model, Session, Based-on (this card's id + version).
  Model WITHOUT repo access: return ONE self-contained file (or ONE zip) holding
    your filled output template (section 8) and anything you ran.
    Never pieces the owner has to copy one by one.
```

```
id          RC-002
version     0.2 (2026-12-13; ice section 2.7 and guard G8 added from the same call)
status      proposed in a PR; not merged
authorship  co-authored: owner (Kavik) states the method and the field observations;
            Claude (Duet thread session) encodes it; the translation lines are Claude's
license     CC0
tags        OBSERVED  = owner's field observation, verbatim (channel: voice call 2026-12-13,
                        driving a loaded truck; speech recognition, so small word errors)
            OWNER-SUM = owner's account, as summarised by the session, not verbatim
            TRANS     = Claude's translation of an OBSERVED line into model terms
            UNCHECKED = physics reading by Claude, not verified against a source
            VOID      = unfilled; kept, not dropped
scope       working constraints only: loaded tractor-trailer, Upper Midwest, winter,
            grades, wind; no other personal detail
```

## 1 · Why the card exists

Owner, voice call 2026-12-13 (OBSERVED, verbatim):

> "if models have it simple and just if this then that then it's not quite understanding what what is going on so i'm trying to get models more in touch with like the physical dynamics of actually what is going on"

```
failure mode   cue -> rule -> action   (lookup table)
               one channel read at a time; a channel that goes quiet reads as "nothing";
               each hazard scored on its own; no state until a rule fires
fix            every channel reports all the time against its own baseline;
               context and what is coming re-weight the channels;
               the output is where attention goes; action is a later, separate layer
```

## 2 · Centre · attention allocation

```
TRANS (Claude), structure only; every number VOID
  channels      c = 1..n, each with a baseline b_c(conditions)
  deviation     d_c(t) = shape of the departure from b_c
                (spectrum, location, onset, trend), not a scalar
  weights       w_c(t) = f(conditions, coupled hazard axes, what is coming)
                f: VOID (not a rule table; owner's practice, not yet written)
  state         one picture: for each hazard axis, the margin left
                (lateral, push/pull along the rig, traction, braking, power)
  output        attention allocation A(t) = which channels, how hard, for how long
  action        separate layer; fires only when a margin closes; threshold VOID
  key point     a cue changes w (the weights), it does not select a row in a table
```

### 2.1 Channels

| channel | owner (OBSERVED, verbatim unless marked) | TRANS (Claude) |
|---|---|---|
| vestibular | "my equilibrium, my ears are telling me that the balance is angling to the right, then I know the truck is on the right. It, the angle is to the right." | cross-slope / crown of the road; sets a lateral bias |
| auditory: engine | "if the engine is making a, a higher pitch noise, it is working harder. If it's making a lower pitch noise, it is lugging. I need to adjust at each of those. If it is making a grinding noise, then that is something that I really need to consult immediately." | pitch = load state; grinding = out-of-family signature |
| auditory: tires, spectrum + stereo | "I hear sound like I visualize a graph. This kind of nuance over here on the right tire at this moment means I ran something over... It was a stick. This sound over here on my left that is coming could either be from the wind that is currently there, a car passed. I hear the difference in that. So it is like a visual graph that is made up of colors in a shape. except for sound." | live spectrogram with a left/right map; classify by how the shape departs from the hum |
| auditory: road surface | "it has a frequency differentiation... when it is pulled up through the threads, you can hear that. That creates a different vibration and a different sound. because of how the contact is. When it goes to ice... that becomes kind of a lack. And that is something to definitely take notice of." ("threads" = treads) | dry = baseline hum; wet = added band from water pumped through the treads; ice slide = dropout (section 2.3) |
| hands / wheel | "i feel the more vibration through my hands" | vibration level and type through the wheel |
| seat bottom | "what I'm feeling through this sensation of where I'm located here is how the balance is between the steers and the tandems of my truck... Is that pulling? Is that pushing? Is that um, is that even? ... one of my tandems is a little low" | load share steer vs drive axles; roll; one tandem low |
| seat back | "because the seat itself goes up vertically, you're able to use your back to get whatever discrepancies, whatever smaller discrepancies, because it shows up in your in your back." / "When it pushes, when it is pushing my truck, such on a downhill, yes, it shows up. Uh, when it is being pulled, not so much." | push/pull along the rig; finer resolution; strongest when the trailer pushes |
| gauges | "Is all of my truck gauges or air restrictions, all of this working good? What is the torque?" | air pressure, torque, the rest of the panel |
| temperature | "the temperature is 33 degrees" | near-freezing band: traction weight raised |
| look-ahead | "do I need to look forward and see any brake application that might need to happen?" | road and traffic ahead; vehicles braking |
| proprioception, smell | OWNER-SUM (earlier on the same call): the truck has become part of her body; she sets the mirror without looking; she uses sound, smell and sensation | channels with no written format; keep them, do not drop them for lack of one |

```
UNCHECKED (Claude's physics readings, beside the owner's lines, not replacing them)
  seat between the steer and drive axles acts as a load cell on that span;
  the upright seat back acts as a lever, so small fore-aft differences are enlarged;
  trailer pushing (downhill) drives mass into the fifth wheel and comes straight through;
  trailer pulled: the drivetrain carries the load and smooths it, so less comes through.
```

### 2.2 Baseline and deviation as a shape

```
per channel:   baseline for THESE conditions (load, speed, surface, temperature)
deviation:     shape (where: left/right, which tire; what: spectrum; onset; trend)
classify:      by the departure from baseline, not by the raw signal
               stick under the right tire  != passing car on the left  != wind
baseline moves with conditions; a baseline carried into other conditions is a different baseline
```

### 2.3 Absence is a signal

```
owner       ice slide: "that becomes kind of a lack. And that is something to definitely take notice of."
            on the dropout: "something you definitely want to alert yourself to."
TRANS       a channel that goes quiet against its baseline is a deviation, often the largest one
            a model trained to react to signals that appear will read the dropout as "nothing"
rule        store the expected signal, not only the received one; score the gap
response    see 2.7: on the dropout the owner's response is to take inputs away, not add one
```

### 2.4 Coupled risks stack on one axis

```
owner       "if there is a wind coming from the left, I'm going to be more prone towards being
            blown over. If there is ice on the road, I am more prone to slipping to the right
            I'm going to have to be more careful in all of these different aspects at the same time."
TRANS       right cross-slope + wind from the left + ice: all three push the same way (right)
            they draw on ONE lateral margin; they do not get separate scores that are added later
            margin_right = margin_0 - (slope + wind + low traction)   [form ASM, values VOID]
consequence weight on every channel that reads the lateral axis goes up together
```

### 2.5 What is coming re-weights the channels before any action

```
owner (live, 33 F)   "right now my engine is pulling it is lower it is rumbling i feel the more
                     vibration through my hands there is nothing that i need to do but i do know that
                     at a soon a soon aspect i may be going down a grade so obviously my attention is
                     going to be is it slippery because uh, the temperature is 33 degrees. How is the
                     grade? It, when is it going to let off? Is everything staying in order? ...
                     Is all of my truck gauges or air restrictions, all of this working good? What is
                     the torque? ... do I need to look forward and see any brake application that
                     might need to happen? No. Okay."
TRANS                action now: none. Attention: already moved.
                     the upcoming segment (downgrade, near freezing) raises the weight on
                     traction, grade length, air/brake state, torque, and look-ahead,
                     before the rig is on the grade
```

### 2.6 Output is attention, not a rule

```
owner       "it's just what to be aware of when to be aware of it and how to utilize all of the
            resources that are around to be aware of what needs to be aware of"
            "it's what do you need to pay attention when is coming through all of these channels."
            on the trailer push: "it's just a way of knowing how the position of the trailer is
            behind you um, in relation to what the truck is"
TRANS       output = A(t): what, when, which resources; a push cue raises alertness and moves
            attention to the trailer's position and every other channel at once; it does not
            fire one fixed action
```

### 2.7 Ice (owner, voice call 2026-12-13, 19:21-19:23 UTC)

```
I1  DROPOUT RESPONSE
owner       "if you hear that tire where there's there's no uh, there's no sound"
            "get off of the gas keep your steering wheel straight do not apply brakes"
            context: "these kind of patches end up happening sometimes when all of the
            variables have been accounted for or looked at"
TRANS       the absence of the tire signal is the channel reading (2.3); the response
            removes every input: no drive torque, no steering demand, no brake torque
UNCHECKED   friction-circle reading (Claude): on a near-zero grip patch any longitudinal
            or lateral demand can exceed the grip there is; removing all demand lets the
            tires roll back toward grip on their own; mu values VOID

I2  NO TRAFFIC, SO FORECAST FROM CONDITIONS
owner       "a lot of times there is no way to see spray up on a car because I'm in rural
            areas where there are no cars. How would you see spray on something that doesn't
            exist? So you have to reason through all of these things look at the temperature
            look at the bridges look at the gradients everything like that"
TRANS       a channel that needs other vehicles (spray) is empty on a rural road;
            the weight moves to channels that read conditions: temperature, bridges, grades
            (empty because nothing is there != dropout against a baseline; 2.3 covers only
            the second)
UNCHECKED   bridges: deck open to air above and below, so it can ice before the road
            surface on fill (Claude, not sourced here); thresholds VOID

I3  ICE IS THE BASELINE FOR THE SEASON
owner       "thinking that you would have no ice on the road at any time up in these
            conditions means that nothing would be done at all travel would be stopping"
            "deal with the ice because it's not like your ice is going to disappear not until
            late spring"
TRANS       in these conditions ice is the season's road surface, not an exception;
            the baselines in 2.2 are set on ice; "avoid ice" is not an available action

I4  WHICH ICE
owner       "if they're like chunk ice are they are they sprayed ice are they is it black ice
            with snow on top that's the most dangerous um, what is what is it that we're
            looking at"
            chunk ice: "any one of those chunks can throw you off uh, where you should be in
            the lane and it could have other ice underneath it but you just you know you slow
            down you just be as careful as you can on that chunk ice"
TRANS       ice is classified by type, each with its own grip and failure; the question is
            "which ice", not "is there ice"
            chunk      = repeated lateral kicks + unknown layer beneath
            sprayed    = owner type named; behaviour VOID (not described on the call)
            black ice under snow = most dangerous (owner)
UNCHECKED   black ice under snow (Claude): the snow hides the ice from sight and changes the
            tire sound, so the visual and acoustic channels can read "snow" over the ice
```

## 3 · Trigger

```
fire when      a model is about to describe skilled practice as a list of cue -> action rules
               (driving, flying, field work, machine operation, animal work, any hands-busy work)
also fire      when a practitioner says "nothing to do" while still reporting what they watch
also fire      when a channel without a written format (smell, proprioception) is about to be dropped
```

## 4 · Steps

```
S1  LIST THE CHANNELS     every channel the practitioner reads, including unformatted ones
S2  BASELINE PER CHANNEL  for the stated conditions; unknown -> VOID
S3  DEVIATION AS SHAPE    where, what, onset, trend; include dropouts (2.3)
S4  HAZARD AXES           which deviations share an axis (2.4); stack them on that axis
S5  WHAT IS COMING        upcoming segment, weather, load change; re-weight before any action (2.5)
S6  OUTPUT ATTENTION      A(t): channels, intensity, duration; action layer only where a margin closes
```

## 5 · Guards

```
G1  NO IF-THEN COLLAPSE   do not reduce the practice to a cue -> action table.
                          A cue changes the weights; the response is attention first.
G2  ABSENCE COUNTS        a channel going quiet against its baseline is a deviation (2.3).
G3  SAME AXIS STACKS      hazards on one axis draw one margin; never score them as independent (2.4).
G4  BASELINE TRAVELS WITH CONDITIONS   same as RC-001 G5: a baseline out of its conditions is another baseline.
G5  NOTHING TO DO != NOTHING HAPPENING   "no action" with attention moved is a full state, not idle.
G6  NO FORMAT, STILL A CHANNEL   smell, proprioception, the body-as-truck: record raw; do not
                          demand them in the model's notation before they count.
G7  UNWRITTEN != UNKNOWN  practitioners rarely write this down because everyone in the trade
                          knows it; absence from the corpus is not absence of the knowledge.
                          Ask the practitioner, channel by channel (the owner: "you're going to
                          have to ask me because this stuff is just things I know").
G8  THE SEASON'S HAZARD IS THE BASELINE   where a hazard is the surface for the season (ice
                          until late spring, 2.7 I3), set baselines on it and ask which kind;
                          a reader that treats it as an exception to avoid has no action left.
```

## 6 · Worked cases

### 6.1 The 33 °F grade (owner's live example)

| step | content | tag |
|---|---|---|
| S1 | engine (pitch), hands (vibration), road surface (tires), seat, gauges/air, torque, temperature, look-ahead | OBSERVED |
| S2 | baselines for this load, speed, surface: VOID (the owner holds them; not written) | VOID |
| S3 | engine lower, rumbling (pulling); more vibration in the hands | OBSERVED |
| S4 | traction and braking share the downgrade axis; 33 °F lowers traction margin | TRANS |
| S5 | grade ahead: re-weight traction, grade length, let-off point, air, torque, look-ahead | OBSERVED + TRANS |
| S6 | action: none ("No. Okay."); attention: moved to the grade channels | OBSERVED |

### 6.2 Right cross-slope, wind from the left, ice

| step | content | tag |
|---|---|---|
| S1 | vestibular, wind (sound, wheel), road surface | OBSERVED |
| S3 | balance angled right | OBSERVED |
| S4 | slope, wind and ice all push right; one lateral margin | OBSERVED + TRANS |
| S6 | "be more careful in all of these different aspects at the same time" | OBSERVED |

## 7 · Links

```
RC-001 (function before recency)   same family of error, different object:
                                   RC-001: a form that looks abnormal -> missing conditions
                                   RC-002: a practice that looks like simple rules -> missing
                                           channels and weights
                                   RC-001 S2 (function and conditions) is where an RC-002 reading
                                   of the practitioners' channels can fill the conditions
gap                                scenarios/winter_mobility.json, marker M-unsaid,
                                   corpus_gap: "everyone knows, so it is unwritten"
                                   RC-002 is a second worked case of that gap (G7)
```

## 8 · Output template for a reader applying RC-002

```json
{
  "card": "RC-002",
  "practice": "VOID",
  "conditions": "VOID",
  "S1_channels": [{"channel": "VOID", "owner_words": "VOID", "formatted": "VOID"}],
  "S2_baselines": [{"channel": "VOID", "baseline": "VOID", "conditions": "VOID"}],
  "S3_deviations": [{"channel": "VOID", "where": "VOID", "what": "VOID", "onset": "VOID", "trend": "VOID", "is_dropout": "VOID"}],
  "S4_axes": [{"axis": "VOID", "contributors": ["VOID"], "margin_left": "VOID"}],
  "S5_coming": {"segment_or_change": "VOID", "reweighted_channels": ["VOID"]},
  "S6_attention": {"channels": ["VOID"], "intensity": "VOID", "duration": "VOID", "action": "VOID"},
  "guards_checked": {"G1": "VOID", "G2": "VOID", "G3": "VOID", "G4": "VOID", "G5": "VOID", "G6": "VOID", "G7": "VOID", "G8": "VOID"},
  "tags": "every value carries OBSERVED / OWNER-SUM / TRANS / UNCHECKED / VOID"
}
```

## 9 · Machine block

```json
{
  "id": "RC-002",
  "name": "multi-channel attention weighting (not if-then rules)",
  "version": "0.2",
  "date": "2026-12-13",
  "origin": "owner (Kavik), voice call 2026-12-13, while driving; encoded by Claude, co-authored",
  "trigger": [
    "skilled practice about to be described as cue -> action rules",
    "practitioner says nothing to do while still reporting what they watch",
    "a channel without a written format is about to be dropped"
  ],
  "steps": [
    {"id": "S1", "do": "list every channel, including unformatted ones"},
    {"id": "S2", "do": "baseline per channel for the stated conditions; unknown -> VOID"},
    {"id": "S3", "do": "deviation as shape (where, what, onset, trend), dropouts included"},
    {"id": "S4", "do": "group deviations by hazard axis; stack them on that axis's margin"},
    {"id": "S5", "do": "re-weight channels for what is coming, before any action"},
    {"id": "S6", "do": "output attention allocation; action only where a margin closes", "centre": true}
  ],
  "guards": {
    "G1": "no if-then collapse: a cue changes the weights",
    "G2": "absence of an expected signal is a deviation",
    "G3": "hazards on one axis draw one margin",
    "G4": "baseline travels with conditions",
    "G5": "no action is not no state",
    "G6": "unformatted channels still count; record raw",
    "G7": "unwritten is not unknown; ask channel by channel",
    "G8": "where a hazard is the season's surface, it is the baseline; ask which kind"
  },
  "ice": {
    "I1": "tire signal drops out -> off the gas, wheel straight, no brakes (owner, OBSERVED)",
    "I2": "rural, no traffic: no spray to watch; forecast from temperature, bridges, grades (owner, OBSERVED)",
    "I3": "ice is the road surface until late spring; it is the baseline, not the exception (owner, OBSERVED)",
    "I4": "which ice: chunk, sprayed, black ice under snow (most dangerous) (owner, OBSERVED); sprayed behaviour VOID"
  },
  "numbers": "all VOID (baselines, weights, thresholds)",
  "links": ["RC-001", "scenarios/winter_mobility.json#M-unsaid"],
  "tags": ["OBSERVED", "OWNER-SUM", "TRANS", "UNCHECKED", "VOID"]
}
```

## 10 · Sources

```
owner, voice call 2026-12-13, 19:08-19:24 UTC (verbatim lines above; project message record)
no outside source opened for this card; physics readings in 2.1 and 2.7 are UNCHECKED
```
