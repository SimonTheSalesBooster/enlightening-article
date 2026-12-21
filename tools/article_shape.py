#!/usr/bin/env python3
"""Measures an article's shape: parts, paragraph length, sentence rhythm, bullet lists, em dashes.
Targets come from long-form essays readers finish: 4 numbered parts, paragraphs of 2-4 sentences
(about 60 words), sentences around 20 words with real spread (about 1 in 10 under 8 words, 1 in 6 over 30),
a one-sentence paragraph about every 7th, prose instead of bullets.
  article_shape.py FILE.md        report + verdict (exit 0 PASS, 1 FIX)
  article_shape.py --selftest     a well-shaped article passes; choppy text, a wall of text and em dashes fail
Judges the shape only. The surprise itself is judged by /enlightening-article.
Part of https://github.com/SimonTheSalesBooster/enlightening-article (Apache 2.0), by Strategy Sprints."""
import re, sys, statistics as st

GIF = r'(?i)(?:!\[[^\]]*\]\(([^)\s]+)\)|<img[^>]+src=["\']([^"\']+)["\'][^>]*>)'

def gifs(t):
    return sum(1 for a, b in re.findall(GIF, t) if re.search(r'\.gif\b|giphy|tenor', a or b, re.I))

def parse(t):
    n_gif = gifs(t)
    t = re.sub(GIF, '', t)                                            # images are not prose
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = re.sub(r'(?s)^---\n.*?\n---\n', '', t)                       # frontmatter
    lines = t.split('\n')
    parts = [l for l in lines if re.match(r'^##\s', l)]
    bullets = [l for l in lines if re.match(r'^\s*([-*•]|\d+[.)])\s+\S', l)]
    paras = [p.strip() for p in re.split(r'\n\s*\n', t) if p.strip() and not p.strip().startswith('#')
             and p.strip() not in ('---', '* * *') and not re.match(r'^\s*([-*•]|\d+[.)])\s', p.strip())]
    sents = lambda p: [s for s in re.split(r'(?<=[.!?…])\s+(?=[A-Z0-9“"(*🐬🐯🌴])', p) if len(s.split()) > 0]
    pw = [len(p.split()) for p in paras]; ps = [len(sents(p)) for p in paras]
    sw = [len(s.split()) for p in paras for s in sents(p)]
    return dict(words=len(t.split()), parts=len(parts), bullets=len(bullets), paras=len(paras), pw=pw, ps=ps, sw=sw, emdash=t.count('—'), gifs=n_gif)

def check(t, body_words_min=1500):
    m = parse(t); out = []; fails = []
    if not m['sw']: return False, ["no prose found"]
    sw, pw, ps = m['sw'], m['pw'], m['ps']
    med_s, sd_s, med_p = st.median(sw), st.pstdev(sw), st.median(pw)
    short = sum(w <= 8 for w in sw) / len(sw); long = sum(w >= 30 for w in sw) / len(sw)
    one = sum(1 for x in ps if x == 1) / len(ps); over = [w for w in pw if w > 130]
    run3 = any(all(w >= 30 for w in sw[i:i+4]) for i in range(len(sw) - 3))
    out.append(f"words {m['words']} · parts {m['parts']} · paragraphs {m['paras']} · sentences {len(sw)}")
    out.append(f"sentence median {med_s:g} (model 20) · spread {sd_s:.1f} (model ~9) · short {short:.0%} (model 9%) · long {long:.0%} (model 17%)")
    out.append(f"GIFs {m['gifs']} (long articles: 1-2, at the turns, each with a caption)")
    out.append(f"paragraph median {med_p:g} words (model 60) · one-sentence paragraphs {one:.0%} (model 14%) · over 130 words: {len(over)}")
    def need(ok, msg):
        if not ok: fails.append(msg)
    need(m['words'] >= body_words_min, f"too short for a full article ({m['words']} words, aim 2,000-3,000)")
    need(3 <= m['parts'] <= 5, f"{m['parts']} parts: use 4 numbered parts (## I. <image title>)")
    need(m['bullets'] <= 6, f"{m['bullets']} bullet/numbered lines: let prose carry the argument")
    need(14 <= med_s <= 26, "sentence median outside 14-26 words")
    need(sd_s >= 6, "sentences too uniform: mix a few under 8 words with careful ones over 30")
    need(0.03 <= short <= 0.25, "short punch sentences: aim for about 1 in 10")
    need(0.05 <= long <= 0.30, "long sentences: aim for about 1 in 6")
    need(not run3, "four sentences of 30+ words in a row: break the run")
    need(35 <= med_p <= 85, "paragraph median outside 35-85 words (model 60: 2-4 sentences)")
    need(not over, f"{len(over)} paragraph(s) over 130 words: split them")
    need(0.05 <= one <= 0.30, "one-sentence paragraphs: about 1 in 7, used for the turn")
    if m['words'] >= body_words_min:
        need(1 <= m['gifs'] <= 3, f"{m['gifs']} GIFs: a long article needs 1-2 GIFs that make the reader laugh, placed at the turns")
    need(m['emdash'] == 0, f"{m['emdash']} em dash(es): use '..', a colon, a semicolon or brackets")
    return not fails, out + (["FIX: " + f for f in fails] if fails else ["PASS"])


