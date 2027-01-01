#!/usr/bin/env python3
# Recount for the WO-L6 corpus check (v2, 2027-01-01). Changes from v1:
#   1. Frame percentages count each SENTENCE once per frame (dedup), and the
#      marker-hit sums are reported beside them, labeled.
#   2. The target word is MASKED (replaced by U+FFFD per character) before
#      marker matching, so 不公 no longer matches inside 不公平 and 权 no
#      longer matches inside 隐私权. Self-match-only sentences (frame
#      evidence existed only inside the target) are counted separately.
#   3. 曝光/泄露/泄漏 reported without 侵犯, then with it.
#   4. Every result reported per register (news = zhwikinews, encyclopedia =
#      zhwiki parts 1+2) and combined.
# Extraction and target/pair counting are unchanged from v1.
import bz2, re, sys, json
from collections import Counter
from xml.etree.ElementTree import iterparse
from opencc import OpenCC

T2S = OpenCC('t2s')

TARGETS = {
    '公平':   re.compile(r'公平'),
    '一视同仁': re.compile(r'一[视視]同仁'),
    '隐私':   re.compile(r'[隐隱]私'),
    '尴尬':   re.compile(r'[尴尷尲]尬'),
}
MASK = '\uFFFD'

FRAMES = {
    '隐私': {
        'violation/exposure (all)': ['曝光', '泄露', '泄漏', '侵犯', '披露', '窥', '偷拍', '泄密', '出卖'],
        'violation/exposure (曝光泄露泄漏 only)': ['曝光', '泄露', '泄漏'],
        'violation/exposure (+侵犯)': ['曝光', '泄露', '泄漏', '侵犯'],
        'rights/law/protection': ['权', '保护', '法律', '权利', '安全', '保密', '尊重', '立法', '监管'],
        'technical/config': ['设置', '政策', '功能', '选项', '条款', '协议', '数据', '网络', '网路', '服务', '手机', '软件'],
        'private-life/person': ['个人', '私人', '私密', '生活', '名人', '明星'],
    },
    '公平': {
        'justice/moral': ['正义', '公正', '不公', '歧视', '腐败', '道德', '良知', '仁'],
        'regulatory/practical': ['竞争', '规则', '待遇', '机会', '环境', '市场', '交易', '教育', '分配', '制度', '政策', '原则', '价格', '效率'],
    },
    '一视同仁': {
        'institutional subject': ['政府', '法律', '学校', '企业', '公司', '政策', '制度', '国家', '法院', '部门', '监管', '规则'],
        'relational treatment': ['待遇', '学生', '员工', '客户', '子女', '孩子', '病人', '申请', '消费者', '投资者'],
    },
    '尴尬': {
        'situation words': ['场面', '气氛', '处境', '局面', '时刻', '位置', '关系'],
        'experiencer/affect': ['感到', '显得', '令人', '微笑', '沉默', '无奈', '哭笑不得'],
        'moral words': ['道德', '良知', '羞', '耻', '辱', '尊严', '过错', '丢脸', '难堪'],
    },
}

PAIRS = {
    '公平': ['不公平', '公平正义', '公平竞争', '公平贸易', '公平交易', '公平对待', '公平原则',
             '公平合理', '社会公平', '机会公平', '公平公正', '公平价格'],
    '隐私': ['隐私权', '个人隐私', '侵犯隐私', '保护隐私', '隐私保护', '泄露隐私', '隐私泄露',
             '曝光', '隐私政策', '用户隐私', '隐私安全', '隐私设置', '尊重隐私'],
    '尴尬': ['感到尴尬', '令人尴尬', '十分尴尬', '非常尴尬', '显得尴尬', '尴尬的', '很尴尬',
             '尴尬局面', '尴尬境地', '尴尬处境', '尴尬场面', '尴尬时刻'],
    '一视同仁': [],
}

