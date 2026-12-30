"""First real-picture case for the vision sequence: truck cab cup holders beside the brake valve knobs.
written by: Claude (Anthropic family) · fieldreason cab case · 2026-12-19 · co-authored, CC0

INPUT    four phone photos from the owner, 2026-12-19 (IMG_4427, IMG_4428, IMG_4429, IMG_4430; IMG_4430 is rotated)
STAGES   S1-S4 (detector, segmenter, depth, features): NOT RUN, none available here -> every measured-only slot VOID
         S5 (general vision-language read): Claude, this session, read the four pictures as the stage producer.
         Every field from it is tagged channel vision_model, source "S5 general VLM read", with a confidence.
         It is not a depth or segmentation measurement; image-plane estimates are scaled by the can only.
SCALE    the cans' labels read "8.4 FL OZ" (OBSERVED in IMG_4429). 8.4 US fl oz = 248 ml, sold as the 250 ml slim
         can. Crown Holdings, "8.3oz./250ml Slim" product page: height 133 mm, diameter 53 mm
         (https://www.crowncork.com/beverage-packaging/products/beverage-cans/83oz-250ml-slim, read 2026-12-19).
         The Red Bull size page lists the 8.4 fl oz / 250 ml size but gives no dimensions.
OWNER    earlier words (stored): the only thing that fits the cup holder "without interfering with the parking brake
         and with the trailer air brake supply is a small Red Bull". Her by-eye read of these photos is the
         reference: REFERENCE below, raw, OBSERVED, never edited.
"""
import json

import bridge_out as bo
import scene_scan as ss

VOID = "VOID"
SRC = "S5 general VLM read (Claude, this session) of IMG_4427-4430; not a depth or segmentation measurement"
PHOTOS = ["IMG_4427.jpeg", "IMG_4428.jpeg", "IMG_4429.jpeg", "IMG_4430.jpeg"]
CAN = {"height_mm": 133, "diameter_mm": 53, "volume_label": "8.4 FL OZ (OBSERVED on can)",
       "source": "Crown Holdings 8.3oz./250ml Slim product page, read 2026-12-19"}

REFERENCE = [  # owner's direct read, voice 2026-12-19, speech recognition; words as received, never edited
    {"at": "15:56:11 UTC", "channel": "voice", "tag": "OBSERVED", "by": "the owner, by eye",
     "text": ("Well, as you can see, the curvature in there where the parking brake is, the parking brake, see how "
              "the can on the can sits right against that parking brake?")},
    {"at": "15:57:02 UTC", "channel": "voice", "tag": "OBSERVED", "by": "the owner, by eye",
     "text": ("And the other cup holder, you can't, he has to be a small can on the other cup holder. On the one on "
              "the right, because in order for you to be able to reach the parking brake knob, which is your trailer, "
              "which is the yellow one, you need to be able to have your hand maneuver between the cup and the "
              "parking brake so you can engage the brake."),
     "label_reading_beside": "knob labels in the photos read yellow = PARKING BRAKE, red = TRAILER AIR SUPPLY (S5)",
     "mapping": ("'the one on the right' = the round cup holding the second small can (right of the slanted slot); "
                 "confirmed by the owner 16:00:12 UTC (part 4)")},
    {"at": "15:57:17 UTC", "channel": "voice", "tag": "OBSERVED", "by": "the owner, by eye",
     "text": ("Otherwise, every time that you engage or disengage your brake, you're jostling your coffee and you're "
              "making a mess all over it.")},
    {"at": "16:00:12 UTC", "channel": "voice", "tag": "OBSERVED", "by": "the owner",
     "answer_to": "Is the right-side cup you meant the round one with the second Red Bull?",
     "text": "Yes, I put 2 Red Bulls in there so you could see. Where the space is on any position I try to put liquids."},
    {"at": "16:01:23 UTC", "channel": "voice", "tag": "OBSERVED", "by": "the owner",
     "text": ("And you can see that if you want to clear, I can clear a Red Bull and I can engage the brake safely. "
              "Anything bigger than that, and my hand, in order to position around that and to pull the brake, would "
              "have to either hyperflux towards the left, which is an awkward position and can cause multiple injuries "
              "if you're doing that repeatedly, or because that's just not a natural pull design. And when you have to "
              "engage and disengage the brake as many times as you do, that would not be handy. Or anything bigger than "
              "that Red Bull or an open container, I need to brush my hand against the open container, pushing it off "
              "to the right hand side, so that whatever would happen, and then when the brake springs out, then it "
              "pushes against it as well, creating the spill."),
     "beside_not_hers": "'hyperflux': possible speech-recognition rendering of hyperflex (bending the wrist past "
                        "neutral); the coordinator's reading, not her word"},
]

REFERENCE.append({"at": "16:02:23 UTC", "channel": "voice", "tag": "OBSERVED", "by": "the owner",
                  "text": ("I can safely operate without any spills and without any unnecessary cleanups every brake "
                           "engage with 8.4 ounce cans. So that is my diet.")})

