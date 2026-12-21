---
name: enlightening-article
description: "Write the article your reader can't predict and can't forget. A pass over any draft: shatters one belief your reader holds about their business or themselves, teaches what matters most that they know least, names an experience they feel in the body but never named, connects distant worlds (bisociation), makes the familiar strange (ostranenie), flips sentence endings (paraprosdokian), keeps the twists coming, and checks the rhythm. Surprise that stays meaningful and relevant. Never invents facts. Free Claude Code skill by Strategy Sprints."
user-invocable: true
---

# /enlightening-article: surprise that stays meaningful

Claude Shannon measured information as surprise: the more a message changes what you expected, the more it tells you. Pure surprise is noise, though. Random letters are maximally surprising and mean nothing. For a human reader, information is surprise that still makes sense: unpredictable while reading, inevitable in hindsight.

So the most informative article you could write for your reader would be as unpredictable as possible while staying meaningful and relevant to them. It would shake how they see their business and themselves. It would teach the important thing they know least about. It would give a name to something they feel but never named. And it would keep them guessing, twist after twist, until the mess they carry inside becomes orderly, understandable and shareable. This skill runs that pass on a draft.

Usage:
- `/enlightening-article plan "<topic>" for "<reader>"`: before drafting. Returns the move map (below) and a 4-part outline.
- `/enlightening-article <draft>`: after the first draft. Scores the seven moves, rewrites the weak passages in place, checks the shape.

`EA_HOME` = the folder this skill came from (default `~/enlightening-article`). Read `$EA_HOME/knowledge/SURPRISE.md` once per session. Run `python3 $EA_HOME/tools/article_shape.py --selftest` once per session, then on every draft.

## Start with the reader

Write down, before anything else: who reads this (one person, their role, their week), what they believe about the topic today, and what they feel about it in their body (tight chest before naming a price, relief when a buyer says "send me a proposal", the 2am replay of a call). Surprise is always surprise *to someone*. Without this, every move below is guesswork.

## The seven moves

| # | Move | The question | Tool |
|---|---|---|---|
| 1 | **Shatter one belief** | Which belief about their business or themselves can't survive this piece? One belief, true and relevant, never a straw man | |
| 2 | **Teach what matters most, known least** | Rank candidate points by importance to the reader × how little they know it. Lead with the top one | |
| 3 | **Name the unnamed** | Which experience do they have half-consciously, in the body? Describe it physically, then give it a name they'll reuse | |
| 4 | **Connect two worlds** | One bridge to a far domain per part, that explains a mechanism | `/bisociation` |
| 5 | **Make the familiar strange** | One ritual they no longer see, described without its name | `/ostranenie` |
| 6 | **Flip the endings** | At the turns, an ending that changes the meaning of the start. Max one per part | `/paraprosdokian` |
| 7 | **Keep them guessing, and laughing** | A twist map: for each part, what the reader expects next, and what happens instead. Laughs are twists too: 2-3 playful moments in a long piece (a dry line, a joke on ourselves, an absurd picture) and 1-2 GIFs at the turns. Scores 2 only with both twists and laughs | |

Score each move 0-2 (0 missing, 1 present but weak or decorative, 2 lands and is true). 12-14 **ENLIGHTENING** · 9-11 **ONE MOVE AWAY** · 5-8 **INFORMATIVE BUT PREDICTABLE** · 0-4 **THEY'VE READ IT BEFORE**.

## Make the mess orderly

The point of all this surprise is relief. People carry the same mess: doubt, half-formed hunches, feelings they can't explain to their team. An enlightening article takes that mess and gives it order, so the reader can understand it and pass it on.
- Write as "we", not "you people". The writer admits to the same mess. Personal and approachable, because we're all human.
- End by compressing the piece into 3-4 short clauses the reader could repeat at dinner, then hand them over in one line.

## Seriousness, then a laugh

A long article that is serious all the way through gets abandoned around the middle, however good it is. The reader needs to breathe. Put the laughs where the tension peaks: right after a hard truth, or at the turn between two parts.
- **1-2 GIFs in every long article** (1,500+ words), each placed at a turn, each with a one-line caption that ties it to the point. A GIF that only decorates is cut.
- Use GIFs you have the right to embed (your own library, or Giphy/Tenor embeds), with alt text that says what happens in them.
- **Laugh with the reader, never at them.** Joke about the old way, the market, ourselves. Never about a client, a group, or the reader.
- Playful never means a riddle: the joke lands on the first read.

## The shape

Four numbered parts with concrete image titles (`## I. The Weak Layer`, not `## The Problem`), about equal length. One governing image that returns in every part. One driving question in the opening, answered at the end. Each part ends on a turn into the next. Paragraphs of 2-4 sentences, sentences with real spread, prose instead of bullets. `tools/article_shape.py` checks the numbers.

## Hard stops

- **INVENTED FACT (CRITICAL):** a fact, study, client, quote or number you can't source. Surprise built on a false fact is the most expensive kind.
- **NOISE:** a surprise that isn't relevant to the reader's world. Unexpected is not enough; it has to matter to them.
- **STRAW BELIEF:** "shattering" a belief nobody holds.
- **TALKING DOWN:** the reader is made to feel stupid. Indict the old way, never the person.
- **RIDDLE:** a line the reader can't understand on one read.
- **TWIST FOR ITS OWN SAKE:** a turn that makes the piece less true.

## Output

1. The reader card (who, today's belief, the felt experience).
2. The move map: the belief to shatter, the top point, the unnamed experience + its new name, the bridge, the strange passage, the flips, the twist map.
3. The score, move by move, with the line that costs each point.
4. The rewritten passages, placed in the draft.
5. `article_shape.py` result (it also counts the GIFs).

## Where it sits

After the first draft, before the editing chain. If you use [Yes Chemistry](https://github.com/SimonTheSalesBooster/yes-chemistry) and [SUCCESs](https://github.com/SimonTheSalesBooster/success-skill): this pass makes the piece surprising, Yes Chemistry orders the feelings, SUCCESs checks it sticks.

Free skill by [Strategy Sprints](https://www.strategysprints.com).