def good_article():
    """A synthetic, well-shaped article: varied sentence lengths, 2-4 sentence paragraphs, 4 parts."""
    lens = [20, 12, 28, 6, 22, 34, 17, 15, 25, 9, 31, 19, 14, 23, 7, 27, 18, 21, 33, 11]
    words = "the buyer said what doing nothing costs and the room went quiet for a moment before anyone spoke again about price".split()
    k = 0; parts = []
    for p in range(4):
        paras = []
        for q in range(9):
            n = 1 if q in (4, 8) else (2 + (q % 3))
            sents = []
            for _ in range(n):
                L = lens[k % len(lens)]; k += 1
                w = [words[(k + i) % len(words)] for i in range(L)]; w[0] = w[0].capitalize()
                sents.append(" ".join(w) + ".")
            paras.append(" ".join(sents))
        parts.append(f"## {'I II III IV'.split()[p]}. Part\n\n" + "\n\n".join(paras))
    return "\n\n".join(parts)

def selftest():
    ok = True
    model = good_article()
    plain = model
    model = model.replace('\n\n## II', '\n\n![A dog falls off the sofa](https://media.tenor.com/x/dog.gif)\n\n## II', 1).replace('\n\n## IV', '\n\n<img src="https://media.giphy.com/y/laugh.gif" alt="laughing">\n\n## IV', 1)
    g, r = check(model); ok &= g; print("well-shaped:   ", "PASS" if g else "FAIL", r[-1])
    chop = "\n\n".join(["## I. One\n" if i == 0 else ("## II. Two\n" if i == 40 else "") + "Short line. Then another. You know it." for i in range(80)])
    g, r = check(chop + "\n\n" + "Word " * 1500); ok &= not g; print("DM-style chop: ", "blocked" if not g else "PASSED (bad)")
    wall = "## I. A\n\n" + " ".join(["This is a sentence that keeps going and going with many clauses and qualifications that never let the reader breathe at all here."] * 40) + "\n\n## II. B\n\n" + " ".join(["Another long sentence that does the same thing and keeps the same rhythm for a very long time indeed without any break."] * 40)
    g, r = check(wall); ok &= not g; print("wall of text:  ", "blocked" if not g else "PASSED (bad)")
    em = model.replace(' and ', ' — ', 3); g, r = check(em); ok &= not g; print("em dash:       ", "blocked" if not g else "PASSED (bad)")
    g, r = check(plain); ok &= not g; print("no GIF:        ", "blocked" if not g else "PASSED (bad)")
    print("SELFTEST", "OK" if ok else "FAILED"); return ok

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: sys.exit(0 if selftest() else 1)
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    g, r = check(open(sys.argv[1]).read()); print("\n".join(r)); sys.exit(0 if g else 1)
