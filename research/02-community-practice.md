# Community practice: what practitioners report works, and what fails

> In this public copy the copied text of each prompt has been removed. Each entry keeps its author and link; read the text at the source.

Researched 2026-12-03. Method: web search plus page fetches. Raw files were pulled with curl wherever a prompt is quoted, so the prompt blocks below are copies, not retypings.

## How to read the evidence

- **Reddit was not reachable.** www.reddit.com is blocked for the search tool, old.reddit.com returns 403 or a login wall, and archive APIs returned nothing. Nothing below comes from r/ClaudeAI, r/ChatGPT or r/PromptEngineering directly. See "Could not verify".
- **Hacker News was reachable** through the Algolia API. One thread (caveman benchmark, 89 points) is rich; the rest were thin.
- **Almost no controlled tests exist.** Most claims are one practitioner asserting something from daily use. Where several unrelated people say the same thing, I mark it **(multiple)**. Where it is one person, **(single)**.
- Tags used: **[fetched]** = I read the page or file myself. **[search summary only]** = the claim comes from a search-result digest and I did not open the page; treat as a lead, not a finding.

---

## Q1. Techniques credited most often for human-sounding, on-point output

### 1. Samples of the target writing beat adjectives describing it **(multiple, the best-supported item)**

- Nielsen Norman Group ran its own prompts on ChatGPT. https://www.nngroup.com/articles/chatgpt-and-tone/ [fetched, via summary]. A single tone adjective was weak: the model latches onto it and exaggerates ("happy" gave copy suited to a theme park). Several descriptors worked better ("happy, professional, business-casual"). Pasting existing copy as an example worked best, and "longer prompts reduced exaggeration because the model had more to replicate."
- Will Francis (marketing practitioner): "Supply two or three short examples you've written." https://willfrancis.com/how-to-stop-claude-writing-like-an-ai/ [fetched]. He adds: choose a sample in the same format as the draft ("a newsletter is a better guide to another newsletter than a formal report"). No measured results; he says it gives "a useful first edit."
- archvalmiki's gist cites NN/g for "few-shot samples beat tone words" and loads a voice-samples file every session. https://gist.github.com/archvalmiki/1aecb1b1be01f0ae77ce95e7a13aa449 [fetched].
- Caveat from the same search: samples can leak their content into the output, and one cited study says models still fail to reproduce informal personal style even with real samples (arXiv 2509.14543, https://arxiv.org/html/2509.14543v1 [search summary only]).

### 2. Ban-lists are the most widely shared tool, with mixed credit

- Widely published: ulfaslak's gist (below), tropes.md (https://tropes.fyi/tropes-md), stop-slop (19.4k stars, https://github.com/hardikpandya/stop-slop [fetched]), blader/humanizer (76.7k stars, built on Wikipedia's "Signs of AI writing" [fetched]), iamgeordie's 150-line list, Jeroen Willems's "Absolute Don'ts", PhotoStructure's banned phrases.
- Positive report **(single)**: iamgeordie, https://iamgeordie.com/blog/the-ban-list [fetched]: "'sound less like a machine' is not an instruction. It's a mood. A list of forbidden phrases is an instruction, and models follow those very well." Condition he attaches: give the list before drafting, not as post-hoc scrubbing.
- Positive report **(single)**: Willems says of his ban on em dashes: "Em dashes have become rare... I haven't seen an actual long em dash in ages." https://www.greaterwrong.com/posts/HjHqxzn3rnH7T45hp/do-you-even-have-a-system-prompt-psa-repo/comment/FNoSAhgMtyeekaoG9 [fetched]. (He also reports a substitution, see Q2.)
- Skeptical **(multiple)**: archvalmiki ("ban lists alone fail... swapping them out leaves the structure, rhythm, and rhetorical moves that still read as AI"), Sabina Varga (https://sabinavarga.substack.com/p/ban-all-words [fetched]: lists "signal distrust, keep growing, and go stale"; "The goal shouldn't be 'not sound like AI'"), and tropes.fyi itself ("let's play cat and mouse!").
- Net: ban-lists work on the phrases they name, the effect on overall prose is disputed, and the people who like them mostly pair them with structure rules.

### 3. Structure rules beat word lists **(multiple, but all in the "anti-slop skill" camp)**

- stop-slop's core rules are mostly constructions: no binary "not X, it's Y" contrasts, active voice with a human subject, vary rhythm, "Put the reader in the room", "Cut quotables". Full file below.
- iamgeordie: "The most valuable ban of all is a construction rather than a word: 'this isn't X, it's Y.'"
- archvalmiki splits 17 surface rules from 6 structural ones (symmetric sections, uniform paragraph or sentence length, fixed topic-evidence-conclusion shape).

### 4. Telling the model who the reader is **(multiple, thin)**

- Francis: "Define the reader and purpose... 'An email asking existing customers to book their next appointment' is more useful than 'marketing copy'."
- stop-slop rule 5: "You beats People."
- PhotoStructure: "Write like a competent engineer speaking to a peer." No tests on any of these.

### 5. Two-pass write-then-edit **(multiple, mostly design claims, not measured)**

- blader/humanizer (76.7k stars) works as mark tells, draft rewrite, audit the draft against the pattern list and the original claims. https://github.com/blader/humanizer [fetched]. The README's "16-of-16 blind-test preference" comes from a GitHub issue (#229) and is self-reported.
- archvalmiki: a deterministic script pass (flags, false positives marked `[FP]`) followed by an LLM contextual pass, then a voice comparison. [fetched]
- Search digests also report "separate the critique from the rewrite" and "first unslop pass cuts too aggressively, follow with a restore check" (https://autonomous.activecampaign.com/playbooks/prompts-to-unslop-your-content, https://my-slops.github.io/Blog/posts/2026/03/the-reviewer-mode-switch-for-ai-assisted-drafts/ [search summary only]). A "20% quality gain" figure for the loop came from a paywalled Substack and is unconfirmed.

### 6. Length caps stated as a shape, not an adjective **(multiple)**

- Francis: "Keep this customer email under 150 words" works better than "be concise."
- Willems's userStyle: "remain under 50 words" for casual chat, "cuts verbosity by 70%" for heavy work (full text below).
- Counter-evidence on vague brevity is in Q2.

### 7. Forbidding formatting **(single, partial success)**

- Willems bans headers, bold and lists in casual replies. His own report: "It's still using quite a bit of formatting and lists when using tools." So the ban holds in chat and leaks in tool or document work.

### 8. Not found or not supported by anything I could read

- **Persona / "friend mode"**: promoted in newsletters (e.g. https://aibuteasy.beehiiv.com/p/stop-telling-chatgpt-to-make-it-sound-human [search summary only]); no results reported.
- **"As you would say it aloud"**: no practitioner report with evidence found.
- **Naming a specific writer or publication**: the one test I read says do not. NN/g: celebrity names "could produce more conversational copy, but it had the same exaggeration problems. NN/g did not recommend it for web copy." A DEV post (https://dev.to/thatechmaestro/replicate-an-authors-writing-style-using-prompt-engineering-insights-from-an-experiment-with-2hfk [search summary only]) says a real sample plus a rewrite prompt beat name references alone.
- **Positive rules only**: asserted by many guides (e.g. https://eval.16x.engineer/blog/the-pink-elephant-negative-instructions-llms-effectiveness-analysis, https://prompt-architects.com/blog/347-why-dont-do-x-often-backfires-in-prompts [search summary only]). One of those digests carries the counterpoint that short, checkable prohibitions ("do not use the words synergy, leverage") work fine. The mechanism cited is human psychology, so it is an analogy.

---

## Q2. Techniques reported to backfire

- **Ban one tic, get another** **(multiple)**
  - tropes.fyi: "Perhaps you told it to stop generating lists and it decided to do this instead." [fetched] Also: "Although some words cycle out of fashion for the models, new ones get introduced."
  - iamgeordie: "the skill nobody credits" becomes "the skill that actually matters," and nothing improved. Banning "this isn't X, it's Y" makes writers restate the claim with different framing.
  - Francis: replacing every em dash with the same mark "can create a different repetitive habit."
  - Willems: after banning em dashes and spaced hyphens, "if they do appear they are always hyphens."
- **Single tone adjective or "be casual" gives caricature** **(NN/g test, plus guides)**: "Overly cheerful outputs sounded forced and unnatural"; edits aimed at "less cartoony."
- **"Be concise" is unreliable** **(measured, but small)**
  - Pedro Santos benchmarked "Be concise. Keep your answer short." on five Claude models, five tasks: output tokens fell 6 to 24 percent on three and rose 28 percent (Sonnet 5) and 42 percent (Opus 4.8) on two. https://dev.to/pedrosantospt/telling-an-ai-to-be-concise-can-make-it-generate-more-tokens-i-benchmarked-it-across-5-models-h2l [fetched]. He also promotes his own ruleset (NoYap), so treat his comparison with caution.
  - Max Taylor found the opposite on one set: "Be brief." cut tokens 34 percent with no quality loss (see Q5). Together: results depend on model and task.
  - Giskard reported an accuracy drop under "be concise" (https://says.com/my/tech/tech-news/stop-prompting-ai-tools-to-be-concise [search summary only]).
- **Telegraphic fragments**: I found no practitioner post documenting this as a failure. The nearest evidence is the caveman skill's own defensive rules ("Never drop not/never/no/only", "Invented abbreviations not (cfg, impl, fn): same tokens, harder read", "A dropped negation costs more than every token saved") which imply the authors hit it. Treat as inferred, not reported.
- **Terse mode is hard to notice or irritating** **(HN, several commenters)**: eulgro: "I enabled it and I had to read carefully to check if it was really active... it makes zero difference." lofaszvanitt: "Caveman is a caveman, speaks like an idiot." Max Taylor's test saw lite mode drop a required term ("at-least-once") once.
- **Instruction side effects**: Willems: after adding copy-editing instructions, "it has stopped rewriting any text I give it, it just points things out."
- **Rule files ignored**: Claude Code issues report "never say 'You're absolutely right'" in CLAUDE.md did not hold (https://claudeissues.com/issue/3382-bug-claude-says-youre-absolutely-right-about-everything [search summary only]).
- **Heavy rule lists making output stiff**: no direct report found. Adjacent: the style file published at ruben.substack.com warns "Do not imitate the voice too hard," "Do not make every sentence punchy," "If it feels forced, simplify it" (https://ruben.substack.com/p/its-not-x-its-y [fetched]); PhotoStructure says keep the file "reasonably short, concise, and coherent."
- **AI-edited prose is itself spotted**: an HN reader on the caveman benchmark write-up: "Every sentence has been sanded smooth... Neat little triplets... It reads like content." (ricardobeat, https://news.ycombinator.com/item?id=47954745 [fetched via Algolia]).

---

## Q3. Claude-specific practice

**Widely shared artifacts (verified popularity from GitHub, fetched 2026-12-03)**

- **caveman** (JuliusBrussee/caveman, 124,678 stars, created 2026-04-04). Verified: it is real and very popular. https://github.com/JuliusBrussee/caveman. Full SKILL.md below. Claims and caveats:
  - README: about 1,160 input tokens of rules per request; "Yours will vary"; "Controlled benchmark (n=1 per task...)"; "Pre-release (v0.1.0-rc.5)"; a cited Adobe finding that cavemanning your own prompt "makes answers worse."
  - Independent: the pantheon-org analysis puts the honest saving at about 50 to 53 percent median versus a terse-prompt control (README headline is 75 percent) and notes "no fidelity measurement" (https://pantheon-org.github.io/agentic-context/analysis/juliusbrussee-caveman/ [fetched]).
  - HN benchmark (below): "Be brief." matched it. One HN commenter claims 26.8 percent token reduction with zero observed degradation on a test harness (lucasduys, https://news.ycombinator.com/item?id=47662816 [single, unverified]).
- **humanizer** (blader/humanizer, 76,667 stars). Skill for rewriting AI-sounding text; 26 patterns from Wikipedia's "Signs of AI writing." README says detectors still flag most of its output.
- **stop-slop** (19.4k stars). Full text below.
- **tropes.md** (ossama.is). One file of cataloged AI-writing tropes to paste in a system prompt. Author's own framing: "any of these patterns used once might be fine."
- **AutoExpert** (spdustin, 6.6k stars, ChatGPT-era). Source of the V=1..5 verbosity convention (Q4).

**Custom-instruction text people actually use**

- Jeroen Willems's userStyle (decision tree plus DO/DON'T pairs, verbatim below). His note: "Claude prioritizes userStyle over userPreferences." **(single)**
- PhotoStructure's "Communication style" block for `~/.claude/CLAUDE.md` (verbatim below). Reasoning given: always-loaded instructions are "the fix that sticks" because skills run only when invoked and caveman-style speech is "jarring." **(single)**
- iamgeordie's 150-line AI-tells file, to be pasted into "standing instructions" (verbatim below).
- twokul gist with "Never say 'You are absolutely right'" (https://gist.github.com/twokul/06632e76baf3dfcab4463f046a9057e7 [search summary only]).

**Output styles**: community terse styles exist (https://github.com/latebit-io/terse, https://github.com/jensensics/claude-code-output-styles, https://github.com/carlosduplar/caveman-output-style-claude-code). An Atomic Object post says the built-in Concise style "makes this post somewhat obsolete" (https://spin.atomicobject.com/?p=3675118 [search summary only]). Vendor docs are out of scope.

**Terse-mode trade-offs, in one place**

- Saves output tokens, adds rule tokens every turn.
- Quality on short factual questions unchanged in the one test run (Q5).
- Compresses the final answer, not reasoning (max-t-dev on HN). Reasoning-compression worries from commenters are not supported by his test.
- Auto-clarity exceptions exist for security warnings, irreversible actions, confused users.
- Prompt-engineering skeptics on HN: "if you think you've outwitted billions of dollars of statistics with a prompt, you're probably wrong" (avaer); rebuttal: prompting mattered more on older models (0xbadcafebee).

---

## Q4. Per-message switches

Found conventions, all prefixes or labels placed in the message. **No suffix tags (+brief, ::deep) turned up anywhere**; every source puts the tag at the start.

| Convention | Who | Scale / tags | Persists? | Full text |
|---|---|---|---|---|
| `V=1`..`V=5` | Dustin Miller (spdustin), AutoExpert, https://github.com/spdustin/ChatGPT-AutoExpert [fetched] | 1 terse, 2 concise, 3 detailed (default), 4 comprehensive, 5 exhaustive | Per message | README lines below. The instruction itself is only inside his larger custom-instruction file |
| `R=<role> V=<0-5>` | mgalgs gist, 2023-09-26 | Roles E, B, G; V 0 to 5; infers missing values; echoes settings on line one unless V=0 | Per message, inferred if omitted | Verbatim below |
| `V=0`..`V=5` | Enterprise DNA and qwe.edu.pl tutorials | "Adopt verbosity based on user settings. V=0 (minimal) to V=5 (maximum)." Default V=2 | Per message | Snippets only, https://www.qwe.edu.pl/tutorial/chatgpt-concise-responses-stop-skimming/ [fetched, quoted]. Tutorial says custom-instruction-only setups are unreliable, pair with per-prompt tags |
| `/TRUTHMODE`, `/REDTEAM`, `/HUMAN`, `/8020`, `/SOCRATES` and others | girlwithaprompt guide | Ten labels, one-line definitions pasted once at chat start | Only when the label is typed | https://girlwithaprompt.com/guides/ten-chatgpt-response-modes/ [fetched]. Guide says "/HUMAN does not bypass AI detectors and may change meaning" |
| `/caveman`, `/caveman ultra`, `stop caveman` | JuliusBrussee/caveman | Levels lite/full/ultra; on until "stop caveman" or "normal mode" | Sticky for the session | Verbatim below |
| `/brief`, `/eli5`, `/deepdive` | Assorted blog lists | Definitions vary by author, for example `/brief` = 3 to 5 lines | Claude.ai treats them as plain text unless defined in project or account instructions | No consistent full text found, https://www.igeeksblog.com/list-of-claude-commands/ [search summary only] |

Other notes:

- The Oct 2023 r/ChatGPT post about typing V=0 to 5 at the start of each prompt could not be opened (Reddit).
- Claude Code has a feature-flagged `/brief` toggle per one list; not confirmed.
- Ethan Mollick and Thariq Shihipar discussed ELI5 as a label (https://digg.com/tech/gnts1rmx [search summary only]); not a style spec.

---

## Q5. Side-by-side comparisons already run

1. **"Be brief." versus caveman** (best of the lot). Max Taylor, https://www.maxtaylor.me/articles/i-benchmarked-caveman-against-two-words [fetched]; HN, 89 points, https://news.ycombinator.com/item?id=47954745.
   - 24 prompts, 5 arms (baseline, "Be brief.", caveman lite/full/ultra), 120 responses, scored by a separate Claude against rubrics.
   - Mean tokens: baseline 636, brief 419, lite 401, full 404, ultra 449. Quality: 0.985 / 0.985 / 0.976 / 0.975 / 0.970.
   - His conclusion: "Be brief." matched caveman; use caveman only for consistent structure. One run per cell, so small differences may be noise (a commenter's point, which he concedes).
2. **"Be concise" across five Claude models**, Pedro Santos (above). Mixed: -24 percent to +42 percent.
3. **Tone prompts on ChatGPT**, NN/g (above). Adjective vs several words vs existing copy vs named writer; existing copy won.
4. **Caveman versus plain terse control**, pantheon-org analysis: 50 to 53 percent median saving, not 75.
5. **Ban list versus whole writing system** (woosal1337, ban list barely moved Claude and cut GPT-5.5 by about 40 percent): **could not open the page**, see "Could not verify."
6. **humanizer**: README claims 16 of 16 blind-test preference from GitHub issue #229; self-reported, not checked.

No comparison I found tests the combinations this tool cares about (sample vs rules vs persona, reading level, structure) on prose quality. The tests are about token counts, not about reading as human.

---

## Prompts found (verbatim)

Eight full texts. Sources fetched by curl or read from the page; nothing retyped. Four-backtick fences are used so any inner backticks survive.

### P1. ulfaslak, "Language to Avoid" (GitHub gist)
Handle: ulfaslak. URL: https://gist.github.com/ulfaslak/dea7f363b83a3c9548e1e3e114f7d21f. Date not on the page.

*Text not reproduced here. See the link above.*

### P2. mgalgs, role and verbosity settings (GitHub gist, 2023-09-26)
Handle: mgalgs. URL: https://gist.github.com/mgalgs/85457dcc6d4d4cf83970975cb2de7c8e

*Text not reproduced here. See the link above.*

### P3. Will Francis, starter prompt "Prompt 01"
Author: Will Francis. URL: https://willfrancis.com/how-to-stop-claude-writing-like-an-ai/ (his fuller Humanizer pack is behind an email signup and was not captured).

*Text not reproduced here. See the link above.*

### P4. Jeroen Willems, Claude userStyle (comment on LessWrong/GreaterWrong, 2025-06-01)
Handle: Jeroen Willems. URL: https://www.greaterwrong.com/posts/HjHqxzn3rnH7T45hp/do-you-even-have-a-system-prompt-psa-repo/comment/FNoSAhgMtyeekaoG9. The comment also holds a userPreferences block, partly redacted by him, not copied here.

*Text not reproduced here. See the link above.*

### P5. PhotoStructure, "Communication style" block for CLAUDE.md or AGENTS.md
Author: PhotoStructure site (byline not confirmed). URL: https://photostructure.com/coding/less-yakking-more-doing/. The page also carries a "Scope" section, not copied.

*Text not reproduced here. See the link above.*

### P6. caveman SKILL.md (JuliusBrussee/caveman, main branch, fetched 2026-12-03)
Handle: JuliusBrussee. URL: https://github.com/JuliusBrussee/caveman (file skills/caveman/SKILL.md). The repo is at a release candidate; text may change.

*Text not reproduced here. See the link above.*

### P7. stop-slop SKILL.md (Hardik Pandya)
Handle: hardikpandya. URL: https://github.com/hardikpandya/stop-slop. The referenced files references/phrases.md, structures.md and examples.md were not captured.

*Text not reproduced here. See the link above.*

### P8. iamgeordie, "AI Tells" anti-slop list (end of the blog post)
Handle: iamgeordie. URL: https://iamgeordie.com/blog/the-ban-list. The author says to paste it into standing instructions and delete what you disagree with. Text extracted from the page's HTML, so italic and bold markers from the source may be lost.

*Text not reproduced here. See the link above.*

### P9. AutoExpert verbosity convention (README lines only)
Handle: spdustin (Dustin Miller). URL: https://github.com/spdustin/ChatGPT-AutoExpert (standard-edition/README.md). Only the README description was captured; the instruction as written into his custom-instruction fields was not isolated.

*Text not reproduced here. See the link above.*

---

## Could not verify

- **All of Reddit.** www.reddit.com blocked for the search tool; old.reddit.com gave 403 and a login redirect; Pullpush returned empty; redlib mirror did not resolve. Missing as a result: the Oct 2023 r/ChatGPT V=0-5 post (https://redlib.hyperreal.coffee/r/ChatGPT/s/EPPw7uYLms), any r/ClaudeAI caveman threads, any r/PromptEngineering style-prompt comparison. The "Reddit-based review" estimate of 30 to 50 percent real-world caveman savings (https://dev.to/andrew-ooo/caveman-review-the-claude-code-skill-that-cuts-65-of-tokens-2boe) was reported to me by a search digest and not opened.
- **woosal1337 experiment** (https://github.com/woosal1337/blog/blob/main/videos/ep01-the-cure-for-ai-slop/experiment-results.md). It surfaced in a search digest claiming "ban list barely moved Claude but cut GPT-5.5 by about 40%." Both the page and the raw file returned 404 for me, and a follow-up search found nothing. Do not rely on the numbers.
- **Giskard "be concise lowers accuracy" study** and the **arXiv style-imitation papers**: seen only in search digests.
- **Paywalled or unopened**: Towards AI caveman eval (https://pub.towardsai.net/claude-code-caveman-eval-two-sentences-took-the-median-cut-from-14-6-to-50-6-3a4bad197b6e), Claude Rewrite Loop Substack (https://claudeunleashed.substack.com/p/the-claude-rewrite-loop-pros-use), uxplanet caveman piece.
- **A page called flotisserie "Applying a Claude writing skill"** (https://flotisserie.cool/2026/03/05/applying-a-claude-writing-skill.html) returned 404 after a redirect.
- **Wikipedia "Signs of AI writing"** and the HN threads about it were not read; humanizer's pattern list inherits from it.
- **Claims of "no suffix tags exist"** is absence of evidence from the searches run, not proof.
- **X/Twitter**: not searched productively; no quoted threads surfaced.
- **tropes.md full text** (17.6 KB) not copied; hosted at https://gist.github.com/ossa-ma/f3baa9d25154c33095e22272c631f5a1 and https://tropes.fyi/tropes-md.
