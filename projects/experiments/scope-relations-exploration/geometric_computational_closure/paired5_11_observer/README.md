# 5 and 11 — coupled observation instruments

EXPLORATORY; not independently reviewed. Co-authored Kavik (direction and glyph concept), GPT (ChatGPT app GPT-6.2, self-report; formal construction and test), 2026-12-17. CC0.
Based-on main 036c85cbb2eaff30afee223e03c3cb846baf982c; exploration parent d04f5e956e224620fc114c81cf2589663594aab9.

Scope: a shared cyclic coordinate t in Z/110, two known modular projection instruments t mod 10 and t mod 22 (binary lifts of 5 and 11), known stride +2 and known reference zero. At each sample read the two binary half-window functions H_m(t)=floor((t mod 2m)/m), m=5 and 11. No noise, feedback, physical apparatus or cost modeled.

The two modular coordinates obey the generalized Chinese remainder relation: a mod 10 and b mod 22 specify one t mod lcm(10,22)=110 exactly when their parity agrees. Of 220 possible coordinate pairs, 110 satisfy shared parity.

OBSERVED exact prefix counts (samples, m5, m11, paired): 1:2,2,4; 2:4,4,16; 3:6,6,36; 4:8,8,64; 5:10,10,100; 6:10,12,110. At five synchronized samples there are 90 singleton and 10 doubleton fibers. At six all 110 are singleton. At 11 samples the individual m11 instrument can distinguish all 22 projected phases but not all 110 shared states.

DERIVED: by five samples the first instrument identifies t mod 10 and hence parity. By six samples the second instrument's boundaries cover the 11-cycle with gaps of length either 1 or 2: its possible residues mod 22 are consecutive blocks of size at most two, so their parity distinguishes the remaining candidate. The two instruments thus jointly identify t in six synchronized samples (12 binary observations), before the second individually identifies its projected residue. This is not a minimum-bit or minimum-cost claim.

CONTRAST: reading H_55 on the same C110 with stride 5 alone gives 22 classes; stride 11 alone gives 10, and their combined readings at a shared initial anchor give 30 classes, not 110. Changing path alone is not equivalent to changing the modular observation relation.

LIMIT: concatenating all 5 and 11 relative binary anchor readings is injective but not isometric on C110 (11550 mismatches among 12100 ordered pairs against shortest ring distance). Position identity and preservation of geometry are different tasks. A glyph should distinguish these operations and their interfaces; no claim of physical transfer.

Reproduction: python3 probe.py > result.json (stdlib, offline).
sha256 probe.py: 6347ca66a53439180aa24f1909c94e243088076db71ebe13375d0e24820b79e6
sha256 result.json: a0c63cae25e1844d53ad040b416b509821cddeec623dd4cc12b6c900b74ff5a1
Falsifier: a duplicate paired signature after six samples or a mismatch in the quantified contrast, under the stated model.
Not-checked: noise, uncertain reference/direction, material apparatus, general optimality, independent review, repository-wide preflight. Draft exploration only.