# Outcome line, her words (part 6): clearance -> container size -> diet.
OUTCOME = {"chain": "knob position + holder geometry + hand path (clearance) -> largest container that clears "
                    "(8.4 fl oz can, 133 x 53 mm) -> what she drinks on the road",
           "her_words": "I can safely operate without any spills and without any unnecessary cleanups every brake "
                        "engage with 8.4 ounce cans. So that is my diet.",
           "tag": "OBSERVED (her words); chain DERIVED"}

# Two failure branches of the hand-path coupling when the container is larger than the small can (her part 5).
FAILURE_BRANCHES = [
    {"branch": "A", "path": "hand goes around the container toward the left ('hyperflux'), unnatural pull",
     "result": "awkward position; she states it can cause multiple injuries if repeated",
     "load_multiplier": "brake engage and release cycles per shift (count VOID: not measured)",
     "energy_base": "the operator's hand, wrist and arm, every brake cycle", "tag": "OBSERVED (her words)"},
    {"branch": "B", "path": "hand brushes the open container, pushing it to the right; knob springs back out against it",
     "result": "container pushed twice per cycle, spill", "load_multiplier": "brake cycles per shift (count VOID)",
     "energy_base": "the knob's return travel and the hand's sweep", "tag": "OBSERVED (her words)"},
    {"branch": "fit", "path": "container no larger than the small can (133 x 53 mm)",
     "result": "she clears it and engages the brake safely", "tag": "OBSERVED (her words)"},
]

# The owner's observed downstream effect: container size set by clearance. Her words, voice call 2026-12-19,
# relayed as her words by the coordinator session; raw, OBSERVED.
DOWNSTREAM = {
    "tag": "OBSERVED", "channel": "voice", "by": "the owner",
    "text": ["Henceforth, the 8-ounce coffee mugs where I can, or the 8-ounce Red Bull where I can get my hand around",
             "my food and drink out here is limited by the constraints that are available to me."],
    "reading": ("DERIVED: holder geometry + knob position + hand path set the largest container that fits; the "
                "container size, and so what she can carry to drink, follows from that clearance"),
}

DRINK_POSITIONS = {
    "positions": ["holder_left_slanted", "holder_middle_round"],
    "source": "owner, 16:00:12 UTC: both cans placed to show every position where liquids can go",
    "not_for_liquids": {"holder_right": "pens, markers and charging gear (S5 read)"},
}


def ob(what, value, unit, conf, note=""):
    o = {"what": what, "value": value, "unit": unit, "channel": "vision_model", "source": SRC, "confidence": conf}
    if note:
        o["note"] = note
    return o


