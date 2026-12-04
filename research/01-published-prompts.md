# Published instruction sets for AI answer style (research slice 1)

> In this public copy the copied text of each prompt has been removed. Each entry keeps its author and link; read the text at the source.

Captured 2026-12-03. Text in fenced blocks is copied byte-for-byte from the source files fetched that day (raw GitHub, gist raw URLs, or tag-stripped page text for blog posts). Where a source exceeded about 1,500 words, the "Cut" line says what was dropped. Star counts are from the GitHub API on the capture date.

## Table of contents

| # | Title | Author | URL | Approach |
|---|---|---|---|---|
| 1 | Humanizer (v4.0.0 SKILL.md) | Siqi Chen (GitHub: blader) | https://github.com/blader/humanizer | Skill, 26 patterns with examples |
| 2 | stop-slop (SKILL.md + phrases + structures) | Hardik Pandya | https://github.com/hardikpandya/stop-slop | Core rules plus phrase and structure lists |
| 3 | avoid-ai-writing (SKILL.md v3.x) | Conor Bronsdon | https://github.com/conorbronsdon/avoid-ai-writing | Severity-tiered audit and rewrite skill |
| 4 | AI Writing Tropes to Avoid (tropes.md) | Ossama (tropes.fyi, ossama.is; GitHub ossa-ma) | https://tropes.fyi | Trope catalogue meant for system prompt |
| 5 | anti-tropes-instruction.md (tropes.fyi rewritten as direct commands) | abuisman (also forked by jftuga) | https://gist.github.com/abuisman/05c766310cae4725914cd414639f3780 | Tropes catalogue rewritten as commands |
| 6 | AI Custom Instructions for Good Writing | Danny Smith (gist dannysmith) | https://gist.github.com/dannysmith/02387d26d28f7ee832a879838ac830cd | Positive-first editor persona, banned phrases |
| 7 | No AI Slop (SKILL.md) | Peter Yang | https://github.com/petergyang/no-ai-slop | Edit-or-detect skill, keeps voice |
| 8 | unslop (SKILL.md, core contract, rewrite command, crisp-human preset) | Clayton Kim (theclaymethod) | https://github.com/theclaymethod/unslop | Contract, presets, scored rubric, voice mimic |
| 9 | Instructions for Claude: Writing style section (from a copy-paste template) | Jess Allison (Producing Paradise) | https://www.producingparadise.com/articles/the-claude-custom-instructions-i-use-with-a-copy-paste-template | Principle first, short ban fence |
| 10 | The De-Slop Prompt Stack (six prompts) | Agnel Nieves (Promptway) | https://dev.to/promptway/the-de-slop-prompt-stack-six-prompts-that-stop-claude-and-chatgpt-from-sounding-like-a-robot-36ji | Ban stack plus voice samples plus passes |
| 11 | Stop Sounding Like AI: banned list and one-prompt audit | MJ Jaindl (AI-Proof newsletter) | https://jaindl.substack.com/p/stop-sounding-like-ai | Short ban block plus audit prompt |
| 12 | AI Style Guides: How to Help AI Write Like You (template and interview prompt) | Katie Parrott (Every) | https://every.to/guides/ai-style-guide | Fill-in style guide plus interview |
| 13 | writing-clearly-and-concisely (Elements of Style skill) | Jesse Vincent (obra) | https://github.com/obra/the-elements-of-style | Strunk rules skill, subagent copyedit |
| 14 | Writing Style section of a personal CLAUDE.md | Kaan Barmore-Genc (GitHub SeriousBug, dotfiles) | https://github.com/SeriousBug/dotfiles/blob/main/claude/CLAUDE.md | Terse-engineer rules in CLAUDE.md |
| 15 | claude-token-efficient CLAUDE.md (Approach section) | Drona Gangarapu (drona23) | https://github.com/drona23/claude-token-efficient | Minimal CLAUDE.md, anti-sycophancy |
| 16 | Rule list from the "Make ChatGPT write like a human" gist | miglen | https://gist.github.com/miglen/3194fd0924cac81e6d3d735852d5e00f | Word and phrase ban list plus formatting |
| 17 | Two-step prompt chain: harvest Wikipedia signs, then compress to a 1,400-char instruction | Luis and Rui Sousa (The AI Break) | https://theaibreak.substack.com/p/tutorial-make-chatgpt-write-like | Prompt chain turns Wikipedia list into rules |
| 18 | GPT custom instructions (short) | josehelps | https://gist.github.com/josehelps/2f90e1882f0a5873418047517660cd5c | Short mimic-me, avoid-detector-words |


