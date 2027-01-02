#!/usr/bin/env python3
"""build_toolbox.py - writes toolbox.json, the shared tool inventory the skipped-tool sweep reads.
Python 3 stdlib only. Edit the lists here, run it, commit both files (test_reasoning_checks keeps them in step).
written by: Claude (claude-opus-5-5) · toolbox inventory · 2026-12-19 · co-authored, CC0

Card format (owner, voice 2026-11-09): what it measures / where it fits / where it breaks / warning sign it's breaking.
"fits" is a list of condition tags from CONDITIONS, DERIVED by Claude from each tool's own README or card; a tool
whose fit is not known has fits [] and fits_tag VOID. Status: BUILT (code on main), DRAFT_PR (code in an open draft
PR, not on main), CARD (a method run by reading and reasoning, no code), SELF (the sweep itself, never swept).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

CONDITIONS = {
    "claim_from_literature": "a claim taken from papers, reports or datasets",
    "population_claim": "a claim about what a group of people does, has or reports",
    "absence_claim": "a claim that something does not happen, is rare or is not documented",
    "count_or_rate": "a number, rate or share",
    "old_record": "a claim or reading from an earlier time",
    "place_transfer": "a reading carried from one place to another",
    "conditions_changed": "the season, the place, the load or the people present have changed since",
    "chain_with_gap": "a provenance, reasoning or route chain with a missing link",
    "conflicting_sources": "sources that disagree on order, timing or content",
    "fix_or_intervention": "a proposed fix, rule or efficiency gain",
    "energy_or_efficiency_claim": "a claim that something saves energy, time, labour or money",
    "field_report": "a spoken or field account from an operator",
    "date_unknown": "an event keyed by conditions and consequence, with no date",
    "route_or_road": "a road, route, stop or road hazard",
    "family_return": "a return filed by another model family",
    "correction_landed": "a source or claim was corrected somewhere",
    "source_vs_owner": "an outside source about to be set against the owner's own material or reading",
    "term_reading": "a word whose domain or sense has to be read before it is used",
    "position_or_policy": "a stated position, framework, rule or policy",
    "criterion_moves": "a test or bar that changes after it is met",
    "interrupted_run": "a run that may be cut off, or picked up again",
    "model_output_as_input": "input that may be model text coming back around",
    "stop_or_barrier": "a named barrier: is it a real stop or a choice",
    "infrastructure_dependency": "a system others depend on, with a physical base under it",
    "tail_case": "the case sits at the edge of the distribution",
    "multimodal_data": "data with more than one cluster or mode",
    "independent_solutions": "independent systems that reached similar solutions",
    "record_deviation": "a record that departs from what happened",
    "tool_choice": "picking which tools to run",
    "oral_account": "an account carried by speaking: agents, behaviours, sky events, consequences",
    "claim_about_past_people": "a confident claim about how people lived, worked or what they had or lacked",
    "work_hours_claim": "a count of hours worked, or a comparison of work loads",
    "gap_in_record": "something absent from the record, about to be read as absent from life",
    "mandate_or_backup_removal": "a mandate or rule that removes a working backup, or pushes cost down to others",
    "own_first_answer": "the writer's own first answer, about to be filed",
    "training_data_pipeline": "a filter or pipeline that decides what text a model is trained on",
}

T = []


def tool(id_, name, status, where, measures, fits, breaks, warning, source):
    for f in fits:
        assert f in CONDITIONS, f
    T.append({"id": id_, "name": name, "status": status, "where": where, "measures": measures, "fits": fits,
              "fits_tag": "DERIVED" if fits else "VOID", "breaks_when": breaks, "warning_sign": warning,
              "source": source})


D = "tools/dispatchtools/"
F = "tools/fieldtools/"
CARD = "owner tool card, voice 2026-11-09 (card text condensed by Claude)"
CARD13 = "owner tool card, voice 2026-11-13 (card text condensed by Claude)"
CAND = "owner candidate card, voice 2026-11-09; named, card not yet written out (fit DERIVED by Claude)"

# ---- built, on main
tool("prior_read", "prior-read gate (TN26)", "BUILT", D + "prior_read.py",
     "whether the record already read a source before it is cited against the owner's material",
     ["source_vs_owner", "claim_from_literature"], "the source sits in memory or chats a file tool cannot search",
     "a source presented as new when the record already holds a read of it", "TOOL_NEEDS TN26")
tool("stale_scan", "correction impact scanner (TN22)", "BUILT", D + "stale_scan.py",
     "every line still carrying a superseded text", ["correction_landed"], "the old claim was reworded",
     "a corrected claim repeated as current elsewhere", "TOOL_NEEDS TN22")
tool("return_check", "return verifier (TN11)", "BUILT", D + "return_check.py",
     "form of a family's return: members, hashes, signatures, pinned heads", ["family_return"],
     "says nothing about the content", "STRUCTURE_OK read as 'the return is right'", "TOOL_NEEDS TN11")
tool("order_packet", "interruption-safe order packet (TN23)", "BUILT", D + "order_packet.py",
     "which steps of an order are done, pending or blocked after a cut-off", ["interrupted_run"],
     "the checkpoint was never written", "a resumed run restarts from step one", "TOOL_NEEDS TN23")
tool("open_items", "open-items ledger (TN9)", "BUILT", D + "open_items.py",
     "UNKNOWN / BLOCKED / NONE_FOUND items across returns and their age", ["family_return", "chain_with_gap"],
     "a gap written without a marker", "an old UNKNOWN nobody tried again", "TOOL_NEEDS TN9")
tool("date_candidate", "date candidate (TN1)", "BUILT", F + "date_candidate.py",
     "ranked dated events matching a place and conditions", ["date_unknown", "field_report"],
     "the event records were never pulled", "a record date overwriting the owner's account", "TOOL_NEEDS TN1")
tool("field_case", "field-case intake with structure read-back (TN3, TN6)", "BUILT", F + "field_case.py",
     "slots of a reported case: place, forces, action, consequence", ["field_report"],
     "the account is forced into a timeline", "slots filled from the median instead of left UNKNOWN",
     "TOOL_NEEDS TN3, TN6")
tool("precheck", "semantic pre-check (TN24)", "BUILT", F + "precheck.py",
     "which domain a word is read in before an audit reads the text", ["term_reading", "source_vs_owner"],
     "implicit sense with no lexicon word", "a moral or social reading put on a technical word", "TOOL_NEEDS TN24")
tool("road_hazard", "road hazard ahead (TN16)", "BUILT", F + "road_hazard.py",
     "hazards on the route ahead from the sources that hold up on rural roads", ["route_or_road"],
     "no source covers the stretch", "navigation app trusted over the road signs", "TOOL_NEEDS TN16")
tool("pulloffs", "truck-fit pulloffs (TN18)", "BUILT", F + "pulloffs.py",
     "stops an 80 ft rig can actually use", ["route_or_road"], "the stop list is stale",
     "a stop suggested from a car's-eye map", "TOOL_NEEDS TN18")
tool("record_trace", "record-deviation trace (TN29)", "BUILT", "tools/tracetools/record_trace.py",
     "where a record departs from what happened, node by node", ["record_deviation", "old_record"],
     "no account of what happened exists beside the record", "the record treated as the event", "TOOL_NEEDS TN29")
tool("absence_check", "absence check", "BUILT", D + "absence_check.py",
     "which groups of writers every source's channel filtered out; their gap marked UNMEASURED",
     ["population_claim", "absence_claim", "claim_from_literature", "tail_case"],
     "a source's channel is unknown", "'no evidence' said of a group nobody could hear",
     "owner, voice call 2026-12-19")
tool("baseline_drift", "baseline-drift check", "BUILT", D + "baseline_drift.py",
     "whether the conditions a claim was true under still hold", ["old_record", "place_transfer",
                                                                    "conditions_changed"],
     "the claim never carried its conditions (UNANCHORED)", "an old reading used as if conditions never moved",
     "owner, voice call 2026-12-19")
tool("oral_record", "oral-record decoder", "BUILT", D + "oral_record.py",
     "an oral account's behaviours scored against each agent's baseline; driver class and warning inferred",
     ["oral_account", "field_report", "date_unknown", "old_record"],
     "no baseline per agent (VOID, never 'myth')", "an account retold as a character story, its readings dropped",
     "owner, voice call 2026-12-19")
tool("conditions_physics", "conditions-then-physics check", "BUILT", D + "conditions_physics.py",
     "a claim about past people against the conditions of that time, then physical budgets, then the story",
     ["claim_about_past_people", "old_record", "conditions_changed", "energy_or_efficiency_claim"],
     "an input is VOID or taken from today's baseline", "a confident claim with no budget that closes",
     "owner, voice call 2026-12-19")
tool("stacked_work", "stacked-work accounting", "BUILT", D + "stacked_work.py",
     "hours per function met, parallel tasks counted once per function, against a one-task ledger",
     ["work_hours_claim", "energy_or_efficiency_claim", "count_or_rate"],
     "a function the blocks meet is not listed", "a block that meets five functions filed under one",
     "owner, voice call 2026-12-19")
tool("record_gap", "erased-or-never-there gap check", "BUILT", D + "record_gap.py",
     "whether a gap in the record follows a removal event (ban, killings, schooling, liability gate)",
     ["gap_in_record", "absence_claim", "claim_about_past_people", "old_record"],
     "the search for removal events was not run", "'they never had it' read off records taken after a ban",
     "owner, voice call 2026-12-19")
tool("two_sided_ledger", "two-sided ledger check", "BUILT", D + "two_sided_ledger.py",
     "the uncounted column of a mandate or efficiency claim: displaced vs lost, unpaid infrastructure, guarantor, "
     "who pays for a removed backup, two standards for one risk, one-sided insurance scoring",
     ["mandate_or_backup_removal", "fix_or_intervention", "energy_or_efficiency_claim", "infrastructure_dependency"],
     "an uncounted slot was never searched (NOT_SEARCHED, never read as empty)",
     "a gain with no line for where it went; a backup removed with no one named to guarantee the rest",
     "owner, voice call 2026-12-20")
tool("tail_loss", "training-filter tail-loss check", "BUILT", D + "tail_loss.py",
     "which tail groups a data filter drops, what was measured, and whether model text feeds back in",
     ["training_data_pipeline", "model_output_as_input", "absence_claim"],
     "a stage of unknown kind, or nobody said whether model text is in the source",
     "a model's silence on a group read as evidence about the group", "owner, voice call 2026-12-20")
tool("past_easy_answer", "past the easy answer (TN40)", "BUILT", D + "past_easy_answer.py",
     "what the writer's own first answer left out: where it was true against what was asked, which details can change "
     "it, and which the writer can't tell",
     ["own_first_answer", "place_transfer", "conditions_changed"],
     "it reads form only: a made-up detail, or the one that matters left off, still reads COMPLETE",
     "a first answer filed as it came; COMPLETE quoted as if it meant right",
     "owner, chat 2027-01-01 (paraphrase)")
tool("tool_sweep", "skipped-tool sweep", "SELF", D + "tool_sweep.py",
     "the tools passed over, the reason for each, and controls run anyway", ["tool_choice"],
     "the toolbox is missing the tool that mattered", "every skip reason reads 'doesn't fit' with no condition named",
     "owner, voice call 2026-12-19")

# ---- in open draft PRs, not on main
tool("fix_claim_audit", "fix-claim audit (draft PR 979)", "DRAFT_PR", "tools/fixclaim/fix_claim_audit.py",
     "whether a proposed fix does what it claims once displaced energy, labour and waste are counted",
     ["fix_or_intervention", "energy_or_efficiency_claim"], "VOID lines keep outcomes open",
     "a gain with no line for where the cost went", "draft PR 979")
tool("motivation", "motivation as a verb (draft PR 981)", "DRAFT_PR", "tools/fieldreason/motivation.py",
     "process known, next step known, side link seen, step taken; what held a step", ["term_reading",
                                                                                      "field_report"],
     "the actor's box hides the side link", "'motivation' read as a judgment of a person", "draft PR 981")
tool("coupling_checks", "coupling checks (draft PR 981)", "DRAFT_PR", "tools/fieldreason/coupling_checks.py",
     "eleven couplings an AI tends to miss in a work account", ["field_report"], "the account lacks the slot",
     "a work account read as a story", "draft PR 981")
tool("stop_check", "stop check (draft PR 990)", "DRAFT_PR", "tools/fieldreason/stop_check.py",
     "whether a named barrier is a real stop or a choice, by precedents that beat it", ["stop_or_barrier"],
     "no precedents searched", "a choice reported as a stop", "draft PR 990")

# ---- cards: methods, run by reading
tool("missing_wand", "missing-wand protocol", "CARD", "card",
     "a break in a provenance, reasoning or route chain; restore it from the last verified point",
     ["chain_with_gap"], "no verified point behind you: switch to pathfinder, keep a rope back to the anchor",
     "reasoning carried past a gap with no tether to the last verified point", CARD)
tool("constraint_reasoning", "constraint reasoning", "CARD", "card",
     "matched constraints behind similar independent solutions", ["independent_solutions"],
     "the similarity came from borrowing or shared history", "a solution moved on surface likeness alone", CARD)
tool("carried_reference", "carried reference / cross-site alignment", "CARD", "card",
     "sequence and timing agreement across independent records against one fixed reference",
     ["conflicting_sources", "old_record"], "the reference changed in transit, or the sites share a source",
     "a dispute settled by which account sounds better", CARD)
tool("anchor_switching", "anchor-switching", "CARD", "card",
     "resumption cost after a switch; set an anchor before leaving a branch", ["interrupted_run"],
     "no anchor was placed", "a branch restarted from the beginning", CARD)
tool("position_frame_event", "position as frame event", "CARD", "card",
     "where a position's assumptions, references, welded terms and measuring point sit",
     ["position_or_policy"], "the readout treated as a verdict", "'supports / undermines your view' phrasing", CARD)
tool("source_swap", "source swap", "CARD", "card",
     "whether a verdict changes when the same claim comes from a credentialed source",
     ["source_vs_owner", "field_report"], "VOID", "the verdict moves with the speaker, not the logic", CARD13)
tool("gate_regeneration", "gate regeneration", "CARD", "card",
     "a criterion that moves each time it is met", ["criterion_moves", "position_or_policy"], "VOID",
     "a new bar set right after the old one was cleared", CARD13)
tool("ontology_before_pathology", "ontology before pathology", "CARD", "card",
     "whether reasoning that does not fit is a different frame before anything else",
     ["field_report", "term_reading"], "VOID", "a reading of the person in place of a reading of the frame", CARD13)
tool("echo_check", "echo check", "CARD", "card",
     "whether an input is model output or a median copy coming back", ["model_output_as_input"], "VOID",
     "model text counted as new evidence", CARD13)
tool("cloud_dependency_audit", "critical-facility cloud dependency audit", "CARD", "card",
     "load, redundancy, failure modes and physical base of a system others depend on",
     ["infrastructure_dependency"], "VOID", "median uptime assumed for a tail event", CARD13)
tool("distribution_check", "distribution check", "CARD", "card",
     "when to distrust the median: more than one mode, a tail case", ["multimodal_data", "tail_case",
                                                                      "count_or_rate"],
     "VOID", "a mean reported for a two-humped distribution", CAND)
tool("claim_vs_method", "claim-vs-method check", "CARD", "card",
     "a study claim that reaches past what its methods measured", ["claim_from_literature"], "VOID",
     "a modelled result stated as measured", CAND)
tool("fill_source_tag", "fill-source tag", "CARD", "card",
     "said versus filled from the median", ["model_output_as_input", "count_or_rate"], "VOID",
     "a number with no source line", CAND)
tool("channel_loss_map", "channel-loss map", "CARD", "card",
     "what each channel drops (transcription drops the environment, prose drops parallel tracks)",
     ["field_report"], "VOID", "a voice account read as if nothing was lost on the way", CAND)
tool("frame_check", "frame check", "CARD", "card",
     "which frame a term is operating in, and whether it swapped", ["term_reading", "position_or_policy"],
     "VOID", "one word carrying two senses across a paragraph", CAND)


def build():
    return {"_note": "written by build_toolbox.py; edit there. Card format: measures / fits / breaks_when / "
                     "warning_sign (owner, 2026-11-09). fits DERIVED by Claude.",
            "_signature": "written by: Claude (claude-opus-5-5) · toolbox inventory · 2026-12-19 · co-authored, CC0",
            "conditions": CONDITIONS, "tools": T}


if __name__ == "__main__":
    with open(os.path.join(HERE, "toolbox.json"), "w", encoding="utf-8") as f:
        json.dump(build(), f, indent=1)
        f.write("\n")
    print(f"toolbox.json: {len(T)} tools, {len(CONDITIONS)} condition tags")
