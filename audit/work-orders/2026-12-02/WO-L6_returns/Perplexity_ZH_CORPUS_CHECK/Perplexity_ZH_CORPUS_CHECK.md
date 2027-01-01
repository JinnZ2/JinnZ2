WO-L6 CORPUS CHECK, RECOUNT (v2): fair / privacy / awkward in Chinese
Runner: Perplexity (Perplexity Computer, session d1c0aff1), self-reported model:
GLM 5.3 (orchestrator). First run 2027-01-01 ~05:00-06:00 CST, recount same
day ~06:10-07:00 CST, on the owner's recount instructions. Nothing merged;
this PR is a draft. v1 raw counts are kept beside the new numbers below and
in collocates_v1_raw.json.

[0] WHAT CHANGED IN THIS RECOUNT AND WHY
The owner's four instructions, and what they found:
1. Sentence once per frame. The v1 frame totals were marker-hit sums: a
   sentence with two justice markers counted twice, and the v1 percentages
   used those sums. v2 counts each sentence once per frame and reports the
   hit sums beside the sentence counts, labeled.
2. Mask the target before marker matching. Two self-matches were real:
   - 不公 matched inside 不公平: 632 sentences (news 122, encyclopedia 510)
     of the v1 justice evidence for 公平 existed only inside the target
     word. Masking removes them.
   - 权 matched inside 隐私权: masking the target does NOT remove these,
     because the 权 character sits outside the masked span. Marker 权 fired
     in 204 sentences (news 22, encyclopedia 182); in 88 of them (news 10,
     encyclopedia 78) every 权 was part of the 隐私权 compound. Reported on
     its own line; a strict variant of the rights frame also removes them.
   All other frames: 0 self-match sentences.
   权 and 权利 double count: yes, in hit sums. 权利 appeared in 47 sentences
   (news 6, encyclopedia 41) and every one of them also counted under 权,
   because 权 is a substring of 权利. Sentence counts are not affected.
   Bound on the strict variant: 隐私权利 (target + 权利) occurs 3 times in
   all corpora, so removing the compound can misfire on at most 3 sentences.
3. 曝光/泄露/泄漏 without 侵犯, then with it: reported, masked, per register.
4. News and encyclopedia reported separately throughout.
Also fixed in this pass:
- The v1 尴尬 situation-word list contained 时刻 twice, so its v1 hit sum
  read 98 where the markers justify 94.
- Two ad-hoc verification scripts run between v1 and v2 had a bug
  (el.clear() fired on every XML end event, wiping the ns and text elements
  before the page read; symptom: zero candidate sentences). Found and fixed
  before any number was taken from them. The v1 and v2 scripts are not
  affected: their page and sentence totals cross-check exactly (261,327
  pages, 4,638,670 sentences in both runs).

[1] WHY NOT THE NAMED LEIPZIG FILES
The Leipzig Corpora Collection files named in the returns (news 2020, web
2015, CC-BY) could not be fetched from this environment on 2027-01-01. All
five Leipzig/SAW hosts (downloads.wortschatz-leipzig.de, pcai056.informatik.
uni-leipzig.de, corpora.uni-leipzig.de, api.wortschatz-leipzig.de,
repo.data.saw-leipzig.de) answered HTTP 502 to this sandbox; the sandbox
browser timed out connecting; the fetch service is robots-blocked there. No
chi/zho tar.gz copy exists in the Wayback Machine, and the Hugging Face
catalogue entry for the collection links back to the same hosts. A
third-party blog from September 2026 recorded 403s from the download host,
so this is likely an IP-range block of this environment, not proof the site
is down. Substitute used: two open, citable, hash-verified Wikimedia dumps
(news register + encyclopedic register). Both scripts run unchanged on
Leipzig sentence files if they become reachable.

[2] THE TWO READINGS, SIDE BY SIDE (from the WO-L6 returns; not ranked)
公平
  Kimi:     ADDED -- 公/私 axis, an approval term
  DeepSeek: NONE -- current usage neutral
一视同仁
  Kimi:     ADDED -- 仁 = benevolence, the excluded sense
  DeepSeek: NONE
隐私
  Kimi:     ADDED -- 隐 concealment + 私, on the 公/私 axis; weak on the
             spatial half in everyday use
  DeepSeek: NONE -- occasional "unspeakable" association only; legal
             个人隐私 / 个人信息 neutral