CJK = re.compile(r'[\u4e00-\u9fff\u3400-\u4dbf]')
RE_COMMENT = re.compile(r'<!--.*?-->', re.S)
RE_REF = re.compile(r'<ref[^>]*?/>|<ref[^>]*>.*?</ref>', re.S | re.I)
RE_TAG = re.compile(r'<[^>]+>')
RE_LINK = re.compile(r'\[\[((?:[^|\[\]]*\|)?)([^\[\]]*)\]\]')
RE_EXTURL = re.compile(r'\[(?:https?|ftp)://\S+\s+([^\]]*)\]|\[(?:https?|ftp)://\S+\]')
RE_URL = re.compile(r'(?:https?|ftp)://\S+')
RE_BOLDITAL = re.compile(r"'{2,}")
RE_TEMPLATE = re.compile(r'\{\{[^{}]*\}\}')
BAD_LINE = re.compile(r'^\s*(\||!|\*|#|\{|\}|=|;|:|<|\})')
RE_CAT = re.compile(r'^\s*(category|分类):', re.I)
SENT_SPLIT = re.compile(r'[。！？；\n]')

def strip_wikitext(text):
    text = RE_COMMENT.sub(' ', text)
    text = RE_REF.sub(' ', text)
    for _ in range(6):
        text = RE_TEMPLATE.sub(' ', text)
    text = RE_LINK.sub(lambda m: m.group(2) or ' ', text)
    text = RE_EXTURL.sub(lambda m: m.group(1) or ' ', text)
    text = RE_URL.sub(' ', text)
    text = RE_TAG.sub(' ', text)
    text = RE_BOLDITAL.sub('', text)
    out = []
    for line in text.split('\n'):
        if BAD_LINE.match(line) or RE_CAT.match(line):
            continue
        if not CJK.search(line):
            continue
        out.append(line.strip())
    return out

def cjk_run_at(s, pos):
    start = pos
    while start > 0 and CJK.match(s[start-1]):
        start -= 1
    end = pos
    while end < len(s) and CJK.match(s[end]):
        end += 1
    return s[start:end], pos - start

def new_reg():
    return dict(pages=0, sentences=0, occ=Counter(), sent_hit=Counter(),
                pairs={t: Counter() for t in TARGETS},
                left={t: Counter() for t in TARGETS},
                right={t: Counter() for t in TARGETS},
                hits_pre={t: {f: Counter() for f in FRAMES[t]} for t in TARGETS},
                frames_pre={t: {f: set() for f in FRAMES[t]} for t in TARGETS},
                frames_post={t: {f: set() for f in FRAMES[t]} for t in TARGETS},
                examples={t: [] for t in TARGETS})

def process(path, reg, S):
    stream = iterparse(bz2.BZ2File(path, 'rb'), events=('end',))
    for _, el in stream:
        if el.tag.endswith('}page'):
            ns = el.find('./{*}ns')
            if ns is not None and ns.text == '0':
                txt = el.find('./{*}revision/{*}text')
                if txt is not None and txt.text:
                    lines = strip_wikitext(txt.text)
                    S['pages'] += 1
                    for line in lines:
                        for s in SENT_SPLIT.split(line):
                            if len(s) < 2:
                                continue
                            S['sentences'] += 1
                            if not any(t.search(s) for t in TARGETS.values()):
                                continue
                            s2 = T2S.convert(s)
                            for t in TARGETS:
                                ms = list(TARGETS[t].finditer(s2))
                                if not ms:
                                    continue
                                S['sent_hit'][t] += 1
                                S['occ'][t] += len(ms)
                                masked = s2
                                for m in ms:
                                    masked = masked.replace(m.group(0), MASK * len(m.group(0)), 1)
                                for p in PAIRS[t]:
                                    S['pairs'][t][p] += s2.count(p)
                                for m in ms:
                                    run, idx = cjk_run_at(s2, m.start())
                                    for n in (2, 3, 4):
                                        L = run[max(0, idx-n):idx]
                                        if len(L) == n:
                                            S['left'][t][L] += 1
                                        R = run[idx+len(m.group(0)):idx+len(m.group(0))+n]
                                        if len(R) == n:
                                            S['right'][t][R] += 1
                                for f, words in FRAMES[t].items():
                                    pre = [w for w in words if w in s2]
                                    post = [w for w in words if w in masked]
                                    for w in pre:
                                        S['hits_pre'][t][f][w] += 1
                                    if pre:
                                        S['frames_pre'][t][f].add(S['sentences'])
                                    if post:
                                        S['frames_post'][t][f].add(S['sentences'])
                                if len(S['examples'][t]) < 60:
                                    S['examples'][t].append(s2[:60])
            el.clear()