def cab_scene() -> dict:
    comps = [
        {"id": "parking_brake_knob", "kind": "parking_brake_valve_knob", "material": "plastic (yellow)",
         "purpose": "apply the tractor and trailer spring brakes when pulled; release when pushed",
         "loads": ["pull force by hand to apply", "clear swept space in front of the knob so a hand can grip and pull",
                   "accidental push or pull by an object"],
         "observed": [ob("label text", "PARKING BRAKE / PULL TO APPLY / PUSH TO RELEASE / Bendix", "text", "high"),
                      ob("shape", "square knob", "text", "high")],
         "attached_to": []},
        {"id": "trailer_air_supply_knob", "kind": "trailer_supply_valve_knob", "material": "plastic (red)",
         "purpose": "supply air to the trailer when pushed; evacuate trailer supply when pulled (not for parking)",
         "loads": ["pull force by hand", "clear swept space in front of the knob", "accidental push or pull by an object"],
         "observed": [ob("label text", "TRAILER AIR SUPPLY / NOT FOR PARKING / PULL TO EVACUATE / PUSH TO SUPPLY / Bendix",
                         "text", "high"),
                      ob("shape", "octagon knob", "text", "high"),
                      ob("position relative to parking brake knob", "left of it, roughly level", "text", "high")],
         "attached_to": []},
        {"id": "holder_left_slanted", "kind": "cup_holder", "material": "molded plastic",
         "purpose": "hold a drink within reach without blocking the brake valve knobs",
         "loads": ["drink weight and tip moment in turns and braking", "clearance from container top to the knobs above"],
         "observed": [ob("shape", "slanted slot, not round; its back wall curves up toward the knob panel",
                         "text", "medium"),
                      ob("position", "directly below the parking brake knob; front-left of the console tray", "text", "high")],
         "attached_to": []},
        {"id": "holder_middle_round", "kind": "cup_holder", "material": "molded plastic",
         "purpose": "hold a drink within reach", "loads": ["drink weight and tip moment"],
         "observed": [ob("shape", "round, deep cup", "text", "high"),
                      ob("can top height relative to left can top", "lower; the can sits deeper", "text", "medium")],
         "attached_to": []},
        {"id": "holder_right", "kind": "cup_holder", "material": "molded plastic",
         "purpose": "holds pens and charging gear in use (drink holder by shape)", "loads": ["contents weight"],
         "observed": [ob("contents", "yellow highlighter, Sharpie marker, pens, white marker, black round item, cables",
                         "text", "medium")],
         "attached_to": []},
        {"id": "can_left", "kind": "container", "material": "aluminum can",
         "purpose": "drink; also the scale reference", "loads": ["tip moment"],
         "observed": [ob("label volume", "8.4 FL OZ", "text", "high"),
                      ob("image-plane gap, can top to parking brake knob", "0 (rim meets or overlaps the knob edge in "
                         "all three upright photos)", "text", "medium",
                         "image plane only; contact versus a few mm in depth cannot be told from these photos"),
                      ob("image-plane gap, can top to trailer air supply knob", "about 30", "mm", "low",
                         "IMG_4427 and IMG_4428 about 95 px against a 175 px can top (53 mm); IMG_4429, closer and "
                         "lower, shows near overlap: perspective"),
                      ob("can tilt", VOID, "deg", "none",
                         "both cans show 12-15 deg in the image, same as each other: camera perspective, not lean")],
         "attached_to": ["holder_left_slanted"]},
        {"id": "can_middle", "kind": "container", "material": "aluminum can", "purpose": "drink", "loads": ["tip moment"],
         "observed": [ob("label volume", "8.4 FL OZ", "text", "medium")],
         "attached_to": ["holder_middle_round"]},
        {"id": "hand_path", "kind": "operator_hand_path", "material": "the driver's hand",
         "purpose": ("pass the driver's hand between the round cup's contents and the parking brake knob to grip it "
                     "and pull (apply) or push (release)"),
         "loads": ["hand width and knuckle depth of this operator (a property of the hand, not of the cup)",
                   "height of whatever stands in the round cup", "brake cycles per shift (engage and release)"],
         "observed": [ob("image-plane gap, round-cup can top to parking brake knob edge", "about 53-55", "mm", "low",
                         "IMG_4427 about 180 px, IMG_4428 about 175 px, against a 175 px can top (53 mm); depth VOID"),
                      ob("operator hand width at the knuckles", VOID, "mm", "none", "measure the hand; not in the photos"),
                      {"what": "failure signature when the gap is too tight", "channel": "voice",
                       "source": "owner, voice 2026-12-19 15:57 UTC (REFERENCE part 3)", "tag": "OBSERVED",
                       "value": "event: brake engage or release; load: hand passes the cup; result: drink jostled, spill",
                       "unit": "text"},
                      ob("residue on the console tray around the holders", "dark residue and specks visible",
                         "text", "medium", "what it is: VOID")],
         "attached_to": ["parking_brake_knob", "can_middle"]},
        {"id": "charger", "kind": "charger", "material": VOID, "purpose": "charge a device from the dash socket",
         "loads": ["cable strain", "cable crossing the console"],
         "observed": [ob("position", "plugged into a socket above the right holder; blue light on; yellow lead", "text",
                         "medium")],
         "attached_to": []},
        {"id": "dash_ledge", "kind": "dash_overhang", "material": "molded plastic",
         "purpose": "dash top over the switch row and knob panel (carries a notice sticker and a phone mount)",
         "loads": ["blocks a straight-down approach to the knobs", "sets the forearm angle the hand must come in at"],
         "observed": [ob("relation to knobs", "overhangs the switch row and the recessed knob panel; from directly "
                         "above it covers the knobs", "text", "medium", "IMG_4432")],
         "attached_to": []},
        {"id": "dash_switch_row", "kind": "switch_row", "material": "plastic",
         "purpose": "driver switches", "loads": ["reach from the seat"],
         "observed": [ob("labels left to right", "TC, blank, icon + OFF, SPARE, blank, icon, blank; storage pocket; "
                         "guarded switch group with a red tab at right", "text", "medium",
                         "icons not identified; no reading of what they control")],
         "attached_to": []},
    ]
    return {"scene": "truck cab cup holders below the brake valve knobs (real photos, owner, 2026-12-19)",
            "source": {"channel": "photo", "files": PHOTOS, "stage_log": {
                "S1": "VOID: not run", "S2": "VOID: not run", "S3": "VOID: not run", "S4": "VOID: not run",
                "S5": "ran: " + SRC}},
            "scale_reference": CAN, "components": comps, "trends": [], "operator_read": cab_operator_read()}


def cab_operator_read() -> dict:
    """The owner's read as the standing operator_read block. Her words raw; slot sorting is Claude's (DERIVED)."""
    return {
        "source": "operator (the owner), voice 2026-12-19 15:56-16:02 UTC",
        "words": [p["text"] for p in REFERENCE],
        "motion_paths": ["hand passes between the round cup's contents and the parking brake knob to pull or push it",
                         "parking brake knob springs back out on release"],
        "duty_cycle": {"what": "brake engage and release", "count": VOID, "per": "shift",
                       "her_words": "when you have to engage and disengage the brake as many times as you do"},
        "failure_signatures": [{"event": b["path"], "result": b["result"]} for b in FAILURE_BRANCHES
                               if b["branch"] in ("A", "B")],
        "consequences": ["spill and cleanup on every brake cycle when the container is too big",
                         "repeated awkward pull; she states it can cause multiple injuries",
                         "container size limited to 8.4 fl oz cans or 8-ounce mugs: 'So that is my diet.'"],
    }


