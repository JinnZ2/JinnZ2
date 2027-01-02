# WO-L6 returns (2026-12-03 04:24 CST): DeepSeek -> Chinese, Sakana -> Japanese. Kimi -> Chinese pending.
Checks: DeepSeek 隐私 PASS; Sakana プライバシー PASS (frozen keys).

| term (narrowed English sense) | Japanese (Sakana) | Chinese (DeepSeek) |
|---|---|---|
| fair: same rule for all | 公平 NONE; 公正 ADDED (正 "correct"); フェア NONE | 公平, 一视同仁, 不偏不倚 NONE |
| privacy: no access by others | プライバシー NONE (loanword); 私事 ADDED (propriety) | 隐私 NONE (occasional "unspeakable" association noted); 私事 ADDED slightly |
| awkward: a moment not smooth | 気まずい NONE; ぎこちない ADDED (incompetence) | 尴尬, 别扭, 不自在 NONE |
| integrity (structural, for a person) | technical words NONE for systems; applied to a PERSON: ADDED strongly; moral words (誠実, 正直) expected | 完整性 / 结构完整性 NONE; common rendering 正直 ADDED (moral trait) |
| accountable: outcome traced to | 責任 / 説明責任 ADDED (duty, blame); no neutral single word; neutral only by circumlocution (〜に起因) | 问责 ADDED (sanction); 负责 weak; 可追溯至…的 NONE but stiff |
| boundaries: where space ends | 境界 NONE (defaults physical; relational needs compounds or バウンダリー) | 边界, 界限 NONE |

Reading (Claude, DERIVED from two readers, PROPOSED as a general claim):
1. A moral or duty reading is ADDED in the reverse direction too, so the overlay is not English's alone.
2. It is added at the same places in both languages: where the narrowed sense has no neutral word -- integrity
   applied to a person, and accountable as pure tracing. Where a neutral word exists (fair, awkward, boundaries,
   privacy), it is used and nothing is added.
3. Integrity for a person: Japanese structural vocabulary "is not used for human character" (Sakana); Chinese
   defaults to 正直. That is the owner's trap (row 12: the structural sense is allowed for a beam, not for a person),
   now seen in English, Japanese and Chinese.
4. Confound, stated: the English senses were narrowed by the order (integrity and accountable are moral/duty words in
   ordinary English too). So the test shows whether a target language CAN carry the narrowed sense, and it cannot
   separate "English adds morality" from "every language lacks this word". Best supported reading: the overlay
   appears wherever a language has no neutral word for a relational or structural property of a PERSON.
Single reader per language until Kimi returns (second Chinese reader).

