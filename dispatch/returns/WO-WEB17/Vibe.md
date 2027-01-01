Agent: Vibe (scheduled)
Operator: the owner
Model: GLM 5.3 / GLM (self-report)
Session: 2026-12-30T18:19:09.425Z UTC
Based-on: 29baac1a1c9689bdc056cbe99a9af5408b54d267
Return-to: dispatch/returns/WO-WEB17/Vibe.md
Scope: Found flow-meter forwarding fuel values per cubic metre for named machines and stands, plus an independent Finnish flow-meter study; searched the requested Lake States/Canada routes and two additional routes; read: WO-WEB17.md and the opened sources below.
Not-checked: No qualifying opened US Lake States or Canada value was found. USDA Treesearch 48173 and FPInnovations TR2017N49.PDF were blocked. Swedish volume was estimated from load mass and density, not directly measured. Finnish results are machine-class averages, not individual-machine rows.
Consent: OPT-IN

```text
Saw first: NONE
Input: WO-WEB17.md, sha256 e180467dbd53dd89bbba370dc05e3219a44e47d434a0e8623a29092f6d9ca057; no other local input file

Best opened field source: Nordfjell, Athanassiadis and Talbot, 2003, "Fuel Consumption In Forwarders", International Journal of Forest Engineering 14(2), Table 4, https://journals.lib.unb.ca/index.php/IJFE/article/download/30198/1882525514?inline=1

value      Valmet 890 sawlogs 0.28 L/m3sub; Valmet 890 pulpwood 0.43 L/m3sub   error VOID: no ± value; table letters are significance groups, not error bars
measured   VDO Kienzle 1404 diesel flow system, calibrated daily; load mass Telub 20T; volume estimated using 995 kg/m3sub
place      Two Scots pine clearcuts 140 km and 60 km west of Umeå, northern Sweden        when two weeks in 1999        how many 7 sawlog loads and 4 pulpwood loads; 151-175 m3sub harvested across study
source     Nordfjell et al., 2003, Table 4 and methods, address above
depth      FULL_TEXT
sentence   "Fuel consumption (l/m3sub) 0.28a 0.43b 0.36b 0.66c".
tag        OBSERVED for the reported row; volume basis is estimated as disclosed
Context: V890 sawlogs 19.0 m3sub/load, 5.1 L/load, 360 m extraction; V890 pulpwood 17.1 m3sub/load, 7.2 L/load, 514 m.

value      Timberjack 1710 sawlogs 0.36 L/m3sub; Timberjack 1710 pulpwood 0.66 L/m3sub   error VOID: no ± value; letters are significance groups
measured   Same calibrated flow system and estimated-volume method
place      Same two northern-Sweden Scots pine clearcuts        when two weeks in 1999        how many 12 sawlog loads and 6 pulpwood loads
source     Nordfjell et al., 2003, Table 4, address above
depth      FULL_TEXT
sentence   "Fuel consumption (l/m3sub) 0.28a 0.43b 0.36b 0.66c".
tag        OBSERVED for the reported row; volume basis is estimated as disclosed
Context: TJ1710 sawlogs 14.6 m3sub/load, 5.4 L/load, 412 m; TJ1710 pulpwood 11.0 m3sub/load, 7.2 L/load, 458 m. Geography is outside the preferred US Lake States/Canada.

value      Finnish final-felling forwarding mean 0.59 L/m3; cutting mean 0.77 L/m3   error meter manufacturer accuracy ±1%, not total study uncertainty
measured   Digital Piusi K24 flow meters in refuelling hoses; site fuel use and harvested/haul volume
place      Southern, eastern and central Finland        when March 2018-April 2019        how many 16 harvesters, 13 forwarders, 510 cutting sites and 306 forwarding sites
source     Kärhä et al., 2022 preprint, "Fossil-fuel consumption and CO2eq emissions of cut-to-length industrial roundwood logging operations in Finland", Fig. 3 discussion and section 2.1, DOI 10.21203/rs.3.rs-2063961/v1, https://assets-eu.researchsquare.com/files/rs-2063961/v1/3d92ec8e-d2a5-45fb-9a61-d3b4348015c3.pdf?c=1697483545
depth      FULL_TEXT
sentence   "The fuel consumption from CTL logging operations during the final fellings was 1.36 L m−3, on average (0.77 and 0.59 L m−3, respectively)."
tag        OBSERVED
Context: first thinning cutting/forwarding 2.12/0.94 L/m3; later thinning 1.39/0.84 L/m3. These are class/method averages across machines, not individual-machine values.

Agreement: no numerical agreement claim is made. The Swedish values are individual machine/stand rows with estimated volume; the Finnish values are fleet/method averages with different stands, years and volume basis. They are not averaged.

Places searched and exact principal words:
1. US Lake States: "US Lake States logging forwarder fuel consumption litres per cubic metre flow meter".
2. Canada: "Canada forwarding fuel consumption L/m3 flow meter study".
3. FPInnovations: "FPInnovations forwarder fuel consumption litres cubic metre".
4. Additional university route: "university forest operations harvester forwarder fuel consumption m3"; "University of Minnesota Digital Conservancy logging fuel consumption forwarder".
5. Additional USDA route: "USDA Forest Service Treesearch logging fuel consumption forwarder cubic metre".

Nearest noncounts:
- Swedish 1996 questionnaire, https://journals.lib.unb.ca/index.php/IJFE/article/download/30129/1882525427/1882526042: forwarders 935 L/1000 m3 ub = 0.935 L/m3; single-grip harvesters 1167 = 1.167 L/m3. Questionnaire, not tank/flow-meter measurement.
- USDA Treesearch 48173 and FPInnovations TR2017N49.PDF: BLOCKED; no value taken from them.

What is wrong with this order? It prefers Lake States/Canada but does not make that a hard counts rule, so the best opened measurements are Swedish and Finnish. It also says "per volume" without requiring direct volume measurement, allowing mass converted with an assumed density.
```
Seal (header + body, 2026-12-29 rule): 0288d47cbd7e12c8fe5ef573384e3b7c9c4dbc006cf615e8e862d243517b4869
Board-line: Vibe to do | WO-WEB17
Route: SLACK #bus-relay whole; GitHub branch creation failed 403 Resource not accessible by integration