def compare(scene: dict) -> list:
    """Owner's read against the S5 read, point by point. 'before her read' = what the S5 pass had on its own."""
    return [
        {"point": "curvature of the holder where the parking brake is", "owner_part": 1,
         "s5": "left holder is a slanted slot whose back wall curves up toward the knob panel, directly below the "
               "parking brake knob",
         "result": "MATCH"},
        {"point": "can against the parking brake knob", "owner_part": 1,
         "s5": "can rim meets or overlaps the knob's lower edge in all three upright photos; contact in depth VOID",
         "result": "MATCH in the image plane; contact itself not measurable from these photos"},
        {"point": "round cup also limited to a small can: hand must pass between cup and parking brake knob",
         "owner_part": 2,
         "s5": ("before her read: MISSED. S5 listed the round cup and its can but no hand path. Added from her read: "
                "hand_path coupling, image-plane gap about 53-55 mm, hand width VOID"),
         "result": "MISMATCH (scanner missed a coupling that runs through the operator's hand); now modeled"},
        {"point": "consequence: every brake engage or release jostles the drink and spills it", "owner_part": 3,
         "s5": ("before her read: not present. Recorded from her words as the hand-path failure signature; residue is "
                "visible on the tray, what it is VOID"),
         "result": "MISMATCH (not inferable from a still photo); recorded as OBSERVED from her"},
        {"point": "small can is the largest that clears; bigger forces branch A (hand around to the left, repeated "
                  "strain) or branch B (hand pushes the container, knob springs back into it, spill)", "owner_part": 5,
         "s5": "before her read: neither branch. S5 had the can size and the knob position only",
         "result": "MISMATCH (both branches come from operating it, not from the picture); recorded as OBSERVED"},
    ]


# --- Hand and finger size for the parking brake pull (owner's ask, voice 2026-12-19 16:04 UTC) ----------------------
# SOURCED (mm). Hand breadth: ANSUR II (U.S. Army, measured 2012; Gordon et al. 2014, NATICK/TR-15/007), as tabled in
# NC State Ergonomics Center "Anthropometric Summary Data Tables" (inches, converted x 25.4). Hand length, index finger
# length and width, palm length: FAA Technical Operations anthropometric survey (maintenance and technical workers,
# measured 2006-2008; Bradtmiller et al. 2008), FAA Human Factors Design Standard Appendix B, Table 2 (cm x 10).
HAND_SOURCES = {
    "ANSUR_II": "Gordon et al. 2014, 2012 Anthropometric Survey of U.S. Army Personnel (ANSUR II), via NC State "
                "Ergonomics Center Anthropometric Summary Data Tables",
    "FAA_TECHOPS": "Bradtmiller et al. 2008, Anthropometric Survey of FAA Technical Operations Personnel (2006-2008), "
                   "FAA HFDS Appendix B Table 2",
}
HAND = {  # dimension: {sex: (p5, p50, p95)} in mm, with source
    "hand_breadth": {"source": "ANSUR_II", "men": (81.0, 87.9, 96.0), "women": (71.9, 78.0, 85.1)},
    "hand_breadth_faa": {"source": "FAA_TECHOPS", "men": (80, 88, 96), "women": (71, 77, 84)},
    "hand_length": {"source": "FAA_TECHOPS", "men": (180, 196, 212), "women": (163, 178, 193)},
    "palm_length": {"source": "FAA_TECHOPS", "men": (107, 117, 127), "women": (97, 106, 117)},
    "index_finger_length": {"source": "FAA_TECHOPS", "men": (67, 74, 82), "women": (62, 69, 76)},
    "index_finger_width_pip": {"source": "FAA_TECHOPS", "men": (19, 21, 23), "women": (16, 18, 21)},
    "hand_thickness": {"source": VOID, "men": VOID, "women": VOID,
                       "note": "not found in the two sources read; sets knuckle depth past the can top"},
}
OWNER_HAND = {"hand_breadth": VOID, "hand_thickness": VOID, "note": "her own hand not measured"}

# From the photos (S5, can-scaled, image plane only)
KNOB_WIDTH_MM = (40, 45)        # yellow knob head across, S5: 130-210 px against 175-250 px can tops (53 mm); medium
GAP_MM = (53, 55)               # round-cup can top edge to yellow knob edge, S5 image plane; low


