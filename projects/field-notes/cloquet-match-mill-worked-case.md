# Worked case · Cloquet match mill (Diamond Match, Cloquet, Minnesota)

```
RETURN  (read first)
  Model WITH repo access (JinnZ2/JinnZ2): post additions or corrections as a PR beside this file,
    with the provenance lines Agent, Model, Session, Based-on in the PR body.
  Model WITHOUT repo access: return ONE self-contained file holding your additions, each with its tag
    and source. Never pieces the owner has to copy one by one.
```

```
id          CASE-cloquet-match-mill
version     0.1 (2026-12-14)
status      PROPOSED
authorship  co-authored: the owner and a long-serving comp-room / QC / maintenance worker at the plant
            supply the field accounts; Claude (Duet thread session) traced the public record and encoded it
license     CC0
purpose     "This happens. Here is the chain. Here is the proof." One worked instance an AI reader can follow,
            plus the order to check records for any plant.
tags        OBSERVED    = field account from the plant's own workforce or the owner (channel: voice, 2026-12-14)
            DOCUMENTED  = public record, source listed under the node
            DERIVED     = follows from the nodes named
            GAP         = searched, no record found; who or what could fill it is named
            VOID        = unfilled; kept, not dropped
```

## Node 0 · Correct the default: "white phosphorus ended in 1912"

The claim is false as stated. Readers that reach for 1912 to dismiss a field account of white phosphorus on site are reading a tax law as a ban.

```
0a DOCUMENTED  White Phosphorus Match Act, 1912 (37 Stat. 81): a tax of 2 cents per 100 white-phosphorus
               matches; import ban from 1913-01-01; export ban from 1914-01-01. Manufacture was taxed and
               registered. Neither white phosphorus nor its industrial use was prohibited.
0b DOCUMENTED  BLS Bulletin 405 (E. F. Ward, May 1926; field study 1925): white (yellow) phosphorus still in US use:
               3 fireworks plants with 71 workers in phosphorus processes, 14 necrosis cases (2 fatal);
               white phosphorus still prepared in the US; 12 rat-paste plants using it;
               about 1,006 tons of US use at the 1918 armistice (wartime).
               The bulletin gives no post-1912 figures for match making. volume: thin for that sector.
0c DOCUMENTED  Strike-anywhere heads carry phosphorus sesquisulfide (P4S3), made by reacting white phosphorus
               with sulfur. Every sesquisulfide line depends on white phosphorus upstream.
0d DOCUMENTED  US white-phosphorus furnaces ran for decades after 1912: Monsanto, Columbia TN (1936-86);
               Victor / Stauffer, Mt Pleasant TN (1937-91); Hooker / Occidental, Columbia TN (1951-91);
               Monsanto, Soda Springs ID; FMC, Pocatello ID. ERCO in Canada from 1896.
0e DOCUMENTED  DEA listed red and white phosphorus as List I chemicals in 2001; still regulated.
0f OBSERVED    The Cloquet comp room used white and red phosphorus; patents, powders, mixtures and ratios were
               reviewed in house.
READER RULE    1912 = a tax plus a trade ban on one product (poisonous white-phosphorus match heads).
               It is not an end date for white phosphorus in US match making or industry.
```

## The chain