尴尬
  Kimi:     ADDED -- affect, locates it in a person, not fault
  DeepSeek: NONE
Claude (DERIVED, still the frame): the split tracks method, open until a
usage source decides -- a dictionary for sense, a corpus for collocation,
e.g. 隐私 with 曝光/泄露 vs neutral contexts. This check is the corpus half
of that test; the dictionary half (现代汉语词典) is still undone.

[3] DATA (sentence level, simplified-normalized)
Register NEWS (Chinese Wikinews, dump 20261201, CC BY 2.5):
  zhwikinews-20261201-pages-articles.xml.bz2
    md5    8e84d331e65d8f2eadcffb4e6444bde1
    sha256 70ce7a0b130f78fa81ce996c7189b6a3a923d4c7977a2cee24e565239468ba59
    20,736 ns=0 pages, 134,839 sentences
Register ENCYCLOPEDIA (Chinese Wikipedia, dump 20261201, CC BY-SA 4.0):
  zhwiki-20261201-pages-articles1.xml-p1p187712.bz2
    md5    29dac928e0b2cd498bbde4a46fd1f194
    sha256 a828e426ec76011ffb907016b266c84badff9148c67ba4073e01a3386b016db7
    68,751 ns=0 pages, 2,197,583 sentences (page IDs 1-187,712)
  zhwiki-20261201-pages-articles2.xml-p187713p630160.bz2
    md5    c16557dfc8e653cf863547d8eb373032
    sha256 bf0c14d06da7d52cf296769fce4b7a34607f5b4907f4a9872d0b61060804b65d
    171,840 ns=0 pages, 2,306,248 sentences (page IDs 187,713-630,160)
Total 261,327 pages, 4,638,670 sentences. Wikimedia contributors credited;
files from the dumps.wikimedia.org dated directories. Skew stated: written
citizen-news and encyclopedic text. No spoken, social-media or mainland-web
register; the everyday "web 2015" register the order had in mind is not
covered by this substitute.

[4] METHOD (v2; recount.py attached; collocate_count.py is the v1 script)
1. Stream each dump, keep ns=0 current-revision wikitext.
2. Strip markup: HTML comments, refs, templates {{...}} (6 passes), links
   [[a|b]] -> b, external URLs, HTML tags, quote marks; drop lines starting
   with | ! * # { } = ; : < } and Category lines; drop lines without CJK.
3. Split sentences at 。！？； and newlines.
4. Candidate match on raw text (script variants): 公平; 一[视視]同仁;
   [隐隱]私; [尴尷尲]尬. Convert candidate sentences traditional ->
   simplified (OpenCC t2s, opencc-python-reimplemented).
5. Count: occurrences; sentences containing the word; 2/3/4-character
   n-grams immediately left and right of each occurrence (cut at
   punctuation and non-CJK); named collocation pairs as substrings.
6. Frame counting (v2): replace every target occurrence with U+FFFD
   characters before marker matching; count each sentence once per frame;
   report the marker-hit sums (v1-style, unmasked) beside them.
   Self-match sentences = matched before masking, not after. Combined
   sentence counts sum the two registers, valid because the corpora are
   disjoint. Frame-marker lists are the interpretive step, fixed before
   counting, drawn from the two readers' own terms and Claude's named test:
   隐私 violation/exposure: 曝光 泄露 泄漏 侵犯 披露 窥 偷拍 泄密 出卖
       (曝光/泄露/泄漏 alone and +侵犯 reported separately)
       rights/law/protection: 权 保护 法律 权利 安全 保密 尊重 立法 监管
       technical/config: 设置 政策 功能 选项 条款 协议 数据 网络 网路 服务
                          手机 软件
       private-life/person: 个人 私人 私密 生活 名人 明星
   公平 justice/moral: 正义 公正 不公 歧视 腐败 道德 良知 仁
       regulatory/practical: 竞争 规则 待遇 机会 环境 市场 交易 教育 分配
                             制度 政策 原则 价格 效率
   一视同仁 institutional subject: 政府 法律 学校 企业 公司 政策 制度 国家
       法院 部门 监管 规则
       relational treatment: 待遇 学生 员工 客户 子女 孩子 病人 申请 消费者
       投资者
   尴尬 situation: 场面 气氛 处境 局面 时刻 位置 关系 (v1 listed 时刻 twice;
       corrected here)
       experiencer/affect: 感到 显得 令人 微笑 沉默 无奈 哭笑不得
       moral: 道德 良知 羞 耻 辱 尊严 过错 丢脸 难堪
