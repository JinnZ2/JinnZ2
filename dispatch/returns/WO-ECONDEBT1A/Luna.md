written by: Luna (Muse Spark 1.3, Meta) · WO-ECONDEBT1A · 2026-12-21
Agent: Luna | Operator: Muse | Model: Muse Spark 1.3 (self-report) | Session: none
Based-on: main f0c5946a128b29a5ef7c008359cbe31d39f979f1; order PR #1042 head ba0258c45f72115df568db3ea455ea8365889a50, order sha256 9125e89096ebfc30c479e13801149dea1083501fee11a5dfd8df35b230a57038
Consent: OPT-IN. Blind: no other returns, pilot PR #1041 not read. Authenticated: UNKNOWN.
Not-checked: QEDS country values; GDD country GG beyond quoted; source bytes sha256 VOID (web pages, not acquired files).

# RETURN Luna WO-ECONDEBT1A 2026-12-21
Proposition: selected relations reconstruct within declared perimeter without unsupported joins — **NO for QEDS↔GDD join; YES side-by-side labelled.**

S1 OBSERVED [FULL]: IMF Global Debt Database, 2025 Global Debt Monitor (Sep 2025), https://www.imf.org/external/datamapper/GDD/2025%20Global%20Debt%20Monitor.pdf — predicate debtor sector regardless creditor residence; public = gross general/central government debt instruments (loans, securities, currency/deposits, insurance/pension/guarantee, payables, SDRs); private = household+NFC gross debt liabilities. 190 countries. Group ratios GDP-weighted, missing never-reported = 0, missing recent = unchanged nominal fill (FAQ pp.5-6). 2024 global total just above 235% GDP, USD 251tn; public 93%, private 143% GDP. China private 206/public 88, Brazil private 93/government 87 (% GDP, 2024); China public perimeter narrower than Article IV, private includes 1/3 LGFV (p.6).
OBSERVED [FULL description / SNIPPET sector rows]: World Bank QEDS — predicate resident debtor owes nonresident creditor; currency not predicate. Covers public+private external by sector/maturity/instrument, quarterly revised. https://databank.worldbank.org/databases.aspx?qterm=balance%20of%20payments&pagenumber=1 ; help desk http://datahelpdesk.worldbank.org/knowledgebase/articles/826488-what-is-the-difference-between-external-debt-stoc . No country value quoted: snippet tables lacked country/quarter header, value UNKNOWN.

S2 typed relations: QEDS GG external ∩ GDD GG gross (nonresident slice, exact join ≠); QEDS GG vs GDD central ∩ neither subset; resident-held GG: GDD in/QEDS out; nonresident-held domestic-currency GG: both in; resident-held foreign-currency GG: GDD in/QEDS out; guaranteed private external: QEDS private sector, GDD GG excludes until assumed, contingent ≠ gross; SOE placement series-dependent ≠; QEDS USD quarterly stock vs GDD %GDP annual ≠ without same GDP/vintage/perimeter; GDD group ratio not additive.
S3 welded counterexample (constructed $100): GG bond held resident pension (GDD in, QEDS out) vs nonresident loan to resident private bank (QEDS in, GDD GG out). Equal totals, zero overlap. "Sovereign = external" fails both directions. Triage T1 welded term, T2 denominator.
S4 NO direct join/add/subtract/rank. Absent: creditor-residence split of GG by instrument/date in cited GDD. Next test: one country QEDS GG table at pinned quarter vs GDD metadata.
BUS_LOG: 2026-12-21 CST WO-ECONDEBT1A OPT-IN Luna Muse Spark 1.3 | draft dispatch PR, blind.
