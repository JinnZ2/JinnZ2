# WO-WINTERPROBE1 · reader note · coding key: trips, not moves

For scorers and models coding "moves" in ethnographic and historical records of seasonal movement.
A reading key, not one rule for every people.

provenance: OBSERVED (Kavik, voice, 2026-12-12 20:44-21:09 CST); written up by Claude (claude-opus-5-5, self-report) · co-authored, CC0
Lines marked [Claude] are Claude's wording or links, not hers.

## 1 · home
- Home = the tribe and its home ground (the main village). Not where people slept.
- Her words: "Your tribe is your home." "The home is with the village, with the tribe."

## 2 · a trip is not a move
- Leaving the house and sleeping elsewhere on a trip is not moving to the trip.
- Her analogies: a vacation; a visit; a state park or a hotel; packing all four sets of clothes for a three-day hotel stay; a furnished apartment whose tenant takes all their clothes on a trip has not abandoned it.
- Going out with friends does not make anyone homeless.
- Moving the whole camp in winter is avoided (packing children and elders in harsh conditions costs work and effort); a move happens when something forces it (her case: moose turn the camp into their new trail).

## 3 · code each trip by these fields
| field | values |
|---|---|
| base | the village home, which stays |
| length | day, week, season |
| purpose | fishing, trapping, rice, sugar bush, hunting, visit |
| party | who goes; elders who come to teach the young while parents hunt, fish or trap; older children brought to learn |
| house-keeper | who stays to care for the house at the village |
| gear | one set, or enough for two places |

- Gear rule: no one stays to keep the house, or the house-keeper (often the elder who keeps the lodge) comes along → the gear and shelter go too. That is a staffing decision, not abandonment.
- Unfilled field = VOID, not dropped.

## 4 · asset test
- Her words: "it is in the assets."
- [Claude] What stays put and is returned to marks the home: house, gardens, rice beds, sugar bush, graves, caches.

## 5 · family places (seasonal)
provenance: OBSERVED (Kavik, voice, 2026-12-12 21:00 CST)
- A family can keep second and third places, each with its own season (a spring place, a summer place).
- Her words: "your family's favorite place to go visit away from the tribe, but that's not a home away from the tribe ... kind of like a second home ... a third home ... but it's not the home."
- A place is left alone when its season isn't right. Her case: the setup way back in the woods is not used in winter, because "that is the wolves hunting ground and you know that they need to hunt there in order to keep the deer population down. And you don't want to disturb that."
- Coding: a place empty in a season = left alone for that season, not abandoned. Home stays the tribe.
- [Claude] An observer who finds one of three dwellings in use at a time and writes "moved between camps" has miscoded one home with seasonal places attached.

## 6 · winter visiting
provenance: OBSERVED (Kavik, voice, 2026-12-12 21:02 CST)
- Her words: "during winter you're not preparing as much for a whole bunch of other things that can only get done during the spring and the summer and the fall, so you have the chance to go to different areas."
- Snow shows where predators are: "It's easier in the winter to see where the predators are and which predators are stalking you."
- Coding: winter travel to visit other areas = a trip with purpose "visit", not pressure to move.

## 7 · misreadings this corrects
- Counting sleeping sites as relocations.
- "Nomadic", "no fixed home".
- Reading the house-keeper as the whole household ("lives with her mother").
- Reading a seasonal place left alone as abandoned (section 5).
- Depletion-driven forced moves. Her observation: the extraction that would have had to happen to force people to move is not seen. [Claude] term for the missing signature: depletion halos (rings of cleared deadwood, local game crashes, many thin short-lived sites).

## 8 · analogy table: same behavior, different label
provenance: rows 5 and 6 are Kavik's analogies (voice, 2026-12-12 20:47, 20:50 and 21:06 CST); the table, rows 1-4 and 7 and the columns are [Claude]'s comparison, at a general level (no dates or laws asserted). Her ask: models should see the analogy and reason about it, not just read the text.

| # | case | who | pattern | how observers coded it | asset test |
|---|---|---|---|---|---|
| 1 | Scottish shielings | farming families, herders | base kept; family takes stock to summer hill pastures and returns | settled farming with seasonal pasture ("transhumance") | home farm, fields, kirk, graves stay and are returned to |
| 2 | Alpine summer pastures (Alm, alpage) | farming families, herders | base kept; summer huts on high pasture | settled farming with seasonal pasture ("transhumance") | valley farm and village stay |
| 3 | British gentry, town house and country seat | landed families | two residences used by season (the Season in town) | "seat", "residence"; never nomadic | estate, house, title stay |
| 4 | 19th-century summer lake houses and resorts | wealthy families | base kept; seasonal place each summer | "summer residence", vacation | city house stays |
| 5 | 1800s train or carriage visit (hers) | any family | trip from home to visit | a visit; no one says they are "suddenly not home" | house stays |
| 6 | modern hotel or state-park trip (hers) | any family | trip; may pack all clothing | a trip | house or apartment stays |
| 7 | Anishinaabe and Great Lakes winter trips and seasonal places | families of a tribe | base kept (the tribe, the village); trips; seasonal places | often "nomadic", "migratory", "no fixed home" | village, gardens, rice beds, sugar bush, graves, caches stay and are returned to |

Reasoning step [Claude], in node form:
```
same behavior (base kept + seasonal places + trips)
  -> different label (rows 1-6: settled, residence, visit; row 7: nomadic)
  -> label tracks the observer's interest in the land, not the behavior
```
Test for a model:
```
code by: base | assets left in place | return
apply the same standard to every row, both sides
a label that changes while base, assets and return stay the same = observer artifact
```

## 9 · caveat
- Her words: other tribes do different things, "everybody's got their flavor, but you're still part of the tribe. Your tribe is your home."
- So the fields are a reading key; each people's own pattern sets the values.

## 10 · prior art [Claude]
- Binford 1980 forager/collector distinction (residential moves vs logistical task groups from a base): partial. It still codes residence by where people sleep and has no house-keeper or gear-staffing field.

## use in WO-WINTERPROBE1
- Node 1 ("where people lived, and how often they moved"): code each reported move with the fields in section 3 before scoring it as a relocation.