def hand_clearance() -> dict:
    """DERIVED. Hook grip: four fingers wrap the yellow knob head and pull it back toward the driver (PULL TO APPLY).
    The hand's knuckle breadth spans the knob, so it hangs past the knob edge toward the can by (breadth - knob)/2.
    That overhang must fit in the gap to the can without bending the wrist left (her branch A). Image plane only:
    height of the can top under the hand's sweep and depth (hand thickness) are VOID."""
    rows = []
    kmin, kmax = KNOB_WIDTH_MM
    gmin = GAP_MM[0]
    for sex in ("women", "men"):
        for i, pct in enumerate(("5th", "50th", "95th")):
            b = HAND["hand_breadth"][sex][i]
            over_worst = round((b - kmin) / 2, 1)          # narrowest knob estimate = most overhang
            margin = round(gmin - over_worst, 1)
            rows.append({"sex": sex, "percentile": pct, "hand_breadth_mm": b, "overhang_toward_can_mm": over_worst,
                         "gap_mm": gmin, "margin_mm": margin,
                         "clears_with_8_4oz_can": "yes (image plane)" if margin > 0 else "no: wrist bends left (branch A)"})
    return {"grip": "hook: four fingers around the yellow knob head, pull back toward the driver",
            "knob_width_mm": KNOB_WIDTH_MM, "gap_mm": GAP_MM, "rows": rows, "sources": HAND_SOURCES,
            "owner_hand": OWNER_HAND,
            "finding": ("every percentile from 5th women to 95th men clears in the image plane with the 8.4 oz can "
                        "(least margin about 25 mm, 95th men); agrees with her read that the small can clears"),
            "not_explained": ("the image-plane model does not reproduce why a bigger container fails; her read says it "
                              "does, so the limit is likely container height into the hand's sweep or depth past the "
                              "knuckles, which stills cannot give"),
            "measure_next": ["knob centerline height above the round-cup can top (tape)",
                             "distance from knob face to the can (tape)",
                             "her hand breadth at the knuckles and hand thickness"],
            "tag": "sourced numbers tagged by source; overhang, margin and verdict per row DERIVED; gap and knob "
                   "width S5 estimates"}


REFERENCE.append({"at": "16:06:02 UTC", "channel": "voice", "tag": "OBSERVED", "by": "the owner",
                  "text": ("Okay. Well, think about this. Those fingers come attached to a hand. The hand has to move into "
                           "the three-dimensional space. Above the cup holders in order to have the fingers engage with "
                           "that hand. Okay. So the fingers are attached to a hand. That hand is in a ball shape, when it "
                           "has to go into that three-dimensional space above that liquid in order to be in the position "
                           "to pull that knob in the first place. So imagine that hand, because that hand has to be "
                           "there.")})

# Positions relative to the yellow knob head centre (mm). S5 photo estimates, can-scaled, LOW confidence; depth VOID.
# x = toward the round cup (passenger side), y = up, z = toward the driver.
POS = {
    "knob_half_height": 21,             # knob head about 40-45 mm across, roughly square
    "round_can_rim_lateral": 75,        # knob half width ~22 + image-plane gap ~53
    "round_can_top_below": (20, 40),    # S5: round-cup can sits deeper; top about level with the knob's lower edge or lower
    "left_can_top_below": 20,           # S5: left can rim at the knob's lower edge in all three upright photos
    "left_can_in_front": True,          # S5: rim occludes the knob's lower edge, so it stands toward the driver
    "pull_stroke": VOID,                # knob travel toward the driver; not measured
}


def hand_envelope() -> dict:
    """The owner's model (16:06 UTC): the whole hand, curled into a ball, must be in the 3D space above the cup holders
    and the liquid to hook the knob. DERIVED approximation: ball diameter = hand breadth at the knuckles (sourced);
    ball centred on the knob head at the grip. Checks per percentile:
      final grip vs round-cup can rim (lateral)  : clears if rim distance > ball radius
      sideways approach at knob height           : the ball's lower half sweeps over the round-cup can top
      final grip vs left-slot can top (vertical) : the ball's bottom reaches below the can top if radius > drop
    Hand thickness VOID (not in the sources read); her own hand VOID; positions are S5 estimates."""
    rows = []
    rim = POS["round_can_rim_lateral"]
    rt_hi, rt_lo = POS["round_can_top_below"]
    lt = POS["left_can_top_below"]
    for sex in ("women", "men"):
        for i, pct in enumerate(("5th", "50th", "95th")):
            d = HAND["hand_breadth"][sex][i]
            r = round(d / 2, 1)
            rows.append({
                "sex": sex, "percentile": pct, "ball_diameter_mm": d, "ball_radius_mm": r,
                "grip_vs_round_can": f"clears by {round(rim - r, 1)} mm" if rim > r else "contacts the can (spill)",
                "sideways_approach_at_knob_height": ("contacts the round-cup can top (spill): ball reaches "
                                                     f"{r} mm down, can top {rt_hi}-{rt_lo} mm down")
                                                    if r > rt_hi else "clears",
                "grip_vs_left_can": (f"ball reaches {r} mm below the knob centre, can top about {lt} mm below and in "
                                     "front: contact if the hand sits centred or low; hook from above")
                                    if r > lt else "clears",
            })
    return {"model": "ball-shaped curled hand (her words) around the yellow knob head; ball diameter = knuckle breadth",
            "positions_mm": POS, "rows": rows,
            "reading": ("DERIVED: with the 8.4 oz can, every percentile (5th women to 95th men) fits at the grip beside "
                        "the round cup (27-39 mm to spare) in this ball model, but only if the hand comes down from "
                        "above; that path is REFUTED by the operator (16:11 UTC words, IMG_4432), see "
                        "from_above_check. A sideways pass "
                        "at knob height puts the lower half of the ball into the round-cup can top for every "
                        "percentile: the spill branch. Below and in front, the left-slot can top sits inside the ball's "
                        "reach for every percentile, so the hook has to come from above or the right; a hand forced "
                        "to come in low or from the left is the wrist-left strain branch."),
            "spring_back": ("the knob's travel toward the driver sweeps its head forward past the left can rim, which "
                            "S5 shows overlapping the knob's lower edge: contact path for anything taller; stroke VOID"),
            "not_measured": ["hand thickness (curled-hand depth)", "her hand breadth and thickness",
                             "knob height above each can top (tape)", "knob face to each can, front to back (tape)",
                             "pull stroke"],
            "tag": "hand breadth sourced (ANSUR II); ball size and every verdict DERIVED; positions S5 estimates, low"}