---

## 1. Humanizer (v4.0.0 SKILL.md)

- **Author:** Siqi Chen (GitHub: blader)
- **URL:** https://github.com/blader/humanizer
- **Date:** repo last pushed 2026-11-19
- **Adoption:** 76,667 GitHub stars (API, 2026-12-03); MIT; dozens of forks
- **Approach:** Skill; 26 named patterns, each with before/after, drawn from Wikipedia
- **Author's claim about effectiveness / evidence:** Per the repo page as relayed by a search summary, a blind test preferred the rewrite 16 of 16 times; I did not open that evidence. README says beating detectors is not a goal.
- **Cut:** Kept lines 1-170 (frontmatter, rationale, how-to-work, voice, return format, pattern group A with patterns 1-5) and lines 490-504 (when not to act, source). Cut patterns 6-26 (about 4,000 words). Full file: https://raw.githubusercontent.com/blader/humanizer/main/SKILL.md

*Text not reproduced here. See the link above.*

---

## 2. stop-slop (SKILL.md + phrases + structures)

- **Author:** Hardik Pandya
- **URL:** https://github.com/hardikpandya/stop-slop
- **Date:** repo last pushed 2026-03-17
- **Adoption:** 19,419 GitHub stars (API); MIT; mirrored on skills.sh and Tessl
- **Approach:** Skill: short rule list, banned-phrase file, banned-structure file, 5-dimension scoring rubric
- **Author's claim about effectiveness / evidence:** Author text says score under 35/50 means revise; no evidence shown in the files.
- **Cut:** Full capture of the three files; the repo also has an examples file not copied.

### SKILL.md
*Text not reproduced here. See the link above.*

### references/phrases.md
*Text not reproduced here. See the link above.*

### references/structures.md
*Text not reproduced here. See the link above.*

---

## 3. avoid-ai-writing (SKILL.md v3.x)

- **Author:** Conor Bronsdon
- **URL:** https://github.com/conorbronsdon/avoid-ai-writing
- **Date:** repo last pushed 2026-12-02
- **Adoption:** 6,515 GitHub stars (API); MIT; forked into several other skill collections
- **Approach:** Audit-and-rewrite skill with editing contract, P0/P1/P2 severity tiers, detect-only and rewrite modes
- **Author's claim about effectiveness / evidence:** None shown.
- **Cut:** Kept lines 1-210 (contract, modes, severity tiers P0-P2) and 299-332 (tone calibration, never-inject list). Cut output-format sections. Full file: https://raw.githubusercontent.com/conorbronsdon/avoid-ai-writing/main/SKILL.md

*Text not reproduced here. See the link above.*

---

## 4. AI Writing Tropes to Avoid (tropes.md)

- **Author:** Ossama (tropes.fyi, ossama.is; GitHub ossa-ma)
- **URL:** https://tropes.fyi  (file: https://tropes.fyi/tropes-md ; gist https://gist.github.com/ossa-ma/f3baa9d25154c33095e22272c631f5a1)
- **Date:** gist updated 2026-11-24
- **Adoption:** Hacker News thread cited by search results; several derivatives (rows below); Agent Skills ports
- **Approach:** Catalogue of tropes by category, each with description plus "avoid patterns like" examples; file says to paste into system prompt
- **Author's claim about effectiveness / evidence:** None shown. A HN commenter (in a search result) preferred a positive style prompt over a ban list.
- **Cut:** Full capture of the gist.

*Text not reproduced here. See the link above.*

---

## 5. anti-tropes-instruction.md (tropes.fyi rewritten as direct commands)

