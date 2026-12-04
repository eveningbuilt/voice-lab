# What exists for shaping how an AI writes: summary

Researched 2026-12-03. Six research files sit next to this one; each claim below is sourced there with a URL and a note on whether the source was actually opened.

## What the research found

**Nobody has published the comparison this tool makes.** The side-by-side tests that exist measure token counts. None compares styles on how human the prose reads or on whether it stays on point.

**The published kits are mostly ban-lists with one common root.** Eighteen ready-to-use sets were collected. The most adopted are Humanizer (77k GitHub stars), Stop Slop (19k) and No AI Slop (14k), and most trace back to Wikipedia's "Signs of AI writing" page. None of them shows a controlled test. They were written as editing passes over finished text, and several authors warn that banning one habit makes the model swap in a neighbouring one.

**Showing beats describing.** The best-supported way to change a model's style is to give it real passages of the writing you want. In one study, examples matched the target style up to 23 times better than a description did, and Nielsen Norman Group's own test agrees. A single adjective ("casual", "friendly") gets exaggerated into caricature.

**Countable rules hold; vague ones do not.** "No markdown", "no em dashes" and "under 150 words" are followed. "Avoid clichés" is not. "Be concise" moved output length anywhere from 24% shorter to 42% longer across five Claude models.

**Two words matched the most popular terse kit.** In a 24-prompt benchmark, "Be brief." did as well as Caveman (124k stars) on both length and quality.

**The tells are measured, and layout is one of the strongest.** Stock words (delve, tapestry, testament), trailing "-ing" clauses, noun-heavy phrasing, "not X but Y", lists of three, padding, a tidy upbeat last line, em dashes. Markdown in ordinary prose is on the list too: formatting alone was enough to identify the model 73% of the time in one study.

**Short instruction sets work better than long ones.** Compliance drops as rules pile up, and earlier rules win.

**No prompt fully removes the AI register.** With twenty sample passages plus a description, detectors still flagged the output 97% of the time. That figure is about detection software, not about whether a reader enjoys the text.

## What this means for you

- Heavy formatting is a measured tell. If your own instructions ask for bold openers, headings or bullets, part of the AI feel may come from that layout. Add your instructions as a "My current rules" baseline to check (the README shows how).
- The long ban-list kits and the short positive styles are both in the tool. The research gives a reason to expect the short ones to do well; your ratings will say.
- Sample passages of writing you like are the strongest lever nobody has pulled yet. Three published prompts for turning samples into a reusable voice description are linked from the voices file.
- Every per-message switch found online is a prefix (`V=3`, `/brief`). A tag at the end of a question has no existing convention, so that part will be our own design.

## The 30 styles in the tool

| Family | Styles |
|---|---|
| Published kits against AI-sounding prose | Humanizer, Stop Slop, No AI Slop, AI tropes to avoid (all four word for word, under their licences), Specific over general, Plain-spoken editor (both restated) |
| Terse modes | Be brief, Caveman (word for word, under its licence), Terse engineer (restated) |
| Writing teachers | Orwell's six rules, Classic style, GOV.UK plain English, Write like you talk, For busy readers |
| Answer shapes | Bottom line up front, Fifty words then depth, Smart Brevity, The consultant's pyramid, Your questions in order, Claim, evidence, how sure |
| Journalists | Wire report, Weekly newsmagazine |
| Explainers | Physicist at the blackboard (Feynman), Wonder with restraint (Sagan) |
| Business and engineering | Owner's letter (Buffett), Terse memo (Musk), Evidence-first engineer (Dan Luu) |
| Storytellers and wits | Narrative historian (Tuchman), Deadpan (Douglas Adams), Short sentences (Hemingway) |

A baseline with no style rules sits beside them, and you can add your own current instructions as a second one.

## Where the detail is

- [01-published-prompts.md](01-published-prompts.md): 18 published instruction sets, each with its author, link and approach.
- [02-community-practice.md](02-community-practice.md): what practitioners report works and what backfires, with links to nine more prompts.
- [03-evidence-and-rating.md](03-evidence-and-rating.md): the studies on AI tells, on what changes style, on how people read, and the rating dimensions.
- [04-craft-canon.md](04-craft-canon.md): 22 writing teachers, each with rules and a draft instruction set.
- [05-structures.md](05-structures.md): 13 ways to structure an answer.
- [06-voices.md](06-voices.md): 34 named voices in 10 categories, each with a draft instruction set.

## Gaps

- Reddit was unreachable, so community practice comes from Hacker News, GitHub and blogs.
- Several books (Zinsser, Pinker, Thomas and Turner, Minto) were read through summaries, not the text.
- The traits listed for some voices (Feynman, Dan Luu, Munger) are the researcher's own reading, with no outside analysis behind them.
