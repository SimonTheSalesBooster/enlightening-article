# The Enlightening Article

**Your reader finished the article. Then nothing changed.** This free Claude Code skill finds where your draft tells them what they already knew, and rebuilds it into the piece they can't predict and can't forget.

Most business articles are correct, useful and forgettable. The reader agrees with every line, because they could have written every line. Nothing in them moves. Claude Shannon would call that zero information: if the reader can predict it, it tells them nothing new.

Random words are unpredictable too, and they mean nothing. The target sits in between: as much surprise as your reader can still make sense of, about the things that matter in their week. Unpredictable while they read. Obvious once they've finished.

`/enlightening-article` runs seven moves over your draft to get there. 🐬

Free. No sign-up. Install below, then type `/enlightening-article`.

---

## The seven moves

| # | Move | What it does to your draft |
|---|---|---|
| 1 | **Shatter one belief** | Finds the one belief about their business or themselves your reader can't keep after reading |
| 2 | **Teach what matters most, known least** | Puts the most important point they know least about first |
| 3 | **Name the unnamed** | Describes something they feel in the body but never named, then gives it a name they'll reuse |
| 4 | **Connect two worlds** | One bridge to a far-away domain that explains a mechanism ([/bisociation](https://github.com/SimonTheSalesBooster/bisociation)) |
| 5 | **Make the familiar strange** | One ritual they no longer see, described as if for the first time ([/ostranenie](https://github.com/SimonTheSalesBooster/ostranenie)) |
| 6 | **Flip the endings** | At the turns, a last few words that change what the sentence meant ([/paraprosdokian](https://github.com/SimonTheSalesBooster/paraprosdokian)) |
| 7 | **Keep them guessing, and laughing** | A twist map: what the reader expects next in each part, and what happens instead. Plus 2-3 playful moments and 1-2 GIFs at the turns, because a long piece that's serious all the way through gets abandoned in the middle |

Each move scores 0-2. 12-14 **ENLIGHTENING** · 9-11 **ONE MOVE AWAY** · 5-8 **INFORMATIVE BUT PREDICTABLE** · 0-4 **THEY'VE READ IT BEFORE**.

Then it checks the shape: four numbered parts, one image carried all the way through, paragraphs of 2-4 sentences, sentences with real rhythm (a few short punches, a few long careful ones), prose instead of bullet lists. `tools/article_shape.py` measures it.

## Why it works

Everyone carries the same mess: hunches they can't explain, a feeling before a hard conversation, a doubt they don't say out loud in the meeting. An enlightening article puts that mess in order. The reader recognises themselves, understands it, and can finally pass it on. That's the moment an article gets shared. 🐯

## What you get

| You type | You get |
|---|---|
| `/enlightening-article plan "<topic>" for "<reader>"` | The reader card, the move map and a 4-part outline, before you write a word |
| `/enlightening-article draft.md` | The seven moves scored, the weak passages rewritten in place, the shape checked |

Hard stops, always: no invented facts, studies, clients or numbers; no surprise that isn't relevant to the reader; no straw beliefs; no talking down; no riddles. A worked plan is in [examples/sample.md](./examples/sample.md).

## Install

```bash
git clone https://github.com/SimonTheSalesBooster/enlightening-article ~/enlightening-article
cp ~/enlightening-article/enlightening-article.md ~/.claude/commands/
python3 ~/enlightening-article/tools/article_shape.py --selftest
```

Plain Python, no dependencies. For moves 4-6, install the three companion skills too: [bisociation](https://github.com/SimonTheSalesBooster/bisociation), [ostranenie](https://github.com/SimonTheSalesBooster/ostranenie), [paraprosdokian](https://github.com/SimonTheSalesBooster/paraprosdokian).

## Honest about the source

Information as surprise comes from Claude Shannon (1948). Bisociation is Arthur Koestler's (1964), ostranenie is Viktor Shklovsky's (1917). The idea of combining them into a recipe for the most informative possible text comes from Gurwinder's essay [The Most Enlightening Words Possible](https://www.gurwinder.blog/p/the-most-enlightening-words-youll) (The Prism, December 2026). Read it: it does everything this skill asks for. The process, the scoring and the rules here are ours. [knowledge/SURPRISE.md](./knowledge/SURPRISE.md) paraphrases the ideas in our own words.

## What's in the repo

| File | What it is |
|---|---|
| `enlightening-article.md` | The skill: reader card, seven moves, score, shape, hard stops |
| `tools/article_shape.py` | Shape check and self-test |
| `knowledge/SURPRISE.md` | The ideas behind it, paraphrased, with credit |
| `examples/sample.md` | A full plan for a made-up reader |

---

## Who made this

**[Strategy Sprints](https://www.strategysprints.com)**, Simon Severino. We're CEO coaches and sales trainers for CEOs: we get teams from lucky punches to repeatable sales, and bigger deals at the price they want. 2,400+ B2B CEOs have gone through our programs. We use this skill on every article we publish.

Part of a family of four free writing skills: [enlightening-article](https://github.com/SimonTheSalesBooster/enlightening-article) (the full pass) · [bisociation](https://github.com/SimonTheSalesBooster/bisociation) · [ostranenie](https://github.com/SimonTheSalesBooster/ostranenie) · [paraprosdokian](https://github.com/SimonTheSalesBooster/paraprosdokian).

Want the tools, the AI skills and a room full of CEOs practising this every week? Join the Sprint Club, 7 days free: https://www.strategysprints.com 🌴

Ready to accelerate now? Book a Discovery Call: https://calendly.com/strategysprint/discovery-call

Happy hunting.

Simon & The Sprinters 🐬⚡️🐆

## License

Apache 2.0. See [LICENSE](./LICENSE).