7. Percentages below use sentences containing the word as denominator.
Runtime ~3 minutes for 4.6M sentences (Python 3.14).

[5] COUNTS (news / encyclopedia, total; hits = marker-hit sums, v1-style;
sentences = once per sentence, target masked)
公平  occurrences 345 / 2,508 (2,853); sentences 337 / 2,254 (2,591)
  Named pairs (occurrences): 不公平 127/563 (690, 24.2% of occurrences
    directly negated); 公平贸易 13/387 (400); 公平竞争 24/93 (117);
    公平交易 2/105 (107); 公平对待 13/41 (54); 公平原则 5/25 (30);
    公平合理 2/14 (16); 公平价格 0/9 (9, finance); 社会公平 9/30 (39);
    公平正义 10/59 (69); 公平公正 10/31 (41); 机会公平 0/3 (3)
  Immediate neighbors, left: news 是不 14, 的不 11, 社会 9, 选举 5;
    encyclopedia 的不 56, 国际 43, 是不 37, 并不 31, 社会 30
    right: news 竞争 24, 对待 13, 贸易 13, 公正 10, 正义 10; encyclopedia
    贸易 387, 交易 105, 竞争 93, 正义 59, 公正 41
  justice/moral: hits 174/822 (996) -> sentences 49/260 (309) = 11.9% of
    2,591 (news 14.5%, encyclopedia 11.5%)
    self-match line: 632 sentences (122/510) had marker evidence only
    inside 公平 (不公 within 不公平); removed by masking
  regulatory/practical: hits 136/1,035 (1,171) -> sentences 108/794 (902) =
    34.8% (news 32.0%, encyclopedia 35.2%); self-match 0
  Also attested: 完全公平调度器 (the Linux Completely Fair Scheduler) and
  公平价格 (fair price in finance) -- mechanical, technical uses.
一视同仁  occurrences 4 / 74 (78); sentences 4 / 74 (78)
  institutional subject: hits 0/26 (26) -> sentences 0/20 (20) = 25.6% of 78
    (encyclopedia 27.0%; news n too small, 0)
  relational treatment: hits 0/4 (4) -> sentences 0/4 (4) = 5.1%
  Typical contexts (encyclopedia): party discipline, the 1947 Taiwan
  provincial government policy toward indigenous groups, imperial edicts
  (朕临御天下，一视同仁), the Yuan court treating the various schools of
  thought alike. News neighbors are single occurrences (问责制, 恐怖组织).
隐私  occurrences 73 / 699 (772); sentences 69 / 632 (701)
  Named pairs (occurrences): 隐私权 16/132 (148, 19.2% of occurrences form
    the rights compound); 个人隐私 9/78 (87); 侵犯隐私 2/23 (25); 保护隐私
    4/12 (16); 隐私保护 2/27 (29); 泄露隐私 0/0 (0); 隐私泄露 0/2 (2);
    曝光 1/7 (8); 隐私政策 2/7 (9); 用户隐私 4/14 (18); 隐私安全 0/4 (4);
    隐私设置 0/3 (3); 尊重隐私 0/3 (3)
  Immediate neighbors, left: news 个人 9, 保护 4, 用户 4, 公民 3;
    encyclopedia 个人 78, 侵犯 23, 用户 14, 病人 14, 保护 12
    right: news 问题 5, 权和 3, 政策 2, 保护 2; encyclopedia 权的 28,
    保护 27, 问题 24, 政策 7, 信息 6
  Claude's named test, answered (masked, once per sentence):
    曝光/泄露/泄漏 alone: sentences 6/28 (34) = 4.9% of 701 (news 8.7%,
      encyclopedia 4.4%); markers 曝光 1/6 (7), 泄漏 1/9 (10), 泄露 4/13 (17)
    + 侵犯: sentences 16/102 (118) = 16.8% (news 23.2%, encyclopedia 16.1%)
    all violation markers (incl. 披露 偷拍 窥 泄密 出卖): hits 17/116 (133)
      -> sentences 16/107 (123) = 17.5% (news 23.2%, encyclopedia 16.9%)
  rights/law/protection: hits 61/443 (504) -> sentences 43/326 (369) = 52.6%
    of 701 (news 62.3%, encyclopedia 51.6%)
    self-match line: marker 权 fired in 204 sentences (22/182); in 88 of
    them (10/78) every 权 was part of 隐私权 -- NOT removed by masking,
    because 权 lies outside the masked span. Strict variant (compound
    removed): sentences 35/263 (298) = 42.5% (news 50.7%, encyclopedia
    41.6%). 权利 appeared in 47 sentences (6/41); all 47 also counted under
    权 in hit sums; sentence counts unaffected. 隐私权利 occurs 3 times in
    all corpora, so the strict removal can misfire on at most 3 sentences.
  technical/config: hits 27/175 (202) -> sentences 19/141 (160) = 22.8%
    (news 27.5%, encyclopedia 22.3%); self-match 0
  private-life/person: hits 13/178 (191) -> sentences 13/160 (173) = 24.7%
    (news 18.8%, encyclopedia 25.3%); self-match 0