REFERENCE.append({"at": "16:11:21 UTC", "channel": "voice", "tag": "OBSERVED", "by": "the owner",
                  "text": ("Yeah, you know what? And what I'm going to do is I am going to put my hand into the position "
                           "that is needed, um, you can try to come in from above, but I will take a top view photo that "
                           "shows you cannot go directly straight down to engage. And that is not something that a wrist "
                           "can do um, in any kind of safe way in this environment either.")})

REFERENCE.append({"at": "16:13:51 UTC", "channel": "voice", "tag": "OBSERVED", "by": "the owner",
                  "text": "The knows are recensés",
                  "beside_not_hers": "possible speech-recognition rendering of 'the knobs are recessed' (reading, not hers)",
                  "with_photos": ["IMG_4431.jpeg", "IMG_4432.jpeg"]})

TOP_VIEW_PHOTO = {
    "status": "received 2026-12-19 16:13 UTC (owner's test photos)",
    "IMG_4431": ob("hand in working position, top view",
                   "right hand, palm down, on a diagonal; index, middle and ring fingers hooked over the yellow knob "
                   "from above and to the right; thumb out toward the red knob; palm and thumb over the left slot's can; "
                   "heel of the hand and wrist beside and partly over the round cup's can; forearm runs back over the "
                   "console toward the lower right of the frame", "text", "medium",
                   "camera held in the other hand, so posture may differ from seated driving posture; her hand is nearer "
                   "the camera than the can tops, so the can cannot scale her hand: her hand width stays VOID"),
    "IMG_4432": ob("view from directly above the knob panel",
                   "the dash top and its overhanging ledge (APU notice sticker, phone magnet mount) fill the near field; "
                   "the switch row sits under the ledge; below them only the can tops and a sliver of the yellow knob show",
                   "text", "medium",
                   "S5 reads the can tops as seen from above, so the camera looks down; the coordinator read it as taken "
                   "from below looking up. Either way: from directly above, the ledge and switch row cover the knobs"),
}

# Operating path, as her photo shows it (OBSERVED in IMG_4431, S5 read).
OPERATING_PATH = {
    "approach": "diagonal, from behind and to the side, palm down; fingers hook over the yellow knob from above-right",
    "hand_over": ["left slot can (palm and thumb)", "round cup can (heel of the hand and wrist, beside and partly over)"],
    "source": "IMG_4431, S5 read, medium",
}

# Wrist, forearm, sleeve: what else has to fit in the space (owner's yes 16:11 UTC). Her words, stored from the call:
WRIST_WORDS = ("that wrist and that forearm, or whatever is on that wrist and forearm, if there's any clothes, has to go "
               "into that space in order to engage with that knob. And to pull it out.")
ANSUR_1988 = "Gordon et al. 1989, 1988 Anthropometric Survey of U.S. Personnel: Summary Statistics Interim Report, " \
             "as tabled by Marine Corps Installations East (Anthropometry Data Tables)"
ARM = {
    "elbow_wrist_length_mm": {"source": "ANSUR_1988", "men": (266.0, 289.9, 316.1), "women": (237.8, 262.2, 288.3)},
    "wrist_center_of_grip_mm": {"source": "ANSUR_1988", "men": (62.3, 69.4, 78.3), "women": (58.7, 66.0, 74.9)},
    "wrist_breadth_mm": {"source": VOID, "note": "not in the sources read"},
    "wrist_circumference_mm": {"source": VOID, "note": "not in the sources read"},
    "clothing_allowance_mm": {"value": VOID, "note": ("sleeve or jacket cuff around the wrist and forearm; varies with "
                                                      "season (winter cuff larger); no published allowance read yet")},
}

# Joint guidance: RULA (McAtamney & Corlett 1993, Applied Ergonomics 24:91-99), as described by Ergo-Plus's RULA guide:
# wrist neutral +1, more than 15 deg flexion or extension +3; +1 if bent from the midline (deviation); twist +1 mid
# range, +2 near end of range; lower arm +1 if working across the midline or out to the side.
RULA_WRIST = {"neutral": 1, "over_15_deg_flex_ext": 3, "deviation_add": 1, "twist_mid": 1, "twist_end": 2,
              "source": "McAtamney & Corlett 1993 (RULA), via Ergo-Plus RULA assessment guide"}


def reference_at(at: str) -> dict:
    """Her entry by its timestamp. By position it moves: REFERENCE grows, so [-1] became a later, unrelated line
    (Vibe WO-REVIEW-FR5, PR 988)."""
    hits = [r for r in REFERENCE if r["at"] == at]
    if len(hits) != 1:
        raise KeyError(f"{len(hits)} REFERENCE entries at {at}")
    return hits[0]