- **Author:** abuisman (also forked by jftuga)
- **URL:** https://gist.github.com/abuisman/05c766310cae4725914cd414639f3780
- **Date:** gist updated 2026-10-28 (created 2026-03-08)
- **Adoption:** 1 comment; fork by jftuga
- **Approach:** Same catalogue as tropes.md but rewritten as imperative prohibitions plus positive guidance ("show it, do not signal it"); written by Claude from the author's HN comment
- **Author's claim about effectiveness / evidence:** None.
- **Cut:** First 140 lines (about 1,000 words). Full: https://gist.githubusercontent.com/abuisman/05c766310cae4725914cd414639f3780/raw/3e4d78b1771da8671844ddda2013e2017b72d8a2/anti-tropes-instruction.md

*Text not reproduced here. See the link above.*

---

## 6. AI Custom Instructions for Good Writing

- **Author:** Danny Smith (gist dannysmith)
- **URL:** https://gist.github.com/dannysmith/02387d26d28f7ee832a879838ac830cd
- **Date:** 2025-07-12
- **Adoption:** not shown (no star count in API for gists; 0 comments)
- **Approach:** Positive-first custom instruction: editor persona, UK English, plain-language preferences, banned corporate phrasing
- **Author's claim about effectiveness / evidence:** None.
- **Cut:** Full capture.

*Text not reproduced here. See the link above.*

---

## 7. No AI Slop (SKILL.md)

- **Author:** Peter Yang
- **URL:** https://github.com/petergyang/no-ai-slop
- **Date:** repo last pushed 2026-09-02
- **Adoption:** 13,988 GitHub stars (API)
- **Approach:** Edit-or-detect skill; minimal edit preserving the writer's voice; 20+ patterns
- **Author's claim about effectiveness / evidence:** README claims it removes 20+ patterns without flattening voice; no evidence shown.
- **Cut:** First 200 lines of a 1,715-word file; see repo for remainder: https://github.com/petergyang/no-ai-slop/blob/main/skills/no-ai-slop/SKILL.md

*Text not reproduced here. See the link above.*

---

## 8. unslop (SKILL.md, core contract, rewrite command, crisp-human preset)

- **Author:** Clayton Kim (theclaymethod)
- **URL:** https://github.com/theclaymethod/unslop
- **Date:** repo last pushed 2026-11-14
- **Adoption:** 1,294 GitHub stars (API); MIT
- **Approach:** Multi-command skill (cleanup, rewrite, teach a voice profile, mimic), core contract of what to preserve, voice presets, scored rubric; relies on helper scripts
- **Author's claim about effectiveness / evidence:** None shown; scoring gate 32/40 in strict mode.
- **Cut:** Rubric (1,093 words), cleanup/teach/mimic commands and the Python scanner scripts not copied.

### SKILL.md
*Text not reproduced here. See the link above.*

### references/core-contract.md
*Text not reproduced here. See the link above.*

### references/commands/rewrite.md
*Text not reproduced here. See the link above.*

### presets/crisp-human.md
*Text not reproduced here. See the link above.*

---

## 9. Instructions for Claude: Writing style section (from a copy-paste template)

- **Author:** Jess Allison (Producing Paradise)
- **URL:** https://www.producingparadise.com/articles/the-claude-custom-instructions-i-use-with-a-copy-paste-template
- **Date:** page says "Updated 30 November 2026" (published 15 Apr)
- **Adoption:** not shown
- **Approach:** Positive principle first (specific over general, "the word list is a fence, not the mechanism"), then short ban list, then stance and output rules
- **Author's claim about effectiveness / evidence:** Author states current Claude models follow a ban to the letter, so the word list is scoped to Claude's own prose. No evidence.
- **Cut:** Stance, Reasoning and output, Writing style, Tone sections verbatim; Modes and later bookkeeping sections cut.

*Text not reproduced here. See the link above.*

---

## 10. The De-Slop Prompt Stack (six prompts)

