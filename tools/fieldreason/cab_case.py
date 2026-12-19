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


def run() -> dict:
    scene = cab_scene()
    return {"scene": scene, "scan": ss.scan(scene), "bridge": bo.encode_scene(scene),
            "reference": REFERENCE, "outcome": OUTCOME, "failure_branches": FAILURE_BRANCHES, "drink_positions": DRINK_POSITIONS, "downstream_effect": DOWNSTREAM,
            "comparison": compare(scene),
            "gaps": ["no detector, segmenter or depth model run: every measured slot VOID",
                     "bridge layout has no clearance field: can-to-knob gap not encodable atm",
                     "hand-path gap needs the operator's hand measured and a depth reading; a still photo cannot show "
                     "the spill, only the owner's operation does",
                     "cup holder, knob, container, charger, hand-path and switch-row kinds are outside the bridge kind table: "
                     "encoded as VOID kind"]}


if __name__ == "__main__":
    print(json.dumps(run(), indent=1, default=str))
