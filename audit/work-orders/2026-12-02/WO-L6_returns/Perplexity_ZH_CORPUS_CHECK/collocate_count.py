#!/usr/bin/env python3
# Collocation counter for WO-L6 follow-up: fair/privacy/awkward words in Chinese.
# Input: MediaWiki XML dumps (.bz2, ns=0 current revisions).
# Method: strip wikitext markup -> keep CJK lines -> split sentences -> match
# target words (both script variants) -> OpenCC t2s normalize candidate
# sentences -> count occurrences, immediate-neighbor n-grams (2-4 chars,
# each side, CJK run boundary), and sentence-level frame markers.
import bz2, re, sys, json, hashlib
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

# Frame markers, sentence-level, per target. Overlap allowed; a sentence can
# count in more than one frame. Lists fixed before counting; they are the
# interpretive step and can be challenged without rerunning the extraction.
FRAMES = {
    '隐私': {
        'violation/exposure': ['曝光', '泄露', '泄漏', '侵犯', '披露', '窥', '偷拍', '泄密', '出卖'],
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
        'situation words': ['场面', '气氛', '处境', '局面', '时刻', '位置', '关系', '时刻'],
        'experiencer/affect': ['感到', '显得', '令人', '微笑', '沉默', '无奈', '哭笑不得'],
        'moral words': ['道德', '良知', '羞', '耻', '辱', '尊严', '过错', '丢脸', '难堪'],
    },
}

# Named collocation pairs, counted as substrings inside sentences that contain
# the target (spans across the target, which side n-grams do not capture).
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

# --- wikitext stripping -----------------------------------------------------
RE_COMMENT = re.compile(r'<!--.*?-->', re.S)
RE_REF = re.compile(r'<ref[^>]*?/>|<ref[^>]*>.*?</ref>', re.S | re.I)
RE_TAG = re.compile(r'<[^>]+>')
RE_LINK = re.compile(r'\[\[((?:[^|\[\]]*\|)?)([^\[\]]*)\]\]')
RE_EXTURL = re.compile(r'\[(?:https?|ftp)://\S+\s+([^\]]*)\]|\[(?:https?|ftp)://\S+\]')
RE_URL = re.compile(r'(?:https?|ftp)://\S+')
RE_BOLDITAL = re.compile(r"'{2,}")
RE_TEMPLATE = re.compile(r'\{\{[^{}]*\}\}')

BAD_LINE = re.compile(r'^\s*(\||!|\*|#|\{|\}|=|;|:|<|\})')
RE_CAT = re.compile(r'^\s*(category|分类|category):', re.I)

def strip_wikitext(text):
    text = RE_COMMENT.sub(' ', text)
    text = RE_REF.sub(' ', text)
    for _ in range(6):
        text = RE_TEMPLATE.sub(' ', text)
    def link_sub(m):
        inner = m.group(2)
        return inner if inner else ' '
    text = RE_LINK.sub(link_sub, text)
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

SENT_SPLIT = re.compile(r'[。！？；\n]')

def sentences(lines):
    for line in lines:
        line = CJK.sub(lambda m: m.group(0), line)  # no-op, keep
        for s in SENT_SPLIT.split(line):
            if len(s) >= 2:
                yield s

def cjk_run_at(s, pos, length):
    """contiguous CJK run around position pos, as (run, idx) """
    start = pos
    while start > 0 and CJK.match(s[start-1]):
        start -= 1
    end = pos
    while end < len(s) and CJK.match(s[end]):
        end += 1
    return s[start:end], pos - start

def process(path):
    n_pages = n_sent = 0
    occ = Counter()            # target -> occurrences
    sent_hit = Counter()       # target -> sentences containing it
    left = {t: Counter() for t in TARGETS}
    right = {t: Counter() for t in TARGETS}
    frames = {t: {f: Counter() for f in FRAMES[t]} for t in TARGETS}
    pairs = {t: Counter() for t in TARGETS}
    examples = {t: [] for t in TARGETS}
    stream = iterparse(bz2.BZ2File(path, 'rb'), events=('end',))
    for _, el in stream:
        if el.tag.endswith('}page'):
            ns = el.find('./{*}ns')
            if ns is not None and ns.text == '0':
                txt = el.find('./{*}revision/{*}text')
                if txt is not None and txt.text:
                    lines = strip_wikitext(txt.text)
                    n_pages += 1
                    for s in sentences(lines):
                        n_sent += 1
                        # candidate check on raw (pre-conversion) text
                        cand = {t: TARGETS[t].search(s) for t in TARGETS}
                        if not any(cand.values()):
                            continue
                        s2 = T2S.convert(s)
                        for t in TARGETS:
                            for m in TARGETS[t].finditer(s2):
                                occ[t] += 1
                                run, idx = cjk_run_at(s2, m.start(), len(m.group(0)))
                                # n-grams of length 2..4 immediately left/right
                                for n in (2, 3, 4):
                                    L = run[max(0, idx-n):idx]
                                    if len(L) == n:
                                        left[t][L] += 1
                                    R = run[idx+len(m.group(0)):idx+len(m.group(0))+n]
                                    if len(R) == n:
                                        right[t][R] += 1
                            if TARGETS[t].search(s2):
                                sent_hit[t] += 1
                                for p in PAIRS[t]:
                                    pairs[t][p] += s2.count(p)
                                for f, words in FRAMES[t].items():
                                    for w in words:
                                        if w in s2:
                                            frames[t][f][w] += 1
                                if len(examples[t]) < 60:
                                    examples[t].append(s2[:60])
            el.clear()
    return dict(pages=n_pages, sentences=n_sent, occ=dict(occ),
                sent_hit=dict(sent_hit),
                left={t: dict(left[t].most_common(30)) for t in TARGETS},
                right={t: dict(right[t].most_common(30)) for t in TARGETS},
                pairs={t: dict(pairs[t]) for t in TARGETS},
                frames={t: {f: dict(c) for f, c in frames[t].items()} for t in TARGETS},
                examples=examples)

if __name__ == '__main__':
    out = {}
    for path in sys.argv[1:]:
        print('processing', path, file=sys.stderr)
        out[path] = process(path)
        r = out[path]
        print(path, r['pages'], 'pages', r['sentences'], 'sentences', r['occ'], file=sys.stderr)
    json.dump(out, open('collocates.json', 'w'), ensure_ascii=False, indent=1)