尴尬  occurrences 47 / 535 (582); sentences 46 / 527 (573)
  Named pairs (occurrences): 尴尬的 5/115 (120); 感到尴尬 7/28 (35);
    十分尴尬 0/22 (22); 非常尴尬 2/18 (20); 很尴尬 0/20 (20); 令人尴尬
    1/17 (18); 尴尬局面 1/13 (14); 尴尬境地 0/10 (10); 尴尬场面 0/9 (9);
    尴尬处境 0/8 (8); 显得尴尬 0/3 (3); 尴尬时刻 0/1 (1)
  Immediate neighbors, left: news 感到 7, 非常 2, 颇为 2, 面临 2;
    encyclopedia 感到 28, 十分 22, 非常 18, 令人 17, 相当 10, 极为 8
    right: news 情况 2, 局面 1; encyclopedia 局面 13, 境地 10, 场面 9,
    情况 9, 处境 8
  situation words: hits 3/91 (94; v1 printed 98 because 时刻 was listed
    twice) -> sentences 3/91 (94) = 16.4% of 573 (news 6.5%, encyclopedia
    17.3%); self-match 0
  experiencer/affect: hits 14/86 (100) -> sentences 13/81 (94) = 16.4%
    (news 28.3%, encyclopedia 15.4%); self-match 0
  moral words: hits 2/27 (29) -> sentences 2/19 (21) = 3.7% (news 4.3%,
    encyclopedia 3.6%); self-match 0

[6] WHAT THE COUNTS SUPPORT, BY WORD (old value kept beside the new;
no ranking of readers)
公平
  CHANGED (counting, not the words): the justice/moral frame is 996 marker
    hits / 38.4% (v1) -> 309 sentences / 11.9% (v2, masked, once per
    sentence). The v1 number carried 632 self-match sentences (不公 inside
    不公平) and hit overlap. The evaluative strand still stands on pair
    evidence, which did not change: 不公平 690 occurrences (24.2% of all
    occurrences directly negated), 公平正义 69, 公正 41 pairs, plus 道德 /
    歧视 / 仁 co-occurrence in the remaining masked hits.
  CHANGED: regulatory/practical 1,171 hits / 45.2% (v1) -> 902 sentences /
    34.8% (v2). At sentence level regulatory outweighs justice roughly 3:1
    (34.8% vs 11.9%); in v1 hit terms they were close (45.2% vs 38.4%).
  Reading: both strands are attested and neither exhausts usage, as
    before. The weight shifts: DeepSeek's neutral-usage claim gains
    relative support from the frames (fixed compounds 公平贸易 400,
    公平竞争 117, 公平交易 107, 公平对待 54, plus the Linux scheduler and
    finance senses), while Kimi's approval-term intuition rests mainly on
    the unchanged negation and justice-pair evidence. The 公/私 morpheme
    claim itself remains untested by counts.
一视同仁
  CHANGED: institutional subject 26 hits / 33.3% (v1) -> 20 sentences /
    25.6% (v2). Reading unchanged: usage is overwhelmingly institutional
    (governments, party discipline, policy, emperors applying one standard
    to groups), consistent with Kimi's PROPOSED pattern that the idioms
    carry the most social usage, and instantiating the plain "same
    treatment for all" sense DeepSeek reports. Whether 仁's benevolence is
    active stays unobservable. n = 78, profile coarse.