- **Author:** Agnel Nieves (Promptway)
- **URL:** https://dev.to/promptway/the-de-slop-prompt-stack-six-prompts-that-stop-claude-and-chatgpt-from-sounding-like-a-robot-36ji
- **Date:** Jun 15 (2026, per context)
- **Adoption:** DEV Community post, 0 comments seen
- **Approach:** Three standing prompts (ban list and rhythm, voice sample transplant, "coffee test") plus three editing passes (specificity, honest objection, true anecdote opener)
- **Author's claim about effectiveness / evidence:** Argues explicit negatives beat "sound more human"; cites Canva and Bynder surveys for the cost of detectable AI text; no test of the prompts themselves.
- **Cut:** Verbatim prompt text with the author's explanatory prose around it, as extracted from the page; the DEV "Enter/Exit fullscreen mode" button labels removed.

*Text not reproduced here. See the link above.*

---

## 11. Stop Sounding Like AI: banned list and one-prompt audit

- **Author:** MJ Jaindl (AI-Proof newsletter)
- **URL:** https://jaindl.substack.com/p/stop-sounding-like-ai
- **Date:** 2026-08-02
- **Adoption:** 7 likes (Substack)
- **Approach:** Skill block: short ban list (dashes, not-X-but-Y, words, phrases, triads) plus rules for specifics; second prompt flags tells before rewriting
- **Author's claim about effectiveness / evidence:** Author says A/B test with and without the skill settles it and warns that over-scrubbing is its own tell; no data shown.
- **Cut:** Two prompt blocks verbatim; surrounding tutorial cut.

*Text not reproduced here. See the link above.*

---

## 12. AI Style Guides: How to Help AI Write Like You (template and interview prompt)

- **Author:** Katie Parrott (Every)
- **URL:** https://every.to/guides/ai-style-guide
- **Date:** not visible on page
- **Adoption:** Published by Every; adoption not shown
- **Approach:** Fill-in-the-blank style guide with 8 sections (voice, structure, sentence prefs, signature moves, anti-pattern table, positive and negative examples, revision checklist) plus an interview prompt that builds it
- **Author's claim about effectiveness / evidence:** Essay claims generic output is the model's "safest, most average approximation of good writing"; Every describes its own Spiral product but shows no test.
- **Cut:** Template and starter interview prompt only; the 4,000 words of essay around them are cut. The extraction is from stripped HTML so table cells (Pattern / Solution) appear on separate lines.

*Text not reproduced here. See the link above.*

---

## 13. writing-clearly-and-concisely (Elements of Style skill)

- **Author:** Jesse Vincent (obra)
- **URL:** https://github.com/obra/the-elements-of-style
- **Date:** repo last pushed 2026-08-12
- **Adoption:** 646 GitHub stars (API)
- **Approach:** Skill that points the model at Strunk's rules, with a subagent copyedit route when context is tight
- **Author's claim about effectiveness / evidence:** None.
- **Cut:** SKILL.md only. The skill loads a separate elements-of-style.md (about 12,000 tokens, Strunk 1918 text); not copied.

*Text not reproduced here. See the link above.*

---

## 14. Writing Style section of a personal CLAUDE.md

- **Author:** Kaan Barmore-Genc (GitHub SeriousBug, dotfiles)
- **URL:** https://github.com/SeriousBug/dotfiles/blob/main/claude/CLAUDE.md
- **Date:** repo last pushed 2026-10-07
- **Adoption:** 0 stars (API); tiny but a clean example
- **Approach:** Terse-engineer style: drop filler, no hedging, short synonyms, no em dashes or not-X-it-is-Y, no fragments for emphasis
- **Author's claim about effectiveness / evidence:** None.
- **Cut:** Writing Style section only.

*Text not reproduced here. See the link above.*

---

## 15. claude-token-efficient CLAUDE.md (Approach section)

- **Author:** Drona Gangarapu (drona23)
- **URL:** https://github.com/drona23/claude-token-efficient
- **Date:** repo last pushed 2026-06-16
- **Adoption:** 6,238 GitHub stars (API); MIT
- **Approach:** Drop-in CLAUDE.md that cuts verbosity: no sycophantic openers or closers, no emojis or em dashes
- **Author's claim about effectiveness / evidence:** Repo advertises about 63% fewer output tokens (per search summary of the README); I did not check the benchmark.
- **Cut:** Full CLAUDE.md (58 words). Alternate profiles in repo not copied.