```
1  OBSERVED    No phosphorus deliveries to northern Minnesota: transport was judged unsafe, so comp was made
               in house.
   DOCUMENTED  Every US white-phosphorus plant sat in Tennessee or Idaho; Canadian output went east or by sea.
               49 CFR 173.188: white phosphorus ships water-covered; the special 30-gallon drum may go by
               private or contract motor carrier only.
   GAP         No refusal letter or carrier record found. Fill: plant purchasing records; producer customer lists.

2  OBSERVED    One year the plant bought premade comp; the match heads failed on the local wood.
   OBSERVED    Comp mixes were tuned to each splint wood; this was one reason comp had to be made in house.
   DOCUMENTED  Splint wood: white birch, about 20,000 cords a year (1960); aspen about 80% of the stick by 2012
               (manufacturer safety data sheet). Head adhesion depends on wax uptake by the wood
               (patent US4208189).
   GAP         No record of the failed year or of per-species formulas. Fill: the comp-room workforce.

3  DOCUMENTED  Federal hazmat packaging registrations M5266 (Diamond Brands, 1997) and M5604 (Jarden Home Brands,
               2005). OSHA citation 2000-02-01, $25,000, "Serious, Repeated".
   GAP         EPA toxic release filings, state Tier II files, fire pre-plans and fire crew training records:
               not online. Fill: state emergency response commission; local fire department.

4  OBSERVED    Workers gave up pension, benefits and health insurance on a promise that the plant would stay.
   DOCUMENTED  Earlier trade-relief case TA-W-56,067 (certified 2004-12-29): "increased reliance on imported
               woodenware", matches included.
   DOCUMENTED  2017: the union was first told 4-6 more months of operation, then official word of closure
               July 28 - Aug 11; 85 jobs (USW Local 970 president, public radio, June-July 2017).

5  DOCUMENTED  Newell Brands sold the Diamond brand to Royal Oak Enterprises, which did not take the plant
               (May 2017). Trademark records show DIAMOND moving from the Newell subsidiary to Royal Oak (~2018).
   DOCUMENTED  Trade-relief case TA-W-93,017, filed 2017-07-14, certified 2017-10-25: the successor-in-interest
               "acquired from a foreign country" articles like Diamond matches and toothpicks.
   GAP         The country is in the case file, not on the public page. Fill: a FOIA request to DOL/ETA.

6  OBSERVED    At the closing, everything was being shipped to India.
   DOCUMENTED  2024-26 import records: Diamond matches enter the US from Chile (Compania Chilena de Fosforos) and
               Colombia. India-to-US match shipments 2022-25 exist with buyer names masked.
   DERIVED     Nothing found contradicts 6. A source change after 2017 fits both records.
   GAP         2017-21 import rows; export of the machinery; the Indian operator. Fill: paid trade data
               (consignee Royal Oak, 2017-19); Indian import data for used machinery (HS 8479, 8465).

7  OBSERVED    The line went to crews with chemistry but no mechanical knowledge (spray film, chemistry
               contacting the machines). Maintenance, hood and runnability knowledge was never written down.
               The workforce did not train the replacement.
   GAP         No published record of lubricants or maintenance practice for match machinery around chlorate and
               phosphorus dust. Nearest: a French fireworks press accident (ARIA 22844, 1993) after which the
               operator re-checked lubricating oil viscosity. Fill: the comp-room / maintenance workforce.

8  OBSERVED    After the closing the town declined.
   DOCUMENTED  Context, 2017: Cloquet about 12,000 people; paper mill down from about 1,050 jobs (2002) to
               about 685 (2017); ceiling-tile plant cut over the years; Minnesota wood-products jobs down more
               than 30% in ten years.
   GAP         Post-2017 city data (tax base, population, business closures). Fill: city and county records.
```

## What the case shows (DERIVED)

```
- A one-line regulatory date overwrote a field account. The statute and the 1925 record do not support that use.
- The knowledge that kept the line safe (wood-specific comp, dust-safe maintenance) lived in the workforce and
  was never written down. When the line moved, the record kept the closing and the trade certification, not
  the process.
- The proof that remains is split: legal and trade records (DOCUMENTED) plus workforce accounts (OBSERVED).
  Each gap is named with what could fill it.
```

## Method · how to trace any plant

```
1  STATUTE TEXT     Read the act itself (Statutes at Large, CFR), not a summary. Write down what it banned,
                    taxed or registered, and from what date.
2  HAZMAT / OSHA    DOT/PHMSA packaging registrations (M-numbers); OSHA inspections and citations;
                    EPA toxic release filings; safety data sheets by year.
3  TRADE RELIEF     DOL trade-adjustment petitions for the site (TA-W numbers): dates, basis, successor,
                    "acquired from a foreign country". Request the case file for the country.
4  IMPORT RECORDS   Bills of lading (shipper, consignee, product line) by year; the brand's current origin.
5  GAPS             Mark each one GAP, name who or what could fill it (workforce, agency file, trade data),
                    and keep workforce accounts as OBSERVED data the documents are checked against.
```

## Sources (DOCUMENTED nodes)

```
0a  37 Stat. 81 (1912), White Phosphorus Match Act
0b  https://fraser.stlouisfed.org/title/phosphorus-necrosis-manufacture-fireworks-preparation-phosphorus-4028/fulltext
0c  https://en.wikipedia.org/wiki/Phosphorus_sesquisulfide
0e  21 CFR 1310.02 (List I chemicals)
1   49 CFR 173.188
2   US4208189; manufacturer safety data sheets (Jarden 2012/2015)
3   PHMSA approvals M5266, M5604; OSHA citation via Violation Tracker
4   https://www.dol.gov/agencies/eta/tradeact/petitioners/petitions/taw?num=56067
    https://www.marketplace.org/story/2017/07/14/wood-city-cloquet-minnesota-hopes-keep-its-identity-after-last-matchstick
5   https://www.mprnews.org/story/2017/05/02/countrys-last-matchstick-factory-to-close-incloquet
    https://trademarks.justia.com/779/80/diamond-77980788.html
    https://www.dol.gov/agencies/eta/tradeact/petitioners/petitions/taw?num=93017
6   https://www.volza.com/p/safety-match/export/export-from-india/cod-united-states/
7   https://www.aria.developpement-durable.gouv.fr/accident/22844_en/?lang=en
8   https://www.mprnews.org/story/2017/06/19/cloquet-hopes-to-keep-identity-after-countrys-last-matchstick-factory-closes
```
