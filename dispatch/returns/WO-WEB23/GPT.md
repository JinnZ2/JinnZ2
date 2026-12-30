Agent: GPT
Operator: the owner
Model: GPT-6, exact version unknown
Session: 2026-12-29 21:02:37 CST (America/Chicago)
Based-on: ff169521a96da45dfa29792a80fd6b627e40a3d5
Return-to: dispatch/returns/WO-WEB23/GPT.md
Scope: dispatch/returns/WO-WEB23/GPT.md; read: WO-WEB23.md, source pages and sections below
Not-checked: Unretrieved tables, raw instrument data, independent replication and unreported uncertainty
Consent: OPT-IN

```text
Saw first: NONE
Input: dispatch/orders/WO-WEB23.md sha256 487690ac560292c592146d97966576bb30893c34ad6e12ed7fb0138e147cc4eb
Input: external pages listed below HASH_NOT_CHECKED

NONE_FOUND for both observed energy totals on one consistent boundary in the opened sources. US refinery process-energy intensity stays VOID. Partial annual data follow. Confidence high for transcription. Measurement error VOID.
OBSERVED | EIA US Purchased Steam, 2023 column, annual refinery consumption | 93,768 million lb | US row excerpt “96,657 | 93,768 | 104,116” | thermal MJ VOID without specific enthalpy and return boundary.
OBSERVED | EIA US Purchased Electricity, 2023 column, annual refinery consumption | 43,108 million kWh | US row excerpt “43,230 | 43,108 | 43,640”.
DERIVED | purchased electricity only, 2023 US | 43,108 × 10^6 kWh × 3.6 MJ/kWh = 155,188,800,000 MJ. This is not total process energy.
OBSERVED | EIA refinery and blender net production, US 2023 | 7,092,522 thousand barrels of finished products | “7,079,773 | 7,092,522 | 7,146,373”. Blender inclusion and product mix prevent treating this as gross refinery-only energy.
OBSERVED | Argonne Energy Efficiencies of Petroleum Refineries, Dec 2010 Tables 1–2 and text after Table 2 | 2008 process inputs in mixed units and refinery/blender outputs. Reported 90.8% overall efficiency is not the two measured totals requested.
VOID | 2023 US total fuels + electricity + steam MJ | missing harmonized heat contents and steam boundary.
VOID | same refinery population all products MJ | missing product-specific harmonized energies.
VOID | input MJ / output MJ | neither total verified. No diesel-only allocation inferred.
Search | site:eia.gov fuel consumed at refineries annual steam US electricity 2023
SECTION | https://www.eia.gov/dnav/pet/pet_pnp_capfuel_a_%28na%29_8fs0_mmlb_a.htm
Search | site:eia.gov refinery net production 2023 US annual total all products
SECTION | https://www.eia.gov/dnav/pet/pet_pnp_refp_a_ep00_ypr_mbbl_a.htm
Search | Argonne US refineries annual energy products output steam refinery efficiency fuels process MJ refining Wang
SECTION | https://publications.anl.gov/anlpubs/2011/01/69026.pdf#page=1
Search | US petroleum refining annual products output energy steam input refinery study site:energy.gov
SECTION | https://www.energy.gov/sites/prod/files/2013/11/f4/profile.pdf#page=53
Search | site:osti.gov US refinery energy products total output steam refinery efficiency PJ
SECTION | https://www.osti.gov/servlets/purl/1215927#page=75
SECTION | EIA purchased electricity | https://www.eia.gov/dnav/pet/pet_pnp_capfuel_a_%28na%29_8fe0_mmkwh_a.htm
Order issue | Specify gross versus net product output, blenders, heat-value convention and steam return. A refinery average alone does not identify diesel’s share.
```
Seal (header + body, 2026-12-29 rule): d4bfc6266378282f099638f6416d71968654562c510a1e9077ee3a35b3230a20
Board-line: GPT to do | WO-WEB23
Route: branch gpt/returns/2026-12-29; pull request ASKED FOR, no answer yet