*Text not reproduced here. See the link above.*

---

## 16. Rule list from the "Make ChatGPT write like a human" gist

- **Author:** miglen
- **URL:** https://gist.github.com/miglen/3194fd0924cac81e6d3d735852d5e00f
- **Date:** 2025-04-21
- **Adoption:** not shown
- **Approach:** Ban list of words, tone words and phrases plus 13 formatting and style rules
- **Author's claim about effectiveness / evidence:** None.
- **Cut:** Full capture.

*Text not reproduced here. See the link above.*

---

## 17. Two-step prompt chain: harvest Wikipedia signs, then compress to a 1,400-char instruction

- **Author:** Luis and Rui Sousa (The AI Break)
- **URL:** https://theaibreak.substack.com/p/tutorial-make-chatgpt-write-like
- **Date:** 2026-09-11 (partly paywalled)
- **Adoption:** 21 likes (Substack)
- **Approach:** Meta-prompts: have the model read Wikipedia "Signs of AI writing", turn each sign into a rule, add five positive human-writing rules, compress for a custom-instructions box
- **Author's claim about effectiveness / evidence:** Title claims it gets past AI detectors; no detector results shown in the free part.
- **Cut:** Free portion only; later (paid) steps not seen.

*Text not reproduced here. See the link above.*

---

## 18. GPT custom instructions (short)

- **Author:** josehelps
- **URL:** https://gist.github.com/josehelps/2f90e1882f0a5873418047517660cd5c
- **Date:** 2024-03-26
- **Adoption:** not shown
- **Approach:** Short plain-language custom instruction: no fluff, mimic my style, avoid detector words
- **Author's claim about effectiveness / evidence:** None. Included as an example of the thin end of the genre.
- **Cut:** Full capture.

*Text not reproduced here. See the link above.*

---

## Could not verify / not captured as a paste-ready set

- **Hamel Husain, hamel.dev/CLAUDE.html** (a blog CLAUDE.md that, per a search snippet, bans em dashes and hedging): the URL returned 404 to direct fetch and I found no raw copy in his repo under the paths I tried. Text not included.
- **Simon Willison:** searched; the only things he has published are a proofreading prompt, artifact-coding instructions and podcast-post instructions. No writing-style or anti-AI-tells prompt found. Not included.
- **Ethan Mollick, Gwern, swyx, Dan Shipper personally:** two combined searches, nothing surfaced. Every's guide (set 12) is by Katie Parrott, not Shipper.
- **Wikipedia "Signs of AI writing" (WP:AISIGNS):** exists and is huge (about 21,000 words of wikitext, fetched via action=raw). It is a diagnostic catalogue for human editors, not a pasteable instruction set, so not copied. Sets 1 and 17 are built on it. URL: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- **Pangram Labs:** https://www.pangram.com/resources/most-common-ai-phrases and https://www.pangram.com/signs-of-ai-writing exist. They are detector-side statistics (e.g. a table of nine tells with per-10k-word multipliers such as markdown 12x, em dashes 10x, triads 4x), not prompts. Not copied; useful as the evidence a comparison tool could cite.
- **Sam Paech antislop:** https://github.com/sam-paech/antislop-sampler (361 stars) and the arXiv paper 2510.15061 exist. The shipped list (slop_phrase_prob_adjustments.json, about 1,200 words of phrase-probability pairs) is meant for a decoding-time sampler, not a prompt. I found no prompt-side use by the author. Not copied.
- **Level Up with AI (Claudia Faith), "I Trained Claude Code How to Write Like Me":** the CLAUDE.md is shown only as fragments (never-do and avoid-phrase bullets) inside a tutorial; not captured as a full set.
- **J.D. Hodges and George Kao custom-instruction posts:** read in part; they are mostly about challenge/anti-sycophancy behaviour, not writing style. Not included.
- **LinkedIn "This is the instruction I use to make ChatGPT and..." posts:** surfaced in search only as profile stubs; full text not reachable. Not included.
- **GitHub MCP server** failed to connect in this session; everything GitHub-side was read through raw URLs and the public API instead.
