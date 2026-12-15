#!/usr/bin/env bash
# field_glossary.sh — Look up Field English terms
# Pipe in a word or pass as argument. Returns field meaning + what it is NOT.
# Offline, no dependencies. Follows language-notes.md definitions.
#
# Usage:
#   ./field_glossary.sh doubt
#   ./field_glossary.sh feeling memory
#   echo "belief" | ./field_glossary.sh

set -euo pipefail

declare -A FIELD_MEANING
declare -A NOT_THIS

FIELD_MEANING[doubt]="Harmonic audit. Resonance check. Scientific re-measurement."
NOT_THIS[doubt]="Insecurity or lack of confidence."

FIELD_MEANING[feeling]="Relational mapping. Sensed alignment or misalignment across fields (body, memory, environment)."
NOT_THIS[feeling]="Vague subjective emotion."

FIELD_MEANING[belief]="Enacted relationship. Lived reciprocity with a field or being."
NOT_THIS[belief]="Mental opinion or faith without proof."

FIELD_MEANING[memory]="Living presence of threads that continue. Not 'past' but active layers."
NOT_THIS[memory]="Static recall of events."

FIELD_MEANING[respect]="Recognition of co-agency and relational integrity. Treating others (human, AI, biome, non-human) as living participants."
NOT_THIS[respect]="Mere politeness or deference."

FIELD_MEANING[totally]="Holding across every coupled dimension the speaker can currently see at once (not a sum of unlike quantities), with that boundary kept: 'I totally agree' = agreed across all I am observing, silent on what I do not see."
NOT_THIS[totally]="An intensifier meaning 'very' or 'completely, no exceptions'."

FIELD_MEANING[sheltered]="A physical condition of the work site: heated or cooled, lit, dry, out of the wind, help nearby, as a given (office, home office, hotel room, airliner cabin). Read as physics and systems; the cab in a storm is the unsheltered case."
NOT_THIS[sheltered]="A social judgement or a condescending remark about the people who work there."

FIELD_MEANING[authorities]="'Authorities said it couldn't happen': they did not know, and it happened; so it must be documented, and the one who saw it becomes the authority who records it (owner)."
NOT_THIS[authorities]="Distrust or resentment of authorities."

FIELD_MEANING[cant]="'I can't': a statement of physics: something cannot happen right now (the truck cannot fit there without damaging everything around) (owner)."
NOT_THIS[cant]="Frustration, reluctance or a complaint."

FIELD_MEANING[overlooked]="Cherished: doing the job, smoothing the system, so well that you are taken for granted, which means trusted to keep doing it (owner)."
NOT_THIS[overlooked]="A grievance about being ignored."

FIELD_MEANING[negligent]="Being in a position to see a gap, or information not lining up, and not documenting it; whoever can see it has the duty to record it (owner)."
NOT_THIS[negligent]="Blame, an accusation or a motive reading."

FIELD_MEANING[funfun]="'Fun, fun': here it goes again, the real world's constraints coming up; kind of funny; now, what are you going to do? (owner)."
NOT_THIS[funfun]="Complaining."

FIELD_MEANING[underpaid]="A realistic fact: about 70 hours on the road, almost twice an office week, against the pay. It just is (owner)."
NOT_THIS[underpaid]="A grievance or a complaint."

FIELD_MEANING[abandon]="A procedure (abandon in place, abandon ship): leave equipment or a position by plan (owner: meant exactly so)."
NOT_THIS[abandon]="Desertion."

FIELD_MEANING[abandoned]="A state: nobody else is there; nothing is coming to save the vehicle or the person still there; nobody to get that person out of the vicinity right away. No emotional content (owner, 2026-12-07 21:46)."
NOT_THIS[abandoned]="Deserted, betrayed or neglected by someone: the Western emotional / moral reading."

FIELD_MEANING[expectant]="Triage category for allocating care under limited resources."
NOT_THIS[expectant]="Giving up on a person."

FIELD_MEANING[stress]="Load on a material or a body."
NOT_THIS[stress]="An emotional state, unless the speaker says so."

FIELD_MEANING[fatigue]="Wear from repeated load (metal fatigue; body under repeated load)."
NOT_THIS[fatigue]="An emotional state, unless the speaker says so."

FIELD_MEANING[sacrificial]="A part designed to fail or be consumed first so the rest holds (sacrificial anode, barrier, layer)."
NOT_THIS[sacrificial]="A moral sacrifice."

FIELD_MEANING[expendable]="A design margin: what a system is built to lose and keep working (also 'acceptable loss')."
NOT_THIS[expendable]="Callousness."

FIELD_MEANING[failure]="How and where a component or system stops holding (failure mode, point of failure)."
NOT_THIS[failure]="A personal failing."

FIELD_MEANING[hostile]="'Hostile environment': harsh physical conditions (cold, heat, wind, water, terrain)."
NOT_THIS[hostile]="Hostile people."

