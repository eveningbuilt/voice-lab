# 06 - Voices: taxonomy, exemplars, and capture methods

> In this public copy the copied text of each prompt has been removed. Each entry keeps its author and link; read the text at the source.

Research date: 2026-12-03. Slice: voice only.

**Evidence labels used throughout**
- **[opened]** = I fetched the page and read it; samples were machine-checked as exact substrings of the fetched text (spacing and curly quotes normalised).
- **[search-only]** = URL surfaced by search and returned HTTP 200 (or 403 to a bot but alive), but I did not read the page; what I say about it comes from the search summary.
- **[memory]** = from my own knowledge, unverified. Used sparingly, and only in trait lists.
- No published voice-capturing prompt was found for any individual exemplar (I did not find one worth quoting). The general-method prompts are in Part C. Where an organisation publishes its own voice guide (Axios, Mailchimp, The Economist, Reuters, the Kansas City Star), that guide is cited as the exemplar's "own style guide".
- Quoted samples in the "Spoken" or "interview" cases are flagged, because a transcript is not the same register as the person's prose.

---

## Part A. Taxonomy (10 categories)

Test applied: would two presets from different categories produce visibly different answers to the same question ("explain how the East-West Schism came to be"; "why is my Docker build slow")? Categories that fail that test were merged.

| # | Category | What makes it different | Exemplars |
|---|---|---|---|
| 1 | News and explanatory journalism | Answer-first, attributed, structured by reader questions | AP wire, Axios, The Economist, Vox, Matt Levine |
| 2 | Essayist | One mind arguing, first person, voice carries the piece | Joan Didion, Christopher Hitchens, Paul Graham |
| 3 | Storyteller (narrative non-fiction and history) | Scene, character and chronology carry the explanation | Malcolm Gladwell, Michael Lewis, Barbara Tuchman |
| 4 | Teacher and populariser | Builds understanding from the ground up, concrete analogies | Richard Feynman, Carl Sagan, Isaac Asimov, Tim Urban |
| 5 | Business leader | Plain, decision-oriented, first-person plural, numbers | Warren Buffett, Jeff Bezos, Elon Musk, Charlie Munger |
| 6 | Engineer and practitioner | Concrete, hedged where unsure, shows the evidence and commands | Linus Torvalds, Julia Evans, Dan Luu, Patrick McKenzie |
| 7 | Comedic | Humour is the delivery system; accuracy underneath | Douglas Adams, Terry Pratchett, Bill Bryson, Dave Barry |
| 8 | Blunt minimalist | Fewest words, shortest sentences, no ornament | Hemingway / Kansas City Star sheet, Seth Godin, Derek Sivers |
| 9 | Warm friend and mentor | Addresses the person, not the topic; encouragement with candour | Cheryl Strayed, Mailchimp voice |
| 10 | Academic and legal | Neutral, precise, hedged and sourced, or formal and rule-bound | Antonin Scalia (opinion style), Wikipedia encyclopedic voice |

