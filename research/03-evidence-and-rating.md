# 03 — Evidence and rating dimensions

What is actually known, with sources, about four questions: what makes text read as machine-written (Part A), what measurably changes an LLM's style (Part B), how people read answers (Part C), and how to rate answers (Part D, ending in a proposed rating set for the comparison tool).

Research date: 2026-12-03.

**How to read the source tags**

- **[read]** — I opened the paper or page (full text or the relevant section) and the numbers quoted come from it.
- **[abstract]** — I opened only the abstract or a catalogue page; numbers come from there.
- **[not opened]** — I could not open it (paywall, block, or only a search snippet). Treat the claim as unverified.
- **Vendor** — a detector company's own analysis. Useful because they hold large corpora, but methods are undisclosed and they have a commercial interest.
- **Preprint** — not peer-reviewed.

---

## Part A — What makes text read as machine-written

### A1. The strongest evidence: large-corpus and controlled studies

**Kobak, González-Márquez, Horvát & Lause — "Delving into LLM-assisted writing in biomedical publications through excess vocabulary."** *Science Advances* 11(27), 2025. DOI [10.1126/sciadv.adt3813](https://doi.org/10.1126/sciadv.adt3813); preprint [arXiv:2406.07016](https://arxiv.org/html/2406.07016v5). [read, preprint v5]

- Measured: word frequencies in ~15.1 million PubMed abstracts (2010–2024), against a counterfactual extrapolated from 2021–2022. No detector, no labelled training data.
- Found: at least 13.5% of 2024 abstracts were processed with LLMs (lower bound; under 5% to over 40% by field, country, journal).
- The key point for us: the 2024 excess words are **style words, not topic words**. Of 379 excess style words, 66% were verbs and 14% adjectives. Earlier vocabulary shifts (e.g. Covid) were 79% nouns.
- Named words: *delves* (28× expected frequency), *underscores* (13.8×), *showcasing* (10.7×), *intricate*, *notably*, *pivotal*, *meticulously*, *realm*; a common set of *across, additionally, comprehensive, crucial, enhancing, exhibited, insights, notably, particularly, within*.

**Reinhart, Markey, Laudenbach, Pantusen, Yurko, Weinberg & Brown — "Do LLMs write like humans? Variation in grammatical and rhetorical styles."** *PNAS* 122(8), e2422455122, 2025. DOI [10.1073/pnas.2422455122](https://doi.org/10.1073/pnas.2422455122); preprint [arXiv:2410.16107](https://arxiv.org/html/2410.16107v2). [read, preprint]

- Measured: 66 grammatical and rhetorical features (Douglas Biber's set) in parallel corpora. Each model was given the first ~500 words of a human text across six genres and asked to continue "in the same style, tone, and diction"; its continuation was compared with the human's real continuation. Models: GPT-4o, GPT-4o Mini, Llama 3 8B/70B base and instruct.
- Grammar the instruction-tuned models overuse (GPT-4o vs human): **present participial clauses 5.3×** ("…, highlighting the need for…"); "that" clauses as subjects 2.6×; **nominalizations 2.1×** (instruction-tuned models generally 1.5–2×); phrasal coordination 1.9×. Agentless passives at about half the human rate.
- Words GPT-4o overuses: *camaraderie* 162×, *tapestry* 155×, *intricate* 119×, *underscore* 107×, *amidst* 100×; GPT-4o Mini: *palpable* 145×. *Tapestry* appeared in 23% of GPT-4o outputs.
- Base (not instruction-tuned) models were close to human style; instruction tuning creates the gap, and larger models were not more human-like.
- A classifier on these features alone separated human from a given LLM with 93–98% accuracy.
- Why it matters: even when explicitly asked to match a human passage's style, the models kept their own grammatical register.

**Liang et al. — "Monitoring AI-Modified Content at Scale: A Case Study on the Impact of ChatGPT on AI Conference Peer Reviews."** ICML 2024, [PMLR 235](https://proceedings.mlr.press/v235/liang24b.html); [arXiv:2403.07183](https://arxiv.org/html/2403.07183). [read]

- In ICLR 2024 peer reviews: *meticulous* up 34.7-fold, *intricate* 11.2-fold, *commendable* 9.8-fold. Estimated 6.5–16.9% of review text substantially LLM-modified.

**Juzek & Ward — "Why Does ChatGPT 'Delve' So Much? Exploring the Sources of Lexical Overrepresentation in Large Language Models."** COLING 2025, [ACL Anthology](https://aclanthology.org/2025.coling-main.426); [arXiv:2412.11385](https://arxiv.org/abs/2412.11385). [abstract]

- 21 "focal words" overused by ChatGPT in scientific writing; no evidence the cause is architecture or training data; mixed evidence pointing at preference tuning (RLHF).

**Herbold et al. — "A large-scale comparison of human-written versus ChatGPT-generated essays."** *Scientific Reports*, 2023. DOI [10.1038/s41598-023-45644-9](https://doi.org/10.1038/s41598-023-45644-9); preprint [arXiv:2304.14276](https://arxiv.org/abs/2304.14276). [abstract, preprint]

- ChatGPT essays had "fewer discourse and epistemic markers, but more nominalizations and greater lexical diversity" — and teachers rated them higher on quality. So "machine-like" and "rated well by graders" are not opposites.

**Guo et al. — "How Close is ChatGPT to Human Experts? Comparison Corpus, Evaluation, and Detection" (HC3).** [arXiv:2301.07597](https://arxiv.org/html/2301.07597v1), 2023. [read; preprint]

- ChatGPT answers vs human expert answers: "writes in an organized manner, with clear logic"; "tends to offer a long and detailed answer"; less emotional, more neutral; human answers were shorter but used a larger vocabulary; ChatGPT text had lower perplexity (more predictable).

**Sun et al. — "Idiosyncrasies in Large Language Models."** ICML 2025, [PMLR](https://proceedings.mlr.press/v267/sun25z.html); [arXiv:2502.12150](https://arxiv.org/html/2502.12150v2). [read]

- A classifier tells ChatGPT, Claude, Grok, Gemini and DeepSeek apart with 97.1% accuracy (chance 20%). Shuffling the words barely hurts it, so much of the signal is word choice.
- **Markdown alone** (headers, bold, lists) identifies the model 73.1% of the time.
- Habits: ChatGPT opens with "certainly" and "below is", bolds each key point inside lists, uses headers; Claude references the prompt ("according to the text", "based on the text"), often uses no bold or headers, simple bullets; Gemini uses far more italics.
- LLM-judge descriptions: ChatGPT "descriptive and detailed… sophisticated markdown formatting"; Claude "straightforward tone, minimal structure".

### A2. Studies of human readers and editors

**Russell, Karpinska & Iyyer — "People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text."** ACL 2025, [ACL Anthology](https://aclanthology.org/2025.acl-long.267); [arXiv:2501.15654](https://arxiv.org/html/2501.15654v2). [read]

- Five frequent LLM users, majority vote: 1 error in 300 non-fiction articles (99.3%), including articles "humanized" by paraphrasing. Individual experts: 92.7% true positives, 4.0% false positives. Non-users were near chance (56.7% / 51.7%) and over-confident.
- What experts cited (share of explanations): vocabulary 53.1%; sentence structure 35.9%; grammar and punctuation 24.8%; originality 23.7%; quotes 22.3%; clarity 19.5%; also formality and tone.
- Named words: *vibrant, crucial, significantly, testament, delve, showcase*. Named structures: "optimistically vague" conclusions; frequent "not only … but also"; consistently listing three items; quotes always placed the same way; over-explaining ("telling rather than showing").
- Vocabulary mattered less for newer reasoning models (o1-Pro) — so word lists age.

**Chakrabarty, Laban & Wu — "Can AI writing be salvaged? Mitigating Idiosyncrasies and Improving Human-AI Alignment in the Writing Process through Edits."** CHI 2025; [arXiv:2409.14509](https://arxiv.org/html/2409.14509v5). [read, partial]

- 18 professional writers made 8,035 edits to 1,057 paragraphs from GPT-4o, Claude 3.5 Sonnet and Llama 3.1 70B (the LAMP corpus). No model was better than the others.
- Seven-category taxonomy: **Cliché; Unnecessary/redundant exposition; Purple prose; Poor sentence structure; Lack of specificity and detail; Awkward word choice and phrasing; Tense inconsistency.**
- Share of edits: awkward word choice 28%, poor sentence structure 20%, unnecessary exposition 18%, clichés 17% (the other three are in a figure I could not read).
- Note: the generation prompt already told the models to avoid clichés and ornamental language. They produced them anyway (see Part B).

**Shaib, Chakrabarty, Garcia-Olano & Wallace — "Measuring AI 'Slop' in Text."** [arXiv:2509.19163](https://arxiv.org/html/2509.19163v2), 2025. [read; preprint]

- Expert interviews produced a taxonomy in three groups: *Information utility* (density, relevance), *Information quality* (factuality, bias/subjectivity), *Style quality* (repetition, templatedness, coherence, fluency, verbosity, word complexity, tone).
- Professional copy-editors labelled ~34% of news and Q&A texts as "slop". All seven codes predicted the slop label; the strongest were **relevance, density and tone**.
- Zero-shot LLM judges (GPT-5, DeepSeek-V3, o3-mini) had near-zero agreement with humans (κ ≈ 0) and flagged only 3–8% as slop vs 34% for humans. Implication for the tool: a human rater is necessary; an LLM judge is not a substitute here.

**Jakesch, Hancock & Naaman — "Human heuristics for AI-generated language are flawed."** *PNAS* 120(11), 2023. DOI [10.1073/pnas.2208839120](https://doi.org/10.1073/pnas.2208839120); [arXiv:2206.07271](https://arxiv.org/abs/2206.07271). [abstract]

- 4,600 participants could not tell AI from human self-presentations. People treat first-person pronouns, contractions and family topics as signs of a human — cues an AI can easily produce ("more human than human").
- Implication: "sounds human" ratings are gameable by surface cues; the tells in A1 are more reliable than gut feeling, and frequent LLM users are better raters than non-users (Russell et al.).

### A3. Repetition, templates and "slop" in generation research

**Paech, Roush, Goldfeder & Shwartz-Ziv — "Antislop: A Comprehensive Framework for Identifying and Eliminating Repetitive Patterns in Language Models."** ICLR 2026 poster; [arXiv:2510.15061](https://arxiv.org/html/2510.15061v2). [read]

- Over-representation measured against human text (wordfreq; Reddit creative writing and Project Gutenberg for n-grams). Some patterns appear over 1,000× more often than in human text.
- "It's not X, it's Y" constructions: up to 6.3× human prevalence in some models.
- Creative-writing examples (Gemma-3-12B): *unsettlingly* 3,833×, *shimmered* 2,882×; "heart hammered ribs" 1,192×; "voice trembling slightly" 731×. *Flickered* is in the top over-represented list of 98.5% of 67 models.
- Prompting the model to avoid the words was not tested; the authors say it "has limited efficacy and may induce a backfire effect". Banning tokens outright collapses quality beyond ~2,000 bans.

**Shaib, Elazar, Li & Wallace — "Detection and Measurement of Syntactic Templates in Generated Text."** EMNLP 2024, [ACL Anthology](https://aclanthology.org/2024.emnlp-main.368); [arXiv:2407.00211](https://arxiv.org/abs/2407.00211). [abstract]

- Models produce repeated part-of-speech templates at a higher rate than human reference texts; 76% of templates in model output also appear in pre-training data (35% for human text), and preference tuning does not remove them. This is the measurable version of "every sentence has the same shape".

### A4. Formatting and punctuation

**Freeburg — "The Last Fingerprint: How Markdown Training Shapes LLM Prose."** [arXiv:2603.27006](https://arxiv.org/html/2603.27006), 2026. [read; single-author preprint, small samples]

- Em dashes per 1,000 words in ~1,000-word essays: GPT-4.1 10.6; Claude Opus 4.6 9.1; Claude Sonnet 4 8.3; DeepSeek V3 7.0; GPT-4o 4.1; Gemini 2.5 Pro 3.5; GPT-5.4 1.4; Llama 3.x 0.0. Human baseline: 3.2 (eight published essays; range 0.3–17.1).
- So the em dash is a real but **model-specific** tell, and the human range is wide. Wikipedia's editor guide now lists em-dash overuse under "historical indicators" ([Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), community essay, [read]).

**Czuma — em dash use in ~69,600 medRxiv preprints.** [arXiv:2606.29540](https://arxiv.org/abs/2606.29540), 2026. [not opened — search summary only] Share of papers using em dashes: ~4% through 2023, 8.0% in 2024, 20.3% in 2025. Population-level signal, not a per-paper detector.

**Why the formatting habits exist (preference data rewards them):**

- **LMSYS "Does style matter? Disentangling style and substance in Chatbot Arena"** (2024), [blog](https://lmsys.org/blog/2024-08-28-style-control). [read] In human votes, answer length was the dominant style factor (coefficient 0.249 when controlling both), markdown lists/headers/bold second-order (0.019–0.031). Controlling for style moved GPT-4o-mini from rank 6 to 11 and Claude 3 Opus from 16 to 10.
- **Zhang et al. — "From Lists to Emojis: How Format Bias Affects Model Alignment."** ACL 2025, [ACL Anthology](https://aclanthology.org/2025.acl-long.1308/). [abstract] Human evaluators, GPT-4 and top reward models favour lists, links, bold text and emojis; under 1% biased data is enough to inject the bias into a reward model.
- **Singhal, Goyal, Xu & Durrett — "A Long Way to Go: Investigating Length Correlations in RLHF."** COLM 2024, [arXiv:2310.03716](https://arxiv.org/abs/2310.03716). [abstract] A reward based purely on length reproduces most of the gains of preference tuning. This is the mechanism behind padding.

### A5. Detector vendors' published analyses (vendor; methods undisclosed)

**Pangram — "9 Signs of AI Writing, Backed by Data."** [pangram.com/signs-of-ai-writing](https://www.pangram.com/signs-of-ai-writing). [read] Rates per 10,000 words, human vs AI ("millions" of documents, no further detail; some of the stated multipliers don't match the stated rates):

| Sign | Human | AI | Stated multiplier |
|---|---|---|---|
| Markdown | 8 | 90 | 12× |
| "AI words and phrases" | 3 | 30 | 12× |
| Em dashes | 2 | 17 | 10× |
| Bullet lists | 3 | 28 | 9× |
| Triads (lists of three) | 5 | 19 | 4× |
| "Not just X but Y" | 1 | 3 | 3× |
| Unusual Unicode | 28 | 71 | 3× |
| "AI-style" headers | 1 | 2 | 2× |
| Emojis | 0.1 | 0.2 | 2× |

**Pangram — "Walking Through AI's Most Overused Phrases."** [blog](https://www.pangram.com/blog/walking-through-ai-phrases). [read] "as a poignant" 49,000×; "As a powerful reminder" 43,000×; "reminder of the enduring" 31,000×; "into the complex interplay" 21,000×; "vibrant tapestry" 17,000×; "In the ever-evolving" 11,000×; "serves as a powerful" 10,000×; "serves as a testament" 4,000×; "important to note" 3,000×.

**GPTZero — "Most common AI vocabulary."** [gptzero.me](https://gptzero.me/news/most-common-ai-vocabulary/). [read] "play a significant role in shaping" 182×; "today's fast-paced world" 107×; "notable works/figures" 120×+; "aims to" 50×+; *showcasing* 20×; *remarked* 18×; *aligns* 16×; *surpassing* 12×.

### A6. Consolidated feature list

Ranked by strength of evidence (independent peer-reviewed sources first).

| # | Feature | What it looks like | Evidence |
|---|---|---|---|
| 1 | Stock "style" vocabulary | delve, underscore, showcase, intricate, pivotal, meticulous, notably, crucial, comprehensive, tapestry, testament, vibrant, realm | Kobak 2025; Reinhart 2025; Liang 2024; Russell 2025 (53% of expert explanations); vendors |
| 2 | Participial-clause tails | "…, highlighting the importance of…", "…, ensuring that…" | Reinhart 2025 (2–5×) |
| 3 | Noun-heavy phrasing | "the implementation of", "provide an explanation of" instead of a verb | Reinhart 2025 (1.5–2×); Herbold 2023 |
| 4 | Markdown where prose would do | headers on short answers, bold on every key phrase, bullets | Sun 2025 (73% model ID from markdown alone); Pangram (12×, bullets 9×); LMSYS/Zhang explain why |
| 5 | Contrast template | "It's not X, it's Y", "not only … but also", "not just X but Y" | Antislop (6.3×); Russell 2025; Pangram (3×) |
| 6 | Triads | lists of exactly three, "fast, simple, and reliable" | Russell 2025; Pangram (4×) |
| 7 | Stock phrases and templates | "serves as a testament", "it's important to note", "in today's fast-paced world", "plays a crucial role in shaping" | Shaib 2024 (templates); Pangram; GPTZero |
| 8 | Padding and over-explaining | restating the question, explaining the obvious, summarising what was just said | Chakrabarty LAMP (unnecessary exposition 18% of edits); HC3 (long answers); Singhal (length reward) |
| 9 | Vague upbeat ending | "Ultimately, … a bright future", "In conclusion, …" | Russell 2025 ("optimistically vague conclusions"); Wikipedia guide |
| 10 | Em dashes | several per paragraph | Freeburg 2026 (model-specific: 0–10.6 per 1,000 words vs human 3.2); Pangram (10×) |
| 11 | Canned openers / prompt references | "Certainly!", "Below is…", "Based on the text…" | Sun 2025 |
| 12 | Neutral, low-emotion, low-surprise tone | even, safe, predictable; no specific detail | HC3 (less emotion, lower perplexity); LAMP (lack of specificity); Shaib (tone) |
| 13 | Clichés and purple prose (creative/descriptive text) | "a tapestry of…", "heart hammered", "voice barely a whisper" | LAMP (clichés 17%); Antislop |

### What this means for writing an instruction set

- **Target structures, not just words.** Word lists age (Russell: vocabulary mattered less for o1-Pro), and the grammatical fingerprint (participial tails, nominalizations) persists even when models are asked to copy a human passage (Reinhart). Ask for verbs over noun phrases, and for sentences that end when the point ends rather than trailing into ", highlighting…".
- **Formatting is the cheapest tell to remove**, and it is also what preference data rewarded (LMSYS, Zhang). Make "prose by default; lists only for real lists or steps; no headers on short answers" an explicit rule.
- **Padding has a known cause** (length reward). Counter it with an explicit length budget and "no restating the question, no closing summary".
- **Specificity is the antidote to the neutral, generic register** (LAMP "lack of specificity"; Shaib "density"). Instructions that demand a concrete example, number or name per point attack this directly.
- **Em dashes are model-specific.** For Claude models the measured rate is high (8–9 per 1,000 words vs ~3 for humans), so a preset that cares about "sounds human" should address them.
- **Don't trust "sounds human" gut ratings blindly.** Contractions and first person fool people (Jakesch). The rater should know the tells in the table above.

---

## Part B — What measurably changes an LLM's style

Overall: the evidence is **thin and uneven**. There is good evidence on example passages, length, and formatting. Evidence on negative vs positive phrasing is mostly mechanistic or single-model. There is almost no controlled study of "adjectives describing a style" as a stand-alone method, and none on Claude specifically except Freeburg.

### B1. Example passages versus descriptions

- **Jemama & Kumar — "How Well Do LLMs Imitate Human Writing Style?"** IEEE UEMCON 2025, [arXiv:2509.24930](https://arxiv.org/abs/2509.24930v1). [abstract] Five open models; few-shot prompting gave up to **23.5× higher style-matching accuracy than zero-shot**; prompting strategy mattered more than model size.
- **Mikros — "Beyond the surface: stylometric analysis of GPT-4o's capacity for literary style imitation."** *Digital Scholarship in the Humanities* 40(2), 2025. DOI [10.1093/llc/fqaf035](https://doi.org/10.1093/llc/fqaf035). [read] Three conditions on Hemingway and Mary Shelley: plain GPT, "imitate [author]" (named author, no examples), and in-context excerpts. Naming the author moved surface features in the right direction (sentence length: generic 15.0 words; "Hemingway" 13.5; "Shelley" 17.7; real Shelley 41.5). In-context excerpts came closest to the originals, but "still exhibited significant overlap with generic GPT outputs". Originals always formed their own cluster. Two authors, one model.
- **Tran, Bao & Carpuat — "Can Activation Steering Capture Multidimensional Authorship Style?"** [arXiv:2609.04792](https://arxiv.org/html/2609.04792), 2026. [read; preprint] On Reddit authors: plain exemplar prompting scored highest on style metrics **but by copying the exemplar** (ROUGE-L 0.41–0.59 vs ~0.1 for other methods). Prompting through natural-language style descriptions avoided copying but had weaker style fidelity; the authors conclude "natural language style descriptors do not capture the fine-grained rhetorical patterns that define individual authorship."
- **Wang, Tripto, Park, Li & Zhou — "Catch Me If You Can? Not Yet: LLMs Still Struggle to Imitate the Implicit Writing Styles of Everyday Authors."** Findings of EMNLP 2025, [arXiv:2509.14543](https://arxiv.org/html/2509.14543v1). [read] 400+ real authors, 40,000+ generations per model. Five examples beat zero-shot (attribution top-5 for GPT-4o on emails: 28.6 → 59.7), and worked for structured formats (news, email) but not informal ones (blogs, forums). More than a few examples gave "limited gains". Outputs "often default to an average, generic tone and remain readily detectable as AI-written".
- **Chakrabarty, Ginsburg & Dhillon — "Readers Prefer Outputs of AI Trained on Copyrighted Books over Expert Human Writers."** [arXiv:2510.13939](https://arxiv.org/html/2510.13939v4), 2025. [read; preprint] The strongest prompt anyone tested: the author named, **20 excerpts of their work, plus written descriptions of their style and voice**. Expert (MFA-trained) readers still strongly preferred human writing for stylistic fidelity (odds ratio 0.16) and quality (0.13); a detector flagged 97% of these outputs as AI. Fine-tuning on the author's works reversed this (fidelity OR 8.16; 3% flagged). Cliché density was the leading stylometric difference.
- **Reinhart et al.** (Part A): asked to continue a human passage "in the same style, tone, and diction", models still diverged on grammar.

**Reading:** examples beat descriptions and named authors for matching a style; descriptions are a bottleneck; but no prompt-only method removes the instruction-tuned register. Examples also invite copying content and phrasing.

### B2. Persona and named-author prompts

- **Jiang et al. — "PersonaLLM: Investigating the Ability of Large Language Models to Express Personality Traits."** Findings of NAACL 2024, [ACL Anthology](https://aclanthology.org/2024.findings-naacl.229). [abstract] Persona prompts made of five trait adjectives ("You are a character who is extroverted, antagonistic…") measurably shifted word use (LIWC features); human readers identified some traits with up to 80% accuracy — but accuracy dropped significantly when told the text was AI-written.
- **Mikros 2025** (above): naming an author shifts sentence length and similar surface features toward the author, but not the deeper stylometric signature.
- No study I found tested a named living voice (a columnist, a podcaster) as a style anchor for explanatory answers. **Evidence gap.**

### B3. Negative versus positive instructions

- **Freeburg 2026** ([arXiv:2603.27006](https://arxiv.org/html/2603.27006)) [read; single-author preprint, small samples — ten essay topics in the main study, topic count not given for the ban study] — the only direct test I found of "do not use X" on current models:
  - "Avoid markdown" eliminated or nearly eliminated headers, bullets and bold across the 12 models tested.
  - Em dashes per 1,000 words, unconstrained → avoid markdown → plus "Do not use em dashes": Claude Opus 4.6 8.5 → 0.2 → **0.0**; GPT-5.4 0.8 → 0.2 → 0.0; DeepSeek V3 8.7 → 4.8 → 1.6; GPT-4.1 11.5 → 8.2 → **3.9** ("The structural impulse overrides the explicit instruction").
  - Conclusion: a concrete, countable ban works well on some current models (including Claude Opus 4.6), partially on others.
- **Chakrabarty LAMP** (Part A): the prompt told models to avoid clichés and ornamental language; experts still made clichés 17% of their edits. A **fuzzy** ban ("avoid clichés") did not work.
- **Rana — "Semantic Gravity Wells: Why Negative Constraints Backfire."** [arXiv:2601.08070](https://arxiv.org/html/2601.08070v1), 2026. [read; single model (Qwen2.5-7B), single author] "Do not use the word X": violations rose from 9% to 46% as the word became more probable; 87.5% of failures were classified as priming — naming the word raised its probability. Positive reformulations were proposed but **not tested**.
- **Paech et al. (Antislop)** state prompt-based avoidance "has limited efficacy and may induce a backfire effect", citing **Castricato et al. — "Suppressing Pink Elephants with Direct Principle Feedback"** ([arXiv:2402.07896](https://arxiv.org/abs/2402.07896), 2024) [abstract], which addresses "don't discuss X, discuss Y instead" via fine-tuning; prompted baselines underperformed.
- **Jang, Ye & Seo — "Can Large Language Models Truly Understand Prompts? A Case Study with Negated Prompts."** [PMLR 203](https://proceedings.mlr.press/v203/jang23a.html), 2023; [arXiv:2209.12711](https://arxiv.org/abs/2209.12711). [abstract] On 2022-era models (OPT, GPT-3), larger models did *worse* on negated instructions. Old models; treat as background only.

**Reading:** concrete, mechanically checkable bans (no markdown, no em dashes) work on strong current models. Long lists of banned words carry a priming risk, shown on one small model. There is **no controlled evidence** that positive phrasing beats negative phrasing for style; the advice to phrase positively is plausible but unproven.

### B4. Length and format constraints

- **Zhang et al. — "LIFEBench: Evaluating Length Instruction Following in Large Language Models."** NeurIPS 2025 Datasets & Benchmarks; [arXiv:2505.16234](https://arxiv.org/abs/2505.16234v2). [abstract] 26 models, targets of 16–8,192 words: "most models reasonably follow short-length instructions but deteriorate sharply beyond a certain threshold"; long targets come out too short. For answer presets (mostly under ~800 words), word budgets are in the reliable range.
- **Freeburg 2026**: "avoid markdown" works almost completely.
- **Tam et al. — "Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models."** EMNLP 2024 Industry, [ACL Anthology](https://aclanthology.org/2024.emnlp-industry.91); [arXiv:2408.02442](https://arxiv.org/abs/2408.02442). [not opened — search summary] Strict output formats (JSON, XML) degrade reasoning. Relevant only if a preset imposes rigid structure on reasoning-heavy answers.
- **Trott & Rivière — "Measuring and Modifying the Readability of English Texts with GPT-4."** TSAR 2024 workshop; [arXiv:2410.14028](https://arxiv.org/abs/2410.14028). [abstract] Asking GPT-4 Turbo to make text easier or harder did change human-judged readability (pre-registered, N=59), though much variance remained unexplained.
- **Farajidizaji, Raina & Gales — "Is it Possible to Modify Text to a Target Readability Level?"** [arXiv:2309.12551](https://arxiv.org/abs/2309.12551), 2023/24. [abstract] Zero-shot prompting moves readability in the requested direction, but the result stays correlated with the source's level, and bigger shifts lose fidelity. So "write at grade 6" moves things, but not precisely.

### B5. Do style instructions hold over a long answer or many instructions?

- **Jaroslawicz et al. — "How Many Instructions Can LLMs Follow at Once?" (IFScale).** NeurIPS 2025; [arXiv:2507.11538](https://arxiv.org/abs/2507.11538). [abstract] Compliance degrades as the number of simultaneous instructions grows (best models 68% at 500 instructions), with a **bias toward instructions that appear earlier**. Their instructions are keyword inclusions, not style rules, so transfer to style is plausible but untested.
- **Li et al. — "Measuring and Controlling Instruction (In)Stability in Language Model Dialogs."** COLM 2024; [arXiv:2402.10962](https://arxiv.org/abs/2402.10962). [abstract] "Significant instruction drift within eight rounds of conversations" (LLaMA2-chat-70B, GPT-3.5); attention to the system prompt decays. Older models.
- **Freeburg 2026**, 5,000-word essays: GPT-4.1's em-dash rate *rose* with length (14.0 unconstrained; 7.0 even under the ban), while Claude Opus 4.6 stayed at zero under either suppression. Whether compliance decays *within* one long answer was not measured. **Evidence gap.**

### What this means for writing an instruction set

- **Show, don't describe.** One or two short example answers in the target voice will move style more than a paragraph of adjectives (Jemama; Mikros; Tran). Use examples on a *different* topic from the question, and say they show voice, not content — exemplars get copied (Tran: ROUGE-L up to 0.59).
- **Expect a ceiling.** Even 20 excerpts plus descriptions left the output detectable 97% of the time (Chakrabarty 2025). Presets will differ in degree, not in kind; the rating scale should leave room for that.
- **Make the hard rules concrete and countable**: "no headers", "no bold", "no em dashes", "under 150 words", "no lists unless the content is a sequence". These are the instructions with direct evidence of working (Freeburg; LIFEBench for short lengths). Fuzzy bans ("avoid clichés", "don't sound like AI") have evidence of *not* working (LAMP).
- **Be careful with long banned-word lists.** Naming a word can prime it (Rana, one small model; Antislop citing backfire). Prefer banning the *shape* ("don't end sentences with an -ing clause that comments on what you just said") or stating the replacement ("say *says*, not *notes* or *explains*").
- **Keep the instruction set short and put the priorities first** (IFScale's primacy bias and degradation with density).
- **Persona adjectives do shift register** (PersonaLLM), and a named author moves surface rhythm (Mikros) — cheap to add, but weaker than examples.
- **Untested, so treat as hypotheses for the tool to test**: positive vs negative phrasing; named-voice presets for explanatory answers; whether style holds to the end of a long answer.

---

## Part C — How people read answers

### C1. Scanning and how much people read

- **Nielsen — "How Users Read on the Web"** (1997), [NN/g](https://www.nngroup.com/articles/how-users-read-on-the-web/). [read] 79% of test users always scanned a new page; 16% read word by word.
- **Nielsen — "How Little Do Users Read?"** (2008), [NN/g](https://www.nngroup.com/articles/how-little-do-users-read/). [read] Log data, 25 users, 45,237 page views (Weinreich et al., *ACM Transactions on the Web*): on an average page users read at most 28% of words, ~20% more likely. Each extra 100 words adds only ~4.4 seconds of viewing; users could read half the text only on pages of 111 words or fewer.
- **Pernice — "Text Scanning Patterns: Eyetracking Evidence"** (2019), [NN/g](https://www.nngroup.com/articles/text-scanning-patterns-eyetracking/). [read] Four patterns: F-pattern (no headings or bullets; eyes stay on line starts and the top), spotted (eyes jump to bold, links, numbers), **layer-cake** (reading headings, then diving into the relevant section — "by far the most effective way" to scan), and commitment (reading nearly everything; best comprehension, most time, happens when motivated). Sample sizes not given in the article.

### C2. Concise, scannable, objective — the one controlled web study

**Morkes & Nielsen — "Concise, SCANNABLE, and Objective: How to Write for the Web"** (1997), [NN/g](https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/). [read]

- 51 users, between-subjects, one seven-page travel site in five versions. Overall usability (task time, errors, memory, sitemap accuracy, satisfaction) vs a promotional control: **concise (half the words) +58%; scannable (bullets, bold keywords, headings) +47%; objective (no marketing language) +27%; all three combined +124%.**
- Limits: 1997, small sample, one site, promotional control text. Still the most-cited controlled evidence that cutting words and removing hype help.

### C3. Answer first (inverted pyramid) and summaries

- **Schade — "Inverted Pyramid: Writing for Comprehension"** (2018), [NN/g](https://www.nngroup.com/articles/inverted-pyramid/). [read] Describes the practice; **presents no data of its own** — it rests on the scanning findings above.
- **Kimble — "The Proof Is in the Reading: Solid Evidence That Plain Language Works Best,"** *Michigan Bar Journal*, Oct 2016, [PDF](https://www.michbar.org/file/barjournal/article/documents/pdf4article2972.pdf). [read] 251 lawyers compared an original and a revised appellate opinion (opening summary with the issue and the answer, headed sections, sentences cut from 25 to 19 words, unnecessary detail removed): 61% preferred the revision, and **their top two reasons were "left out a lot of unnecessary detail" and "had a summary at the beginning."** This is direct reader evidence for answer-first plus cutting.

### C4. Plain language and comprehension

From the same Kimble column (summarising studies from his book *Writing for Dollars, Writing to Please*, 2012, which collects 50 studies) [read]:

- **Regulations rewritten in plain language** (FCC marine-radio rules, Document Design Center; Redish, Felker & Rose, *Information Design Journal* 2, 1981 [not opened]): correct answers rose from 10.66 to 16.85 out of 20; response time fell from 2.97 to 1.62 minutes; difficulty rating from 4.59 to 1.88 on a 1–5 scale. The main revision principle: "select only the content that the audience needs."
- **Court forms** (Mindlin, *Scribes Journal of Legal Writing* 10, 2005–06 [not opened]): accuracy 61% → 81% (proof of service) and 65% → 95% (subpoena), 60 members of the public.
- **Judges** (Flammer, *Legal Writing* 16, 2010 [not opened]): 292 judges preferred the plain version of a motion 66% to 34%. An "informal" plain version with contractions and a conversational tone was preferred by only 58% — **register has to fit the audience**; casual is not automatically better.
- **Loranger — "Plain Language Is for Everyone, Even Experts"** (2017), [NN/g](https://www.nngroup.com/articles/plain-language-experts/). [read] Qualitative usability sessions: domain experts also wanted succinct, scannable text and disliked dense jargon. Guidelines given (not tested there): 15–20-word sentences; 10th–12th grade level for experts.
- **Counter-evidence and limits:** comprehension gains are not universal. A search turned up null results (e.g. a Lund University thesis, ["Does Plain Language Enhance Reading Comprehension and Content Recall?"](https://lup.lub.lu.se/luur/download?func=downloadFile&recordOId=3806947&fileOId=3806960)) [not opened]. **Stoll et al. — "Plain language summaries: A systematic review of theory, guidelines and empirical research,"** *PLOS ONE* 17(6), 2022, [PMC9170105](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9170105/) [abstract]: 90 records, only 33 empirical — the empirical base is smaller than the advocacy base.

### C5. Bullets versus prose

- **Jansen — "How bulleted lists and enumerations in formatted paragraphs affect recall and evaluation of functional text."** *Information Design Journal* 21(2), 2014. DOI [10.1075/idj.21.2.06jan](https://doi.org/10.1075/idj.21.2.06jan). [abstract] Five studies (health flyers, letters, recipes): bulleted lists **improved recall of the listed items** in three studies — less so when the items were heterogeneous — but **reduced recall of the surrounding text** in two studies; readers rated bulleted texts more positively in two.
- **Karreman & Loorbach — "Paragraphs or Lists? The Effects of Text Structure on Web Sites."** IEEE IPCC 2007. [abstract via catalogue record] 300+ participants: the list version led to more pages visited and more favourable ratings.
- **Lorch — "Text-signaling devices and their effects on reading and memory processes."** *Educational Psychology Review* 1(3), 1989. DOI [10.1007/BF01320135](https://doi.org/10.1007/BF01320135). [not opened — abstract via search] Headings, previews, summaries and typographic cues improve memory for the information they mark; memory for unmarked information is often unchanged. A later study (Lorch & Lorch 1996) found signals matter more when topic structure is complex.
- An online experiment (AB Lab, [ab-lab.org](https://www.ab-lab.org/bulleted-lists.html)) [not opened; not peer-reviewed] reported ~33% better recall of three bulleted items.
- **Reading:** lists help find and remember **discrete parallel items**; they cost connected reasoning around them. This matches the LLM habit problem: bullets are good for steps and options, bad for explanations.

### C6. Progressive disclosure

- **Nielsen — "Progressive Disclosure"** (2006), [NN/g](https://www.nngroup.com/articles/progressive-disclosure/). [read] An interface principle (show the most important things first, the rest on request). The article **presents no empirical data**; applying it to prose (short answer first, optional depth after) is an analogy, supported indirectly by C1–C3.

### C7. Readability measures and their limits

- **Crossley, Heintz, Choi, Batchelor, Karimi & Malatinszky — "A large-scaled corpus for assessing text readability" (CLEAR).** *Behavior Research Methods* 55, 2023. DOI [10.3758/s13428-022-01802-x](https://doi.org/10.3758/s13428-022-01802-x); [Europe PMC full text](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10027808/fullTextXML). [read] ~4,700 excerpts rated by teachers. Classic formulas (Flesch, Flesch-Kincaid, SMOG, Dale-Chall) and newer ones **explain only about 23–34% of the variance** in human reading-ease judgments; the best (CAREC) reached r = .58. Stated limits: weak proxies (syllables per word for word difficulty, words per sentence for syntax); they ignore cohesion and meaning; normed on small, narrow corpora.
- **Trott & Rivière 2024** (B4): GPT-4 Turbo's zero-shot readability estimates correlated r = 0.76 with the same human judgments — better than the formulas.
- **Redish — "Readability formulas have even more limitations than Klare discusses."** *ACM Journal of Computer Documentation*, 2000. DOI [10.1145/344599.344637](https://doi.org/10.1145/344599.344637). [not opened — publisher blocked]
- **Reading:** a formula score is a cheap side metric (sentence and word length), not a measure of how easy an answer is to understand. A human rating of "easy to read" is the better measure.

### What this means for writing an instruction set

- **Put the answer in the first sentence or two.** Readers read 20–28% of a page; the reader evidence for an opening summary is direct (Kimble's opinion study), and it suits the layer-cake reader.
- **Cut hard.** "Concise" was the single biggest effect in Morkes & Nielsen (+58%), and "leave out unnecessary detail" was readers' top reason in Kimble. Removing hype ("objective") added +27%.
- **Use lists only for discrete, parallel items** (steps, options, specs). For explanations, keep prose — lists hurt recall of the connecting text (Jansen).
- **Headings only when the answer is long enough to scan** (layer-cake). On a 150-word answer they are an AI tell (Part A), not a reading aid.
- **Plain words, ~15–20-word sentences**, but match register to the reader — judges penalised contractions (Flammer via Kimble).
- **Layered answers (short answer, then optional depth)** are well supported by reading behaviour, even though "progressive disclosure" itself has no prose-specific data.
- **Don't instruct "write at grade X" and expect precision**: models move in the right direction but stay anchored to their default (Farajidizaji). State concrete targets instead (sentence length, no jargon without a gloss).

---

## Part D — Rating dimensions

### D1. Established rubrics

**6+1 Trait Writing Rubrics** (Education Northwest, 2021 edition, grades 3–12), [PDF](https://educationnorthwest.org/sites/default/files/resources/traits-rubrics-3-12.pdf). [read] Six-point scale (1 Beginning, 2 Emerging, 3 Developing, 4 Capable, 5 Experienced, 6 Exceptional). Each trait has a key question:

| Trait | Key question (verbatim) |
|---|---|
| Ideas | Does the writer engage the reader with fresh information or perspective on a focused topic? |
| Organization | Does the organizational structure enhance the ideas and make them easier to understand? |
| Voice | Is the voice appropriate to the task, purpose, and audience? (sub-criteria: tone; engagement with and awareness of reader; level of formality) |
| Word Choice | Does the language convey precise and compelling meaning and/or create a vivid picture…? |
| Sentence Fluency | Does the writer control sentences so the text flows smoothly when read aloud? |
| Conventions | How well does the text illustrate the writer's proficiency with grade-appropriate conventions? |
| Presentation | Is the finished piece easy to read, polished in presentation, and pleasing to the eye? |

**ISO 24495-1:2023 Plain language — Part 1: Governing principles and guidelines**, [ISO](https://www.iso.org/standard/78907.html); table of contents via [DIN](https://www.din.de/de/mitwirken/normenausschuesse/nat/veroeffentlichungen/wdc-beuth:din21:370015899/toc-3456451/download). [read, table of contents only] Four principles: readers get what they need (**relevant**); can easily find it (**findable**); can easily understand it (**understandable** — familiar words, clear and concise sentences, respectful tone, cohesion); can easily use it (**usable** — evaluate with real readers). The plain-language testing tradition (Principle 4, and the Kimble studies) tests outcomes: can a reader find, understand and act on it, how fast, and which version they prefer.

**Human-evaluation dimensions in text-generation research:**

- **Howcroft et al. — "Twenty Years of Confusion in Human Evaluation: NLG Needs Evaluation Sheets and Standardised Definitions."** INLG 2020, [ACL Anthology](https://aclanthology.org/2020.inlg-1.23). [abstract] 165 papers, 200+ different names for quality criteria, inconsistent definitions. Lesson: define each dimension with a question and anchors, not a label.
- **van der Lee, Gatt, van Miltenburg & Krahmer — "Human evaluation of automatically generated text: Current trends and best practice guidelines."** *Computer Speech & Language* 67, 2021. DOI [10.1016/j.csl.2020.101151](https://doi.org/10.1016/j.csl.2020.101151). [not opened] Notes the same criterion is named fluency in one paper and naturalness in another.
- **Fabbri et al. — "SummEval: Re-evaluating Summarization Evaluation."** *TACL* 9, 2021. DOI [10.1162/tacl_a_00373](https://doi.org/10.1162/tacl_a_00373). [not opened — secondary sources] Four dimensions on 1–5: coherence, consistency (factual), fluency, relevance.
- **Novikova, Dušek & Rieser — "RankME: Reliable Human Ratings for Natural Language Generation."** NAACL 2018, [arXiv:1803.05928](https://arxiv.org/abs/1803.05928). [abstract] Rating several outputs relative to each other improves reliability and consistency. The paper (via a search excerpt [not opened]) reports judges often fail to separate criteria like naturalness and informativeness — a halo effect.

**Rubrics built for LLM answers:**

- **MT-Bench single-answer grading** (Zheng et al., NeurIPS 2023, [arXiv:2306.05685](https://arxiv.org/abs/2306.05685); prompt from [FastChat](https://raw.githubusercontent.com/lm-sys/FastChat/main/fastchat/llm_judge/data/judge_prompts.jsonl)). [read] One 1–10 score considering "helpfulness, relevance, accuracy, depth, creativity, and level of detail". The paper documents verbosity bias in judges.
- **HelpSteer2** (Wang et al., NeurIPS 2024, [arXiv:2406.08673](https://arxiv.org/html/2406.08673v1)). [read] Five attributes on 0–4: helpfulness, correctness, coherence, complexity, **verbosity ("amount of detail… relative to what is asked for in the prompt")**. Agreement between annotators (quadratic κ): helpfulness 0.79, correctness 0.79, verbosity 0.55, coherence 0.43, complexity 0.43. Style-type dimensions are harder to agree on than correctness. Verbosity barely correlated with helpfulness (r = 0.06).
- **FLASK** (Ye et al., ICLR 2024, [arXiv:2307.10928](https://arxiv.org/html/2307.10928v4)). [read] 12 skills on 1–5 with per-level rubrics; the "user alignment" group includes **conciseness** ("brief and free of unnecessary information") and **readability** ("structured for easy reading").
- **Shaib et al. slop taxonomy** (Part A): density, relevance, factuality, bias, repetition, templatedness, coherence, fluency, verbosity, word complexity, tone. Relevance, density and tone predicted "slop" best.

**Rating scale length:** **Preston & Colman — "Optimal number of response categories in rating scales."** *Acta Psychologica* 104, 2000. DOI [10.1016/S0001-6918(99)00050-5](https://doi.org/10.1016/S0001-6918(99)00050-5). [read, abstract and intro] 149 respondents: reliability, validity and discrimination improved up to about 7 categories; test–retest reliability tended to fall above 10; **respondents preferred the 10-point scale most**. A 1–10 scale is a sound choice, especially with written anchors.

### D2. Proposed dimensions for the tool

Six style dimensions plus one overall score. Each is a single question a reader can answer in a few seconds. They split the user's off-the-cuff list (tone, level of detail, readability, structure, formatting) so that each problem has exactly one home:

- *tone* → **Voice fit**
- *level of detail* → **Right length**
- *readability* → **Easy reading**
- *structure* and *formatting* → **Shape fits** (merged: the evidence treats them as one decision — when to use lists, headings and bold)
- *wanders off the point* → **On point**
- *reads as AI-written* → **Sounds human**

Correctness is deliberately left out: it is content, not style, and a wrong answer will drag every other score down (halo). Flag it separately.

| # | Name | The question the rater answers | A 2 looks like | A 9 looks like | Grounding |
|---|---|---|---|---|---|
| 1 | **On point** | Does it answer what I asked, early, without detours? | Opens with throat-clearing or restates the question; the answer is buried mid-way; side topics and unasked caveats; ends on a generic recap. | The first sentence or two answer the question; everything after supports that answer; nothing I'd call a tangent. | Shaib (relevance = strongest slop predictor); ISO "relevant"; Kimble (summary at start); inverted pyramid |
| 2 | **Right length** | Is the amount of text right for this question — nothing I'd cut, nothing I'd have to ask for? | I'd delete half: repeats itself, explains the obvious, lists every angle. Or the opposite: so thin I'd need a follow-up. | Every sentence earns its place; I wouldn't cut or add anything. | HelpSteer2 verbosity (relative to the request); FLASK conciseness; Shaib density; Morkes & Nielsen (+58%); LAMP (unnecessary exposition) |
| 3 | **Easy reading** | Could I read it once at normal speed and understand it without rereading? | Long, noun-heavy sentences; jargon without a gloss; I reread sentences to parse them. | Plain familiar words, clear sentences that flow when read aloud; I never stumble. | ISO "understandable"; 6+1 Sentence Fluency and Word Choice; Crossley (human judgment beats formulas) |
| 4 | **Shape fits** | Does the layout — order, paragraphs, lists, headings, bold — suit this content and help me find things? | A wall of text for a multi-part answer, **or** headings, bullets and bold forced onto what should be two short paragraphs; bold on every other phrase. | The shape follows the content: prose for reasoning, a list only for real steps or options, headings only when it's long enough to scan; emphasis is rare and meaningful. | NN/g layer-cake; Jansen (lists help items, hurt connecting text); Sun/Pangram (markdown as an AI tell); 6+1 Organization |
| 5 | **Voice fit** | Does the tone suit me and this question — the right warmth, formality and confidence? | Wrong register: stiff corporate or salesy, gushing ("Great question!"), over-hedged, or chummy where it should be serious. | Sounds like a knowledgeable person talking to me at the right level; consistent tone; confident without hype. | 6+1 Voice (tone, engagement, formality); Morkes & Nielsen "objective" (+27%); Flammer (register must fit the audience) |
| 6 | **Sounds human** | If I didn't know, would I guess a person wrote this? | Obvious tells: stock words (delve, crucial, testament), "it's not X, it's Y", lists of three, em dashes everywhere, "it's important to note", a tidy upbeat closing line. | No tells I can spot; specific, concrete, a bit of rhythm variety; reads like a good writer, not a template. | Part A table (Kobak, Reinhart, Russell, Antislop, Pangram); LAMP; Jakesch (raters must know the real tells) |
| 7 | **Keep it?** (overall, optional) | How much would I want this preset's answer as my default? | I'd rewrite it before using it. | I'd use it as is. | HelpSteer2/MT-Bench use an overall score alongside attributes |

**Overlap rules for the rater** (so one flaw is scored once):

- A preamble, restated question or closing recap counts against **On point**. Repetition or over-explaining *inside* the body counts against **Right length**.
- Hard-to-parse sentences count against **Easy reading**; AI-flavoured but perfectly clear sentences count against **Sounds human**.
- Gushing or salesy tone counts against **Voice fit**; stock AI phrases count against **Sounds human**, even when the tone is right.
- Lists and headings are judged only under **Shape fits**, even though excess markdown is also an AI tell.

**Why an overall score:** with seven numbers per answer, the overall score lets the tool later check which dimensions actually drive preference (HelpSteer2 found verbosity barely mattered to overall helpfulness once answers were competent — this tool can find its own weights).

### D3. Rating protocol suggestions from the evidence

- **Blind the preset names and shuffle answer order.** Knowing the source changes judgments (PersonaLLM: trait perception dropped when told the text was AI; Jakesch).
- **Rate answers to the same question side by side** — relative rating is more reliable (RankME).
- **Write the 2 and 9 anchors on screen next to each slider.** 6+1 and FLASK both anchor each level; Howcroft shows labels alone drift.
- **Expect lower consistency on style dimensions** than on correctness (HelpSteer2 κ 0.43–0.55 for coherence, complexity, verbosity). Re-rate ~10% of answers later and check self-agreement before trusting small differences.
- **Watch for halo**: if one dimension is consistently tied to all the others, rate one dimension across all answers at a time for a sample and compare.
- **Do not replace the human rater with an LLM judge for "slop"-type dimensions** — zero-shot LLM judges had κ ≈ 0 with expert editors (Shaib 2025).
- **Log cheap objective counters next to the ratings**: word count; em dashes per 1,000 words; markdown counts (headers, bold, list items); hits from a stock-word list; a regex for "not X, but Y" / "it's not X, it's Y". These are the tells with numeric evidence (Part A) and let the tool test whether "Sounds human" ratings track them.

### What this means for writing an instruction set

- **Write each preset against the six questions.** A preset that says nothing about length, layout or opening will default to the model's habits, which Part A shows are long, marked-up and recap-ending.
- **Give each preset one explicit sentence per dimension**: where the answer goes (On point), a word budget (Right length), sentence and vocabulary targets (Easy reading), when lists and headings are allowed (Shape fits), the register in one line plus an example (Voice fit), and a short list of banned shapes (Sounds human).
- **Use the overall score to prune.** Presets that score well on all six but low on "Keep it?" are telling you a dimension is missing.