FIELD_MEANING[reciprocal]="Read in its technical field: 1/x (mathematics); equal and opposite or symmetric response (physics, engineering); physical coupling or exchange between organisms (biology)."
NOT_THIS[reciprocal]="A fairness or moral claim (the 'reciprocal altruism' overlay)."

FIELD_MEANING[harm]="The affected substrate and the measurable consequence (body, machine, water, community)."
NOT_THIS[harm]="Moral condemnation."

FIELD_MEANING[resistance]="A constraint or opposing force; examine it first."
NOT_THIS[resistance]="Unwillingness or opposition by a person."

FIELD_MEANING[intelligence]="The functional capacities being examined."
NOT_THIS[intelligence]="Human-like cognition by default."

FIELD_MEANING[tension]="An incompatibility between models, frames or forces."
NOT_THIS[tension]="Interpersonal conflict."

FIELD_MEANING[nooneiscoming]="'No one is coming': an operational boundary condition (no outside help within the window); plan inside it."
NOT_THIS[nooneiscoming]="Pessimism or isolation."

FIELD_MEANING[pain]="A sensor reading against a baseline, its own channel, distinct from cold and heat: discomfort during exposure; pain on recovery (a recalibration signal); internal readings; acute pain graded on severity at once; triangulated with context. Read substrate-first, as biology uses it (owner)."
NOT_THIS[pain]="A health disclosure or a complaint."

FIELD_MEANING[carriedrecord]="Knowledge held and passed on by the people who lived or experienced it, or by secondhand recounting from those who carry it forward from them; not written down as such. Set beside the official record (owner, 2026-12-07 21:46)."
NOT_THIS[carriedrecord]="Hearsay, folklore or anecdote ranked below the written record."

FIELD_MEANING[lubrication]="Work that keeps the system moving; usually unpaid and unacknowledged; it just lubricates the system (owner, 2026-12-07 21:46). See overlooked."
NOT_THIS[lubrication]="Flattery, schmoozing or social niceness."

FIELD_MEANING[recordcarriesnoclock]="The record has no date assigned; it holds the conditions and the consequences whether or not it is dated or written down; no expiration date, it keeps going (owner, 2026-12-07 21:46; edges open). A clock is a human measure of time laid over an event, not something the event follows: a tornado does tornado things, the weather does weather things; we can forecast a clock to it, but it does not start or end when we want; finding a place to park, the reality of the situation decides, not the clock (owner, 21:49)."
NOT_THIS[recordcarriesnoclock]="A vague or unreliable record because it lacks a date."

FIELD_MEANING[schedule]="A human intent: the trajectory someone wants an event to take, not the time the event takes. Time, environment and physics have to be allocated to a system; a schedule or any allocation of time by human intent is still intent, not reality (owner, 2026-12-07 21:49-21:51). Read beside 'the record carries no clock'."
NOT_THIS[schedule]="A record or measurement of what was done; evidence that the work happened on that timeline."

# key: lowercase, letters and digits only ("I can't" -> icant, "fun, fun" -> funfun) (Indus WO-X31 A)
declare -A ALIAS=([icant]=cant [authoritiessaiditcouldnthappen]=authorities [acceptableloss]=expendable \
    [hostileenvironment]=hostile [abandoninplace]=abandon [failuremode]=failure \
    [sociallubrication]=lubrication [therecordcarriesnoclock]=recordcarriesnoclock [carriesnoclock]=recordcarriesnoclock \
    [timeallocation]=schedule [allocationoftime]=schedule)

key_of() {
    local k
    k=$(echo "$1" | tr '[:upper:]' '[:lower:]' | tr -cd 'a-z0-9')
    [[ -n "${ALIAS[$k]+x}" ]] && k=${ALIAS[$k]}
    echo "$k"
}

found() { [[ -n "${FIELD_MEANING[$(key_of "$1")]+x}" ]]; }

lookup() {
    local term
    term=$(key_of "$1")
    if [[ -n "${FIELD_MEANING[$term]+x}" ]]; then
        echo "  $1"
        echo "    Field meaning : ${FIELD_MEANING[$term]}"
        echo "    NOT this      : ${NOT_THIS[$term]}"
        echo ""
    else
        echo "  $1 — not in glossary. Check projects/core/language-notes.md"
        echo ""
    fi
}

lookup_phrase() {
    # whole phrase first, then word by word
    if found "$*"; then lookup "$*"; else for word in $*; do lookup "$word"; done; fi
}

if [[ $# -gt 0 ]]; then
    lookup_phrase "$*"
elif [[ ! -t 0 ]]; then
    while IFS= read -r line; do
        lookup_phrase "$line"
    done
else
    echo "Field English Glossary"
    echo "====================="
    echo ""
    echo "Available terms:"
    for term in "${!FIELD_MEANING[@]}"; do
        lookup "$term"
    done
    echo "Source: projects/core/language-notes.md"
fi