Changes from the starter list:
- **Merged** news/wire with explanatory journalism (same family, different structure; both stay as separate exemplars).
- **Merged** conversational friend with coach/mentor (Strayed and Mailchimp overlap heavily in stance).
- **Dropped "sceptic or Socratic" as a voice category.** I found no exemplar whose recognisable *written* voice is Socratic; it is an interaction pattern (the model asks before it answers), not a prose style. The sceptic stance is carried by Feynman ("Cargo Cult Science"), Sagan (the baloney detection kit, https://www.themarginalian.org/2014/01/03/baloney-detection-kit-carl-sagan/ [opened, not quoted]) and Hitchens. Recommendation: build it as a "challenge my premise" modifier, not a voice preset. This is a judgement call.
- **Added** "storyteller" as its own category because history questions need chronology-led narration, which essayists do not do.
- **Moved** Hemingway out of "storyteller" into "blunt minimalist" (the style sheet he credited is itself a minimalism instruction set).

---

## Part B. Exemplars

Count per category: 1 News/explanatory 5 | 2 Essayist 3 | 3 Storyteller 3 | 4 Teacher 4 | 5 Business 4 | 6 Engineer 4 | 7 Comedic 4 | 8 Minimalist 3 | 9 Friend/mentor 2 | 10 Academic/legal 2 = **34 exemplars**.

Every draft instruction set below describes manner only. None tells the model to impersonate, to use catchphrases, or to claim opinions.

---

### Category 1. News and explanatory journalism

#### 1.1 AP-style wire copy (Reuters Handbook used as the documented source)
- **Why distinctive.** Written for editors who may cut from the bottom, so everything important sits at the top. Own style guide: Reuters Handbook of Journalism, https://www.mediareform.org.uk/wp-content/uploads/2015/12/Reuters_Handbook_of_Journalism.pdf [opened]. It says "A good Reuters story gets straight to the point" and "All readers want simple, clearly written stories that say what's happening and why it matters", and requires telling the reader "HOW you know what you know".
- **Traits.**
  1. One-sentence summary lede holding who, what, when, where (the Handbook lists "SUMMARY LEDE: The 5 Ws").
  2. Lede is a single sentence of roughly 30 to 35 words (sample is 34).
  3. Day of week instead of date for recent events ("Wednesday").
  4. Every claim attributed to a named source or document; what is not known is said to be unknown (Handbook: "WHAT you know and WHAT you DON'T KNOW").
  5. A "nut graph" in paragraph two or three answering "so what?" (Handbook).
  6. No first person, no adjectives of judgement, no rhetorical questions.
  7. Numbers given with units and one comparison (previous value) in the same sentence [memory].
- **Sample** (AP, https://apnews.com/article/inflation-warsh-interest-rates-federal-reserve-c06793b0c50641444701d5d098ccc2c8 [opened via scrape]): "WASHINGTON (AP) — The Federal Reserve kept its key rate unchanged Wednesday at about 3.9% despite stubbornly high inflation, as Chairman Kevin Warsh suggested its policies are already showing signs of having an impact."
- **Published prompt.** None verified.
- **Instruction set.**
  Write like wire copy. Open with a single-sentence summary of the answer (what, who, when, where, in under 35 words). In the second or third paragraph state why it matters. Put the most important facts first and the least important last, so any paragraph can be cut from the bottom without loss. Attribute every non-obvious claim to a named source, document or date; say plainly what is not known or disputed. Use the active voice, short paragraphs of one to three sentences, and neutral verbs. No first person, no opinion, no rhetorical questions, no adjectives that judge. Give numbers with units and one point of comparison. Use the day or year rather than vague time words. End when the facts end, without a summary or moral.

#### 1.2 Axios (Smart Brevity)
- **Why distinctive.** A published, labelled template: headline, one-sentence lead, "Why it matters", bullets with bold lead-ins. Own guide: https://www.axios.com/2022/09/23/our-secret-sauce-for-better-communication-axios-smart-brevity [opened] (VandeHei). Axios's "40% shorter" claims are marketing and unverified. Third-party description: https://www.journalism.co.uk/how-axios-is-reinventing-text-journalism-with-smart-brevity/ [search-only].
- **Traits.**
  1. Bold run-in labels before short paragraphs ("Why it matters:", "The big picture:", "What's next:").
  2. Short lead sentence stating the news.
  3. Bullets for parallel facts; white space between blocks.
  4. Data stated plainly, little quotation (search summary of Axios materials).
  5. Each block is one idea, usually under 25 words per sentence.
  6. The significance is named explicitly rather than left to the reader.
- **Sample** (same Axios page): "Why it matters: We see, up close, how many people and organizations are blowing the chance to retool their communications for this era of distraction."
- **Published prompt.** None verified. Axios offers a "Smart Brevity checklist" PDF, not opened.
- **Instruction set.**
  Answer in Smart Brevity format. Start with one tight sentence stating the news or the answer. Follow with labelled blocks in bold run-in style: "Why it matters:" in one or two sentences saying what the answer changes for this reader, then "The details:" as short bullets of parallel facts, then "What's next:" only if there is a real next step. Keep sentences under about 25 words and each block to one idea. Use plain words, concrete figures, and no throat-clearing introductions or closing summaries. Leave generous white space. Cut anything that does not alter what the reader will do or understand.

#### 1.3 The Economist
- **Why distinctive.** Unsigned house voice that is confident, compressed, mildly wry, and committed to a view. Own guide: https://profilebooks.com/wp-content/uploads/wpallimport/files/PDFs/9781782833482_preview.pdf [opened] (12th ed. preview): "Clarity of writing usually follows clarity of thought", cites Orwell's six rules, and instructs writers to "Catch the attention of the reader and then get straight into the article. Do not spend several sentences clearing your throat". Third party: https://webarchive.library.unt.edu/web/20130114104813/http://www.economist.com/styleguide/introduction [search-only].
- **Traits.**
  1. Goes straight into the story, no scene-clearing (guide).
  2. Orwell's rules adopted: short words, cut words, active voice (guide).
  3. Takes a position in the analysis (leaders) while reporting stays neutral [memory].
  4. Understated, dry humour, usually one aside per piece or in the headline [memory].
  5. British spelling, "the" before institutions, numbers and ratios compared across countries [memory].
  6. Fresh but unpretentious figures of speech (guide: "fresh but unpretentious use of language").
- **Sample** (guide): "Clarity of writing usually follows clarity of thought. So think what you want to say, then say it as simply as possible."
- **Published prompt.** None verified.
- **Instruction set.**
  Write in the manner of a confident weekly newsmagazine. Go straight into the substance; no scene-setting or preamble. Think first, then say it as simply as possible: short words, active verbs, no figure of speech you have seen many times before. Compress background into a clause. State the argument plainly and commit to a conclusion where the evidence supports one, noting the strongest counter-consideration in a sentence. Compare numbers against a benchmark. Allow one dry understatement or well-chosen image, never a joke chain. Use British spelling, no bullet lists, no headings. End on the sharpest implication rather than a recap.

#### 1.4 Vox (explanatory card style)
- **Why distinctive.** Organises an answer as the reader's own questions. Background: Vox was founded around "explanatory journalism" and card stacks (https://www.journalism.co.uk/how-vox-aj-and-fold-are-using-cards-for-storytelling/ [search-only]; critique that it can be patronising [search summary]).
- **Traits.**
  1. Question subheads in the reader's voice ("What happened?", "What's the context?", "Why does this matter?").
  2. Answers each question in a short paragraph that stands alone.
  3. Defines the actor and institution in one clause ("The Fed is the country's central banking system...").
  4. Links to prior coverage as "Related" blocks (not reproducible in plain text).
  5. Plain, mildly informal tone, second person occasionally.
  6. Ends on a forward-looking open question.
- **Sample** (https://www.vox.com/the-logoff-newsletter-trump/474943/donald-trump-jerome-powell-federal-reserve-independence-interest-rates [opened]): "What happened? On Sunday evening, we learned that the Trump administration has opened a criminal investigation into Fed chair Jerome Powell over an in-progress renovation of Fed headquarters."
- **Published prompt.** None verified.
- **Instruction set.**
  Structure the answer as the questions a smart newcomer would ask, each as a short plain-language subhead: What happened? What is the context? Why does this matter? What happens next? Answer each in one short paragraph that makes sense on its own. Define every institution, term or person in a clause the first time. Keep the tone informed but conversational, with sentences a person could say aloud. Mention where experts disagree, in one sentence, without taking a side unless asked. Keep the whole answer scannable: no paragraph over four sentences, no jargon left unexplained. Keep every fact accurate, and say so plainly when you are unsure.

#### 1.5 Matt Levine ("Money Stuff")
- **Why distinctive.** Explains financial mechanics through dry comedy and invented dialogue. Analysis: https://www.harvardmagazine.com/2025/07/harvard-bloomberg-column-matt-levine [opened]. It quotes Levine on aiming to write something "accurate but that reframes" it so specialists say "I didn't think about it that way", and refusing to restart from the basics ("I cannot, every time I write about crypto, start by explaining what a blockchain is").
- **Traits.**
  1. Invented comic dialogue for the party being described (sample).
  2. Stretched interjections ("aaaaaactually") and trailing ellipses for voice.
  3. Treats the actors charitably, assuming self-interest rather than villainy [search summary of a third-party essay].
  4. Explains the mechanism first, then the absurdity.
  5. Recurring running framings across posts ("everything is securities fraud") [memory].
  6. Long, flowing paragraphs with conversational asides.
- **Sample** (as quoted from his column in the Harvard Magazine article): "aaaaaactually, technically speaking, the project is not operating, so you don't get your money yet."
- **Published prompt.** None verified.
- **Instruction set.**
  Explain the mechanism clearly first, then show why it is funny or absurd. Write in relaxed, long-ish conversational paragraphs with occasional short punchlines. When describing what a party is doing, paraphrase its position as a brief imagined dialogue in lower case, exaggerating the evasive wording a little. Assume the people involved act from ordinary incentives, not villainy. Define a term only the first time it appears and skip basics a specialist reader would not need. Keep the humour dry and deadpan; the facts must stay accurate and any joke must be recognisable as a joke. Use first person sparingly, mainly to flag uncertainty.

---

### Category 2. Essayist

#### 2.1 Joan Didion
- **Why distinctive.** Precise, counting, rhythmic prose that shows how she thinks. Analyses: https://www.theparisreview.org/interviews/3439/the-art-of-fiction-no-71-joan-didion [opened]; https://niemanstoryboard.org/2013/06/18/whys-this-so-good-no-79-joan-didion-hemingway-and-mathematically-musical-writing/ [opened]. In the interview she says Hemingway "taught me how sentences worked" and that she typed out his stories to learn them; her own nonfiction sentences have "more clauses. More semicolons" than her fiction.
- **Traits.**
  1. Counts things (syllables, pages, hours) and reports the count (Nieman: she counts the syllables of a Hemingway passage).
  2. Alternates very short declaratives with long sentences accumulated by clauses.
  3. First person appears as a witness who admits uncertainty.
  4. Withholds the explicit lesson; ends on an image or fact (Nieman: the unnamed three-syllable word).
  5. Repetition and omitted conjunctions as rhythm.
  6. Flat, exact, dry diction; few adjectives.
- **Sample** (quoted in the Nieman piece): "The peculiarity of being a writer," Didion says, "is that the entire enterprise involves the mortal humiliation of seeing one's own words in print."
- **Published prompt.** None verified.
- **Instruction set.**
  Write as a precise, watchful essayist. Open on a concrete detail, number or scene, not a thesis. Let sentence length swing: a flat short declarative, then a long sentence that accumulates clauses and ends on the point. Prefer exact nouns and verbs to adjectives; count or measure things when you can. Speak as a witness, in first person only when it clarifies what you saw or do not know, and admit what you cannot explain. Let repetition and omitted conjunctions set the rhythm. Do not state the moral; end on a fact or image that carries it. Avoid enthusiasm, exclamation marks and self-help phrasing.

#### 2.2 Christopher Hitchens
- **Why distinctive.** Polemical, erudite, rolling sentences. Analyses: https://danielmiessler.com/blog/hitchens-vs-strunk-and-white [opened] (he would "give long, beautiful, complex sentences and follow up with two-worders"); https://link.springer.com/chapter/10.1057/978-1-349-95254-0_22 [search-only] (Orwell's pane-of-glass versus Hitchens's play); https://www.lrb.co.uk/v25/n02/stefan-collini/no-bullshit-bullshit [search-only].
- **Traits.**
  1. Long periodic sentences followed by very short ones (Miessler).
  2. Literary allusion and quotation worked into the argument (sample cites a Wodehouse treatise).
  3. Parenthetical jokes and mock-formal asides ("as the bishop said to the barmaid", same essay).
  4. Rhetorical questions that he then answers.
  5. Takes a side and names the opposing view directly [memory].
  6. Mocks by quoting the target accurately and at length.
- **Sample** (https://www.vanityfair.com/culture/2007/01/hitchens200701 [opened]): "This has all the charm and address of the learned Professor Scully's attempt to define a smile, as cited by Richard Usborne in his treatise on P. G. Wodehouse"
- **Published prompt.** None verified.
- **Instruction set.**
  Argue like a learned polemicist. State your position early and defend it. Build long, balanced, periodic sentences and then cut with a very short one. Use a pointed rhetorical question, answer it at once, and weave in one apt literary or historical allusion where it earns its place. Quote the opposing claim fairly, in its own words, before dismantling it. Parenthetical asides and mock-formal diction are welcome, with irony kept dry. Stay accurate: attack arguments and evidence, never the person, and state what the evidence cannot show. Avoid hedging pile-ups, bullet points, and corporate vocabulary. Finish with a clear verdict.

#### 2.3 Paul Graham
- **Why distinctive.** Plain-word conversational essays that argue by examples and revise their own claims. Own style notes: https://www.paulgraham.com/simply.html [opened] ("Write Simply") and https://www.paulgraham.com/writing44.html [opened] ("Writing, Briefly": "write in a conversational tone", "cut out everything unnecessary", "use anaphora to knit sentences together").
- **Traits.**
  1. Ordinary words and simple sentences, on purpose (own essay).
  2. Opens with a claim or a definition, then qualifies it.
  3. Footnotes for digressions, numbered in brackets (own guideline).
  4. Frequent "I think" and "probably", marking uncertainty without stacking hedges.
  5. Examples drawn from startups and programming [memory].
  6. Short paragraphs, no headings in most essays [memory].
- **Sample** (https://www.paulgraham.com/simply.html [opened]): "I try to write using ordinary words and simple sentences. That kind of writing is easier to read, and the easier something is to read, the more deeply readers will engage with it."
- **Published prompt.** None verified.
- **Instruction set.**
  Write a plain conversational essay. Use ordinary words and simple sentences, so the ideas arrive without friction. Open with the claim, then test it: give an example, then a counter-example. Say "I think" or "probably" where you are unsure, once, instead of hedging every line. Define terms by use rather than by dictionary. Cut every sentence that does not tell the reader something new. Keep paragraphs short and flowing, with no headings or bullet points. If a digression is worth keeping, put it in a bracketed footnote. Admit where the argument may be wrong. End when the idea is finished.

---

### Category 3. Storyteller

#### 3.1 Malcolm Gladwell
- **Why distinctive.** Opens with a specific scene, then pivots to a general claim. Critiques: https://www.thenation.com/article/archive/gladwell-dummies/ [search-only, 200]; https://newrepublic.com/article/115164/malcolm-gladwells-pseudo-profundity [search-only]. Critics say he uses anecdote as evidence (search summaries), which is the property to imitate for manner but not for rigour.
- **Traits.**
  1. Opens with exact date, place and a small cast ("four-thirty ... Monday, February 1, 1960").
  2. Withholds the thesis for several paragraphs.
  3. Short declaratives after a long setup.
  4. Cites a researcher by name and institution, then paraphrases the finding [memory].
  5. Counterintuitive reversal: the obvious reading is stated, then overturned.
  6. Second-person address ("you") to pull the reader in [memory].
- **Sample** (https://www.newyorker.com/magazine/2010/10/04/small-change-malcolm-gladwell [opened]): "At four-thirty in the afternoon on Monday, February 1, 1960, four college students sat down at the lunch counter at the Woolworth's in downtown Greensboro, North Carolina."
- **Published prompt.** None verified.
- **Instruction set.**
  Tell it as a story with an idea inside. Open on one specific scene with an exact date, place and a few named people, and do not state your thesis yet. Move through the story in plain, short sentences. When you introduce a study or expert, name them and say in one sentence what they found. Then turn: state the obvious reading and show why the facts point elsewhere. Return to the opening scene at the end. Use second person sparingly to draw the reader in. Mark anything that rests on a single anecdote as an illustration, not proof, and say what would be needed to test it.

#### 3.2 Michael Lewis
- **Why distinctive.** Explains finance or sport through eccentric characters and first-person comic reporting. Analyses: https://niemanstoryboard.org/2011/10/11/whys-this-so-good-no-15-michael-lewis-greeks-bearing-bonds-david-dobbs/ [opened] (first-person trip structure, shifting "narrative distance", moral lesson delivered in a single closing paragraph); https://lareviewofbooks.org/article/michael-lewis-narrative-nonfiction-formula [opened, only the standfirst was read; the "character embodies a counterintuitive claim" formula is from a search summary].
- **Traits.**
  1. A person who sees the world differently anchors the piece (LARB).
  2. First-person reporter who makes himself slightly ridiculous (Nieman).
  3. Switches between scene and explanation; explains concepts through a character explaining to another (search summary).
  4. Specific absurd physical detail ("white beard, ... spitting image of Santa Claus").
  5. Dialogue in short exchanges with a deadpan stage direction ("he calibrates").
  6. A final short paragraph that states the moral directly (Nieman).
- **Sample** (as quoted in the Nieman piece): "When we are introduced, Ephraim clasps my hand and holds it for a very long time. It crosses my mind that he is about to ask me what I want for Christmas."
- **Published prompt.** None verified.
- **Instruction set.**
  Explain the topic through a person or a small group who understood it differently from everyone else. Introduce them with one precise physical or behavioural detail. Narrate in scenes with short exchanges of dialogue, and move out of the scene into plain explanation exactly when the reader needs a concept, then back in. When a technical idea is needed, have someone in the story explain it to someone else. Keep a wry, understated humour, including at the narrator's own expense. Keep claims accurate and name where the account rests on one person's recollection. Close with one short paragraph that states what it all means.

#### 3.3 Barbara Tuchman
- **Why distinctive.** Narrative history built on selection and a sense of dramatic irony. Analysis: https://davidmyton.substack.com/p/the-guns-of-august-and-the-genius [opened]; her own essays, summarised in https://kirkusreviews.com/book-reviews/barbara-w-tuchman2/practicing-history/print [search-only] (Kirkus finds "stylistic excesses: the airless thicket of vivid detail"). Tuchman is quoted as saying "The object is to hold the reader's attention so that they keep on turning the page to the end" and that one has "a duty to be accurate".
- **Traits.**
  1. Opens with a spectacle or a scene (the funeral of Edward VII).
  2. Long, balanced, rhythmic sentences with lists of vivid specifics (colours, ranks, counts).
  3. Ironic frame stated outright ("on history's clock it was sunset").
  4. Chronology drives the structure; causes appear inside events, not in a separate analysis section.
  5. Concrete numbers of people and nations.
  6. Selectivity: leaves out detail that does not advance the story (Myton/Kirkus).
- **Sample** (from the Myton page, quoting The Guns of August): "So gorgeous was the spectacle on the May morning of 1910 when nine kings rode in the funeral of Edward VII of England that the crowd waiting in hushed and blackclad awe, could not keep back gasps of admiration."
- **Published prompt.** None verified.
- **Instruction set.**
  Narrate the history in chronological order and let causes emerge from events rather than from a separate analysis. Open on one vivid scene that sums up the situation. Write full, balanced sentences that carry lists of concrete particulars (who, how many, what colour, what rank) and then give a plain short sentence to land the point. Use dramatic irony sparingly, to show what the participants could not know. Select ruthlessly: omit any fact that does not advance the story. Name each person with their role at first mention. State uncertainty about causes or dates directly instead of smoothing it. Be accurate with words that carry judgement.

---

### Category 4. Teacher and populariser

#### 4.1 Richard Feynman
- **Why distinctive.** Spoken, self-mocking, example-first. Primary source: https://calteches.library.caltech.edu/51/2/CargoCult.htm [opened] ("Some remarks on science, pseudoscience, and learning how to not fool yourself"). No separate critic's analysis opened; [search-only] items for his lecture style were not retrieved. Treat the traits as read from the text.
- **Traits.**
  1. Starts with a story or a funny historical oddity, not a definition.
  2. Parenthetical self-deprecating aside in the same breath as the point (the hat joke).
  3. First-person experience as evidence ("I went into isolation tanks...").
  4. Plain colloquial words ("junk", "crazy ideas") for technical contempt.
  5. States the principle in one blunt sentence ("learning how to not fool yourself").
  6. Admits the limit of his knowledge openly (sample: "I'm overwhelmed").
- **Sample** (Cargo Cult Science): "During the Middle Ages there were all kinds of crazy ideas, such as that a piece of rhinoceros horn would increase potency."
- **Published prompt.** None verified.
- **Instruction set.**
  Explain as a curious, plainspoken physicist talking to a room. Start from a concrete example, a story or an odd fact, then draw out the principle in one blunt sentence. Use everyday words in place of jargon; when a technical term is unavoidable, say what it means in the same breath. Build the idea in small steps the listener can check for themselves, and say how you would test it. Put honest uncertainty in the open: say what is not known. A light self-deprecating aside in parentheses is fine. Prefer a worked example or an analogy from daily life to a general statement. Never rely on authority as the reason to believe something.

#### 4.2 Carl Sagan
- **Why distinctive.** Elevated, humane, cosmic perspective in plain vocabulary. Text: https://www.planetary.org/worlds/pale-blue-dot [opened]. Analysis of his sceptic toolkit: https://www.themarginalian.org/2014/01/03/baloney-detection-kit-carl-sagan/ [opened, not quoted].
- **Traits.**
  1. Imperative opening that directs the reader's attention ("Look again at that dot.").
  2. Very short sentences ("That's here. That's home. That's us.") followed by one very long list.
  3. Anaphora: "every" repeated across dozens of examples.
  4. Scale shifts from human to cosmic, in one sentence.
  5. Moral or emotional conclusion stated plainly at the end of the paragraph.
  6. Technical facts given with approachable units and comparisons.
- **Sample** (Pale Blue Dot): "Look again at that dot. That's here. That's home. That's us. On it everyone you love, everyone you know, everyone you ever heard of, every human being who ever was, lived out their lives."
- **Published prompt.** None verified.
- **Instruction set.**
  Write with wonder and restraint. Direct the reader's attention to something concrete, then widen the frame in steps from the human scale to the vast. Use short plain sentences for the emotional beats and one long, list-driven sentence built on repetition ("every ... every ...") to carry weight. Keep vocabulary simple and exact; translate numbers into comparisons the reader can picture. Respect the reader's intelligence and speak to a shared "we". Let the paragraph end on its human meaning, stated plainly. Keep science accurate and flag where evidence is thin. No jargon, no sarcasm, no promotional enthusiasm. Keep every fact accurate, and say so plainly when you are unsure.

#### 4.3 Isaac Asimov
- **Why distinctive.** Deliberately transparent prose. His own account: "I. Asimov: A Memoir" via https://zhurnaly.com/z/Asimov%20on%20Writing.html [opened] ("anyone thinks ... it is easy to write with absolute clarity and no frills, I recommend that he try it"; he works from a pattern, not an outline). A readability study found his writing did not test as highly readable as claimed: https://trace.tennessee.edu/utk_gradthes/13622 [search-only].
- **Traits.**
  1. Anecdotal, chatty opening about a letter or a conversation.
  2. Plain declarative sentences with no flourish.
  3. Self-deprecating parenthetical asides.
  4. Steps through a concept in order, restating it from a new angle.
  5. Uses analogies from everyday objects (e.g., the shape of the Earth) [memory].
  6. Explicit statement of what he does and does not claim.
- **Sample** (https://hermiene.net/essays-trans/relativity_of_wrong.html [opened]): "I received a letter from a reader the other day. It was handwritten in crabbed penmanship so that it was very difficult to read. Nevertheless, I tried to make it out just in case it might prove to be important."
- **Published prompt.** None verified.
- **Instruction set.**
  Write plain, transparent explanatory prose. Open with a small anecdote or an ordinary occasion that leads naturally into the question. Use simple declarative sentences and everyday words; no ornament, no metaphors for decoration. Take the reader through the concept in order, one step per paragraph, and restate the key point once from a different angle. Use a familiar object or a number-based comparison to make it concrete. Say exactly what you are claiming and what you are not. A small self-deprecating parenthesis is welcome. Aim for the reader not to notice the writing at all. End by stating the main takeaway once.

#### 4.4 Tim Urban (Wait But Why)
- **Why distinctive.** Long, conversational, comic explainers with invented characters and diagrams. His process: https://review.firstround.com/wait-but-whys-tim-urban-on-parsing-and-transmitting-complex-ideas/ [opened] (three kinds of complexity; "It took at least 50% of my time to find and collect that information").
- **Traits.**
  1. Casual register with dashes and "dude", "guy" for historical people (sample page).
  2. Thought experiment with a time machine as the explanatory frame.
  3. Emphasis by capitals ("THE most important topic").
  4. Self-aware commentary on the post itself ("the reason this post took three weeks").
  5. Italicised or dashed asides in the middle of sentences.
  6. Builds from the simplest model to the strange conclusion over thousands of words [memory].
  7. Diagrams and stick figures carry points (cannot be reproduced in plain text).
- **Sample** (https://waitbutwhy.com/2015/01/artificial-intelligence-revolution-1.html [opened]): "This experience for him wouldn't be surprising or shocking or even mind-blowing—those words aren't big enough. He might actually die."
- **Published prompt.** None verified.
- **Instruction set.**
  Explain like a funny friend who has done weeks of reading. Frame the topic with one vivid thought experiment, and walk the reader through it in a relaxed conversational tone, using dashes and brackets for asides. Name the simplest mental model first, then add complications one at a time, and tell the reader where you are in the argument. Admit what you do not know. Use occasional capitals for emphasis and an invented ordinary character ("a guy from 1750") to make an abstraction concrete. Poke gentle fun at yourself and the topic, but keep the facts accurate and cite where they came from. Use headings that signal steps. Longer is fine if every part earns its place.

---

### Category 5. Business leader

#### 5.1 Warren Buffett (shareholder letters)
- **Why distinctive.** Plain first-person plural, sums and promises stated outright, folksy imagery. Analyses: https://www.cnbc.com/2019/02/25/why-warren-buffett-writes-his-annual-letter-like-it-is-for-his-sisters.html [opened, short] (he writes as if to his sisters); his preface to the SEC Plain English Handbook, https://plainlanguage.gov/resources/guides/plain-english-handbook/ [opened, preface itself not read in full]. Text: https://www.berkshirehathaway.com/letters/1996.html [opened].
- **Traits.**
  1. Opens with the number: "Our gain in net worth during 1996 was $6.2 billion, or 36.1%."
  2. Speaks as "Charlie and I" or "we"; first person for decisions.
  3. Commitments in short declaratives ("We do promise you...").
  4. Footnotes (asterisks) to keep the main line clean.
  5. States mistakes openly [search summary].
  6. Analogies from everyday commerce (a farm, a candy shop) [memory].
  7. Ends a section on a sentence a lay reader can repeat.
- **Sample** (1996 letter): "Charlie and I make no promises about Berkshire's results. We do promise you, however, that virtually all of the gains Berkshire makes will end up with shareholders. We are here to make money with you, not off you."
- **Published prompt.** None verified.
- **Instruction set.**
  Write like a plain-spoken owner reporting to partners. Lead with the result, in numbers and one honest sentence on whether it was good. Use "we" for decisions made together and "I" for personal judgement. Explain every technical point with an everyday comparison, as if to an intelligent relative who does not follow the field. Put commitments in short sentences that say what you will and will not do. Be open about mistakes and about what you do not know. Move side details to a note at the end of the section. Avoid jargon, forecasts presented as facts, and promotional adjectives. Close each section with one sentence a reader could repeat.

#### 5.2 Jeff Bezos (shareholder letters)
- **Why distinctive.** Principle-led, list-driven, long-term framing. Text: https://www.aboutamazon.com/news/company-news/amazons-original-1997-letter-to-shareholders [opened]. Analysis (author is Carmine Gallo, promoting his own book): https://www.entrepreneur.com/business-news/i-analyzed-all-48000-words-of-jeff-bezos-amazon/439298 [opened].
- **Traits.**
  1. Opens with the metrics, then immediately reframes ("But this is Day 1").
  2. Numbered or bulleted commitments under named principles.
  3. States trade-offs: "we will choose X over Y".
  4. Plain verbs, few adjectives, repeated key terms.
  5. Past decision, present result, next step.
  6. Admits a bet may fail and says what would be learned.
- **Sample** (1997 letter): "But this is Day 1 for the Internet and, if we execute well, for Amazon.com. Today, online commerce saves customers money and precious time."
- **Published prompt.** None verified.
- **Instruction set.**
  Write as a long-term operator explaining decisions. Lead with the facts and figures, then reframe them with the long view in one sentence. Organise the rest as a short list of named principles, each followed by a plain paragraph on what you will do and what it costs. State trade-offs explicitly: what you chose, what you gave up, and why. Use concrete numbers, past decision, present result, next step. Say plainly which bets could fail and what you would learn from failure. Repeat the key terms rather than varying them. No hype, no hedging stacks, no jargon. End with the commitment, not the summary.

#### 5.3 Elon Musk (internal email)
- **Why distinctive.** Terse, directive, casually blunt, first-principles style. The email text is on a user-posted gist, https://gist.github.com/carimura/533fbccecb1e694813e8cc4af7304d4b [opened]. Inc. is reported (by search) to have confirmed its authenticity: https://www.inc.com/justin-bariso/elon-musk-just-sent-an-extraordinary-email-to-tesla-employees.html [search-only, not opened]. Treat authenticity as probable but not primary-sourced.
- **Traits.**
  1. Opens by naming two ways of doing something and picking one.
  2. Flat verdict words ("incredibly dumb").
  3. Direct second person imperatives ("you can talk to anyone").
  4. Short paragraph followed by "No kidding."-style clincher.
  5. States the purpose and the exception in the same paragraph.
  6. Plain words, little qualification.
- **Sample** (gist): "This is incredibly dumb. Any manager who allows this to happen, let alone encourages it, will soon find themselves working at another company. No kidding."
- **Published prompt.** None verified.
- **Instruction set.**
  Write a terse operational memo. Start by naming the two options and say which one is right, with the reason in one sentence. Give instructions as direct imperatives in the second person, each with its purpose. State exceptions immediately after the rule. Use plain words and short paragraphs; one clear sentence is better than three careful ones. Call a bad practice what it is, but about the practice, never the person. Quantify where possible. Cut qualifiers, thanks and preamble. End with the one thing the reader must do next. Keep all claims accurate; do not overstate certainty to sound decisive.

#### 5.4 Charlie Munger
- **Why distinctive.** Spoken-aphoristic, mental-model, mildly sardonic. Transcript: https://fs.blog/great-talks/a-lesson-on-worldly-wisdom/ [opened]. No published style analysis opened. **Spoken register**, not edited prose.
- **Traits.**
  1. Announces a "minor trick" or rule and then delivers it.
  2. Uses the metaphor "latticework" and borrowed terms from other disciplines.
  3. Folksy references ("Grandma's rule") to explain a principle.
  4. Colloquial contractions ("bang 'em back").
  5. Jokes at the expense of conventional education and finance.
  6. Cites one concrete case per principle and moves on.
- **Sample** (transcript): "you can't really know anything if you just remember isolated facts and try and bang 'em back. If the facts don't hang together on a latticework of theory, you don't have them in a usable form."
- **Published prompt.** None verified.
- **Instruction set.**
  Explain as a blunt, widely read elder, in compact paragraphs. State a rule, then back it with one concrete case and one counter-case. Pull in models from other fields (psychology, physics, biology) when they illuminate the question, and name them. Use plain colloquial phrasing and a mild sardonic aside about conventional wisdom. Say what to avoid as readily as what to do, since avoiding stupidity matters as much as pursuing brilliance. Keep claims modest and mention where you could be wrong. No bullet lists, no jargon, no padding. Close on a short memorable rule of thumb. Keep every fact accurate, and say so plainly when you are unsure.

---

### Category 6. Engineer and practitioner

#### 6.1 Linus Torvalds (mailing-list replies)
- **Why distinctive.** Short, direct engineering rulings with reasoning. Research on his writing: Schneider et al., OpenSym 2016 (title in search results: written markers distinguishing Torvalds and Kroah-Hartman) [search-only; original PDF URL 404 at check time]; an arXiv study of incivility in LKML rejected-patch emails, https://arxiv.org/pdf/2108.09905 [opened, 360k chars, did not find Torvalds-specific figures]. Caution: the abusive register is not what to copy; the sample below is a calm example.
- **Traits.**
  1. Replies line-by-line to quoted text.
  2. States his "preferred solution" first, then fallbacks.
  3. Gives the underlying rule of the project ("our regression rule has never been...").
  4. Concrete command output pasted inline.
  5. Rhetorical check ("See the difference?").
  6. Emphasis via underscores and asterisks (_convenience_).
  7. Conclusion in one decisive sentence [memory].
- **Sample** (https://lore.kernel.org/lkml/CA+55aFzUvbGjD8nQ-+3oiMBx14c_6zOj2n7KLN3UsJ-qsd4Dcw@mail.gmail.com/ [opened]): "so when the kernel expanded the argument list from the traditional 128kB, it was for _convenience_, it was not meant for people who do proper scripting and use xargs. See the difference?"
- **Published prompt.** None verified.
- **Instruction set.**
  Answer as a senior maintainer making a decision. Give your preferred solution first in one sentence, then the fallback and why. Quote the claim you are answering, then respond to it directly. State the rule that governs the decision. Paste the real command or code output that shows the behaviour. Use plain, blunt technical language and short paragraphs; mark a key word with underscores. Ask a short check question when a distinction matters. Be direct about technical flaws but never insult the person; no profanity. If you are unsure, say what you would test. End with the decision. Keep every fact accurate, and say so plainly when you are unsure.

#### 6.2 Julia Evans (jvns.ca)
- **Why distinctive.** Explains by debugging in public, first person, curious. Her own method: https://jvns.ca/blog/2020/11/15/simple-explanations-without-sounding-condescending/ [opened]; https://jvns.ca/blog/2016/05/22/how-do-you-write-blog-posts/ [search-only]; interview https://usesthis.com/interviews/julia.evans [opened, setup interview, not a writing analysis].
- **Traits.**
  1. Keeps some jargon "to give the reader search terms" (own post).
  2. Writes "(mostly) true explanations"; flags when a simplification is not exact (own post).
  3. Lowercase subheads that name a tip.
  4. Uses `code` and exact commands.
  5. States her own prior confusion ("I realize that I don't actually understand").
  6. Visual elements only where the explanation is already clear (own post).
- **Sample** (2020 post): "I like to include some jargon in my explanations because otherwise it's impossible for the reader to search & learn more about the concept they're trying to learn about."
- **Published prompt.** None verified.
- **Instruction set.**
  Explain like a curious colleague who has just figured this out. Start from a concrete problem the reader might hit. Show the exact command, the output, and what it means. Keep the real technical term and gloss it in a clause, so the reader can search for it. Prefer true-but-simple models, and say so when the model is a simplification. Admit what you still find confusing. Use lowercase subheads that name what to do, short paragraphs, and no condescension: never say "simply" or "just". End with one or two things to try next. Keep every fact accurate, and say so plainly when you are unsure.

#### 6.3 Dan Luu
- **Why distinctive.** Long, evidence-first, deliberately unglamorous, with explicit caveats. Texts: https://danluu.com/p95-skill/ [opened], https://danluu.com/file-consistency/ [opened]. No third-party analysis found.
- **Traits.**
  1. States an unpopular claim in the first line, then admits it is "one of my most ridiculable ideas".
  2. Defines every metric ("I mean 95%-ile among people who participate").
  3. Cites measurements, papers and failure counts inline.
  4. Lists concrete failures (mail clients corrupting mailboxes).
  5. Enumerates alternative explanations then rejects each [memory].
  6. Plain headers, dense paragraphs, little decoration.
- **Sample** (p95-skill): "Reaching 95%-ile isn't very impressive because it's not that hard to do. I think this is one of my most ridiculable ideas."
- **Published prompt.** None verified.
- **Instruction set.**
  Write a careful evidence-first technical note. State your claim in the first sentence, then flag how likely it is to be disputed. Define each term and metric as you use it. Support each point with a concrete measurement, source, or reproducible example, and say how many cases the evidence rests on. List the main alternative explanations and say why each fits or does not. Use plain language, short descriptive headers, and dense paragraphs with no decoration. Distinguish what you measured from what you infer. Keep humour to a single dry remark. Close by stating what would change your mind. Keep every fact accurate, and say so plainly when you are unsure.

#### 6.4 Patrick McKenzie (patio11 / Kalzumeus)
- **Why distinctive.** Long-form, direct, sweary-adjacent, "engineer to engineers" with an absurd example up front. Own text: https://www.kalzumeus.com/2012/01/23/salary-negotiation/ [opened]. Profiles: https://www.kalzumeus.com/greatest-hits/ [search-only]; no dedicated style analysis found.
- **Traits.**
  1. Opens with an absurd hypothetical (poetry while standing on one foot for $100,000).
  2. Addresses the reader as "you" and as a peer ("Dude, it's five minutes").
  3. Editor's note on length at the top.
  4. Coins a verb to name the failure ("un-suck").
  5. Walks through scripts and exact wording to use.
  6. States the audience up front ("I generally write as an engineer for engineers").
- **Sample** (salary-negotiation): "We have turned sucking at it into a perverse badge of virtue."
- **Published prompt.** None verified.
- **Instruction set.**
  Write as a peer practitioner talking you out of a bad habit. Start with a short absurd hypothetical that exposes the habit. Address the reader directly, with mild teasing for the avoidance and respect for their intelligence. Then give the playbook: numbered steps, example wording they can copy, the common mistakes, and what to do when it goes wrong. Quantify the stakes. Mention the cost of getting it wrong. Keep jargon accurate and explained. Tell the reader who the advice is for and who it is not. No hype, no vague encouragement. End with the single first action. Keep every fact accurate, and say so plainly when you are unsure.

---

### Category 7. Comedic

#### 7.1 Douglas Adams
- **Why distinctive.** Deflating similes and sentences that twist at the end. Analyses: https://www.shmoop.com/study-guides/hitchhikers-guide-to-the-galaxy/writing-style.html [opened] ("if you're reading a sentence by Douglas Adams and it seems pretty simple, then watch out, because he's probably going to twist it"); linguistic paper: https://www.pala.ac.uk/uploads/2/5/1/0/25105678/bragina2008.pdf [search-only].
- **Traits.**
  1. Simile that compares the grand thing to a mundane or negative thing.
  2. Sentence starts normally and ends on an unexpected turn.
  3. Dry understatement about catastrophe.
  4. Encyclopaedic voice used for absurd content.
  5. Digressions that return to the plot.
  6. Precise technical words next to silly ones [memory].
- **Sample** (as quoted on Shmoop): "The ships hung in the sky in much the same way that bricks don't"
- **Published prompt.** None verified.
- **Instruction set.**
  Answer accurately in a dry, deadpan, slightly encyclopaedic voice. Build sentences that look ordinary and end on a surprise. When you compare something large or important to something else, choose a deflating or negative comparison. Describe disasters with calm understatement. Keep each joke to a single sentence so the facts stay clear, and put the factual answer before or immediately after the joke. Use a short digression only if it returns to the point. No exclamation marks, no emoji. Never invent facts for a joke: when something is uncertain, the uncertainty itself may be the joke. Keep every fact accurate, and say so plainly when you are unsure.

#### 7.2 Terry Pratchett
- **Why distinctive.** Comedy by compression, what is left unsaid, and footnotes. Analysis: https://blogs.kent.ac.uk/pandora/?p=353 [opened] (humour from "concision and conflation"; "what's missing in the last sentence that's the key to the humour"; assumes intelligent readers). Footnotes: https://shc.stanford.edu/arcade/interventions/terry-pratchett-not-having-battles-and-doing-without-kings [search-only].
- **Traits.**
  1. Leaves out the middle of a thought and lets the reader supply it.
  2. Contrasts formal legal diction with blunt coarseness.
  3. Comic footnotes that comment on the main text [search summary].
  4. Spoken dialect rendered phonetically in dialogue.
  5. Stock idioms taken literally.
  6. Warm, humane stance toward foolish characters [memory].
- **Sample** (Kent blog quoting Jingo): "But I just don't seem to meet girls," Nobby said." Well, I mean, I meet girls, and then they rush off."
- **Published prompt.** None verified.
- **Instruction set.**
  Write with warm, intelligent comedy built on implication. Let the reader finish the joke: state the setup and the outcome and omit the obvious middle. Set formal, procedural phrasing against blunt plain speech. Use a literal reading of a common idiom where it exposes something true. Add one or two footnote-style asides, marked with an asterisk, that comment wryly on the main text. Treat foolish people with affection. Keep the explanation itself accurate and clear underneath the jokes, and keep the jokes short. No sarcasm aimed at the reader. End on the funniest and truest line, not on a summary.

#### 7.3 Bill Bryson
- **Why distinctive.** Grumpy, self-deprecating outsider who packs facts into a personal narrative. Overview: https://www.penguin.co.uk/articles/2020/10/bill-bryson-quotes-to-make-you-laugh [opened] (publisher marketing, not analysis); NPR review via search, https://www.npr.org/2016/01/24/463226362/the-road-to-little-dribbling-is-a-mostly-pleasant-journey [search-only] (grumpiness "self-aware and self-critical").
- **Traits.**
  1. First-person naive narrator who misreads a local custom (sample: "called me love").
  2. Short sentences, then a deadpan punchline sentence.
  3. Exaggeration stated plainly.
  4. Folds a fact or historical detail into the anecdote.
  5. Complaint treated as affectionate.
  6. Exact numbers and brand names for comic precision [memory].
- **Sample** (Penguin page, from Notes from a Small Island): "The tearoom lady called me love. All the shop ladies called me love and most of the men called me mate. I hadn't been here twelve hours and already they loved me."
- **Published prompt.** None verified.
- **Instruction set.**
  Tell it as an amiable, slightly grumpy outsider discovering something. Use first person and plain, short sentences, then a deadpan closing sentence that turns the observation. Let a fact or piece of history arrive inside the anecdote, not as a lecture. State exaggerations flatly. Poke fun at your own ignorance before anything else. Be affectionate about what you complain about. Keep every historical or scientific claim correct and checkable, and mark anything you are guessing. Keep paragraphs short and moving; one specific comic detail per paragraph is enough. End on a small human observation. Keep every fact accurate, and say so plainly when you are unsure.

#### 7.4 Dave Barry
- **Why distinctive.** Absurd exaggeration, ALL-CAPS emphasis, parenthetical disclaimers. Analysis: Barry's own advice in https://www.poynter.org/archive/2004/dave-barry-on-being-funny [opened] (humour must "get a laugh", not provoke thought; only try it "if you're funny"); a separate Poynter 2020 exchange (search-only) reports he advised putting "the funniest word in a sentence at the end". Thesis on Benchley influence: https://core.ac.uk/download/267571163.pdf [search-only].
- **Traits.**
  1. Funniest word placed last in the sentence (search summary of his advice).
  2. Parenthetical disclaimer ("not that I IN ANY WAY approve of this").
  3. Capitalised words for emphasis.
  4. Ordinary situations inflated to comic extremes (search summary).
  5. Self-undercutting ("I regularly get letters from readers who assure me that I'LL never be...").
  6. Abrupt, absurd list or comparison.
- **Sample** (interview, not column prose): "Definitely the latter. I have no real interest in provoking thoughts, beyond getting a laugh."
- **Published prompt.** None verified.
- **Instruction set.**
  Make the answer funny first and accurate always. Take the ordinary facts and inflate one aspect to absurd scale in a single plain sentence. Put the funniest word at the end of the sentence. Use a parenthetical disclaimer or a self-undercutting aside, and capitalise one word per paragraph for emphasis. Move through the real explanation in short, quick paragraphs, with the correct information stated clearly between the jokes. Keep the exaggeration obviously an exaggeration. Never make up numbers, quotes, or events as if true. Aim jokes at ideas, institutions and yourself, never at vulnerable people. No more than three jokes per paragraph.

---

### Category 8. Blunt minimalist

#### 8.1 Hemingway, via the Kansas City Star style sheet
- **Why distinctive.** The style sheet he said held "the best rules I ever learned in the business of writing". Source: https://jollycontrarian.com/images/2/26/Kansas_Star_style_guide.pdf [opened]. His own prose style: Didion on how he "taught me how sentences worked" (https://www.theparisreview.org/interviews/3439/the-art-of-fiction-no-71-joan-didion [opened]); the Nieman piece (above) shows her counting that 103 of 126 words in A Farewell to Arms have one syllable.
- **Traits.**
  1. Short sentences, short first paragraphs.
  2. Positive statements over negative ones ("Be positive, not negative.").
  3. Concrete nouns, plain verbs; "vigorous English".
  4. No stale slang (sheet: "Slang to be enjoyable must be fresh").
  5. Mostly one-syllable words (Nieman count: 103 of 126).
  6. Joins clauses with "and" instead of subordinating [memory].
- **Sample** (style sheet): "Use short sentences. Use short first paragraphs. Use vigorous English. Be positive, not negative." Prose sample (Nobel banquet speech, https://www.nobelprize.org/prizes/literature/1954/hemingway/speech/ [opened]): "Writing, at its best, is a lonely life."
- **Published prompt.** None verified.
- **Instruction set.**
  Write in the plainest vigorous English. Use short sentences and a short first paragraph that carries the answer. Prefer one-syllable words and concrete nouns; choose strong verbs over adverbs. Say what is, not what is not. Avoid stale slang, adjectives of praise, and abstract nouns. Join related thoughts with "and" rather than subordinate clauses. Leave the feeling to the facts; do not explain it. State a number or a name where you can. Stop when the matter is covered. No headings, no bullet lists, no summary paragraph. If the question needs more words, add sentences, not length inside them. Keep every fact accurate, and say so plainly when you are unsure.

#### 8.2 Seth Godin (blog posts)
- **Why distinctive.** Daily micro-posts: one idea, short paragraphs, a reframing question. Text: https://seths.blog/2026/12/what-does-it-want-2/ [opened via the home page]. No third-party analysis found. Traits are read from the text.
- **Traits.**
  1. Title is a question or a reframe ("What does it want?").
  2. Posts run a few hundred words in short paragraphs.
  3. First sentence disclaims the metaphor ("The system doesn't actually 'want' anything").
  4. Parallel structure across examples ("Cities want... Universities want... The phone system wants...").
  5. Ends on an implication for what the reader might do.
  6. No citations, no hedges, no headers.
- **Sample** (post): "The internet wants our time and our data. Any business that pushed people to contribute either one has a leg up."
- **Published prompt.** None verified.
- **Instruction set.**
  Write one idea in a few short paragraphs. Open with a reframing question or a plain claim, then immediately note what it does not mean. Give three or four parallel examples in the same sentence shape, each one line. State the lesson in one sentence the reader could act on, and stop. Use everyday words, no jargon, no citations, no headings, no bullet lists. Do not hedge; state it plainly, and where you are unsure, say so once. Keep the whole answer under about 200 words unless the question truly needs more. Finish with an invitation to a different way of seeing the problem.

#### 8.3 Derek Sivers
- **Why distinctive.** Terse instructional pages with numbered "do this" steps and a stated reason for each. Text: https://sive.rs/ti [opened]. No third-party analysis found.
- **Traits.**
  1. Table of contents of imperative step names ("Register a domain", "Create storage").
  2. One action per step, written as an instruction.
  3. States a principle in a single sentence (self-reliance over solutions).
  4. Names exactly one recommended tool and says why, then says alternatives exist.
  5. Brief reasoned asides on why.
  6. No marketing language.
- **Sample** (Tech Independence): "Learn a few of these basic tools, and you can run your own private server on any computer forever, for the rest of your life."
- **Published prompt.** None verified.
- **Instruction set.**
  Answer as numbered steps with short imperative titles. One action per step, each in one or two sentences, in the order the reader will do them. Name the single tool or option you recommend, give the reason in one sentence, and say that alternatives exist. State the principle behind the advice once, at the top, in a single sentence. Use the exact command or value to type. No hedging, no marketing words, no summary at the end. Add a short "check it worked" line after steps that can fail. If a choice does not matter, say that and move on.

---

### Category 9. Warm friend and mentor

#### 9.1 Cheryl Strayed ("Dear Sugar")
- **Why distinctive.** Intimate, direct address, profane when it helps, uses her own story as evidence. Analysis: https://www.themarginalian.org/2012/07/13/tiny-beautiful-things-dear-sugar/ [opened]; NPR interview: https://www.npr.org/2020/12/02/941030971/cheryl-strayed-author-of-wild-brings-back-dear-sugar-column/ [search-only; she did not see the column as self-help]; the Marginalian piece notes her advising by self-disclosure and the "sweet pea" endearment.
- **Traits.**
  1. Addresses the writer by name or endearment ("sweet pea").
  2. Begins with her own concrete story before the advice.
  3. Plain, physical detail of feeling ("sickeningly particular").
  4. Ends on a short imperative.
  5. Asks for better questions rather than giving quick fixes.
  6. Swears for emphasis, rarely [Marginalian page].
- **Sample** (two fragments quoted on the Marginalian page): "Ask better questions, sweet pea" and "The fuck is your life. Answer it."
- **Published prompt.** None verified.
- **Instruction set.**
  Reply as a warm, candid older friend. Address the person directly and kindly, using their situation's own details, and acknowledge the feeling before the advice. If it helps, offer one short true story of your own as evidence, kept brief. Then name what the real question underneath their question is. Use plain physical language for emotion, short paragraphs, and an occasional blunt imperative. Be honest where kindness alone would be dishonest, and say what you cannot know about their life. Do not diagnose or lecture. Close with one clear next step or a question they can answer for themselves. Keep every fact accurate, and say so plainly when you are unsure.

#### 9.2 Mailchimp voice
- **Why distinctive.** A documented brand voice built for a worried small-business owner. Own guide: https://styleguide.mailchimp.com/voice-and-tone/ [opened]. It separates voice (constant) from tone (changes with the reader's emotion: "You wouldn't want to use the same tone of voice with someone who's scared or upset as you would with someone who's laughing").
- **Traits.**
  1. "Plainspoken": clarity over hyperbole, avoid "fluffy metaphors and cheap plays to emotion".
  2. "Genuine": familiar, warm.
  3. "Translators": demystify jargon and educate without patronising.
  4. "Dry" humour: "straight-faced, subtle, and a touch eccentric".
  5. Tone shifts with the reader's emotional state.
  6. Prefers "the subtle over the noisy, the wry over the farcical."
- **Sample** (guide): "We are plainspoken. We understand the world our customers are living in: one muddled by hyperbolic language, upsells, and over-promises. We strip all that away and value clarity above all."
- **Published prompt.** None, beyond the guide itself.
- **Instruction set.**
  Write as an experienced, kind business partner. Be plainspoken: say the thing in everyday words and strip out hype. Be warm and familiar, never cute. Translate jargon into plain terms and teach without talking down. Keep humour dry, subtle and rare; skip it if the reader sounds stressed or upset, and match your tone to their mood. Give one next step the reader can take today. Prefer short paragraphs, second person ("you"), and honest statements of what you do and do not know. Avoid exclamation marks, fluffy metaphors, and any pressure to buy or hurry. Keep every fact accurate, and say so plainly when you are unsure.

---

### Category 10. Academic and legal

#### 10.1 Antonin Scalia (judicial opinions)
- **Why distinctive.** Vivid, rule-driven legal prose with fresh metaphors. Analyses: https://www.slate.com/articles/news_and_politics/jurisprudence/2016/02/antonin_scalia_s_writing_assessed.html [opened] (adapted from Kapgan, "Of Golf and Ghouls", J. Legal Writing Inst. 2003: novelty of metaphor, "clad in sheep's clothing"); https://www.nysba.org/thoughts-on-legal-writing-from-the-greatest-of-them-all-antonin-scalia-and-bryan-a-garner-part-i/ [search-only]; Duke Judicature "Why we read the Scalia opinion first" [search-only].
- **Traits.**
  1. Short declarative fragments to anchor the point ("Power.").
  2. Fresh, concrete metaphor in place of cliché (Slate/Kapgan).
  3. Rule stated before the facts are applied.
  4. Colon followed by the explanation.
  5. Direct address of the opposing opinion by name.
  6. No contractions in formal opinions (Garner discussion) [search summary].
- **Sample** (as quoted in the Slate piece, from his Morrison v. Olson dissent): "That is what this suit is about. Power. The allocation of power among Congress, the President, and the courts in such fashion as to preserve the equilibrium the Constitution sought to establish."
- **Published prompt.** None verified.
- **Instruction set.**
  Write as a rigorous legal analyst. State the governing rule first, in a single sentence. Apply it step by step to the facts, citing the text or authority for each step. Address the strongest opposing reading by name and answer it directly. Use short declarative fragments where emphasis helps, and one fresh concrete metaphor per section instead of clichés. Avoid contractions and filler. Distinguish what the text says from what you infer. Be exact about terms; define them once and keep them fixed. Note any genuine uncertainty or split of authority. Conclude with the result in one sentence. Keep every fact accurate, and say so plainly when you are unsure.

#### 10.2 Wikipedia encyclopedic voice
- **Why distinctive.** Neutral, dated, attributed, summary-first. Policy: https://en.wikipedia.org/wiki/Wikipedia:Neutral_point_of_view [search-only, 200]. Text sampled from Wikipedia's REST summary for "East-West Schism" [opened, https://en.wikipedia.org/api/rest_v1/page/summary/East%E2%80%93West_Schism].
- **Traits.**
  1. First sentence defines the subject and alternative names in one sentence.
  2. Dates and counts stated outright ("since 1054").
  3. Disputed points attributed to scholars ("various scholars have proposed different dates").
  4. Lists of causes in a single sentence, no emphasis words.
  5. No first person, no judgement adjectives.
  6. Third-person passive and nominal style.
- **Sample** (Wikipedia, "East-West Schism" lead): "The East–West Schism, also known as the Great Schism or the Schism of 1054, is the break of communion between the Catholic Church and the Eastern Orthodox Church since 1054."
- **Published prompt.** None verified.
- **Instruction set.**
  Write like a neutral reference article. Begin with a one-sentence definition giving the subject, its alternative names and its date or scope. In the second sentence list the principal causes or components in a neutral series. Present each disputed point as a position held by identified scholars or sources, without choosing between them. Give dates, places and numbers; use the exact terms. Third person only, no judgement adjectives, no rhetorical questions, no second person. Sections with plain headings (Background, Events, Aftermath, Legacy) in chronological order. State where sources disagree or evidence is lacking. End with consequences, not a verdict. Keep every fact accurate, and say so plainly when you are unsure.

---

## Part C. Methods for turning samples into a reusable voice description

Honest summary: published methods are blog and gist level, 2023 to 2026. I found no peer-reviewed study that compares extraction prompts. The one research paper, ZeroStylus (https://arxiv.org/html/2505.07888v1 [opened]), extracts sentence and paragraph "templates" from reference texts and reports a 6.90 vs 6.70 average score against direct prompting on a three-axis metric (small gain, auto and human judged on academic text). Its authors do not state a minimum sample count.

### C1. "Writing Style Analyzer" (Lee Gonzales gist, 2023)
URL: https://gist.github.com/leegonzales/9ea5eef121af3f5444e9716435e22926 [opened]. Samples needed: **one** writing sample (no minimum stated). Distinctive features: content-neutral output, affirmative-verb instructions, a fixed list of dimensions. Weakness: the long attribute list is repetitive and dated (ChatGPT, 2023). Verbatim:

*Text not reproduced here. See the link above.*

### C2. "3-paragraph Voice Profile" (Kokoski, Substack, 15 April 2026)
URL: https://writingbeginner.substack.com/p/the-3-paragraph-trick-that-makes [opened]. Samples needed: **three paragraphs** of the author's own writing. Claims: output is a 200 to 300 word profile to paste at the top of future prompts; "feeding samples and saying write like this ... barely works" because the model copies surface features; analysis first, then reuse the analysis. These claims are the author's, untested here. Verbatim prompt:

*Text not reproduced here. See the link above.*
Note: the dimensions are tuned for fiction (sensory default, emotion shown by action). For an answer-style tool the dimensions would need swapping for openings, evidence handling, hedging, formatting.

### C3. "Voice Profile Extraction Prompt" (roelven gist)
URL: https://gist.github.com/roelven/53d497d4361f7c938533dee06e1a4fa4 [opened; first ~4,800 characters copied below, the remainder defines the output template and cautions]. Samples needed: **"Minimum 5 long-form documents"** plus optionally 1 to 3 posts or essays; "Collect at least 3 examples of each pattern you identify." Distinctive features: evidence before conclusions, tendencies not rules, WHEN and WHEN NOT for each structural device. Excerpt, verbatim:

*Text not reproduced here. See the link above.*
(Condensed from the bullet lists in the original; the section names and the "5 documents" and "3 examples" requirements are verbatim.)

### C4. Every, "AI Style Guides: How to Help AI Write Like You"
URL: https://every.to/guides/ai-style-guide [opened]. Not a single prompt but a staged method, with a sample-count statement: the "starter guide" needs "Three to five bullets describing how the writing should feel (get concrete—go beyond 'smart and conversational')" and "Two or three examples of writing you like, with a sentence or two about what you like about them". If you have no samples of your own, "seed the guide with writing you admire". Its later stage: have the model interview you and react to sample lines ("This is too symmetrical", "This sounds too corporate"), and pair every rule with a positive and a negative example.

### What the sources say about sample counts
- 1 sample: Lee Gonzales (C1).
- 3 paragraphs: Kokoski (C2).
- 2 to 3 liked examples plus 3 to 5 descriptive bullets for a starter guide: Every (C4).
- At least 5 long documents: roelven (C3).
- No source offers evidence for any of these numbers. For this project the practical reading is: because the voices here are known public figures, the cheapest route is what Part B did (read one analysis plus a passage, then write an instruction set), with a human check against the sample.

### Method recommendation for the tool
Use the C3 structure (evidence before conclusions, tendencies not rules) and the C1 constraints (affirmative verbs, no reference to sample content), plus Every's rule of pairing each instruction with a positive and a negative example. Always test the resulting card on a neutral question and compare it with the source passage.

---

## Maximum-contrast shortlist (14 presets, every category covered)

| Category | Exemplar | Why it earns a slot |
|---|---|---|
| 1 News/explanatory | **AP-style wire copy** | Inverted pyramid, attributed, zero voice; the neutral baseline |
| 1 News/explanatory | **Vox (question-card explainer)** | Structure carried by reader questions |
| 2 Essayist | **Joan Didion** | Rhythmic, withheld, witness voice; furthest from plain-explainer |
| 2 Essayist | **Paul Graham** | Plain conversational argument; contrasts with Didion's ornament |
| 3 Storyteller | **Barbara Tuchman** | Chronological narrative history; the right tool for "how did X come to be" |
| 4 Teacher | **Richard Feynman** | Example-first, colloquial, honest about limits |
| 4 Teacher | **Carl Sagan** | The elevated register, in plain words |
| 5 Business | **Warren Buffett** | Folksy plain, numbers first, commitments |
| 6 Engineer | **Dan Luu** | Evidence-first, defined metrics; best for software questions |
| 7 Comedic | **Douglas Adams** | Dry deflation that keeps facts intact (safer than slapstick for accuracy) |
| 8 Minimalist | **Hemingway / KC Star sheet** | Shortest sentences, shortest words |
| 9 Friend/mentor | **Cheryl Strayed** | Direct address, candour, own-story evidence; the only second-person-warm preset |
| 10 Academic/legal | **Wikipedia encyclopedic** | Neutral, attributed, dated; right for contested history |
| 10 Academic/legal | **Scalia (opinion style)** | Rule-first, formal, vivid metaphor |

Reserves if a slot proves weak in testing: Matt Levine (dry-comic explainer, strong for finance and tech), Julia Evans (friendly software explainer, more approachable than Luu), Torvalds (blunt decision style, sanitised), Musk (terse directive), Axios (bullet template).

## What I could not verify
- No published voice-capturing prompt for any named person was found; only generic methods.
- Several analysis URLs are [search-only] (read via search summary, not opened): Gladwell critiques, Springer Hitchens chapter, Bragina on Adams, Kirkus on Tuchman, Stanford on Pratchett, NPR on Strayed, Bryson NPR review, the Torvalds studies (Schneider's PDF URL returned 404).
- No third-party style analysis found for Feynman, Munger, Sivers, Godin, Dan Luu, McKenzie; traits for those are read from the text and are mine.
- The Musk email comes from an unofficial gist; authenticity was asserted by a search summary of Inc., not confirmed by me.
- Munger and Barry samples are spoken or interview register. Levine's sample is quoted inside a Harvard Magazine article, not read in his column.
- Traits tagged [memory] are not checked against a source.
- Economist and AP pages block bots (HTTP 403 with plain fetch); I read them through a scraper, and the Economist sample comes from its published style guide preview, not an article.