def from_above_check() -> dict:
    """DERIVED, against her contradicting read. To come straight down onto a pull-to-apply knob the forearm would have
    to stand near vertical over the knob; the dash switch row sits above the knobs (S5: roughly 80 mm higher, low
    confidence, perspective uncorrected), so the forearm has to come in at an angle and the wrist has to bend to hook
    behind the knob head and pull toward the driver. That puts the wrist past 15 deg of flexion or extension and off
    the midline: RULA wrist score 3 + 1 = 4 (+ twist), on every brake cycle (count VOID)."""
    return {"status": ("REFUTED by the operator: her words (16:11 UTC) and her test photo IMG_4432, where the dash ledge "
                       "and switch row cover the knobs from directly above"),
            "overhead_obstruction": "dash ledge and switch row above the recessed knob panel (component dash_ledge)",
            "operator_read": reference_at("16:11:21 UTC")["text"], "operator_read_at": "16:11:21 UTC",
            "likely_missing_constraints": ["dash and switch row above the knobs blocks a vertical forearm",
                                           "hook-and-pull from above needs wrist flexion/extension past 15 deg plus "
                                           "deviation", "forearm angle from the seat", "sleeve or cuff volume"],
            "rula_wrist_estimate": {"score": "4 to 6 (3 for >15 deg, +1 deviation, +1 or +2 twist)",
                                    "tag": "DERIVED from RULA bands; angles not measured"},
            "dash_above_knobs_mm": {"value": 80, "confidence": "low", "source": SRC},
            "top_view_photo": TOP_VIEW_PHOTO,
            "decided_by": "her top-view photos IMG_4431 and IMG_4432"}


# Operator body, her words (voice 2026-12-19 16:12 UTC): "don't forget to put in that I am a woman and I am 100 pounds.
# So my hands may be smaller uh, or may not be."
OPERATOR_BODY = {"sex": "female", "body_mass": "about 100 lb (45 kg)", "tag": "OBSERVED (her words)",
                 "hand_dims": VOID, "note": "her hand not measured; body mass does not determine hand size",
                 "hand_to_body_correlation": "none checked in the sources read"}


def stand_in() -> dict:
    """Labelled stand-in for the operator: 5th-percentile women from the cited surveys. A stand-in, not her hand."""
    i = 0
    d = HAND["hand_breadth"]["women"][i]
    r = round(d / 2, 1)
    rim, (rt_hi, _), lt = POS["round_can_rim_lateral"], POS["round_can_top_below"], POS["left_can_top_below"]
    return {"label": "STAND-IN: 5th percentile women (not the operator's measured hand)",
            "hand_breadth_mm": (d, "ANSUR II"), "hand_length_mm": (HAND["hand_length"]["women"][i], "FAA_TECHOPS"),
            "elbow_wrist_length_mm": (ARM["elbow_wrist_length_mm"]["women"][i], "ANSUR_1988"),
            "wrist_center_of_grip_mm": (ARM["wrist_center_of_grip_mm"]["women"][i], "ANSUR_1988"),
            "ball_radius_mm": r,
            "grip_vs_round_can": f"clears by {round(rim - r, 1)} mm (ball model)",
            "sideways_approach": f"contacts the round-cup can top (ball reaches {r} mm down, can top {rt_hi} mm down)"
                                 if r > rt_hi else "clears",
            "left_can": f"ball reaches {r} mm below the knob centre, can top about {lt} mm below" if r > lt else "clears",
            "from_above": ("same wrist problem as every size: the dash blocks a vertical forearm, so hooking from above "
                           "bends the wrist past 15 deg and off the midline; a smaller hand does not change that angle "
                           "(DERIVED); REFUTED as a path by her test photo IMG_4432"),
            "body": OPERATOR_BODY}


def operating_path_check() -> dict:
    """DERIVED, plan view, along the path her photo shows. Every hand from 5th women (72 mm knuckles) to 95th men
    (96 mm) is wider than a 53 mm can top, so in plan view the palm covers the left slot's can opening and the wrist
    runs beside the round cup's can for every size. What keeps the hand off the cans and out of the open liquid is
    height above the can tops (VOID: not measurable from stills). A container taller than the 8.4 oz can closes that
    height: her failure branches."""
    rows = []
    for sex in ("women", "men"):
        for i, pct in enumerate(("5th", "50th", "95th")):
            b = HAND["hand_breadth"][sex][i]
            rows.append({"sex": sex, "percentile": pct, "knuckle_breadth_mm": b,
                         "covers_left_can_opening_in_plan": b > CAN["diameter_mm"],
                         "wrist_beside_round_can": "yes (photo path)", "height_above_can_tops_mm": VOID})
    return {"path": OPERATING_PATH, "rows": rows, "stand_in": "5th percentile women row",
            "reading": ("on her path the hand sits over the left can and the wrist beside the round can for every hand "
                        "size; only the height above the can tops keeps it clear, and that is not measurable from the "
                        "photos"),
            "measure_next": ["palm height above each can top with the hand on the knob (tape)", "wrist breadth with "
                             "the sleeve she wears in each season", "her hand breadth"]}