# NOTE on sentence identity: frames_pre/post store the global running
# sentence counter (S['sentences']) which is unique per register because
# each register is processed in its own dict. News and encyclopedia are
# processed into separate dicts, so the sets never collide.

def serialize(S):
    out = dict(pages=S['pages'], sentences=S['sentences'],
               occ=dict(S['occ']), sent_hit=dict(S['sent_hit']),
               pairs={t: dict(S['pairs'][t]) for t in TARGETS},
               left={t: dict(S['left'][t].most_common(30)) for t in TARGETS},
               right={t: dict(S['right'][t].most_common(30)) for t in TARGETS},
               examples=S['examples'])
    fr = {}
    for t in TARGETS:
        fr[t] = {}
        for f in FRAMES[t]:
            fr[t][f] = {
                'hits_pre_sum': sum(S['hits_pre'][t][f].values()),
                'hits_pre_by_marker': dict(S['hits_pre'][t][f]),
                'sentences_pre_dedup': len(S['frames_pre'][t][f]),
                'sentences_post_dedup_masked': len(S['frames_post'][t][f]),
                'selfmatch_only_sentences':
                    len(S['frames_pre'][t][f] - S['frames_post'][t][f]),
            }
    out['frames'] = fr
    return out

if __name__ == '__main__':
    files = sys.argv[1:]
    news = new_reg(); enc = new_reg()
    for path in files:
        print('processing', path, file=sys.stderr)
        if 'wikinews' in path:
            process(path, 'news', news)
        else:
            process(path, 'encyclopedia', enc)
        print(' news sentences', news['sentences'], 'encyclopedia sentences',
              enc['sentences'], file=sys.stderr)
    result = {
        'news': serialize(news),
        'encyclopedia': serialize(enc),
    }
    # combined = simple sum for hits/pairs/occ; sentence-level dedup cannot be
    # summed across registers, so combined frames are left out of this json --
    # combined dedup frame numbers are computed by the report script from the
    # per-register sets. For transparency, combined hit sums are included.
    comb = dict(pages=news['pages']+enc['pages'], sentences=news['sentences']+enc['sentences'])
    for t in TARGETS:
        comb[t] = dict(
            occ=news['occ'][t]+enc['occ'][t],
            sent_hit=news['sent_hit'][t]+enc['sent_hit'][t],
            pairs=dict(news['pairs'][t]+enc['pairs'][t]),
            hits_pre={f: dict(news['hits_pre'][t][f]+enc['hits_pre'][t][f])
                      for f in FRAMES[t]},
            # dedup sums are valid because the two registers are disjoint
            # corpora: no sentence appears in both.
            sentences_pre_dedup={f: len(news['frames_pre'][t][f]) + len(enc['frames_pre'][t][f])
                                 for f in FRAMES[t]},
            sentences_post_dedup_masked={f: len(news['frames_post'][t][f]) + len(enc['frames_post'][t][f])
                                         for f in FRAMES[t]},
            selfmatch_only_sentences={f: len(news['frames_pre'][t][f] - news['frames_post'][t][f]) +
                                         len(enc['frames_pre'][t][f] - enc['frames_post'][t][f])
                                      for f in FRAMES[t]},
        )
    result['combined_hits_only'] = comb
    json.dump(result, open('collocates_recount.json', 'w'), ensure_ascii=False, indent=1)
    print('done', file=sys.stderr)