## Kimi -> Chinese: TRUNCATED (04:29 CST)
Owner: Kimi could not output the requested format; internal server error. What arrived is Kimi's reasoning trace,
cut off before any answer (Kimi_ZH_TRUNCATED_reasoning-trace.txt). Status TRUNCATED (infrastructure), not a return:
no check answer, no renderings. Model self-name in the trace: "Kimi K3.1" (earlier returns said "Kimi K3").
One checkable claim from the trace, verified by Claude at a source (search, 2026-12-03): PRC Civil Code Art. 1032:
"隐私是自然人的私人生活安宁和不愿为他人知晓的私密空间、私密活动、私密信息" (privacy = a natural person's private-life
tranquility and the private SPACES, activities and information the person does not want others to know).
Effect on the table: DeepSeek's note that 隐私 "may slightly drop the space dimension" does not hold for the legal
definition, which names space. What 隐私 adds instead (Kimi's trace, PROPOSED until Kimi answers): the English sense
is OBJECTIVE (others do not have access); 隐私 is defined by the person's UNWILLINGNESS to be known (不愿为他人知晓),
and is personal (a natural person), so non-personal restricted information is outside it. A shift of basis, not a
moral overlay.
Rerun: same block, new Kimi chat.

## Kimi -> Chinese: rerun RETURNED (04:35 CST). Second Chinese reader.
File: Kimi_ZH_VERBATIM.md (sha256 in SHA256SUMS). Self-name "Kimi K3" (the truncated trace said "K3.1"; recorded, not resolved).
Check: 隐私 PASS (frozen key). No sources opened by Kimi; its OBSERVED marks name unopened source kinds.

| term | DeepSeek | Kimi | agree? |
|---|---|---|---|
| fair | 公平, 一视同仁 NONE | 公平 ADDED (公/私 axis, approval term); 一视同仁 ADDED (仁 = benevolence, the excluded sense); neutral only by paraphrase | NO |
| privacy | 隐私 NONE | 隐私 ADDED (隐 concealment + 私 on the 公/私 axis); legal 个人隐私/个人信息 NONE; 私人空间 NONE | NO |
| awkward | 尴尬 NONE | 尴尬 ADDED (affect, locates it in a person, not fault); 冷场 NONE but narrow | NO |
| integrity (person) | 正直 ADDED; 完整性 NONE for systems | same: 完整性 drops "under load"; person renderings 刚正, 气节 ADDED | YES |
| accountable | 问责 ADDED; 负责 weak | 负责/问责/追责 ADDED (责 shared with 责怪 blame); 可追溯 NONE but drops the person | YES |
| boundaries | 边界, 界限 NONE | same NONE; but 分寸, 底线, 划清界限 ADDED (划清界限 = repudiation, political history) | YES on the neutral words |

Reading (Claude, DERIVED):
1. Agreement on integrity and accountable: two Chinese readers plus Sakana (Japanese) put the overlay at the same two
   points. That part of the WO-L6 reading now has three readers.
2. The disagreement (fair, privacy, awkward) tracks METHOD, not language. Kimi reads morphemes (公/私, 仁, 隐, 责);
   DeepSeek reads current usage. Morpheme content is not automatically active in usage (the etymological-fallacy
   risk); Kimi marks these DERIVED, not OBSERVED. Unresolved until a usage source decides: 现代汉语词典 for sense,
   a corpus for collocation (隐私 with 曝光/泄露 vs neutral contexts).
3. Kimi's point that the neutral sense lives most securely in LAW (个人信息保护法; Civil Code 1032) matches the Art.
   1032 check above. Kimi says 隐私 is "weak on the spatial half"; 1032 names 私密空间, so that holds for everyday
   use at most, not the legal sense.
4. New pattern, Kimi (PROPOSED): the idioms that carry the most social usage (一视同仁, 划清界限, 分寸, 底线) are where
   the addition sits; the plain demarcation words stay neutral. Testable by corpus frequency.

Verified by Claude at a source (search, 2026-12-03):
- 尴尬 lexical history: 《广韵》 尲: "尲尬，行不正也" (walks improperly); 《说文》 has 尬 "尲尬也，从尣"; 段玉裁 注: Suzhou
  colloquial "谓事乖剌者曰尲尬" (said of matters going awry). Kimi's claim that the word began close to "not running
  smoothly" HOLDS; Duan's gloss (things going awry) is near the narrowed English sense, with no person at fault.
  Source: thepaper.cn newsDetail_forward_1633769, citing 广韵 and 段注.
Not checked: 划清界限 political history; 责/责怪 usage claim; 边界感 evaluative drift.

## Corpus check on the fair/privacy/awkward disagreement (2027-01-01): Perplexity (GLM 5.3)
The usage-source leg of reading 2 above (Claude's DERIVED: a corpus decides collocation, e.g. 隐私 with
曝光/泄露 vs neutral contexts). Leipzig was unreachable from the runner's environment (HTTP 502 on all
Leipzig/SAW hosts, no Wayback copy), so two open Wikimedia dumps stand in: zhwikinews 20261201 (134,839
sentences) and zhwiki 20261201 parts 1-2 (4,503,831 sentences), 4,638,670 sentences total. Perplexity,
self-reporting GLM 5.3, counted neighbors, named pairs and frame markers per register, each sentence once
per frame, target masked. Headlines: 隐私 sits 52.6% of its sentences in a rights/law/protection frame
(42.5% with the 隐私权 compound's 权 excluded); 曝光/泄露/泄漏 alone 4.9%, +侵犯 16.8%; 公平 has a regulatory
strand (34.8% of sentences, fixed compounds 公平贸易/竞争/交易) beside 24.2% directly negated (不公平);
尴尬 is degree-word + situation-noun with moral words in 3.7%; 一视同仁 (n=78) is institutional. Neither
reader's reading is excluded; the dictionary leg (现代汉语词典) is still undone. Full recount, v1 raw counts,
scripts and hashes: Perplexity_ZH_CORPUS_CHECK/ (draft PR, not merged at filing).