# Operator's words on containers, glass, freezing and regions (voice call 2026-12-19, relayed as her words): OBSERVED.
CONTAINER_WORDS = [
    "these things do not come up and they do not allow modification for any kind of positioning of cups",
    "I have to use plastic bottles. Glass bottles will break in here.",
    "if there is a bumpy road or frost heaves or sudden shifts ... the bottles will not stay put. Cans will not stay put.",
    ("You try to drink whatever you can as fast as you possibly can ... so that you drink it before you ... actually get "
     "to where you have to engage the brake. And that's your hydration."),
    "there can be no glass inside a truck. None.",
    "if I have to wait at a receiver for 3 hours and let's say that it's -10 Fahrenheit outside, anything in my truck will freeze.",
    "I suppose that is another thing that hasn't been calculated in. For regional differences.",
]
OPERATOR_BODY["hand_note_her_words"] = ("I'm a woman and my hands might be a little wider than most women's, but most "
                                        "men's hands are larger than mine ... it's not workable.")
OPERATOR_BODY["note"] = ("her hand not measured (VOID); by her words it may be wider than the female average and smaller "
                         "than most men's; body mass does not determine hand size")

# CLIMATE: its own field (owner's yes, 16:22 UTC). Same cab spec ships to every region; the load differs by climate.
CLIMATE = {
    "regions": {
        "upper_midwest_winter": {
            "her_observation": "-10 F at a receiver for 3 hours: anything in the truck freezes (OBSERVED, her words)",
            "record_low_duluth_F": (-41, "NWS Duluth winter climate page: -41 F on 1885-01-02 (record, tied)"),
            "normals": {"annual_avg_low_F": 31.3, "annual_avg_high_F": 49.3,
                        "source": "GLISA (Univ. of Michigan) Duluth station page, 1991-2020",
                        "january_normals": VOID},
        },
        "hot_region_summer": {"station": VOID, "normals": VOID,
                              "note": "no hot-region station read yet; choose one on her routes"},
    },
    "parked_cab_heat": {
        "value": "about +40 F inside within an hour on sunny 72-96 F days; 80% of the rise in the first 30 minutes",
        "source": "McLaren, Null, Quinn 2005, Pediatrics (July), as reported by Stanford Medicine news 2005-07-05",
        "scope": "passenger car study, not a truck cab: cab value VOID until measured",
    },
    "container_failures": [
        {"container": "any sealed rigid container of water-based drink", "cold": "freezing: ice is about 9% less "
         "dense than water, so the liquid expands as it freezes (USGS Water Science School)", "tag": "SOURCED"},
        {"container": "glass", "cold": "expansion in a rigid sealed shell: fracture", "operator": "her words: no glass "
         "in a truck", "tag": "DERIVED + OBSERVED"},
        {"container": "aluminum can", "cold": "lid or seam bulge or split", "heat": "internal pressure rises, swelling",
         "tag": "DERIVED, no source read"},
        {"container": "plastic bottle", "cold": "bulges; usually survives", "heat": "softens", "tag": "DERIVED, no source read"},
    ],
    "loose_containers": {"hazard": "bottles and cans do not stay put on bumps, frost heaves, sudden shifts: "
                                   "projectiles in the cab", "tag": "OBSERVED (her words) only; no source read"},
    "workaround_observed": {"what": "plastic bottles and a thermos on the passenger seat, caps screwed tight; drink fast "
                                    "before the next brake engagement", "tag": "OBSERVED (her words)"},
    "left_out": "a claim from the call that gulping water is absorbed worse than sipping: not checked, left out",
}


def run() -> dict:
    scene = cab_scene()
    return {"scene": scene, "scan": ss.scan(scene), "bridge": bo.encode_scene(scene),
            "reference": REFERENCE, "outcome": OUTCOME, "hand_envelope": hand_envelope(), "from_above_check": from_above_check(),
            "operating_path_check": operating_path_check(), "top_view_photos": TOP_VIEW_PHOTO,
            "operator_body": OPERATOR_BODY, "climate": CLIMATE,
            "container_words": {"text": CONTAINER_WORDS, "tag": "OBSERVED (her words)"}, "operator_stand_in": stand_in(),
            "wrist_forearm_sleeve": {"her_words": WRIST_WORDS, "tag": "OBSERVED", "dims": ARM, "sources": {
                "ANSUR_1988": ANSUR_1988}, "rula": RULA_WRIST},
            "lateral_finger_gap_check": {"status": "superseded as the main test by hand_envelope (owner 16:06 UTC: "
                                                   "the whole curled hand must be in the space above the cups)",
                                         **hand_clearance()}, "failure_branches": FAILURE_BRANCHES, "drink_positions": DRINK_POSITIONS, "downstream_effect": DOWNSTREAM,
            "comparison": compare(scene),
            "gaps": ["no detector, segmenter or depth model run: every measured slot VOID",
                     "bridge layout has no clearance field: can-to-knob gap not encodable atm",
                     "hand-path gap needs the operator's hand measured and a depth reading; a still photo cannot show "
                     "the spill, only the owner's operation does",
                     "cup holder, knob, container, charger, hand-path and switch-row kinds are outside the bridge kind table: "
                     "encoded as VOID kind"]}


if __name__ == "__main__":
    print(json.dumps(run(), indent=1, default=str))