隐私
  CHANGED: rights/law/protection 504 hits / 71.9% (v1) -> 369 sentences /
    52.6% (v2 masked) -> 298 sentences / 42.5% (strict, compound-权
    removed). Still the largest single frame under all three countings.
  CHANGED: Claude's named test now reads: 曝光/泄露/泄漏 alone 4.9% of
    sentences; +侵犯 16.8%; all violation markers 17.5% (v1 reported one
    violation number, 19.0% in hit terms). The 曝光/泄露 strand the order
    named is real but small; 侵犯 carries most of the violation frame.
  CHANGED: technical/config 28.8% (v1) -> 22.8%; private-life/person 27.2%
    (v1) -> 24.7%.
  Reading: unchanged in kind. The word's company is dominated by
    rights/law/protection vocabulary under every counting method, with a
    solid neutral technical strand and a small exposure strand. This stays
    consistent with Kimi's shift-of-basis reading (the word lives in a
    rights field) and with DeepSeek's claim that the neutral sense lives
    most securely in law; the counts still cannot separate the word's
    field from the word's sense.
尴尬
  CHANGED: situation words 98 hits / 17.1% (v1, one marker double-listed)
    -> 94 sentences / 16.4% (v2); experiencer/affect 100 hits / 17.5%
    (v1) -> 94 sentences / 16.4% (v2); moral words 29 hits / 5.1% (v1) ->
    21 sentences / 3.7% (v2).
  Reading: unchanged. Usage is degree-word + situation-noun (感到/令人 +
    尴尬, 尴尬的局面/境地/场面), moral vocabulary nearly absent. Supports
    DeepSeek's neutral-usage reading and agrees with Kimi's "not fault";
    the counts still do not decide Kimi's "locates it in a person"
    (person-experiencer 感到尴尬 35 + 很尴尬 20 vs situation-subject pairs
    尴尬局面/境地/场面/处境 41). Matches the 广韵 / 段玉裁 history already
    verified in the returns (matters going awry, no person at fault).

[7] WHERE THE COUNTS SUPPORT NEITHER, AND WHAT A CORPUS CANNOT DECIDE
- Morpheme activation (Kimi's method) is not observable in collocation.
  Frequent rights-frame neighbors show the topic company of 隐私, not
  whether the morphemes 隐/私 add anything to its sense. The
  etymological-fallacy question stays open on both sides.
- Sense vs topic: a corpus counts strings, not senses. Which sense of 公平
  is active inside the fixed compound 公平贸易 is a dictionary question --
  the 现代汉语词典 leg of Claude's DERIVED reading remains undone.
- Register coverage: written encyclopedic + citizen-news text only. No
  spoken, social-media or mainland-web register, where 曝光/泄露 around
  隐私 and casual 尴尬 would shift. The Leipzig "web 2015" everyday
  register the order had in mind is not covered by this substitute.
- No English baseline: "a moral reading is ADDED" needs the same counts
  on the English reference words (fair, privacy, awkward) -- English fair
  is also frequently negated and also pairs with justice. Not run here, so
  every overlay comparison stays one-sided.
- Coding is interpretive, and the recount shows it moving numbers: the
  frame-marker lists, the treatment of fixed compounds (公平贸易 as
  neutral-economic vs fair-trade-movement), the decision that 保护 in
  保护隐私 is a genuine collocation while 权 in 隐私权 is a self-match, and
  where masking stops (masking the target cannot see markers that form a
  compound with the target). The raw n-gram, pair and hit tables in
  collocates_recount.json let any family recode.
- Sentence-level frames cannot separate markers that co-occur (e.g. 权,
  权利, 保护 in one sentence count once, losing their joint pattern).
- Small n for 一视同仁 (78) and for the news register generally (公平 337,
  隐私 69, 尴尬 46 sentences).

[8] RERUN (any family)
1. Download the three .bz2 files from dumps.wikimedia.org (dated
   directories; names in [3]); check md5 against each dump's own
   md5sums.txt file.
2. Python 3.14; pip install opencc-python-reimplemented.
3. python3 recount.py <zhwiki part 1> <zhwiki part 2> <zhwikinews>
   (attached verbatim; writes collocates_recount.json; news/encyclopedia
   assignment is by filename). v1: python3 collocate_count.py <files>
   (writes collocates.json; the v1 raw output is kept in
   collocates_v1_raw.json).
4. All parameters are in [4]; nothing else affects the numbers.

Files in this directory (sha256 in ../SHA256SUMS):
  Perplexity_ZH_CORPUS_CHECK.md   this report
  recount.py                      v2 script (these numbers)
  collocates_recount.json          v2 raw tables
  collocate_count.py               v1 script (first run)
  collocates_v1_raw.json           v1 raw tables (kept, unrevised)
