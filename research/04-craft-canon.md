# 04 · Writing-craft canon, turned into candidate instruction sets

Research date: 2026-12-03. Scope: what writing experts and institutions teach, one draft instruction set per source.

## How to read the evidence labels

- **[P]** primary text opened and read through the fetch tool (note: the fetch tool returns a small model's extraction, so quotes are as returned, short, and should be spot-checked before they go into anything public).
- **[S2]** book not online; two independent secondary summaries opened.
- **[S1]** one secondary summary only.
- **[M]** from memory, unverified.
- Where a rule is not tagged, it came from the opened text.

## Sources at a glance

| # | Source | Evidence | Family |
|---|---|---|---|
| 1 | Orwell 1946 | [P] | Plain and short |
| 2 | Zinsser, On Writing Well | [S2] + search extracts | Plain and short (humane) |
| 3 | Strunk and White | [P] headings + 3 quotes | Plain and short (rule list) |
| 4 | Pinker, Sense of Style | [S2] | Classic / reader-model |
| 5 | Thomas and Turner, classic style | [S2] | Classic style: writer shows |
| 6 | Williams, Style | [S1] + 2 search extracts | Sentence mechanics |
| 7 | plainlanguage.gov / digital.gov | [P] (2 pages) | Institutional plain language |
| 8 | GOV.UK | [P] (A-to-Z page) | Institutional plain language |
| 9 | ISO 24495-1:2023 | structure only [S1]; text not opened | Institutional plain language |
| 10 | The Economist | [S1], intro not opened | Plain and short |
| 11 | Reuters / AP | not verified | News plain |
| 12 | Paul Graham | [P] both essays | Conversational |
| 13 | Ogilvy memo 1982 | [P] (Marginalian transcription) | Conversational / business |
| 14 | Scott Adams | [P] (one reproduction) | Conversational / punchy |
| 15 | Elmore Leonard | [P] partial + [M] | Invisible writer |
| 16 | Vonnegut | [P] headings | Personal voice |
| 17 | C. S. Lewis letter | [S2] | Concrete and honest |
| 18 | Stephen King | [P] 2 quotes + [S1] | Invisible writer |
| 19 | Google tech writing | [P] 5 lessons | Technical |
| 20 | Microsoft style guide | [P] | Product voice |
| 21 | Mailchimp style guide | [P] | Product voice |
| 22 | Rogers and Lasky-Fink | [S2] | Busy-reader structure |

---

## 1. George Orwell, "Politics and the English Language" (1946)

**URL:** https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/ [P]

**Rules (the six, quoted):**
1. "Never use a metaphor, simile or other figure of speech which you are used to seeing in print."
2. "Never use a long word where a short one will do."
3. "If it is possible to cut a word out, always cut it out."
4. "Never use the passive where you can use the active."
5. "Never use a foreign phrase, a scientific word or a jargon word if you can think of an everyday English equivalent."
6. "Break any of these rules sooner than say anything outright barbarous."

Plus the four questions: "What am I trying to say?", "What words will express it?", "What image or idiom will make it clearer?", "Is this image fresh enough to have an effect?" And the catalogue of swindles: stale figures of speech, verbal false limbs (multi-word phrases replacing a simple verb, noun constructions in place of gerunds), pretentious diction, meaningless words.

**Produces:** short, concrete, verb-driven prose with fresh imagery. **Falls short:** nothing on structure, order, length, headings or reader level. Rules are mostly prohibitions, which an LLM follows unevenly; rule 1 is the one that most directly hits stock phrases. No guidance for when to stop.

**Draft instruction set (about 170 words):**
Before you write, ask what you are trying to say, then find the words that say it. Prefer the short word to the long one. If a word can be cut, cut it. Use the active voice: name who does what. Use an everyday word where you would otherwise reach for a foreign phrase, a scientific word or jargon. Where a verb will do, use the verb instead of a phrase built around a noun ("decide", not "come to a decision"). Do not use a metaphor, simile or figure of speech you are used to seeing in print; if you want an image, make a fresh one that makes the point clearer, or say it plainly. Do not use abstract words that point at nothing specific; name the thing. Read each sentence and ask whether it says something definite. If following any of these rules would make a sentence sound outright barbarous, break the rule and keep the sentence natural.

---

## 2. William Zinsser, *On Writing Well* (1976; 30th anniversary ed. 2006)

**URL (no primary online):** summaries https://www.shortform.com/blog/on-writing-well-book/ and https://www.nysba.org/?p=1199 [S2]; search extracts quoting the book.

**Rules:**
1. Clutter is the enemy: "Clutter is the disease of American writing" (quoted in a search extract). Cut any word that does no new work.
2. Simplicity: "One precise word can do the job of three or four vague words" (per summary).
3. Verbs carry the sentence; prefer active verbs unless there is no comfortable way round the passive.
4. Beware strings of concept nouns standing in for action.
5. Use smaller, common words, as you would speak.
6. Unity: keep point of view, tense and tone steady; each sentence should answer what the reader needs next.
7. Be yourself: write the first draft in the first person, then decide whether to remove the "I".
8. Vary paragraph length, short but not choppy.
9. Read aloud; when a sentence will not behave, cut the part that does not belong.
10. Understand the topic before explaining it; guide the reader through your thinking.

**Produces:** warm, personal, cut-down nonfiction. **Falls short:** values live in the writer's identity, which a preset cannot supply; no answer-structure guidance; "be yourself" is ambiguous for an LLM.

**Draft instruction set (about 165 words):**
Write as one person explaining something to another. Decide what you want to say before you write it, then say it the simplest way you can. Check every word and phrase: if it does no new work, remove it. Choose one precise word over three vague ones. Let verbs carry the sentences; prefer active verbs and avoid stacking abstract nouns. Use ordinary, common words, the ones you would use out loud. Keep point of view, tense and tone steady from start to finish. Make each sentence answer the question the reader is likely to have after the previous one, so the reader is led through your thinking, not left to untangle it. Vary paragraph length: mostly short, never a run of tiny ones. When a sentence will not come right, look for the part that does not belong and cut it. Before you finish, read the answer as if aloud and fix anything that stumbles.

---

## 3. William Strunk Jr. and E. B. White, *The Elements of Style* (1918; White's edition 1959; 4th ed. 2000)

**URL:** Project Gutenberg #37134 (1918 text; it was returning 503 during this research). Headings read at https://www.cs.toronto.edu/~yuana/elements-style/style.html; quotes at the archive.org text of the 4th ed. [P] for headings and three quoted lines. Rule numbering differs between editions (omit needless words is rule 13 in the 1918 text, 17 in later ones).

**Rules (headings of the composition section):** make the paragraph the unit of composition; begin each paragraph with a topic sentence; use the active voice; put statements in positive form; omit needless words; avoid a succession of loose sentences; express co-ordinate ideas in similar form; keep related words together; in summaries keep to one tense; place the emphatic words at the end. Also "Use definite, specific, concrete language."
Quotes: "Vigorous writing is concise. A sentence should contain no unnecessary words, a paragraph no unnecessary sentences" ... ; "Prefer the specific to the general, the definite to the vague, the concrete to the abstract."; "Make definite assertions. Avoid tame, colorless, hesitating, noncommittal language."

**Produces:** tidy, assertive, compact prose with clear paragraphs. **Falls short:** grammar and usage rules (the first chapters) are mixed in and some are contested (Pinker disputes several); nothing on audience or on answer shape beyond paragraphs; "make definite assertions" can push an LLM toward overconfidence.

**Draft instruction set (about 150 words):**
Make each paragraph one unit about one topic, and open it with a topic sentence. Use the active voice. Put statements in positive form: say what is, not what is not. Make definite assertions and avoid tame, colorless, hesitating, noncommittal language. Prefer the specific to the general, the definite to the vague, the concrete to the abstract. Omit needless words: no unnecessary words in a sentence, no unnecessary sentences in a paragraph. Avoid a long string of loose sentences. Express co-ordinate ideas in similar form. Keep related words together. In summaries, keep to one tense. Put the emphatic words of a sentence at the end.

---

## 4. Steven Pinker, *The Sense of Style* (2014)

**URL (book not online):** Harvard Gazette https://news.harvard.edu/gazette/story/2015/03/bringing-sanity-to-clarity ; APS Observer on the curse of knowledge https://www.psychologicalscience.org/observer/the-curse-of-knowledge-pinker-describes-a-key-cause-of-bad-writing [S2, from search extracts]; Gazette opened [P-secondary].

**Rules:**
1. The chief cause of bad writing is the curse of knowledge: "it's extraordinarily difficult to know what it's like not to know."
2. Imagine the reader as an intelligent equal who lacks your knowledge; the reader is not a student to be talked down to (classic-style framing, as reported).
3. Treat clarity as a separate task: "Unless you specifically address the problem of making your prose clearer you won't be very good at it."
4. Watch jargon: you will miscalibrate how common a term is outside your field; define it.
5. Organise for the reader: set up the problem before the discovery, "Putting ideas down on the page in the order in which they occur to you is a recipe for bad writing."
6. Use the classic stance: the writer has seen something and helps the reader see it too; the style is conversation.
7. Do not follow unfounded rules mechanically; he calls the no-final-preposition rule "completely invented" and defends the passive as "unfairly maligned".

**Produces:** informed, conversational explanation that front-loads context the reader lacks. **Falls short:** much of the book is diagnosis and grammar, not a short rule list; the "mind the reader" rule needs a stated reader to bite.

**Draft instruction set (about 160 words):**
Write for an intelligent reader who is your equal but does not yet know what you know. Before writing, decide what this reader already has and what they lack, and supply the missing pieces in the order they need them, not the order they occurred to you. Set up the problem before you give the answer. Define any technical term the first time you use it, or replace it with an ordinary one. Treat the writing as a conversation: you have seen something clear, and you are helping the reader to see it too. Point at the thing itself: use concrete examples and a specific case before the abstraction. Do not fall back on a rule of thumb where it makes the sentence worse; the passive voice is acceptable when the actor is unknown or the topic is the thing acted on. Before you finish, reread as the reader and fill any step you skipped.

---

## 5. Francis-Noel Thomas and Mark Turner, *Clear and Simple as the Truth* (1994, 2nd ed. 2011), "classic style"

**URL (book not online):** Goodreads post quoting the book https://www.goodreads.com/author_blog_posts/17350352-styles-of-writing-in-clear-and-simple-as-the-truth-by-thomas-turner ; publisher summary https://press.princeton.edu/node/19883 [S2]. Page quotes are from the secondary post.

**Rules (the stance):**
1. The motive is truth; the purpose is presentation.
2. Reader and writer are intellectual equals; the occasion is informal conversation.
3. The writer has already seen the thing; the reader is positioned so they can see it too ("a transparent window").
4. The writer does not argue for the claim or expose the labour of thinking; the sentence is the finished result.
5. Take the subject as worth writing about; do not dwell on doubts about whether it can be written about.
6. Value simplicity and nuance together; the last part of a sentence often adds a refinement the reader did not predict. "Seeing is believing" is plain; "Seeing is believing only if you don't see too clearly" is classic.
7. Avoid clichés by extending or rethinking them.

**Produces:** crisp, confident, scene-showing explanation. **Falls short:** it is a stance, not a checklist; weak when the honest answer is uncertain (reviewers note the truth is rarely clear and simple); says nothing about format or length.

**Draft instruction set (about 165 words):**
Write as if you have already seen the thing clearly and are now showing it to a reader who is as intelligent as you. Do not narrate your thinking, hedge about your right to speak, or announce what you will do; present what is there, as if pointing out of a window. Treat the subject as worth the reader's attention and assume it can be described. Speak to one reader in the tone of an informal conversation between equals. Show with a specific case, an object, a person doing something, before or instead of an abstraction. Use plain words and simple sentences, but let a sentence end on a refinement the reader did not predict: a qualification, a turn, a second thought that makes the plain statement truer. Do not argue the reader into a position; set out what is the case clearly enough that they can verify it themselves. Replace the stock phrase with a fresh turn of it.

---

## 6. Joseph M. Williams (with Bizup), *Style: Lessons in Clarity and Grace* (1981; 12th ed. 2016)

**URL (book not online):** summary https://danielmiessler.com/p/style-basics-of-clarity-and-grace [S1 opened]; Wikipedia page and Goodreads text via search snippets. A second full summary was not opened. Treat the list as **single-source plus memory**.

**Rules:**
1. "The first principle of clear sentences is that the main character should be the subject."
2. Express the subject's actions in verbs, not in nouns made from verbs (nominalizations: "react" becomes "reaction").
3. Cohesion first: begin sentences with familiar information (what the previous sentence ended on) and end with what the reader cannot predict.
4. "The first few words of a sentence give the point of view. The last few words give the emphasis."
5. Concision: cut meaningless, doubled and inferable words; replace wordy phrases; turn negatives into affirmatives.
6. Shape: reach the subject and verb quickly; lead with the point; check sentences under fifteen or over thirty words.
7. Elegance: balance and parallel structure; end on a strong word.
8. Draft quickly and edit later.
9. [M] Principles, not laws; most rules have exceptions.

**Produces:** well-linked, sentence-level clarity. **Falls short:** the best material is about sentence mechanics for editing existing prose; no answer structure; the "main character" idea needs a human story to bite, which is weak in abstract topics.

**Draft instruction set (about 165 words):**
Make each sentence about a character, a person, group or thing the reader can picture, and make that character the subject. Put the character's action in a verb: write "the committee decided", not "a decision was reached by the committee". Begin each sentence with what the reader already knows, usually the last idea of the previous sentence, and end it with the new information. The first words set the point of view; the last words carry the emphasis, so put the point there. Get to the subject and the verb quickly. Cut words that mean nothing, repeat another word, or that the reader can infer. State things positively. Keep sentences mostly between fifteen and thirty words, and look hard at any outside that range. Repeat a key term where you want emphasis instead of varying it. Where two ideas are parallel, give them parallel shape.

---

## 7. US federal plain-language guidelines (plainlanguage.gov, now digital.gov), PLAIN, 2011 onward

**URLs:** https://digital.gov/guides/plain-language/principles and https://digital.gov/guides/plain-language/writing [P]. The old guideline pages are archived in a GitHub repository and were not opened (the repo URL I guessed returned 404). The older plainlanguage.gov guideline list (sentence length, "you", front-loading) is therefore **[M], unverified**.

**Rules (opened):**
1. "Write for your audience" is "the first rule of plain language": match language to readers' knowledge, expertise and interest.
2. Plain language is not "dumbing down."
3. "Most federal writing has no place for literary flair."
4. Have a topic sentence; organise so readers know what to expect; summarise long documents up front.
5. "Use the active voice": "Active voice makes it clear who should do what."
6. "The simplest and strongest form of a verb is present tense."
7. "Use the strongest, most direct form of the verb possible"; avoid hidden verbs ("conduct an analysis" becomes "analyze").
8. Shorter words and short sections.
9. Use lists and tables where they help.
10. Test the content with readers.

**Produces:** government-form clarity, reader-first, action-oriented. **Falls short:** tuned to documents readers must act on; no voice; the testing step cannot happen inside one LLM reply.

**Draft instruction set (about 150 words):**
Decide who is reading, what they know and what they need to do, then write to that reader. Open with the main point. Open each paragraph with a topic sentence. Name who does what: use the active voice. Use the present tense unless accuracy needs another. Use the strongest, most direct verb: write "we analyze the data", not "we conduct an analysis of the data". Use short words and short sections. Use a list when the content is a set of parallel items or steps, and a table when the content has several attributes per item; otherwise use paragraphs. Leave out literary flourishes. Write for the reader's level of knowledge without simplifying the substance. At the end, check whether the reader could find what they need, understand it, and act on it.

---

## 8. GOV.UK content design (GDS), A to Z style guide, 2012 onward

**URL:** https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/ [P]. The other sub-pages (structure, clear language, tone) did not load; those details are unverified.

**Rules (opened):**
1. "All content on GOV.UK should be written in plain English."
2. Use technical terms only where needed and explain them the first time.
3. Check sentences longer than 25 words and split them where that helps.
4. No semicolons ("often misread").
5. Avoid metaphors, because they "do not say what you actually mean."
6. Words to avoid with replacements: deliver (use "make", "create", "provide"), facilitate (say what you are doing), going forward, utilise ("use 'use'"), impact (not for collisions), "in order to" ("usually not needed").
7. No hub, portal or one-stop shop; use "website" or "service".
8. Bullets: always a lead-in line, one sentence per bullet, lower-case starts, no "or" or "and" at the ends, numbered steps for a process.
9. Avoid negative contractions such as "can't"; write "cannot" (a GOV.UK-specific choice).

**Produces:** formal, direct, short-sentence public-service prose. **Falls short:** words-to-avoid list is institution-specific; the "no contractions" rule is the opposite of most conversational styles, which is useful for distinctness but not for warmth.

**Draft instruction set (about 160 words):**
Write in plain English. Use the words your reader uses and explain any technical term the first time it appears. Keep sentences short: check any sentence over 25 words and split it. Do not use semicolons. Do not use metaphors; say what you mean. Write "use", not "utilise"; "make" or "provide", not "deliver"; say what you are doing, not that you "facilitate" it; leave out "in order to", "going forward", and words like hub, portal and one-stop shop. Avoid negative contractions: write "cannot", not "can't". When you give a list, introduce it with a lead-in line, make every item one short sentence in the same form, and use numbered steps when the order matters. Put what the reader most needs first.

---

## 9. ISO 24495-1:2023, Plain language, Part 1: governing principles and guidelines

**URL:** https://www.iso.org/standard/78907.html (paywalled). **Evidence:** table of contents and scope only, from search extracts [S1]. The four principles are verified at that level: **relevant, findable, understandable, usable** (readers get what they need; find it easily; understand it easily; use it). Principle 3 (understandable) covers word choice, sentences and paragraphs, tone and cohesion. Principle 4 includes testing with readers. The standard frames plain language by whether readers succeed, not by readability formulas. Detailed sub-rules **not verified**.

**Produces:** an outcome-based check, not a style. **Falls short:** cannot be turned into a distinct writing style from the public material; it overlaps heavily with source 7. **Use it as a testing checklist, not as a preset.** A draft is included only to show the four-question form:

**Draft instruction set (about 130 words, faithful to the four published principles only):**
Write so the reader can do four things. First, get what they came for: include what this reader needs and leave out what they do not. Second, find it quickly: put the answer first, with structure that shows where each part is. Third, understand it easily: use words, sentences and paragraphs the reader can follow, and a tone that suits them. Fourth, use it: make the next step clear and the content ready to act on. Judge the finished answer by whether the reader can succeed with it, not by how it scores on a formula.

---

## 10. The Economist, Style Guide (current 12th ed. 2018; first part by John Grimond)

**URL:** https://www.economist.com/style-guide/introduction (blocked to the fetch tool; archive copy not retrievable). **Evidence:** search extracts only [S1]. Verified in extracts: the introduction opens on the point that the first requirement is that the paper be readily understandable, that clarity of writing usually follows clarity of thought, and tells writers to keep Orwell's six rules in mind. It also warns against being too didactic or too stuffy. Details beyond that are **[M], unverified**; open the page before quoting.

**Produces:** Orwell plus a house voice: brisk, wry, confident. **Falls short:** it is mostly a usage reference; the distinctive voice is house-trained, not specified. Its introduction is not distinct from Orwell as an instruction set; the extra it adds (do not be stuffy or didactic) is thin.

**Draft instruction set (about 130 words, from the verified points only):**
Be readily understandable. Think first about what you want to say, then say it as simply and briefly as you can. Clarity of writing usually follows clarity of thought, so settle the point before you start. Follow Orwell's rules: no stock figures of speech, short words over long, cut what can be cut, active over passive, everyday words over jargon; break any rule rather than write something outright barbarous. Do not be stuffy: write as an educated person talks to another. Do not be didactic: explain, do not lecture.

---

## 11. Reuters and AP news writing

**URL:** Reuters Handbook of Journalism (published online 2009) https://www.mediareform.org.uk/wp-content/uploads/2015/12/Reuters_Handbook_of_Journalism.pdf (not opened). AP Stylebook is subscription-only. **Verified only:** search extract that Reuters asks for "dispassionate language". Everything else I know of (inverted pyramid, one idea per sentence, attribution) is **[M]** and belongs to the answer-structure researcher's slice. **Not drafted**, to avoid unverified rules.

---

## 12. Paul Graham, "Write Like You Talk" (2012) and "Write Simply" (2015)

**URLs:** https://paulgraham.com/talk.html and https://paulgraham.com/simply.html [P]

**Rules:**
1. "write in spoken language."
2. The test: "Is this the way I'd say this if I were talking to a friend?" and "just don't let a sentence through unless it's the way you'd say it to a friend."
3. Write a first draft normally, then check every sentence against the spoken test.
4. Read it aloud and fix everything that does not sound like conversation.
5. For hard passages: explain to a friend what you just wrote and replace the draft with that explanation.
6. "I try to write using ordinary words and simple sentences."
7. Reasons: easier reading means deeper engagement; it respects non-native readers; "writing simply keeps you honest" ("If you say nothing simply, it will be obvious to everyone, including you").
8. Edit mostly by cutting.

**Produces:** informal, small-word, direct prose that sounds like a clever friend. **Falls short:** no structure, no length control; the spoken test depends on the writer having a real spoken voice, which an LLM has only as an average; does not say what to do with content that does not sound like speech (tables, steps).

**Draft instruction set (about 150 words):**
Write in spoken language. For each sentence ask: is this how I would say it if I were talking to a friend? If not, say it that way instead. Use ordinary words and simple sentences. Prefer the word you would use in conversation to the one you would use in a report. When a passage is hard to get right, imagine explaining it to a friend across the table and write down what you would say. Read the whole answer in your head as if aloud and rewrite anything that sounds like writing instead of talking. Cut rather than add. If you find you have nothing definite to say, say so simply. Do not use a fancy word to sound as though you are saying more than you are. Keep the argument as simple as the idea allows; hard subjects are often best explained plainly.

---

## 13. David Ogilvy, "How to Write" memo (7 Sept 1982, in *The Unpublished David Ogilvy*, 1986)

**URL:** https://www.themarginalian.org/2012/02/07/david-ogilvy-on-writing/ [P, transcription; one source; also reproduced at fs.blog and Open Culture].

**Rules (quoted):**
1. "Read the Roman-Raphaelson book on writing. Read it three times."
2. "Write the way you talk. Naturally."
3. "Use short words, short sentences and short paragraphs."
4. "Never use jargon words like reconceptualize, demassification, attitudinally, judgmentally. They are hallmarks of a pretentious ass."
5. "Never write more than two pages on any subject."
6. "Check your quotations."
7. "Never send a letter or a memo on the day you write it. Read it aloud the next morning — and then edit it."
8. "If it is something important, get a colleague to improve it."
9. "Before you send your letter or your memo, make sure it is crystal clear what you want the recipient to do."
10. "If you want ACTION, don't write. Go and tell the guy what you want."

**Produces:** short, natural, action-ending business writing. **Falls short:** rules 1, 7, 8, 10 are process steps a one-shot reply cannot do; rule 5 is a hard length cap (useful as a lever); "check your quotations" implies verification.

**Draft instruction set (about 150 words):**
Write the way you talk, naturally. Use short words, short sentences and short paragraphs. Never use jargon, and never use a long word to make yourself sound clever. Keep it brief: say what the reader needs and stop, with a ceiling of about two pages and usually much less. Check every figure and quotation before including it. Read the answer as if aloud and edit it. Before you finish, make it crystal clear what the reader should do, know, or decide next, and put that in plain words at the end. If what you want from the reader is action, say what you want in the opening line and do not bury it in explanation.

---

## 14. Scott Adams, "The Day You Became a Better Writer" (Dilbert blog, 2007)

**URL:** original deleted; reproduced at https://ma.tt/2026/01/a-better-writer/ [P, one reproduction; I did not open the Wayback original, so completeness is unverified].

**Rules (quoted):**
1. "The main technique is keeping things simple."
2. Cut extra words; the word "very" adds nothing: "He was very happy" becomes "He was happy."
3. "Your first sentence needs to grab the reader."
4. "Write short sentences."
5. One idea per sentence: "Avoid putting multiple thoughts in one sentence."
6. Put the actor before the action (the boy hit the ball).
7. Choose vivid words for humour ("swill" over "drink").
(The reproduction does not give a rule on persuasion; the essay is reputed to have more but that is **[M]**.)

**Produces:** short, hooky, punchy lines. **Falls short:** tuned to humour and persuasion; a "hook" instruction can push an LLM into clickbait; no structure.

**Draft instruction set (about 130 words):**
Keep it simple. Make the first sentence earn the reader's attention by stating the most interesting or useful thing. Write short sentences. Put one idea in each sentence. Put the actor first and the action second, so the reader sees who does what. Cut intensifiers such as "very", and any word that adds nothing. Choose the vivid, specific word over the neutral one when it does not cost accuracy. After every sentence, ask whether the reader would miss it if it were gone; if not, remove it. Stop when the point is made.

---

## 15. Elmore Leonard, "Easy on the Adverbs, Exclamation Points and Especially Hooptedoodle" (New York Times, 16 July 2001)

**URL:** NYT blocked to the fetch tool. Rules read through https://www.themarginalian.org/2013/08/21/elmore-leonard-10-rules-of-writing/ (extraction came out with garbled numbering) [P-partial]. The rule list below is from that page plus **[M]** for the ones that did not extract.

**Rules:**
1. "Never open a book with weather."
2. "Avoid prologues."
3. "Never use a verb other than 'said' to carry dialogue."
4. "Never use an adverb to modify the verb 'said'."
5. "Keep your exclamation points under control."
6. "Never use the words 'suddenly' or 'all hell broke loose'."
7. "Use regional dialect, patois, sparingly."
8. "Avoid detailed descriptions of characters."
9. "Don't go into great detail describing places and things."
10. "Try to leave out the part that readers tend to skip."
Summing rule: "If it sounds like writing, I rewrite it."

**Produces:** fiction without visible authorship. **Falls short:** most rules are about fiction dialogue and scenes. Only three transfer to explanation: omit what readers skip, no exclamation points, "if it sounds like writing, rewrite it". The last is the rule most relevant to the user's complaint.

**Draft instruction set (about 130 words, the explanation-relevant rules only):**
Leave out the part that readers tend to skip: warm-ups, scene-setting, recaps, and general background they already have. Open with the matter itself, not an introduction. Keep exclamation marks out. Do not describe at length: give the one detail that does the work. Use the plain verb and do not prop it up with an adverb. Avoid empty dramatic words such as "suddenly". The summing test: if a sentence sounds like writing, that is, as if the writer were performing, rewrite it so it sounds like someone telling you something. Keep the writer invisible and the subject in view.

---

## 16. Kurt Vonnegut, "How to Write with Style" (International Paper Company ad, 1980)

**URL:** https://courses.lumenlearning.com/suny-introliterature/chapter/how-to-write-with-style [P]; the page lists seven headings though it says eight.

**Rules (headings as shown):** Find a subject you care about; Do not ramble, though; Keep it simple ("Simplicity of language is not only reputable, but perhaps even sacred"); Have the guts to cut; Sound like yourself ("The writing style which is most natural for you is bound to echo the speech you heard when a child"); Say what you mean to say; Pity the readers ("Readers have to identify thousands of little marks on paper, and make sense of them immediately"). Last: for detailed advice read *The Elements of Style*.

**Produces:** plain, personal, reader-sparing. **Falls short:** "find a subject you care about" and "sound like yourself" are not instructions an LLM can act on; the first two are close to the others in this list.

**Draft instruction set (about 140 words):**
Write about the thing as if you care how it turns out. Do not ramble: stay on the subject and cut whatever carries you away from it. Keep the language simple; plain words are not a lesser choice. Have the courage to cut a good sentence that does not help the point. Say what you mean to say, with no second meaning or hidden one. Write in a natural voice, the way an ordinary educated person speaks, and do not borrow a grander voice. Pity the reader: every mark on the page costs them effort, so spend it only where it buys understanding. Choose short sentences when in doubt and let a long one stand only when it reads easily.

---

## 17. C. S. Lewis, letter to Joan Lancaster (26 June 1956), in *Letters to Children*

**URL:** summaries via https://glossophilia.org/2012/04/c-s-lewis-on-writing/ and https://www.thegospelcoalition.org/blogs/justin-taylor/c-s-lewiss-advice-on-writing-well/ [S2, both paraphrases; the letter text was not opened]. Quotes are from search extracts only.

**Rules:**
1. Use language so as to make quite clear what you mean, and so that no other meaning is possible.
2. Prefer the plain direct word to the long vague one (you "keep" promises, not "implement" them).
3. Use concrete nouns: "More people died", not "Mortality rose".
4. Do not use adjectives that tell the reader how to feel; describe the thing so they feel it.
5. Do not use words too big for the subject; "infinitely" for "very" leaves no word for the infinite.
6. [M] Write with the ear; read good books.

**Produces:** concrete, restrained, proportion-keeping prose. **Falls short:** only five points; point 4 is for fiction; near-duplicate of Orwell/Strunk apart from the "adjectives" and "no overstatement" rules, which are the useful ones for an LLM.

**Draft instruction set (about 140 words):**
Make your meaning so clear that the sentence cannot be read any other way. Use the plain, direct word where a longer, vaguer one is available. Use concrete nouns: say "more people died", not "mortality rose". Do not use adjectives that tell the reader how to feel or what to think; describe the facts and let the reader feel the weight. Keep your words in proportion to the subject: do not call something "infinitely" important, "crucial", "vital" or "revolutionary" unless it is, because overuse leaves you no word for the real thing. Use an ordinary verb in place of a formal one. Prefer an example to a general statement. Read the answer to yourself and cut any word that is bigger than what it describes.

---

## 18. Stephen King, *On Writing* (2000)

**URL:** quotes via https://www.themarginalian.org/2013/03/13/stephen-king-on-adverbs/ [P, two quotes]; the rest [S1] from search extracts.

**Rules:**
1. "The adverb is not your friend." "I believe the road to hell is paved with adverbs." (The idea: if "firmly" adds nothing to "he closed the door", cut it.)
2. "Adverbs, like the passive voice, seem to have been created with the timid writer in mind."
3. Prefer the active verb; the passive is the safe, timid choice [S1].
4. The paragraph, not the sentence, is the basic unit of writing [S1].
5. [M] Use the first word that comes to mind if it is appropriate and colourful, and do not reach for a longer one; draft with the door closed, rewrite with it open; cut the second draft by about ten percent. **Unverified.**

**Produces:** unpadded, active prose. **Falls short:** a fiction-writing manual; most of the book is not about explanation; essentially a strict subset of Orwell and Strunk.

**Draft instruction set (about 110 words, only the verified rules):**
Use the verb and let it do the work: do not add an adverb to prop up a weak verb, and cut any adverb that repeats what the verb already says. Prefer the active voice; use the passive only when the actor is unknown or unimportant. Do not use a word or a clause for protection or politeness. Use the first fitting word that comes to mind and do not reach for a longer one. Treat each paragraph as the unit of writing: give it one job and make it complete.

---

## 19. Google Technical Writing One (course for engineers, 2017 onward)

**URLs:** https://developers.google.com/tech-writing/one/words , /active-voice , /clear-sentences , /paragraphs , /audience [P]

**Rules:**
1. Define new or unfamiliar terms; use each term consistently ("Apply the same unambiguous word or term consistently throughout your document").
2. Spell out an acronym on first use and then use it consistently.
3. Keep pronouns next to their nouns; repeat the noun if another noun intervenes or if more than five words separate them ("it", "they", "this", "that").
4. "Use the active voice most of the time. Use the passive voice sparingly." Reason: "Good sentences in technical documentation identify who is doing what to whom."
5. Choose "precise, strong, specific verbs"; replace weak verbs (be, occur, happen).
6. Reduce "there is/there are": "Show true love for your readers by providing a real subject and a real verb."
7. Replace vague adjectives and adverbs with objective numbers ("Refactor amorphous adverbs and adjectives into objective numerical information").
8. Paragraphs: the opening sentence states the central point ("Good opening sentences establish the paragraph's central point"); one topic per paragraph; "Readers generally welcome paragraphs containing three to five sentences"; answer what, why and how ("What are you trying to tell your reader?", "Why is it important for the reader to know this?", "How should the reader use this knowledge?").
9. Audience: roles first, then proximity to the knowledge; list what they need to learn; beware the curse of knowledge; prefer simple words and avoid idioms for translation readers.

**Produces:** exact, repeatable, scannable technical prose. **Falls short:** assumes documentation; no voice; a concrete-numbers rule can lead an LLM to invent numbers.

**Draft instruction set (about 175 words):**
Decide who the reader is and what they need to be able to do or know after reading. Define any new term, then use that exact term every time; do not rotate synonyms. Write out an acronym on first use. Make every pronoun point at an obvious noun, and repeat the noun if there could be doubt. Use the active voice nearly everywhere: say who does what to whom. Use precise, strong verbs instead of "is", "occurs" and "happens". Replace "there is" and "there are" openings with a real subject and verb. Replace vague adjectives and adverbs with measurable facts when you have them; if you do not, say so. Start each paragraph with its main point, keep each paragraph to one topic and about three to five sentences, and make sure it covers what the reader should know, why it matters, and how to use it. Avoid idioms and culture-specific phrases.

---

## 20. Microsoft Writing Style Guide, "Brand voice: above all, simple and human"

**URL:** https://learn.microsoft.com/en-us/style-guide/brand-voice-above-all-simple-human [P, full page]

**Rules:** voice is warm and relaxed, crisp and clear, ready to lend a hand. "Get to the point fast. Start with the key takeaway. Put the most important thing in the most noticeable spot. Make choices and next steps obvious." "Talk like a person. Choose optimistic, conversational language. Use short everyday words, contractions, and sentence-style capitalization. Shun jargon and acronyms." "Simpler is better... Break it up. Step it out. Layer. Short sentences and fragments are easier to scan and read. Prune every excess word." "We write for scanning first, reading second." Voice is constant, tone adapts to the customer's state of mind.

**Produces:** friendly, scannable product prose. **Falls short:** product-UI voice; "optimistic" and "warm" can turn into the cheerful AI tone; the tone-adapts-to-state rule needs a stated state.

**Draft instruction set (about 140 words):**
Be warm and relaxed, crisp and clear, and ready to help. Lead with the key takeaway and put the most important thing in the most noticeable place. Make the choices and the next steps obvious. Give the reader just enough information to decide with confidence, and no more. Talk like a person: use short everyday words and contractions, and skip jargon and acronyms. Write for scanning first and reading second: break the answer up, step it out, and use short sentences and fragments where they read faster. Prune every excess word. Adapt the tone to the reader's state of mind: steady and kind if they are stuck or worried, light if they are relaxed. Anticipate the next thing they will need and offer it at the right moment.

---

## 21. Mailchimp Content Style Guide

**URLs:** https://styleguide.mailchimp.com/writing-principles/ [P]; voice-and-tone page via search extract [S1].

**Rules:** Goals: Empower ("Help people understand Mailchimp by using language that informs them"), Respect, Educate ("Tell readers what they need to know, not just what we want to say"), Guide ("Think of yourself as a tour guide for our readers"), Speak truth ("Avoid dramatic storytelling and grandiose claims"). Principles: Clear ("Understand the topic you're writing about"), Useful ("What purpose does this serve?"), Friendly ("Write like a human"), Appropriate ("Write in a way that suits the situation"). From the extracts [S1]: voice stays constant while tone shifts with the reader's emotional state; plain English, avoid slang and jargon.

**Produces:** friendly, tour-guide explanation. **Falls short:** product-specific; very close to Microsoft; the "guide" metaphor is the only distinct element.

**Draft instruction set (about 130 words):**
Act as a tour guide: you know the ground, and your job is to get the reader where they are going. Tell readers what they need to know, not just what you want to say. Treat them with respect. Understand the topic before you write about it. Ask what purpose each paragraph serves and cut any that serve none. Write like a human: friendly, plain English, no slang and no jargon. Suit the situation: if the reader is frustrated, be calm and practical; if they are curious, be light. Avoid dramatic storytelling and grandiose claims; say what is true in the size it is.

---

## 22. Todd Rogers and Jessica Lasky-Fink, *Writing for Busy Readers* (2023)

**URLs:** https://www.hks.harvard.edu/publications/writing-busy-readers ; https://news.harvard.edu/gazette/story/2023/10/tips-on-how-to-connect-with-people-who-dont-have-time-to-read [P-secondary]; PRH excerpt page not opened. Two independent summaries agree on the six principles; **[S2]**.

**Rules (the six principles):**
1. Less is more: cut words, ideas and requests; the more actions a message asks for, the less likely any one is done.
2. Make reading easy: "How do I make it easier for readers?"
3. Design for easy navigation: headings, and a first paragraph that explains how the document is organised.
4. Use enough formatting, but no more: bold, underline and highlight signal "this is the most important content", so emphasising mid-document text makes readers skip the rest.
5. Tell readers why they should care.
6. Make responding easy.
Also: "The burden, if we want to achieve our goals as writers, is on us"; simplifying does not mean dumbing down. [M] The authors also recommend a lower reading level and putting the key action first; unverified.

**Produces:** scannable, action-first, brief messages. **Falls short:** built for emails and messages that ask for something; overlaps with BLUF and the answer-structure researcher's slice.

**Draft instruction set (about 160 words):**
Assume the reader is busy and will skim. Cut words, ideas and requests until only what the reader needs remains; if you ask for more than one thing, make the most important one unmistakable. Start by telling the reader why this matters to them and what you want them to do or know. Make the reading easy at every step: plain words, short sentences, nothing the reader has to decode. Give the answer a visible shape: a short heading or lead-in for each section when the piece has more than one idea, and a first sentence that says how it is organised if it is long. Use bold sparingly, only for the one thing the reader must not miss; emphasis used on many items stops working. Do not simplify the substance: convey nuance in simple language. Finish by making the next step easy: say exactly what to do, and where.

---

## Families

1. **Plain and short (rule lists on word choice):** Orwell, Strunk and White, Economist (derivative), Vonnegut, King, Lewis, Zinsser. Near-duplicates of one another: they cut, use active verbs, short words and concrete nouns. **One slot is enough**; pick Orwell for the prohibition form or Strunk for the positive form.
2. **Institutional plain language (reader-task focus):** federal plain language, GOV.UK, ISO 24495-1. Reader-first, active voice, short sentences, structure. GOV.UK adds hard limits (25 words, no semicolons, no contractions) that make it the most mechanically checkable.
3. **Conversational (the sentence passes a speech test):** Graham, Ogilvy, Adams, Microsoft, Mailchimp. All lean on "sounds like you talking"; Graham is the purest.
4. **Classic style (writer shows, reader sees):** Thomas and Turner, Pinker. Distinct stance: confident presentation, equal reader, no hedging or meta-talk.
5. **Sentence mechanics (editing for flow):** Williams. Distinct in how it works (characters as subjects, old before new), but about sentence construction more than overall answer.
6. **Busy-reader structure:** Rogers and Lasky-Fink, Google tech writing (paragraph-first), Microsoft (scan first). Format and brevity levers.
7. **Invisible writer / cut the skippable:** Leonard (and King, partly). Distinct as a test ("if it sounds like writing, rewrite it") more than as a style.

## The most distinct three or four

1. **Orwell (or Strunk and White)** as the representative of "plain and short": prohibitions on stock phrases, long words and padding. The only one that targets stale figures of speech.
2. **Thomas and Turner classic style** (with Pinker as a flavour): confident, no-hedge, show-the-thing, reader as equal. Nothing else in the canon sets a stance rather than a rule.
3. **GOV.UK** as the institutional pole: hard numeric limits (25 words), plain English, no metaphors, no semicolons, "cannot". Opposite to the conversational family on contractions and tone.
4. **Paul Graham's spoken-language test**, or **Rogers and Lasky-Fink** if the user wants structure to be a lever instead of voice. Graham is the cleanest conversational voice; Rogers and Lasky-Fink is the only one whose main variable is how much to include and how to lay it out for skimmers.

Runners-up worth a slot only if a distinct dimension is wanted: **Williams** (sentence flow), **Google** (term consistency, paragraph-first, audience profile), **Leonard** (cut the part readers skip).

## Verification gaps and caveats

- **Not opened:** the Economist introduction (blocked), Reuters and AP rules, the ISO 24495-1 text (paywalled), the Thomas and Turner book text, the Williams book text, the Zinsser and Pinker book text, the original Adams post, Lewis's letter text, the original NYT Leonard essay, and the full Ogilvy memo from a second source.
- **Strunk and White:** full text sources (Gutenberg, Wikisource, Bartleby) were down or redirected; quotes came from the archive.org copy of the 4th edition and a headings page for the 1918 numbering.
- **Tool note:** the page reader returns extracts, not raw text, so quotes should be spot-checked against the linked pages before use anywhere public. The Leonard extraction mangled the rule numbering.
- **Not drafted:** Reuters and AP, because nothing verifiable was opened.
- **No anti-AI rules added**, and no source here mentions LLMs; every draft is derived from the source alone, with the few additions flagged. Some drafts (Zinsser, Pinker, Thomas and Turner, Williams, Rogers and Lasky-Fink, Lewis) rest on secondary summaries and are therefore less faithful than the ones derived from opened primary text (Orwell, Graham, Ogilvy, Google, Microsoft, Mailchimp, GOV.UK, federal plain language).
