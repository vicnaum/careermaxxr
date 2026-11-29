# D5 — Structuring what you say and write

This domain is about the shape of what you say and write: the order of ideas, how many there are, how plainly they are worded and how they end. For a Staff Engineer it is where technical judgment either reaches decision-makers or dies in the weeds: design docs and RFCs, exec updates, answers to a VP's question in a meeting, status notes, decks, recaps and requests to other teams. Good structure makes you sound senior; rambling, jargon and buried asks quietly cost you credibility even when the work is excellent.

A few big ideas organise it. Know your point before you start: what you want people to think, feel and do, and the one sentence they should remember. Lead with the answer, then support it with about three grouped, ordered points, signposted aloud in speech and made visible with headings in writing. Say less: one strong point, short sentences, short turns, then stop. Translate for the listener: plain words, analogies and business impact instead of jargon. Always land on a recommendation and a clear ask, and close every decision with a written who-what-when.

The main tensions are about context. Answer-first is the default, but when a conclusion will surprise or meet resistance, give the reasons first (Minto reserves this for surprising conclusions); in stories, a held payoff beats an up-front headline, but never in status reports. Brevity helps until the audience lacks what it needs to understand you, and sources disagree on whether being understood is your job (most say it is). Slides should be sparse when you present them and dense when they will be pre-read or forwarded. Sources split on showing rejected alternatives (always, to pre-empt 'did you consider X?') versus only when the reader already has them in mind; on memorised answer frameworks versus deeper understanding; and on using AI to draft versus writing important messages yourself. Choose by audience, channel and stakes.

## 1. Know your goal, point and audience first

_Before you open your mouth or the doc, decide what you want them to think, feel and do, the one sentence they should remember, and who exactly you're talking to._

### D5.001 Decide what you want them to think, feel and do · `core`

**Rule.** Before any meeting or message, decide what you want the other person to know or think, feel, and do, and build what you say backwards from that.  
**Why it works.** Rambling comes from not knowing your end goal, so you voice your thinking process; people also neglect emotion and stay vague on action. A defined target tells you what to say and what to leave out.  
**How.** Write the three outcomes; pick the thought you want them to have when you finish; then choose the wording most likely to be received well in that context.  
**Limits.** Don't become so goal-directed that you turn rigid and ignore what others are asking.  
**For a Staff Engineer.** Before a cross-team sync, write: they should know the deadline moved, feel it's handled, and approve the new plan.  
**Sources.** YouTube: askvinh ×4; YouTube: JeffersonFisher ×2; Think Faster, Talk Smarter ×1 · evidence: assertion 6, first-hand 1 · situations: meeting-facilitation, exec-update, 1on1-manager, presenting

> "A goal isn’t simply our intended meaning but also the broader impact we intend that meaning to have." — Think Faster, Talk Smarter, Dimension #1—Precision: “Um, What’s the Point Exactly?”

### D5.002 Build everything around a one-sentence central message · `core`

**Rule.** Very early, boil your presentation or document down to one central idea you can say in a sentence, and make every part support it.  
**Why it works.** Audiences give partial attention and can't remember a stream of slides; one thesis driven through the whole thing gives them a frame and gives you a filter for tangents. Once the thesis and main points exist, the opening and close are reflections of them, and a crafted sentence becomes what people remember.  
**How.** Write the sentence and three main points first; state it early in plain English, set off with pauses; cut anything that isn't need-to-know.  
**For a Staff Engineer.** Before a quarterly architecture review, write 'We must consolidate our three queues this year', the line you want execs to repeat, and remove every slide that doesn't serve it.  
**Tensions.** YouTube: alexanderlyon says a thesis can be conveyed through examples rather than stated outright.  
**Sources.** YouTube: alexanderlyon ×8; The Charisma Myth ×1 · evidence: assertion 3, anecdote 3, first-hand 2, research 1 · situations: presenting, exec-update, written-proposal, design-review

> "you really want to make sure that you can boil down your main point to one sentence they call this a thesis statement in essays" — YouTube: alexanderlyon, A3O4mbU_7SU [00:00]

### D5.003 Clarity is your job: know the audience · `core`

**Rule.** Take responsibility for being understood: analyse what the audience knows, thinks and wants, pitch at their level, and decide in advance what to say.  
**Why it works.** People who don't get your idea are rarely stupid; you failed to know them. Assuming they know what you know loses them, assuming they know nothing sounds condescending. Busy senior listeners lose patience with improvised explanations, and experts have spent thousands of hours learning but almost none explaining.  
**How.** Before speaking, spend a few minutes on: what they know, what they think of you and the topic, where they'll resist, what motivates them. Practise explaining as a separate skill: capture, structure, practise, iterate.  
**Limits.** As the listener, flip it: take responsibility for understanding (Radical Candor).  
**For a Staff Engineer.** Before a review with the CFO, figure out what they already know about cloud costs and whether they see your team as the cause, then pitch the explanation there.  
**Sources.** YouTube: askvinh ×2; Radical Candor ×1; Think Faster, Talk Smarter ×1; YouTube: alexanderlyon ×1 · evidence: anecdote 2, assertion 2, first-hand 1 · situations: exec-update, presenting, cross-team-alignment, skip-level

> "It was his responsibility to make the ideas that seemed so obvious to him equally obvious to FDR. He failed." — Radical Candor, Be clear to others

### D5.004 Pin down the one question you're answering · `standard`

**Rule.** Before writing or speaking, state the single question your audience has and the answer you want them to take away; if you have two questions, collapse them; if you can't state it, fix that first.  
**Why it works.** Most unclear documents describe findings without answering the question asked, and writers unsure of their point hide it in vague purpose statements. The whole document pivots on the question, which exists because of the reader's situation; two linked questions are really one. Asking whoever requested a talk what the audience should take away surfaces the real success criteria.  
**How.** Work top-down: subject, reader's question, answer, then check against situation and complication; if stuck, work back from the points you want to make to the question they answer. Most business messages answer one of: what should we do, should we do it, how do we do it, why did it happen.  
**Limits.** When your thinking isn't developed enough to know the question, work bottom-up (The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.)).  
**For a Staff Engineer.** Before an RFC write 'Question: should we adopt gRPC for internal APIs? Answer: yes, for new services only'; if you can't, you're not ready to write it.  
**Sources.** The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×4; The Minto Pyramid Principle (3rd ed.) ×1; The Next Conversation: Argue Less, Talk More ×1; YouTube: askvinh ×1 · evidence: first-hand 4, assertion 2, anecdote 1 · situations: written-proposal, presenting, exec-update, incident-postmortem

> "The purpose of the entire exercise is to make sure you know what Question it is you are trying to answer" — The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.), The Top-Down Approach

### D5.005 Agree the result or decision the work must serve before you start · `standard`

**Rule.** Before a meeting, analysis, presentation or project, nail down the specific outcome, decision or success criterion it serves, and for complex deliverables agree the outline first.  
**Why it works.** Without a stated goal, activity feels like progress, meetings end in mushy conclusions, people optimise for different outcomes, and you produce correct work that answers the wrong question. Mismatched deliverables come from under-specified requests plus builders who don't ask; without a success criterion work feels endless. A goal decides what material is relevant; reviewing the blueprint catches wrong scope before effort is sunk.  
**How.** Write the outcome you want from each meeting; ask what decision an analysis feeds; clarify requests with probing questions and examples; define success up front; agree outline and success metrics, then flesh out.  
**For a Staff Engineer.** When a VP asks for 'an analysis of our infra costs', ask whether it informs a cut, a migration or a budget, and share an outline before two weeks of work; open a sync with 'by the end we need a decision on the API owner'.  
**Sources.** YouTube: theseriouscto ×3; YouTube: JeffSu ×3; High Output Management ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 4, assertion 4 · situations: decision-request, meeting-facilitation, scope-negotiation, 1on1-manager, cross-team-alignment, written-proposal, presenting

> "Now, again from your worksheet, begin to draw conclusions and specific examples to support them." — High Output Management, 026.jpeg / 027.jpeg - sample annotated performance review

### D5.006 Decide the recommendation before building slides · `standard`

**Rule.** Work out the insight and recommendation first; slides are only the visualization layer of thinking already done.  
**Why it works.** Business presentations exist to drive a decision; polished slides without a clear recommendation fail at the critical part.  
**How.** Write down the decision you want and the argument for it before opening the slide tool.  
**Limits.** Fine to skip for low-stakes presentations.  
**For a Staff Engineer.** Before a migration-proposal deck, write the one-paragraph recommendation and the ask; if you can't, the deck isn't ready.  
**Sources.** YouTube: JeffSu ×1 · evidence: first-hand 1 · situations: presenting, decision-request, written-proposal

> "Remember, we're not here to just perform market research. We're here to give our client a recommendation." — YouTube: JeffSu, mi2vCsP1oKY [02:01]

### D5.007 Decide your ask before you draft · `standard`

**Rule.** Know your call to action before writing, and frame requests as 'we want X; to do it we need you to do Y; here is how', with time-ordered steps.  
**Why it works.** A predetermined destination lets every part of the message build toward it, so the ask feels natural. A request plants a question the reader didn't have; if you haven't pinned it down, the document drifts. 'How?' questions are answered by steps.  
**How.** Write the ask first; write down the reader's implied question; answer with steps.  
**For a Staff Engineer.** Before messaging another team's lead, write the one sentence of what you need from them; build the rest of the message around it.  
**Sources.** YouTube: alexanderlyon ×1; The Minto Pyramid Principle (3rd ed.) ×1 · evidence: assertion 2 · situations: cross-team-alignment, written-proposal, decision-request

> "So if you figure out what this call to action is before you draft your message, everything else in your message can build persuasive momentum toward that moment." — YouTube: alexanderlyon, H1TwgGPLlLY [02:00]

### D5.008 Boil it down to one takeaway · `standard`

**Rule.** Reduce many points or features to one memorable takeaway or short slogan, and make trade-offs about what to cut, even others' work.  
**Why it works.** Audiences retain one message, not a list; a single takeaway is what spreads. A direction works only if people follow it when you're not in the room, and a slogan sticks and gets retold. Everything feels important and there's social pressure to include each contributor, but including everything dilutes the key message.  
**How.** Lead with the single strongest insight. Compress a strategy into a short, repeatable phrase.  
**For a Staff Engineer.** A technical strategy needs a one-line version ('one way to deploy') engineers can quote in design reviews when you're absent.  
**Sources.** YouTube: JeffSu ×2; The Staff Engineer's Path ×1 · evidence: assertion 2, anecdote 1 · situations: presenting, exec-update, cross-team-alignment

> "This is a place where the pithy one-liner or “bumper sticker” slogan I mentioned earlier can really shine." — The Staff Engineer's Path, Work on your story

### D5.009 Make it about the listener: what's in it for them · `standard`

**Rule.** Shape each message to the actual listener's knowledge, scope, purpose and mindset, organised around what they gain rather than how you look.  
**Why it works.** Every listener asks 'why does this matter to me?' and trades time for their own benefit; a generic or self-focused message lands with one audience and falls flat with another. Emotional and analytical processing inhibit each other, so match the appeal to their mindset.  
**How.** List what each audience gains; choose examples from their world; adjust depth and what they must do with it.  
**Limits.** Emotional add-ons can undercut messages about high-consequence decisions with strong arguments.  
**For a Staff Engineer.** The same migration update is a risk/cost note for the VP, a timeline for PMs and an API change list for engineers; pitch to product teams in terms of their shipping speed.  
**Sources.** YouTube: alexanderlyon ×4; YouTube: askvinh ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: assertion 3, anecdote 1, research 1, first-hand 1 · situations: exec-update, presenting, cross-team-alignment, written-proposal

> "An executive wants the big picture implications." — YouTube: alexanderlyon, TfWU_tl9KOE [07:03]

### D5.010 Pitch the message at your audience's altitude · `standard`

**Rule.** Decide the depth, length and version of a message from the audience: bottom line for executives, takeaways plus context for the team, full detail for reference docs.  
**Why it works.** Executives need brevity, analogies and actionable choices; engineers need detail and terminology; one deck rarely serves both. Busy people won't read long documents, which sit unread in tabs. Brilliant work explained in the weeds lands as zero. Senior people value their time, so pre-filtered data gets faster review. A message built from what the situation needs fits better than one cast in a fixed mode in advance.  
**How.** Prepare separate executive and technical versions. Make documents skimmable and concrete and offer shorter versions. Send seniors data already filtered to what they need. Don't consider work done until you can say why it matters in 10 seconds. Decide whether to inform or persuade after analysing audience, goals and occasion.  
**For a Staff Engineer.** A design proposal often needs a one-page exec brief with options and costs plus the full RFC for reviewers; sending execs the RFC means it won't be read.  
**Sources.** YouTube: JeffSu ×2; Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: ALifeEngineered ×1; The Staff Engineer's Path ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 3, assertion 3 · situations: exec-update, design-review, written-proposal, presenting

> "Ask yourself, if I had 10 seconds to explain why this work matters, what would I say? That's your altitude for senior stakeholders." — YouTube: ALifeEngineered, qn4T9QciJ44 [07:05]

## 2. Lead with the answer

_Put the conclusion, status or ask first and the support after, with one deliberate exception for conclusions that will meet resistance._

### D5.011 Lead with the answer · `core`

**Rule.** Put your conclusion, recommendation, status or request in the first sentence, then the supporting points, then detail only as needed, even if you reasoned your way there bottom-up.  
**Why it works.** People narrate in the order they discovered or lived things, which buries the answer. Readers and executives skim until bored and may only read the first line; managers relay that line to their own bosses. A listener given background first must hold it in memory without knowing where it leads, drifts, latches onto stray words and fills the gap with worst-case guesses or the wrong relationship between ideas. Winding up to the point creates anxiety and defensiveness, people judge the rest by the strength of what comes first, and senior people read a slow build-up or a monologue as poor judgment.  
**How.** Know your point before you start. Open with one concise, action-led sentence in terms of impact the audience cares about; then two or three supporting points; then data. Say what you are and aren't asking for, and in leadership meetings state the ask at the start and again at the end. Drop throat-clearing openers. Lead with the outcome you achieved rather than the method. With seniors keep to at most three items and short turns so it becomes a dialogue. Practise by summarising others' rambling updates bottom-line-first; catching yourself saying 'so basically what I'm trying to say' means you went bottom-up.  
**Limits.** Can feel abrupt to people used to build-ups. Applied to personal disagreements the recommendation-plus-proof format comes across as cold and combative. Adapt meeting templates to company style (An Elegant Puzzle). When the other person asks for context, give it; casual catch-ups don't need it. Occasionally a checklist run-through is appropriate (The First 90 Days).  
**For a Staff Engineer.** Open an exec update, design-doc summary or 'where are we on X?' answer with the recommendation or status ('we will slip two weeks; I need a decision on X'), not the history of the investigation, and restate the ask before the meeting ends.  
**Tensions.** YouTube: askvinh suggests context, then the core point, then why it matters; D5.012 reserves reasons-first for conclusions that will meet resistance.  
**Sources.** YouTube: JeffSu ×9; YouTube: ALifeEngineered ×6; YouTube: askvinh ×6; YouTube: alexanderlyon ×5; YouTube: JeffersonFisher ×4; The Next Conversation ×2; An Elegant Puzzle ×2; Think Faster, Talk Smarter ×1; The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×1; The Minto Pyramid Principle (3rd ed.) ×1; Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1; The Charisma Myth ×1; The First 90 Days ×1 · evidence: assertion 23, first-hand 15, anecdote 3 · situations: exec-update, decision-request, written-proposal, 1on1-manager, interview, presenting

> "it's fine to think from the bottom up but if you want a clear and impactful presentation you want to present from the top down" — YouTube: JeffSu, qcis85AStL4 [03:02]

### D5.012 Give reasons first when the conclusion will meet resistance · `core`

**Rule.** When your conclusion will surprise or be resisted, walk people through your facts and reasoning before you state it, and show how you got there.  
**Why it works.** Once people hear a conclusion they disagree with, they stop listening and build counter-arguments, so reasons given afterwards look like justification for an arbitrary position. Logic that seems self-evident to you isn't to others; showing your path invites correction and makes acceptance more likely. A surprising conclusion triggers 'Why? Are you sure?', so the reader needs the chain first.  
**How.** Give interests, reasoning and objective standards, then the proposal. For a sensitive view, share your facts, then your conclusion, then ask for their view, speaking tentatively and inviting challenge. Otherwise default to the answer first; switch to reasoning-first only when the conclusion is alien to what the reader expects or the action can't be understood without the logic.  
**Limits.** Minto limits reasoning-first to surprising conclusions or actions that need the logic to be understood (The Minto Pyramid Principle (3rd ed.)).  
**For a Staff Engineer.** When proposing to deprecate a system another team loves, lay out the incident data and cost numbers before saying 'so I think we should sunset it', and invite them to poke holes in the reasoning.  
**Tensions.** Conflicts with lead-with-the-answer advice (The Next Conversation, see D5.011, YouTube: ALifeEngineered,, YouTube: JeffersonFisher, see D5.011); The Minto Pyramid Principle (3rd ed.) reconciles them by reserving reasons-first for surprising conclusions.  
**Sources.** Getting to Yes ×2; The Minto Pyramid Principle (3rd ed.) ×1; Crucial Conversations ×1; Radical Candor ×1 · evidence: anecdote 3, assertion 2 · situations: decision-request, pushback-from-senior, cross-team-alignment, written-proposal

> "If you want someone to listen and understand your reasoning, give your interests and reasoning first and your conclusions or proposals later." — Getting to Yes, Talking about interests

### D5.013 Say up front what it's about and what you need from them · `standard`

**Rule.** In the first few words name the topic, then say what you want from the listener (approval, input, help or just a heads-up), your headline, and for longer talks a brief road map.  
**Why it works.** Listeners silently ask what you're talking about, why you're telling them and what your point is; until that's answered they spend attention guessing, can't tell what to listen for and jump to conclusions. The brain struggles to process information until it knows what to do with it. When people know what's coming they relax and follow.  
**How.** Open with 'I need your approval on…' or 'FYI, no action needed'. Then three sentences: context, intent, key message. For longer talks say where you're going and not going.  
**For a Staff Engineer.** Start a 1:1 or an email to your director with 'Quick one about the Q3 plan; I need your call on staffing; my recommendation is to delay feature X' before any details.  
**Sources.** YouTube: alexanderlyon ×4; Think Faster, Talk Smarter ×1 · evidence: assertion 3, research 1, first-hand 1 · situations: exec-update, decision-request, 1on1-manager, meeting-facilitation, written-proposal, presenting

> "Now, the easy way to avoid this is after providing context, you literally tell the other person what you want them to do with the information you're giving them." — YouTube: alexanderlyon, IbpPnT66XWI [04:03]

### D5.014 Tell stories as a three-layer pyramid · `standard`

**Rule.** Structure a story or answer as a short headline, a roughly two-minute core of what you did, and a base of detail you give only when asked.  
**Why it works.** The listener (e.g. an interviewer taking notes) needs two or three signals they can write down and defend; too little gives them nothing, too much buries it. STAR-style formats push people into chronological storytelling, while top-down delivers the answer first and lets the listener choose where to go deeper.  
**How.** Prepare a ~15-second headline, a two-minute core, and deeper detail held in reserve. Deliver top-down and let questions pull out the depth.  
**Limits.** Telling it upside-down (all breadth and depth up front) causes rambling and forces the listener to interrupt.  
**For a Staff Engineer.** Use this for promo-packet narratives and interview loops: one-line impact headline, the two-minute version of what you drove, and the deep technical detail ready for follow-ups.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: first-hand 2 · situations: interview, promo-case, exec-update

> "So, think about it in terms of a pyramid with three layers, right? So, the very first is like the headline." — YouTube: ALifeEngineered, kt7HzEMHYbU [06:02]

### D5.015 Deliver the conclusion, not your decision tree · `standard`

**Rule.** When someone needs your position, think silently and deliver the conclusion rather than narrating your reasoning aloud.  
**Why it works.** Thinking aloud leads listeners down multiple paths, confuses them and makes even experts sound unsure.  
**How.** Pause, decide, then state the answer and the key reason.  
**Limits.** Thinking aloud is appropriate when brainstorming together.  
**For a Staff Engineer.** When the VP asks 'can we ship Friday?', give the yes/no and the main risk, not a tour of every consideration.  
**Sources.** YouTube: askvinh ×1 · evidence: first-hand 1 · situations: exec-update, decision-request

> "You're showing them a rough draft when what they want is actually the final version." — YouTube: askvinh, aA3O-mczM_8 [07:03]

## 3. Openings and persuasive arcs

_Reusable shapes for introductions and pitches: situation-complication-question-answer, problem-solution-benefit and their senior-audience variants._

### D5.016 Open with situation, complication, question, answer · `core`

**Rule.** Introduce a document, presentation or short pitch as a brief story: the situation the audience already accepts, the complication that changed it, the question that raises, and your answer as the thesis.  
**Why it works.** Reminding people of what they know makes them receptive before you say anything disputable, while contested claims in the opening trigger argument before they reach your answer. The complication creates tension and a sense of need, and shows you understand their constraints, turning a demand into a joint problem; the question makes the answer feel like theirs. Listeners accept a proposal far more readily once they've heard the problem motivating it. Plain chronology isn't analysis, so the story of what happened belongs in the introduction, not the body.  
**How.** Write the opening to remind rather than inform: only familiar facts, but enough to show a problem exists and your solution is plausible; tell the background in the order the reader lived it so the last known thing is the complication; keep it shorter the closer you are to the reader. Then the recommendation, with supporting points as the body. For a short spoken or Slack pitch, one beat each: what we all know, what changed, what I recommend. Asking the question aloud makes a talk slightly interactive.  
**Limits.** If you find yourself adding exhibits to the introduction, you are overstating the obvious.  
**For a Staff Engineer.** First paragraph of an RFC or Slack proposal: 'All services deploy through one pipeline; build times tripled this year; how do we get under ten minutes? Split the monorepo build.'  
**Sources.** YouTube: alexanderlyon ×4; The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×4; YouTube: JeffSu ×3; The Minto Pyramid Principle (3rd ed.) ×3; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 8, first-hand 6, anecdote 1 · situations: written-proposal, exec-update, decision-request, presenting, design-review

> "This classic pattern of story-telling—Situation, Complication, Question, Answer— permits you to make sure that you and the reader are “standing in the same place”" — The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.), The Introductory Flow

### D5.017 Persuade with problem, solution, benefit · `core`

**Rule.** To persuade or ask for funding, headcount or help, present the problem in the audience's terms, then your solution, then the benefits, biggest first.  
**Why it works.** People only care about a solution once they feel the need; a problem described in their terms makes the solution feel made for them, and the benefit at the end lets them picture the payoff. A simple skeleton frees attention to read the listener and adjust; spoken labels ('the problem is', 'my suggestion is') make the structure obvious, and the biggest benefit captures attention while it's freshest.  
**How.** Open with the problem as your thesis, present the solution, help them picture it fixing that need, end with a call to action. In live pitches put a verbal label before each part. Give benefits their own space, or drop them and go deeper on problem and solution when they're obvious. For internal audiences problem-cause-solution also works; informative talks use sequence, chronology or space instead.  
**Limits.** Benefits sound redundant when the solution obviously cancels the problem. Stay ethical: no hidden agenda, exaggerated benefits or downplayed risks. Some subjects have no prefab structure; build your own subpoints. There's no way to know in advance which structure is best; choose by audience.  
**For a Staff Engineer.** Pitch a platform migration or headcount ask as: the on-call pain the teams feel, the plan with two engineers, the reduced pager load they get back. In a hallway catch-up, 'The problem is…, my suggestion is…, the payoff is…'.  
**Sources.** YouTube: alexanderlyon ×17; Think Faster, Talk Smarter ×2 · evidence: assertion 14, first-hand 5 · situations: decision-request, written-proposal, presenting, exec-update, cross-team-alignment

> "When you're sharing that type of message, the best way to organize your main points is in problem-solution benefit order." — YouTube: alexanderlyon, YJXUOJKtn8o [20:16]

### D5.018 With seniors, add the cause, consequence and your next step · `standard`

**Rule.** When pitching to leaders two or more levels up, or when your fix is costly, state problem, cause, consequence of doing nothing and fix; for seniors add downside, upside and first step, and never bring an executive a problem without a proposal.  
**Why it works.** Senior stakeholders often don't see the underlying drivers, so naming the cause makes your solution a tight logical fit; the consequence creates urgency before the ask. Naming the downside yourself shows you're not naive, and a concrete first step marks you as someone who acts. A problem without a proposal makes executives wonder whether they need someone more senior, and a room can't align without a proposal to align behind.  
**How.** Four sentences: problem, cause, consequence, solution; for senior audiences seven: add downside, upside, first step. Reuse the same order for emails and as a deck storyline.  
**Limits.** As general advice for managers the 'never bring a problem without a solution' rule is weaker; it matters most with executives (Staff Engineer: Leadership Beyond the Management Track).  
**For a Staff Engineer.** 'Deploys take 40 minutes because of the monolith build; we lose ~2 eng-weeks a month; I propose splitting the build; it costs a quarter, saves X, and I'll start with a spike next sprint.'  
**Sources.** YouTube: alexanderlyon ×5; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 4, first-hand 2 · situations: decision-request, exec-update, written-proposal, 1on1-manager

> "I frequently seen the problem, cause, solution design used when we're talking to supervisors or leaders or decision makers who are two or more levels above us in an organization." — YouTube: alexanderlyon, 7BgneOP6eDk [15:09]

### D5.019 Match the introduction to where the reader stands · `standard`

**Rule.** Work out where the reader stands on the problem and solution, identify which standard question your document answers, and use the matching introduction pattern.  
**Why it works.** A reader with no idea how to fix the problem asks 'What should we do?', one with a proposed fix asks 'Is it right?' or 'How do we implement it?'; most business documents answer one of a few questions (what should we do, should we do what we plan, how do we do it, why did it happen). Writing as if they need the problem explained wastes their time and answers the wrong question.  
**How.** Diagnose: do they know the problem? do they already have a solution in mind? Then write an introduction that tells them only what they already know and ends on the trigger for their question.  
**For a Staff Engineer.** If leadership already decided to move to Kubernetes and asked for a plan, write a 'How do we do it?' doc, not a 'Should we?' doc relitigating the choice.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×5 · evidence: assertion 3, anecdote 2 · situations: written-proposal, exec-update, decision-request

> "The DDT document was a situation in which the reader knew both the problem and the solution." — The Minto Pyramid Principle (3rd ed.), Appendix B: The Reader Knows Little or Nothing

### D5.020 Open with the audience's pain · `standard`

**Rule.** Open any pitch, post or written case with the audience's biggest pain, ordered from greatest to least, and craft the hook last from what you found while preparing.  
**Why it works.** A familiar problem grabs attention and makes people want the fix; people pay to remove pain, and most readers only take in the first reason. Research surfaces the best hooks; combining hook types amplifies impact. Packaging a statistic in a rhetorical question engages more than stating it.  
**How.** Lead with the largest pain; write the opening last; consider combining story, question, quote, statistic or visual, keeping it concise.  
**For a Staff Engineer.** Open a proposal for a new on-call tool with 'Last quarter we paged engineers 1,400 times at night' rather than the tool's features.  
**Sources.** YouTube: theseriouscto ×2; YouTube: alexanderlyon ×2 · evidence: first-hand 2, assertion 2 · situations: written-proposal, presenting, decision-request

> "Start with a problem and then the blog post explains the problem that you're faced with and how you improved or fixed it." — YouTube: theseriouscto, VotHw6Ek_Ao [00:00]

### D5.021 Structure a funding request around 'should I approve?' · `standard`

**Rule.** Frame a request for money or headcount as 'we have a problem; this solution costs N; please approve', defended by the standard reasons approvers check.  
**Why it works.** The approver's only question is whether to approve, so every point should answer it: it can't wait, this is the best fix, it's affordable, and any genuine extra benefits.  
**How.** Lead with the request and cost; support with urgency, efficacy, financial sense; add extra benefits only if facts support them.  
**Limits.** Only include the 'other goodies' point if the facts genuinely support it.  
**For a Staff Engineer.** A headcount or infra-budget ask to a VP: one-line ask with the number, then why now, why this, what it costs vs. returns.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×1 · evidence: assertion 1 · situations: decision-request, written-proposal, exec-update

> "In supporting a request for approval, there tend to be three, sometimes four, standard reasons used to defend the expenditure:" — The Minto Pyramid Principle (3rd ed.), Seeking Approval to Spend Money

### D5.022 Shape a proposal around the reader's real question · `standard`

**Rule.** Structure a proposal so the introduction states the problem and request, and the body is the steps of your approach when trusted, or the reasons to choose you when it's competitive.  
**Why it works.** Boilerplate headings (Background, Objectives, Issues, Approach, Benefits) breed overlapping lists. New buyers need proof you grasp their problem before trusting your solution; familiar ones decide on the approach. Loose 'issues' sections don't bring thinking to a decision point.  
**How.** Answer 'how would you help us?' with steps, or 'should we pick you?' with: we understand the problem, our approach is sound, we've applied it before, we're good to work with. Reserve 'issue' for yes/no questions; don't add a standalone Issues section.  
**Limits.** In a competitive bid, organizing around steps undersells you. Clients don't always actually decide on the approach.  
**For a Staff Engineer.** Pitching a platform to a sceptical partner team: open with their problem in their words and why your team is the right one; for a team that already trusts you, lay out the rollout steps.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×4 · evidence: first-hand 2, assertion 1, anecdote 1 · situations: written-proposal, cross-team-alignment

> "in which the introduction explains the problem and the document itself is structured either around the approach" — The Minto Pyramid Principle (3rd ed.), page-241.png, Exhibit B-2 You can structure a consulting proposal around 'steps'

### D5.023 Pick an organizing pattern that fits the content · `standard`

**Rule.** Choose your structure deliberately to match the content: chronological for processes, problem-solution-benefit to persuade, causes, spatial or topical groupings.  
**Why it works.** A recognizable pattern helps listeners follow and remember; the structure also shapes what you analyze and leave out, keeping you on one line of argument.  
**How.** Pick the pattern before drafting.  
**For a Staff Engineer.** An incident review fits chronology; a migration pitch fits problem-solution-benefit.  
**Sources.** YouTube: alexanderlyon ×2; Think Faster, Talk Smarter ×1 · evidence: assertion 3 · situations: presenting, written-proposal

> "if you're doing a persuasive presentation it's very likely you'll be ordering them in a problem solution benefits mainpoint order" — YouTube: alexanderlyon, XqOC58-strg [02:00]

### D5.024 Reorder the opening to set the tone · `niche`

**Rule.** Choose the order of situation, complication and answer (or question vs. declaration) deliberately, because the same content can sound standard, blunt, worried or stern.  
**Why it works.** All the elements must be present, but their order changes how urgent, blunt or worried the message feels. The same feedback reads very differently as collaborative questions with an offer of help versus a declaration pointing to consequences.  
**How.** Use answer-first for directness, complication-first for concern, question-first for an aggressive push. For feedback, start collaborative in a first conversation and move to a firmer declaration with consequences when you need urgency.  
**Limits.** The declarative, consequence-focused version comes across as harsher.  
**For a Staff Engineer.** For a risk escalation, leading with the complication signals urgency; for a routine update, answer-first. With a peer missing commitments, start with questions, escalate the framing only if it repeats.  
**Sources.** The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×1; Think Faster, Talk Smarter ×1 · evidence: first-hand 1, assertion 1 · situations: exec-update, giving-feedback, written-proposal

> "the order of the parts can be varied to reflect the tone you want to establish in the document." — The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.), Why that order?

### D5.025 Choose confident or conditional framing deliberately · `niche`

**Rule.** Frame a headline confidently to build trust, or conditionally ('success depends on X') to set up a resource request.  
**Why it works.** The same data can generate confidence or make a dependency explicit; naming the dependency makes the resource ask feel necessary.  
**How.** Decide what you want from the audience, then pick the framing.  
**For a Staff Engineer.** 'We'll hit the launch if we get the second SRE' makes the headcount ask part of the plan.  
**Sources.** YouTube: JeffSu ×1 · evidence: assertion 1 · situations: exec-update, decision-request

> "the first one paints a very optimistic picture and focuses on generating confidence the second one is cautiously optimistic and explicitly calls out our success depends on something" — YouTube: JeffSu, qcis85AStL4 [02:02]

## 4. Structure the body: a few points, grouped and signposted

_Give the body about three points, make their grouping and order mean something, signpost them aloud, and cut what doesn't fit._

### D5.026 Support the point with about three connected points · `core`

**Rule.** Organise the body as about three main points (never more than five) that answer the audience's main questions, split along one consistent variable and linked as a narrative; sub-group anything longer.  
**Why it works.** People remember in chunks and can't instantly grasp more than four or five items; beyond that they group on their own or forget. Three is the smallest number that forms a pattern and sounds complete. Long lists feel like information dumps and leave listeners to infer how items relate, while connected points read as a story. Mixing variables breaks the pattern, and the struggle to cut forces decisions about what matters. Naming subgroups communicates insight and reveals gaps.  
**How.** Ask which primary questions listeners need answered and make those the buckets. Cut to three, each a part of the same whole. With more items, group them into a few named categories (e.g. 'doesn't exist' vs 'exists but inadequate'). Say them as 'one, two, three' and return to them as a refrain when questions wander. For prepared talks pick the pattern for the main points first, then derive the thesis.  
**For a Staff Engineer.** An exec pitch for a platform investment as 'why now, what it unlocks, what it costs'; an incident summary as three takeaways instead of twelve findings; a 14-item tech-debt list as three named categories.  
**Sources.** YouTube: alexanderlyon ×8; YouTube: JeffersonFisher ×2; The Minto Pyramid Principle (3rd ed.) ×2; An Elegant Puzzle ×1; The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×1; Think Faster, Talk Smarter ×1; YouTube: askvinh ×1 · evidence: first-hand 7, assertion 6, anecdote 2, research 1 · situations: presenting, exec-update, written-proposal, incident-postmortem

> "people remember things in chunks and a chunk of three is" — YouTube: alexanderlyon, 4bwDr7WVBwo [05:03]

### D5.027 Preview your points, then signpost every transition aloud · `core`

**Rule.** In speech, give a one-sentence headline, preview your two to four points in a few crisp labels, number them aloud as you go ('first… second…'), and mark each move to the next point explicitly rather than smoothly.  
**Why it works.** Listeners have no headings or white space and rely on audible structure; signposts let drifting listeners get back on track and make you sound prepared and in command. Smooth lead-ins ('another issue is', 'that leads us to') sound like more of the same point. A preview signals you have a plan and makes would-be interrupters wait; a detailed preview sounds like the body has started. 'Finally' gets heard as your conclusion. Structuring also clarifies your own thinking.  
**How.** Say 'Three things: cost, risk, timeline' with pauses between labels, then begin. Between points: one-sentence recap, pause, next preview ('That's the first point. The second is…'). Use numbers, not 'finally'. Use it in meetings and status updates as well as talks, with more polish when presenting.  
**Limits.** Unnecessary when your keywords already make each point unmistakable. Adding a tangent right after the preview confuses.  
**For a Staff Engineer.** Open an exec review with 'We'll hit the date with one risk. Three things: progress, the risk, what I need from you', which also buys you the floor until you're done.  
**Sources.** YouTube: alexanderlyon ×23; YouTube: JeffersonFisher ×1 · evidence: assertion 11, first-hand 8, anecdote 3, research 2 · situations: presenting, exec-update, meeting-facilitation, design-review, being-interrupted

> "your structure like they're solving a riddle, your message is already unclear." — YouTube: alexanderlyon, TfWU_tl9KOE [01:01]

### D5.028 Organise documents as a visible pyramid · `core`

**Rule.** Lead with the single main point and its key supports, make every level summarise the group of ideas beneath it (three or so per group, most important first), and use formatting so the hierarchy shows at a glance.  
**Why it works.** Readers absorb ideas top-down: each statement raises a question the level below answers. Once they have the full thinking up front, the rest only explains or defends it, so they can scan and stop when satisfied. The eye registers visual logic before the mind does, so the main points can be grasped in about 30 seconds. Writing each summary forces you to discover what you think and makes the argument hard to dispute.  
**How.** State the main point and key supports in the opening; check each group holds one kind of idea in logical order; make headings, indentation and numbering match the levels; in short documents use the supports as topic sentences rather than repeating them as headings.  
**Limits.** Feels heavy at first; start with SCQA and adopt the full pyramid only if people say your writing is unclear.  
**For a Staff Engineer.** Structure a design doc so the first paragraph states the decision and its three reasons, each heading a section; the summary, headings and first sentences alone should give a reviewer the whole argument.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×4; The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 4, anecdote 1, first-hand 1 · situations: written-proposal, design-review

> "The major value of making a proper summary statement is that it helps you to find out what you really think." — The Minto Pyramid Principle (3rd ed.), Look for Closer Links

### D5.029 Cut anything that doesn't support the point above it · `standard`

**Rule.** Include a fact, bullet, slide or detour only if it explains or defends a higher point and adds something new; anything that fits none of your main points is nice-to-know to cut, or a sign your points are wrong.  
**Why it works.** Unrelated facts support no inference and dilute the message; writers keep them because they're true. Detail on problem-free steps buries the point, and repetition stalls the sense of progress that each fresh element creates. Structure gives details a home and knowing where you are lets you explore briefly without getting lost.  
**How.** Decide the story, then test each detail and slide against your main points. When explaining a flawed system, describe only the steps where problems occur. Brief tangents or jokes are fine if you explicitly come back.  
**Limits.** Long or endless tangents still derail the message (Think Faster, Talk Smarter).  
**For a Staff Engineer.** In an incident review deck show only the failing pipeline steps and drop the 'interesting' metrics slide that doesn't bear on the root cause.  
**Sources.** YouTube: alexanderlyon ×6; The Minto Pyramid Principle (3rd ed.) ×2; Think Faster, Talk Smarter ×1 · evidence: assertion 7, anecdote 1, first-hand 1 · situations: written-proposal, presenting, design-review, incident-postmortem, meeting-facilitation

> "If it doesn't fit into your structure, either you have the wrong structure, the wrong main points, or it's just not need-to-know information." — YouTube: alexanderlyon, lmsqTxNjSlA [07:11]

### D5.030 Say what each group of points adds up to · `standard`

**Rule.** Top every group with the insight its items jointly support, not a blank label like 'three problems' or 'Considerations'; summarise actions by their joint result and observations by what their similarity implies.  
**Why it works.** Blank labels don't anchor listeners, so they latch onto the first point and talk past each other, and they hide incomplete thinking. There are only two legitimate links, shared characteristic or joint effect; mixed ideas can only be summarised as 'things'. Naming the relationship lifts the listener a level so one idea suggests the items. Lists presented as facts are often disguised action steps.  
**How.** Ask why these ideas belong together; name the group with one plural noun; rewrite 'There are three problems' as 'Our release process fails at handoffs'; rewrite disguised action lists as steps toward a stated effect.  
**Limits.** Precision isn't needed in every summary, but only relax it when you know your reasoning is valid.  
**For a Staff Engineer.** Rename a design-review section of seven 'Considerations' bullets to 'Three risks to data integrity', or split it.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×9; The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×2 · evidence: assertion 7, anecdote 4 · situations: written-proposal, design-review, exec-update, presenting

> "[call these statements intellectually blank because they do not in fact summarize the essence of the ideas grouped below them, they simply state the kind of idea that will be discussed." — The Minto Pyramid Principle (3rd ed.), Avoid Intellectually Blank Assertions

### D5.031 Support the main point with parallel reasons, not a long chain · `standard`

**Rule.** Make everything explain or defend one main point, supported where possible by a parallel set of like reasons or actions labelled with one plural noun, never a mix of chain and set.  
**Why it works.** A set of like points takes less effort to absorb than a deductive chain where each depends on the last, even if you developed the idea deductively. A deductive top level forces the reader to hold findings, match them to causes and fixes, and wait to learn what to do. Naming the group (reasons, steps, risks) lets you check that the conclusion speaks only about those points.  
**How.** Put the single thought at the top; at the top level present the actions first with the argument for each underneath; label each group with a plural noun and check bottom-up that unrelated facts couldn't equally support the conclusion.  
**Limits.** Use deductive order when the reader truly cares more about the argument than the actions.  
**For a Staff Engineer.** A tech-direction memo states the recommendation and three parallel reasons instead of walking findings -> causes -> fixes before revealing what to do.  
**Sources.** The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×3; The Minto Pyramid Principle (3rd ed.) ×3 · evidence: assertion 6 · situations: written-proposal, design-review, exec-update

> "They are tedious, primarily because they make a mystery story out of what should be a straightforward point." — The Minto Pyramid Principle (3rd ed.), When to Use it

### D5.032 Give every list a deliberate order · `standard`

**Rule.** Order every group on purpose: time order for steps, structural order for parts of a whole, strongest first for ranked items; if no order fits, the grouping is wrong.  
**Why it works.** Order reflects the analysis behind the group and itself signals relative importance; listeners read the order you mention things as your real ranking. Random order signals no analysis, while imposing order exposes news items posing as ideas and reveals missing points. Drawing order gives a buildable picture for structural parts.  
**How.** Ask what kind of group it is, then order accordingly; default to strongest first; check the order of priorities or values before you speak or publish.  
**Limits.** You may deliberately reverse to weakest-to-strongest for emotional effect.  
**For a Staff Engineer.** List migration risks by severity and rollout steps by time; in a tech strategy, 'velocity, then reliability' tells teams which wins ties.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×4; The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×1; YouTube: alexanderlyon ×1 · evidence: assertion 4, first-hand 1, anecdote 1 · situations: written-proposal, presenting, team-crisis

> "If you don’t find one, it tells you instantly that there is something wrong with the grouping." — The Minto Pyramid Principle (3rd ed.), Imposing Logical Order

### D5.033 Make points non-overlapping and complete, not exhaustive · `standard`

**Rule.** Keep supporting points and their evidence distinct, and cover the listener's obvious questions with no gaps, without trying to say everything you know.  
**Why it works.** No overlaps and nothing left out means an honest summary exists; a gap invites pushback on exactly that gap, and recycled stories or stats across points blur them. Reading 'exhaustive' literally is a common cause of long-windedness.  
**How.** Put each piece of evidence in exactly one bucket and check it supports the point above. Order parts by how the whole works or how the eye reads the diagram. Check that every obvious question and step is covered.  
**Limits.** Non-overlap is a default, not an absolute. Taking 'collectively exhaustive' literally leads to dumping everything and rambling.  
**For a Staff Engineer.** In a migration proposal, cover cost, risk, timeline and rollback each once; don't repeat the same outage anecdote in three sections, and don't list every edge case you know.  
**Sources.** YouTube: alexanderlyon ×4; The Minto Pyramid Principle (3rd ed.) ×2 · evidence: assertion 6 · situations: written-proposal, presenting, design-review

> "Instead, just make sure you have the right spread of subpoints and that there are no obvious questions or parts of the process that are left out." — YouTube: alexanderlyon, Jtx01xQNw5A [08:06]

### D5.034 Each statement should answer the question it raises · `standard`

**Rule.** Treat communication as a question-and-answer dialogue: each statement raises a question and the next part must answer exactly that one.  
**Why it works.** Telling someone something new triggers 'why?' or 'how?'; answering it holds attention, while answering questions not yet raised loses them.  
**How.** After each point, ask what question it raises in the reader and answer that next.  
**For a Staff Engineer.** In a design doc, after 'we should move to event sourcing' the next paragraph must answer 'why?', not describe the schema.  
**Sources.** The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×1 · evidence: assertion 1 · situations: written-proposal, exec-update

> "The way to ensure total reader attention, therefore, is to refrain from raising any questions in the reader’s mind before you are ready to answer them." — The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.), The Vertical Relationship

### D5.035 Use the classic intro-body-conclusion structure · `standard`

**Rule.** Structure talks as a short intro with central idea and preview, three signposted main points, and a conclusion that restates the point and recaps.  
**Why it works.** Rambling is the most common audience complaint; a predictable structure makes the message easy to follow and remember.  
**How.** Draft the three parts explicitly before writing slides.  
**For a Staff Engineer.** Use the same skeleton for a five-minute stand-up demo as for a 30-minute tech talk.  
**Sources.** YouTube: alexanderlyon ×3 · evidence: assertion 3 · situations: presenting, exec-update

> "Then organize the body of your presentation around three clear main points, say first, second and third when you get to each of those points." — YouTube: alexanderlyon, Ns_z4wEtdRM [00:00]

### D5.036 Find the main point bottom-up when you can't see it · `standard`

**Rule.** When you can't see your conclusion, write every point down in its barest wording, group by type, work out how the groups relate, and state what the common link means.  
**Why it works.** Wordy phrasing disguises duplicates and mixes outcomes with steps, and polished language soothes critical thinking so empty lists sound insightful. Laying points out reveals cause-and-effect chains, duplicates and gaps; naming the link produces the insight. Sketching a picture can expose a conclusion words obscure.  
**How.** Shorten each point to a few words, cluster same-type points, order the groups by the question you're answering, name the link and draw the conclusion; draw a diagram when words fail. If no relationship emerges, the grouping is wrong.  
**For a Staff Engineer.** After an incident with twenty contributing factors, or a retro with 30 pain points, compress and cluster until you can say 'all of these trace back to missing ownership of the shared config'.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×6; The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×1 · evidence: anecdote 4, first-hand 2, assertion 1 · situations: incident-postmortem, written-proposal

> "You can work out the ideas from the bottom up by following a 3-step process." — The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.), The Bottom-Up Approach

### D5.037 Break vague problems into MECE parts · `standard`

**Rule.** Attack an ambiguous problem by stating assumptions, splitting it into non-overlapping, complete parts, gathering information per part, and summarizing with a bottom-line recommendation.  
**Why it works.** Explicit assumptions turn an unanswerable question into tangible sub-problems; a complete, non-overlapping split is easy to follow and check. A structure prevents panic and directly generates next steps.  
**How.** State assumptions; segment MECE; ask targeted questions per part; end with a BLUF recommendation.  
**For a Staff Engineer.** Handed 'why is our cloud bill up?', split by service, environment and pricing change, investigate each, and come back with one recommendation.  
**Sources.** YouTube: JeffSu ×2 · evidence: first-hand 2 · situations: decision-request, exec-update, new-role

> "Define the problem and break it down into component parts gather" — YouTube: JeffSu, lcRILuvAWgU [02:00]

### D5.038 Audit a list against a logic tree · `niche`

**Rule.** Check a list of issues, proposals or comments by mapping each onto the structure of the problem; items that fit nowhere are irrelevant and empty branches are gaps.  
**Why it works.** Every valid grouping comes from some analytical structure; a brainstormed or flat list hides overlaps, irrelevancies and omissions, while a MECE tree gives every legitimate item one home.  
**How.** Impose the framework that must have been in the author's head (a process, an org chart, an ROI tree) and see what they covered and what they skipped; ask about the gaps.  
**For a Staff Engineer.** Reviewing someone's design doc or a team's list of reliability issues: map them onto the request path or system diagram to see which components nobody addressed.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×3 · evidence: anecdote 2, first-hand 1 · situations: design-review, written-proposal

> "[f you tried to diagram the alternative ways to reduce the cost of energy, you would get a choice diagram like Exhibit 50, where the numbers of the issues that relate to it have been inserted." — The Minto Pyramid Principle (3rd ed.), page-184.png, Exhibit 50 Show ways to cut energy costs

### D5.039 Structure a talk around audience questions · `niche`

**Rule.** Build a talk around the questions your audience would ask, using them as slide titles and simply answering each one.  
**Why it works.** Questions make a talk two-way and conversational and serve as content cues, so you relax and don't worry about delivering a perfectly crafted script.  
**How.** List the questions the audience will have, order them, make each a slide title, and answer it.  
**For a Staff Engineer.** Title the sections of your design review deck 'Why now?', 'What are the options?', 'What will it cost?', 'What could go wrong?'; it matches what reviewers are already asking.  
**Sources.** Think Faster, Talk Smarter ×1 · evidence: anecdote 1 · situations: presenting, design-review, exec-update, written-proposal

> "He began structuring them around important research questions, using these questions as the titles of his slides." — Think Faster, Talk Smarter, Conversations, Not Performances

### D5.040 Use your chain of questions as the outline · `niche`

**Rule.** Structure write-ups and presentations as the sequence of questions you asked while working it out, walking others through them.  
**Why it works.** The questions trace the path to understanding, so the audience retraces your discovery, builds the same mental model and buys in rather than being told.  
**How.** Reuse your learning questions as headings; go through them in order Socratically.  
**For a Staff Engineer.** An onboarding doc for a complex service organized as 'Why does this exist? Where does a request go? What breaks?'  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: first-hand 2 · situations: written-proposal, presenting

> "You can use the Socratic method to bring other people with you and fast forward them on what you've discovered." — YouTube: ALifeEngineered, HjJQ3qIGXjI [14:10]

## 5. Say less

_Brevity carries weight: short sentences, short turns, short messages, and stopping after your strongest point._

### D5.041 Say less; stop over-explaining · `core`

**Rule.** Give the short answer and stop; trust people to ask for more instead of anticipating every question.  
**Why it works.** Over-explaining comes from fear of not being believed, but it backfires: the more words it takes to tell the truth, the more it sounds like a lie or like you don't understand. Extra rationale gives more openings for debate, hides the point, creates confusion (especially with sensitive, nuanced topics) and makes a 'no' sound negotiable. Fewer words carry more weight each.  
**How.** Check every 'because' against whether they asked for it; keep assertive messages and boundaries to about three sentences; answer an accusation with a short 'No' and silence; state your needs once, briefly and positively, rather than piling on documents and history.  
**Limits.** A gauge, not a hard rule: it matters when the moment matters, not in casual talk or long-form contexts. Too concise and the audience may lack enough to understand you.  
**For a Staff Engineer.** When declining scope or pushing back on a deadline, give the decision and one reason; a long justification invites line-by-line negotiation.  
**Tensions.** YouTube: JeffersonFisher says it is not your job to make others understand; Staff Engineer: Leadership Beyond the Management Track, see D5.052 (Staff Engineer) says being understood is your responsibility.  
**Sources.** YouTube: JeffersonFisher ×13; The Next Conversation ×1; Think Faster, Talk Smarter ×1; YouTube: askvinh ×1 · evidence: assertion 12, first-hand 3, anecdote 1 · situations: saying-no, scope-negotiation, being-blamed, conflict-with-peer

> "If you can't say it in three sentences, you need to rethink it." — YouTube: JeffersonFisher, AOhcmzuq0u8 [19:11]

### D5.042 Make one strong point, then stop and let silence work · `core`

**Rule.** Pick your strongest point, say it in a few sentences, and stop: don't pile on further justifications, and hold the pause for the other person to respond.  
**Why it works.** Over-explaining usually comes from fearing you won't be believed; scattered points dilute impact, sound defensive and keep the burden on you. What comes last sticks, so weaker add-ons hand back the advantage. Silence puts the next move on them and reveals whether they support or oppose. Attention is a cost you impose: the longer you speak, the more value you owe.  
**How.** Plan your strongest point and end there; resist the second, third and fourth reason; after stating a concern hold the pause instead of filling it.  
**Limits.** Use silence as an anchor, not a weapon.  
**For a Staff Engineer.** Pushing back on a deadline: 'This needs two more weeks because the data migration can't be rolled back', then wait, instead of listing every concern.  
**Sources.** YouTube: JeffersonFisher ×5; The 48 Laws of Power ×1; The Charisma Myth ×1; YouTube: theseriouscto ×1 · evidence: assertion 7, anecdote 1 · situations: saying-no, pushback-from-senior, scope-negotiation, 1on1-manager, exec-update, presenting, decision-request, conflict-with-peer, meeting-facilitation

> "What comes last sticks in the mind as a kind of exclamation point. There is no better time to stop and walk away than after a victory." — The 48 Laws of Power, LAW 47 / KEYS TO POWER

### D5.043 Speak in short, declarative sentences · `core`

**Rule.** Speak in short, headline-like sentences with a silent pause at each full stop, instead of long run-on 'super sentences' padded with hedges.  
**Why it works.** Short statements sound like facts, confident and memorable; run-ons and qualifiers ('maybe', 'potentially') come from thinking aloud, wear listeners out and sound unsure. Simple declarative sentences sound authoritative; falling endings sound certain.  
**How.** Cut every word that doesn't carry meaning, plus fillers, qualifiers and apologies; pause where each period goes, as if reading bullet points; prepare meeting contributions in advance; don't assume context you haven't given.  
**Limits.** Don't shave answers to single words, which sound clipped and dismissive. It feels stiff at first. Used all the time it can come across as bossy or tiring; switch it on, or use clipped delivery, for points that matter.  
**For a Staff Engineer.** When raising a risk in planning, say 'This won't hold at peak. We need a queue.' rather than a hedged paragraph.  
**Sources.** YouTube: alexanderlyon ×8; YouTube: askvinh ×5; Power: Why Some People Have It and Others Don't ×1 · evidence: assertion 6, first-hand 5, anecdote 3 · situations: meeting-facilitation, exec-update, presenting

> "Short sentences pop. They sound much more confident, more concrete, and much more memorable than long-winded sentences." — YouTube: alexanderlyon, VjkCp0MkpS4 [01:01]

### D5.044 Get to the heart in two or three sentences; rambling quietly costs credibility · `standard`

**Rule.** Drop preamble, qualifications and backstory, say the core once in short sentences, and notice when you've talked too long.  
**Why it works.** The core sentences carry almost all meaning; extras dilute it and add things to argue with, while concise statements sound confident and land. Politeness norms make listeners play along while privately concluding you can't read cues or organise your thoughts; windy sentences and repetition read as inefficient and uninfluential.  
**How.** Cue yourself with 'If I had to boil it down…' and give the bottom line; stop at the moment of maximum effect; watch for circling, losing the original question or disengaged faces. Be concise without being curt.  
**Limits.** Intentional repetition of your single core idea is still useful; curt replies read as cold.  
**For a Staff Engineer.** In a design review, 'I'd block this: it doubles write load on the shared DB' beats a five-minute ramble; long-windedness is a quiet reason Staff candidates read as 'not senior enough'.  
**Sources.** YouTube: alexanderlyon ×4; YouTube: JeffersonFisher ×2; The 48 Laws of Power ×1; YouTube: NewelOfKnowledge ×1; The Charisma Myth ×1; YouTube: askvinh ×1 · evidence: assertion 7, first-hand 2, anecdote 1 · situations: design-review, exec-update, meeting-facilitation, presenting, 1on1-manager

> "Skip the preamble, the qualifications, the backstory. Don't think out loud, just bottom-line it." — YouTube: alexanderlyon, 2xPwQLFxqLw [01:04]

### D5.045 Cut to what the listener needs · `standard`

**Rule.** Reduce your expertise to the few priorities or steps people can use now, and cut details they don't need or already have.  
**Why it works.** Each detail makes the listener brace to track it and work out whether it matters; irrelevant ones waste attention and dilute the message. People follow simple plans, not complex ones that make the expert sound smart; busy people want answers to their problem, not a semester. Audiences fill gaps from context.  
**How.** Pick the few priorities and translate theory into action for their situation; remove distinctions that don't affect the point; improve precision, relevance, accessibility and concision one at a time without pushing any to an extreme.  
**Limits.** Too little information confuses (Think Faster, Talk Smarter); each dimension overdone becomes rigid, narrow, dumbed down or cryptic (Think Faster, Talk Smarter).  
**For a Staff Engineer.** Advising a product team on reliability, give three things to do this quarter; in a leadership incident summary, drop bucket names and byte counts unless they change the decision.  
**Sources.** YouTube: alexanderlyon ×3; Think Faster, Talk Smarter ×2; YouTube: JeffersonFisher ×1; YouTube: ALifeEngineered ×1; YouTube: JeffSu ×1 · evidence: assertion 3, first-hand 3, anecdote 2 · situations: exec-update, cross-team-alignment, written-proposal, presenting

> "As a leader, you can reduce all of the information and complexity down to the few things your people actually need to understand." — YouTube: alexanderlyon, r1i0a8zQnP0 [03:04]

### D5.046 Keep written messages short and declarative · `standard`

**Rule.** Write emails and messages short and direct, without hedges, preambles or padding; if a message you're initiating doesn't fit in about three sentences, rethink it, and in tense exchanges keep texts to one sentence.  
**Why it works.** Condensing forces you to know your point; effective senior leaders compress many ideas into few words and state rather than explain. Long messages comfort the writer, get lost, and give a defensive reader one side remark to answer instead of your point. Credibility-seeking preambles waste the first seconds and signal insecurity. A delayed short reply shows self-control.  
**How.** Delete openers like 'Sorry to bother you'; start with the value or the ask; cut sentences that only justify. In a written dispute, wait before replying and keep it short.  
**Limits.** When others ask for context, give fuller information.  
**For a Staff Engineer.** A director update reads 'Migration done; 2% error rate, fix shipping today'; in a heated ownership thread reply in one or two sentences or move it to a call.  
**Sources.** YouTube: JeffersonFisher ×13 · evidence: first-hand 8, assertion 5 · situations: written-proposal, exec-update, cross-team-alignment, conflict-with-peer

> "if I can't say it in three sentences, I need to go back and think about it." — YouTube: JeffersonFisher, kozZ0Vt26A8 [18:12]

### D5.047 Cut 'just', fillers, intensifiers and apologetic openers · `standard`

**Rule.** Remove minimisers like 'just', fillers, intensifiers ('very', 'really', 'basically', 'obviously'), over-justification and 'sorry' openers from work messages when you need to be taken seriously.  
**Why it works.** 'Just' sounds hesitant, as if apologising for taking space; extra words make you less believable and turn a message into a chore to decode. Intensifiers water down impact, and asserting something is obvious reveals it isn't. Apologising for handling your priorities weakens you; many exclamation points read as over-eager.  
**How.** Scan requests before sending: 'I just wanted to check in' becomes 'Checking in on the API review'; replace 'sorry for the delay' with 'thanks for your patience'; use one precise word and full stops.  
**Limits.** Doesn't matter in casual talk. Concise is not curt: one-word replies ('K', 'cool') land badly.  
**For a Staff Engineer.** Replace 'just following up on my design review request' with 'Following up: I need your review by Friday to hit the launch date.'  
**Sources.** YouTube: JeffersonFisher ×11; YouTube: alexanderlyon ×1 · evidence: assertion 11, first-hand 1 · situations: cross-team-alignment, saying-no, written-proposal, exec-update, 1on1-manager

> "the more words it takes to tell the truth, the more it sounds like a lie." — YouTube: JeffersonFisher, KQBKejFMC20 [1:03:47]

### D5.048 Take short talking turns · `standard`

**Rule.** In conversations and meetings, speak two or three sentences, then hand the conversation back.  
**Why it works.** Long monologues overload listeners, invite interruption, make people feel trapped and undo rapport; short turns let people react in real time and check understanding.  
**How.** Make a point, give a quick example, stop; give a few organised points with frequent check-ins; spend about half the time listening.  
**For a Staff Engineer.** In a 1:1 with a skip-level, offer a short answer and let them steer rather than a ten-minute account of your project.  
**Sources.** YouTube: alexanderlyon ×8 · evidence: assertion 5, first-hand 2, anecdote 1 · situations: 1on1-manager, skip-level, meeting-facilitation, small-talk

> "When they use long talking turns, they're more likely to get interrupted with questions." — YouTube: alexanderlyon, YJXUOJKtn8o [15:10]

### D5.049 Keep sensitive and declining messages short · `standard`

**Rule.** Keep reconciliation, delicate outreach, declines and bad-news messages very short.  
**Why it works.** Fewer words leave less to twist, second-guess or get upset about, and leave room for the other person to respond; a pile of excuses reads as a cover story and makes you sound less honest.  
**How.** Write the minimum; skip the stack of reasons.  
**For a Staff Engineer.** Saying no to a cross-team request: two sentences with the decision and one reason, not a paragraph of excuses.  
**Tensions.** Getting to Yes, see D3.135 (Getting to Yes) argues for explaining your real thinking rather than a bare 'no'.  
**Sources.** YouTube: JeffersonFisher ×2; The Next Conversation ×1 · evidence: assertion 3 · situations: saying-no, conflict-with-peer

> "The more words you have to use, the more you sound like you’re lying." — The Next Conversation, Chapter 12 Difficult Conversations / 3. Begin with your end

### D5.050 Give the amount of information the situation expects · `niche`

**Rule.** Match your answer length to what the situation expects: not so little that people must pull it out of you, not so much that you dominate.  
**Why it works.** Conversations flow when people supply the expected quantity; a sharp drop versus your usual answers looks like withholding, and too much forces others to do extra work.  
**How.** Notice your normal answer length and stay near it, especially under scrutiny.  
**For a Staff Engineer.** In an incident review, suddenly giving one-word answers reads as hiding something.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: anecdote 1, first-hand 1 · situations: incident-postmortem, interview

> "Don't make people pull information out of you and don't dominate conversations by talking the whole time." — YouTube: alexanderlyon, 6CYo77AIIzk [03:03]

## 6. Plain language and explaining technical work

_Plain words, no unexplained jargon, analogies, business-impact framing and the right depth make expertise usable by others._

### D5.051 Use plain words, not impressive vocabulary · `core`

**Rule.** Use the simplest everyday word that does the job and short subject-verb-object sentences; save complexity for the ideas that truly need it.  
**Why it works.** Fancy words add effort, get misused, invite follow-ups that expose you, and create distance; reaching for them usually comes from insecurity or impostor fear. Searching for a complex word also makes you stumble. Explaining simply signals mastery.  
**How.** Swap multi-syllable 'vocabulary words' for plain ones; build a wide vocabulary for precision but use at most about one fancy word per conversation.  
**For a Staff Engineer.** In an exec update on a reliability problem, 'requests fail when the cache is cold' beats 'suboptimal latency characteristics in cold-start regimes'.  
**Sources.** YouTube: alexanderlyon ×9; YouTube: askvinh ×4; YouTube: JeffersonFisher ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 11, first-hand 3, anecdote 1 · situations: exec-update, presenting, written-proposal

> "Don't be tempted to use fancy-sounding vocabulary words because you think it'll sound smart or as a form of camouflage." — YouTube: alexanderlyon, YJXUOJKtn8o [03:03]

### D5.052 Explain so an intelligent outsider can follow · `core`

**Rule.** Beyond your core team, drop jargon and acronyms, explain any term you can't avoid, and use plain concrete language so a smart non-specialist understands both the problem and the solution; being understood is your job.  
**Why it works.** Your context isn't universal. The curse of knowledge and the urge to signal expertise make messages long and distancing; outsiders rarely ask about unknown terms, so jargon silently fails while they pretend to follow, and over time they label you too technical to talk to. Jargon also makes less experienced engineers stop contributing. A proposal nobody understands has no value; explaining simply shows mastery and leaves people feeling smarter. One necessary hard word is manageable, but surrounded by others it gets lost. Fellow engineers fill gaps for you, hiding the problem.  
**How.** Assume the lowest common language for mixed audiences; keep only essential terms, each in an otherwise plain sentence; check a term is known the first time; add concrete detail and analogies; test on a non-technical friend and rehearse aloud. With technical peers, name common situations in a sentence.  
**Limits.** Among people who share the vocabulary, jargon speeds communication; specialist writing still needs technical language (The Minto Pyramid Principle (3rd ed.)). Pushing accessibility too far can seem like dumbing down (Think Faster, Talk Smarter, YouTube: alexanderlyon).  
**For a Staff Engineer.** Explain a consistency trade-off to a VP of Sales as 'customers might see an old price for up to a minute', not 'eventual consistency in the read replicas'.  
**Sources.** YouTube: alexanderlyon ×6; YouTube: ALifeEngineered ×3; YouTube: askvinh ×2; Think Faster, Talk Smarter ×2; YouTube: JeffSu ×2; The Software Engineer's Guidebook ×1; The Staff Engineer's Path ×1; Staff Engineer: Leadership Beyond the Management Track ×1; The Manager's Path ×1; The Minto Pyramid Principle (3rd ed.) ×1 · evidence: assertion 12, first-hand 6, anecdote 2 · situations: exec-update, cross-team-alignment, presenting, skip-level, design-review, interview

> "Keep in mind that it’s your obligation to be understood, not the obligation of everyone else to understand you." — Staff Engineer: Leadership Beyond the Management Track, Getting in the room

### D5.053 Translate technical work into business impact · `core`

**Rule.** With leaders and business audiences, describe technical problems and work in their terms: revenue, users, cost, risk, time, lost productivity and delayed launches.  
**Why it works.** Leaders, including your manager's manager, can't tell elegant code from duct tape; they act on problems stated in terms they can weigh against cost and risk. 'Complex pipeline' gets a nod while quantified lost developer time gets bandwidth; jargon like 'refactoring' triggers 'engineers want to redo things', and hiding behind detail looks evasive. Speaking their language earns invitations to where direction is set.  
**How.** State effort, expected result and risk, ideally in money or percentages; write work items as problem, approach and measurable outcome; learn the business vocabulary (CAC, LTV, churn, retention, margins, ROI).  
**For a Staff Engineer.** Argue for tech-debt work as 'flaky CI costs each engineer ~3 hours a week, about 2 headcount, and delayed the last two launches', not 'refactor the monolith'.  
**Sources.** YouTube: theseriouscto ×8; Power: Why Some People Have It and Others Don't ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 7, first-hand 2, anecdote 1 · situations: exec-update, decision-request, promo-case, skip-level, written-proposal, 1on1-manager

> "It's not about being technical. It's about speaking in cost, risk, and time." — YouTube: theseriouscto, 7xN6-Be904Q [02:00]

### D5.054 Explain with an analogy to something familiar · `core`

**Rule.** Explain an unfamiliar or technical idea by linking it to something the listener already knows, and add technical detail only if asked.  
**Why it works.** New facts not hooked onto existing knowledge aren't retained; an analogy gives a ready mental model, lowers effort and makes the idea memorable and persuasive. People helping your project won't invest as much in understanding as you do.  
**How.** Use analogies, metaphors, similes, memorable names or examples, ideally from the listener's own world; when someone doesn't get it, explain it differently rather than slower or louder; offer a detailed version separately.  
**Limits.** AI-generated analogies are often unrealistic; use things people actually do day to day. A very simplified version alone can seem nonsensical.  
**For a Staff Engineer.** Describe backpressure to a director as a restaurant that stops seating guests when the kitchen is full, then go deeper only if they ask.  
**Sources.** YouTube: askvinh ×7; The Staff Engineer's Path ×1; Think Faster, Talk Smarter ×1; YouTube: alexanderlyon ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 5, anecdote 3, assertion 3 · situations: exec-update, presenting, cross-team-alignment

> "Give people a head start by providing a convenient, memorable name for the concept, using an analogy, or connecting it back to something they already understand." — The Staff Engineer's Path, Mental models

### D5.055 Spell out acronyms · `standard`

**Rule.** Spell out acronyms, abbreviations and insider jargon instead of making people decode them.  
**Why it works.** Every acronym makes the listener pause to translate while you keep going; the gaps add up until they lose the thread. Acronyms also mean different things to different teams (POV, SME, KPI).  
**How.** Say the full words and define important terms, especially in documents for cross-functional partners and new team members.  
**Limits.** Abbreviations are fine where the audience truly shares the context.  
**For a Staff Engineer.** In an RFC read by product and other teams, write out your team's internal service names and acronyms on first use.  
**Tensions.** YouTube: JeffSu allows abbreviations when readers share context; YouTube: alexanderlyon say spell them out even with insiders.  
**Sources.** YouTube: alexanderlyon ×6; YouTube: JeffSu ×2 · evidence: first-hand 5, research 2, assertion 1 · situations: written-proposal, cross-team-alignment, presenting

> "Acronyms and insider language force your listeners to use mental energy to decode a message instead of absorbing it." — YouTube: alexanderlyon, ZOEYY0OkgQM [00:00]

### D5.056 Use specific words and countable numbers · `standard`

**Rule.** Replace vague words and size adjectives with concrete specifics (who, what, when) and countable numbers or comparisons people can picture.  
**Why it works.** Speakers consistently overestimate how clearly they're understood (Keysar and Henley); 'soon' or 'big' feel clear in your head while listeners fill gaps with wrong assumptions. Size words and team-relative units mean nothing to outsiders, and raw technical figures make people switch off; numbers in context are understood and acted on.  
**How.** Swap 'soon' for 'by Thursday 5pm', 'take care of this' for 'roll back the config and notify #ops', 'large effort' for '20 partner teams'; translate figures into simple ratios or comparisons.  
**For a Staff Engineer.** Incident comms: 'Payments API errors at 4% since 14:10 UTC; rollback ETA 14:45'; promo case: 'coordinated 14 teams across 3 orgs'.  
**Sources.** YouTube: alexanderlyon ×4; YouTube: ALifeEngineered ×1; YouTube: askvinh ×1 · evidence: assertion 3, research 3 · situations: incident-postmortem, exec-update, promo-case, cross-team-alignment, interview

> "overestimate how clearly they're being understood." — YouTube: alexanderlyon, TfWU_tl9KOE [03:01]

### D5.057 If you can't explain it simply, keep working on it · `standard`

**Rule.** Test and build your understanding by writing about the idea and explaining it repeatedly, to a beginner in everyday language and to an expert who will challenge it.  
**Why it works.** People reach for complex language when their thinking isn't clear; simple wording forces clarity. Concise delivery comes from practice, not talent: holding an uninterested layperson tests clarity, surviving an expert tests accuracy.  
**How.** Draft the beginner version before the talk or doc; explain it several times before you need it; tell it to a non-expert and to a skeptic.  
**Limits.** Don't oversimplify so far you lose the heart of the matter.  
**For a Staff Engineer.** Before pitching an architecture direction to the CTO, explain it to a PM and to a skeptical principal; where you stumble is where your thinking is thin.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: alexanderlyon ×1; YouTube: askvinh ×1; YouTube: ALifeEngineered ×1; YouTube: NewelOfKnowledge ×1 · evidence: anecdote 2, assertion 2, first-hand 1 · situations: presenting, written-proposal, design-review, exec-update

> "having an understanding in your head is half the battle - being able to express that understanding is just as hard and valuable." — Staff Engineer: Leadership Beyond the Management Track, What are some resources (books, blogs, people, etc) you’ve learned from? Who are your role models in the field?

### D5.058 Simplicity signals mastery; complexity-as-status signals insecurity · `standard`

**Rule.** Explain and present things simply; resist adding complexity or formal frameworks to look expert.  
**Why it works.** Insecure experts show complexity to prove they're smart, which overwhelms; stakeholders trust and act on what they understand. Making something simple requires deep understanding. Simple framing keeps discussions accessible, so you get more feedback.  
**How.** Use plain language and boxes-and-arrows diagrams; adopt formal frameworks only when they clearly add value and the team understands them.  
**For a Staff Engineer.** Present an architecture with a plain diagram juniors can follow; you'll get more useful review comments than with a C4 deep-dive.  
**Sources.** YouTube: askvinh ×3; YouTube: theseriouscto ×1; The Software Engineer's Guidebook ×1 · evidence: first-hand 4, assertion 1 · situations: design-review, exec-update, presenting

> "But my personal philosophy is that a very intelligent person will take something complicated and make it simple and easy to understand." — YouTube: theseriouscto, 8Miqe8rKweI [00:00]

### D5.059 Explain one layer below the headline · `standard`

**Rule.** When explaining a technical trade-off, go one layer deeper than the headline: concrete enough to show the real decision, not down to the nitty-gritty.  
**Why it works.** Too high-level ('complicated vs simple') hides the actual decision, while full detail loses the listener; the intermediate layer lets them judge your reasoning.  
**How.** Name the concrete trade-off (what you gain, what it costs) without implementation details.  
**For a Staff Engineer.** In an exec update on a database choice, the Staff Engineer explains 'faster writes but we lose cross-region transactions', not 'it's simpler' or schema minutiae.  
**Sources.** YouTube: ALifeEngineered ×1 · evidence: assertion 1 · situations: exec-update, presenting, decision-request

> "You can just go one layer down in terms of the details so that we can frame the disagreement a little bit more without going into okay, he wanted to use consistent rights" — YouTube: ALifeEngineered, QbFgSk70Or0 [13:15]

### D5.060 Explain complex things one layer at a time · `standard`

**Rule.** To explain something deep, start from what the listener already knows and go one layer deeper at a time, using a narrative map, a simple diagram and defined terms.  
**Why it works.** Each step links to something already understood, so nothing is lost and nothing said is wrong. A story with a map gives newcomers a mental model of why things are the way they are, which outlasts a list of components. A visual model plus plain wording reduces mental effort.  
**How.** Follow only the branch that matters; add precision later. For a system, name the few high-level flows, go deep on one representative flow, and define ambiguous terms. When words alone fail, draw a simple diagram and strip the language down.  
**Limits.** When the person eventually needs the formal, precise version, the simplified model may need reworking.  
**For a Staff Engineer.** Onboarding a new team onto your architecture: walk one request end to end on a whiteboard instead of listing services.  
**Sources.** YouTube: ALifeEngineered ×1; Staff Engineer: Leadership beyond the management track ×1; YouTube: askvinh ×1 · evidence: first-hand 2, assertion 1 · situations: new-role, presenting, design-review

> "You take someone from what they already know to what they need to know one layer at a time without losing anything important." — YouTube: ALifeEngineered, kdy-C61fb5g [08:04]

## 7. Answering questions and thinking on your feet

_Answer the actual question directly and briefly, use ready structures when put on the spot, and handle the unknown, the loaded and the multi-part question honestly._

### D5.061 Answer the question asked, directly and first · `core`

**Rule.** Answer exactly the question that was asked, in the form it was asked (yes/no, a fact, a choice), in the first words, then add about one sentence and stop or offer more.  
**Why it works.** When the answer comes at the end of a timeline, listeners hear evasion and suspect you're hiding something, even when you're truthful. Over-answering sounds unsure and opens new directions; one-word answers sound dismissive and paragraph answers sound like rambling. Direct answers sound composed and leave room for the next question.  
**How.** Pause briefly, restate to yourself what was asked and its type, give the answer plus one sentence of detail, then 'want me to walk through why?'. Keep Q&A answers to two or three sentences and treat Q&A as dialogue, not a continuation of your monologue.  
**Limits.** Too short comes across as clipped; too long as rambling.  
**For a Staff Engineer.** Asked 'did the migration cause the outage?' or 'will it ship this quarter?', start with 'Yes, partly' or 'Yes, with one risk', not a tour of the architecture.  
**Sources.** YouTube: JeffersonFisher ×7; YouTube: alexanderlyon ×5; Think Faster, Talk Smarter ×1; High Output Management ×1 · evidence: first-hand 8, assertion 5, anecdote 1 · situations: exec-update, pushback-from-senior, incident-postmortem, interview, presenting, design-review

> "try to say the yes or no the answer direct answer up front and then follow up with an explanation that supports that answer not the other way around" — YouTube: JeffersonFisher, _6zTxMDSxlM [15:16]

### D5.062 Give the short answer, then let them steer · `core`

**Rule.** Answer in one sentence including the result, add only the context the follow-up asks for, and offer more depth instead of front-loading it.  
**Why it works.** Answering from the bottom of the pyramid raises cognitive load, makes people doubt you understood the question and makes you look junior. You can't predict which detail they care about, so pre-loaded context bloats the answer; their follow-up tells you what they actually want. Long, jargon-heavy answers usually come from fear of being wrong and read as defensive. Volunteering everything treats the exchange like a test and signals insecurity.  
**How.** Give the whole story in short form within the first 30 seconds, then pause. End with a check-in ('want more detail on the rollout?'). For status questions: one clear sentence, minimal context, then ask whether they want more. Be a well, not a waterfall: respond to what is asked rather than pre-empting the next question.  
**Limits.** If someone asks a clear multi-part question, answer each part.  
**For a Staff Engineer.** When a VP asks 'where are we on the outage fix?', say 'Patched in prod, root-cause fix lands Thursday' and stop; let them ask about risk or staffing if they care.  
**Tensions.** YouTube: JeffersonFisher says to be transparent and volunteer relevant information before anyone has to ask, while YouTube: JeffersonFisher (same source) say not to dump everything; the line is relevance to them versus pre-empting guessed questions.  
**Sources.** YouTube: ALifeEngineered ×3; YouTube: askvinh ×3; YouTube: JeffersonFisher ×3 · evidence: first-hand 6, assertion 3 · situations: exec-update, interview, 1on1-manager, skip-level

> "say the shortest answer and only that." — YouTube: ALifeEngineered, awI5nf2ZQoQ [10:07]

### D5.063 Pour impromptu answers into a ready-made structure · `core`

**Rule.** When put on the spot, drop your thoughts into a simple memorised structure (Point-Reason-Example-Point, What-So What-Now What, 'two types / three steps') instead of thinking aloud or saying everything you know.  
**Why it works.** Impromptu speech forces you to solve content and form at once; raw thinking comes in the order your brain produced it, not the order the listener needs. A structure solves form, tells you where you are, forces selection, stops repetition and over-detail, and sounds confident. A reason plus even a little evidence (a specific number) makes you more persuasive, and restating the point signals you're done. Ending on 'now what' gives purpose and in small talk hands the turn back.  
**How.** PREP (point, reason, example/evidence, point) for opinions and feedback; What-So What-Now What for status and implications; STAR for big questions; Point-Action-Result-Ask to contribute concisely. If frozen, pause, pick one thought, give proof. Build a small library and practise many fast reps.  
**For a Staff Engineer.** Asked 'should we adopt gRPC?': 'Yes; typed contracts; last quarter's schema bug is the example; so yes, starting with new services.' Status: 'The migration slipped; it blocks Q3 billing; I need one engineer from payments.'  
**Tensions.** YouTube: askvinh says answer faster by deepening real understanding rather than memorising; YouTube: askvinh (same source) recommends a library of frameworks.  
**Sources.** YouTube: askvinh ×14; YouTube: alexanderlyon ×8; Think Faster, Talk Smarter ×3 · evidence: first-hand 12, assertion 11, research 2 · situations: meeting-facilitation, exec-update, interview, design-review, small-talk, being-interrupted, decision-request

> "But, what a framework does is it acts as a filter. It distills your thinking into a meaningful, clear, concise, and coherent response." — YouTube: askvinh, FsxorSNJBaA [16:11]

### D5.064 Say 'I don't know', never bluff, and offer a next step · `core`

**Rule.** When you don't know, say so calmly and pair it with something useful: relevant experience, what you do know, a referral, or a commitment to find out.  
**Why it works.** Audiences detect bluffing and pounce, and false certainty causes trouble later; an honest admission plus follow-through builds trust and removes the pressure of always having an answer.  
**How.** Pause, frame from your experience, then pivot to what you can do; offer the best information you have that addresses the asker's underlying concern; if you didn't understand the question, ask for it another way. Rehearse honest alternatives to 'I don't know' before a tough Q&A.  
**Limits.** Hesitating or acting embarrassed undermines it; promising follow-up and not delivering, or offering 'what I do know' that adds nothing, or using it as a dodge, backfires.  
**For a Staff Engineer.** When the CTO asks for a capacity number you don't have in an incident review, say you don't have it, give the closest data point, and commit to a time for the real figure.  
**Sources.** YouTube: alexanderlyon ×4; YouTube: askvinh ×3; YouTube: JeffersonFisher ×2; The Next Conversation ×1; YouTube: NewelOfKnowledge ×1; YouTube: theseriouscto ×1 · evidence: assertion 6, first-hand 6 · situations: exec-update, presenting, incident-postmortem, interview

> "it's 100 acceptable if you don't know the answer don't try to bs them they will smell blood in the water what matters is how you say it" — YouTube: alexanderlyon, p0A_IRKfG-w [00:00]

### D5.065 Start with 'The one thing…' · `standard`

**Rule.** Answer broad or spontaneous questions by naming the single most important point first, and let people ask for more instead of telling them everything.  
**Why it works.** Experts overwhelm listeners by dumping everything they know; the opener sets a constraint that forces you to prioritise and commit to one point, keeps answers coherent and buys thinking time. Listeners are trying to do something, not reach your level of understanding.  
**How.** Open with 'The one thing…'; finish each sentence before starting the next thought; give one clear answer per question; give only the context needed for the decision or next step in front of them.  
**For a Staff Engineer.** Asked 'what's wrong with our CI?', say 'The one thing that would help most is caching dependencies' rather than listing seventeen issues.  
**Sources.** YouTube: askvinh ×9; YouTube: ALifeEngineered ×1 · evidence: first-hand 5, assertion 5 · situations: exec-update, meeting-facilitation, interview

> "By starting my response with the one thing, it created a constraint. I can't talk about the 20 things that's currently going on in my mind." — YouTube: askvinh, N7igZBck1gA [07:06]

### D5.066 Clarify the question before you answer or start work · `standard`

**Rule.** When a question is unexpected, broad or ambiguous, rephrase it back or ask one clarifying question to narrow it before answering or starting the work.  
**Why it works.** People often answer the question they assume was asked, or go blank because a broad question floods them with possible contexts; a quick confirmation lets the other side correct you, buys thinking time and is cheaper than days on the wrong deliverable.  
**How.** Ask 'so the goal is X, right?' or which part they're weighing; then answer what you know and admit what you don't.  
**Limits.** It must be a genuine request, not stalling.  
**For a Staff Engineer.** When a VP asks for 'a plan for reliability' or 'your view on platform strategy', confirm whether they want a budget ask, an incident roadmap or a specific trade-off first.  
**Sources.** YouTube: askvinh ×3; YouTube: JeffersonFisher ×2; YouTube: JeffSu ×2 · evidence: assertion 4, first-hand 3 · situations: exec-update, interview, pushback-from-senior, decision-request

> "instead of reaching for an answer straight away, reach for specificity." — YouTube: askvinh, _dxGTPeOK68 [00:00]

### D5.067 Listen for what they actually want to know · `standard`

**Rule.** Listen instead of rehearsing or waiting to rebut; work out what the person wants and why, and answer the question behind the question.  
**Why it works.** You can't rehearse and listen at once; answering the question you prepared for tells an exec their concern never registered. Fixing on the first point to rebut stops you hearing the rest, while people usually state what they really mean later.  
**How.** Listen in order to ask a question, not to make a point; answer the need behind the literal wording, and stay approachable so people ask you at all.  
**Limits.** Don't turn it into infodumping every loosely related snippet.  
**For a Staff Engineer.** In an exec Q&A on your proposal, figure out whether the question is really about cost, risk or timeline before answering.  
**Sources.** YouTube: ALifeEngineered ×1; YouTube: JeffersonFisher ×1; The Staff Engineer's Path ×1 · evidence: assertion 2, first-hand 1 · situations: exec-update, conflict-with-peer, design-review

> "The first sentence should only make sense as a response to what they just said." — YouTube: ALifeEngineered, awI5nf2ZQoQ [07:06]

### D5.068 Answer: one line, one example, why it matters · `standard`

**Rule.** Answer questions directly: a one-sentence answer that matches the question, one concrete example, and why it matters to the asker (or what you're doing to fix it).  
**Why it works.** A direct answer signals transparency; concrete details are remembered; spelling out relevance shows competence. A reply that doesn't logically correspond to the question is the first thing that makes you look evasive. When a question exposes a weakness, turning relevance into remediation shifts focus to your forward action.  
**How.** Answer exactly what was asked first. Add one short example. Close with relevance; if the question exposes a problem, say what you're doing about it.  
**Limits.** Too much detail in the example bores and distracts; keep it to a few sentences (Think Faster, Talk Smarter).  
**For a Staff Engineer.** Asked by a VP 'why is the migration late?', answer the cause in one line, one concrete example, then the recovery plan.  
**Sources.** Think Faster, Talk Smarter ×2; YouTube: alexanderlyon ×1 · evidence: first-hand 1, assertion 1, anecdote 1 · situations: exec-update, pushback-from-senior, interview, presenting

> "First, answer the question in a single, clear, declarative sentence." — Think Faster, Talk Smarter, Application #4 — Craft Your Content

### D5.069 Say where you stand, even when unsure · `standard`

**Rule.** When asked your opinion, open with 'Here's what I know' and state your position, including what you don't know yet.  
**Why it works.** Wishy-washy hedging loses respect; framing even uncertainty clearly reads as solid, informed and trustworthy.  
**How.** Start with 'Here's what I know… here's what I don't know yet', then give your current view.  
**For a Staff Engineer.** When asked in a design review whether the new datastore will scale, say 'Here's what I know: it handles 3x current load in tests; what I don't know yet is write amplification at peak.'  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: anecdote 2, assertion 1 · situations: design-review, exec-update, meeting-facilitation

> "Very easy way to be more respected in your meetings when you get asked for opinions is to begin with the phrase, here is here's what I know." — YouTube: JeffersonFisher, bo8zFMO6jsI [06:03]

### D5.070 Predict the hard questions and prepare short answers · `standard`

**Rule.** Before an important meeting or presentation, list the likely topics and hardest questions, prepare a few points or one-line answers for each without scripting, and for high-stakes reviews send a pre-read to affected teams and fold in their objections.  
**Why it works.** Most 'spontaneous' situations are predictable; prepared answers free you to listen, keep you on message and stop trap questions or competitive peers catching you flat-footed. Objections handled offline and in the material mean no surprises, fewer hard live questions and less nervousness.  
**How.** Spend about 30 minutes predicting questions; ask people who've been through it; write talking points; circulate the material early and address challenges in it.  
**Limits.** Over-planning, memorising verbatim answers or aiming for perfection backfires.  
**For a Staff Engineer.** Before an architecture review or calibration, write the five hardest questions with one-line answers and share the doc with affected teams so the meeting becomes a confirmation, not a fight.  
**Sources.** YouTube: JeffSu ×2; YouTube: ALifeEngineered ×1; YouTube: alexanderlyon ×1; Think Faster, Talk Smarter ×1; YouTube: JeffersonFisher ×1; The 48 Laws of Power ×1 · evidence: first-hand 4, anecdote 2, assertion 1 · situations: exec-update, design-review, calibration, pushback-from-senior, cross-team-alignment, written-proposal

> "What questions would be weird for nobody to ask?" — YouTube: ALifeEngineered, awI5nf2ZQoQ [13:09]

### D5.071 When pressed, ask whether it must be decided now · `standard`

**Rule.** When pushed for an answer you don't have yet, ask whether it really needs deciding now, or ask for time to give a better answer.  
**Why it works.** Most urgency is false; half-formed answers improvised to please come back to bite you, and people almost always accept 'I'll have a better answer with time'. Under time pressure people also mechanically repeat an earlier answer even when the options have changed.  
**How.** Say a good answer needs a little time and commit to when; if the options shift mid-discussion, stop and re-evaluate instead of reaffirming your earlier position.  
**Limits.** Some things genuinely are immediate and need an answer now.  
**For a Staff Engineer.** When a director asks in a meeting whether you can commit to a Q3 date, ask if it's needed today and offer a considered answer by Friday.  
**Sources.** YouTube: JeffersonFisher ×3; YouTube: askvinh ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: first-hand 3, assertion 1, anecdote 1 · situations: deadline-pressure, decision-request, scope-negotiation, pushback-from-senior

> "is this something we need to decide right now? And that question most of the time is the answer is no." — YouTube: JeffersonFisher, IAUUJulzHxU [58:40]

### D5.072 Use the question itself as your hook · `standard`

**Rule.** When a question catches you off guard, latch onto a concrete element of it, then state your position and build toward a real example.  
**Why it works.** Restating or hooking onto the question buys a moment and frames the answer; committing to one concrete hook gets you moving and produces a distinctive answer rather than generic adjectives.  
**How.** Repeat or grab a concrete word from the question; give a one-sentence position; preview reasons or tell a real story.  
**For a Staff Engineer.** When an exec asks an unexpected question in a review, pick up their phrasing, give your one-line position, then your reasons.  
**Sources.** Think Faster, Talk Smarter ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 1, assertion 1 · situations: interview, exec-update, meeting-facilitation

> "Committing to focusing on the onion and seeing where it led me was an important decision I took in the moment" — Think Faster, Talk Smarter, Discovering YOU

### D5.073 Answer a loaded question at the big-picture level · `standard`

**Rule.** When someone floods you with a long, loaded question, acknowledge the concerns briefly and answer the core issue in two or three big-picture sentences.  
**Why it works.** Answering at a higher level of abstraction addresses the person without getting dragged into a defensive point-by-point rebuttal, and the room relaxes.  
**How.** Name the concerns in a phrase, then answer the underlying issue rather than each charge.  
**Limits.** Don't overuse it: if someone asks a clear two- or three-part question, answer each part.  
**For a Staff Engineer.** In an all-hands Q&A where an engineer fires off a multi-part complaint about the reorg's on-call changes, acknowledge the frustration and answer the central 'why' rather than litigating each claim.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: first-hand 1 · situations: presenting, pushback-from-senior, meeting-facilitation

> "he did not dig into the details and try to answer all 10 or 12 points he did not take on that defensive tone" — YouTube: alexanderlyon, 0O65oM6FTg0 [03:00]

### D5.074 Treat multi-part questions as fair and answer each briefly · `standard`

**Rule.** When someone stacks several questions, treat them as separate fair questions, not a trap, and make each answer shorter the more parts there are.  
**Why it works.** People stack questions because they expect only one turn; reading it as hostile makes you defensive. A full answer to each part takes time from others in the room.  
**How.** Answer each part concisely in turn so one person doesn't take over the Q&A.  
**For a Staff Engineer.** In a design review Q&A, a three-part question from one reviewer gets three one-line answers so others still get their turn.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: first-hand 1, assertion 1 · situations: presenting, design-review

> "try not to see this as a hostile or confrontational moment just handle the situation as if you're being asked separate questions" — YouTube: alexanderlyon, TS5Q0fdprJA [01:01]

### D5.075 Answer group questions at the room's level and take the rest offline · `standard`

**Rule.** When fielding a question in front of a group, answer at the depth the main audience needs, and when you can't answer or it's niche, acknowledge it warmly and move it offline.  
**Why it works.** A truthful, comprehensive answer still loses the room if only a few care; framing a question as valuable but too large for the shared time protects your credibility and the group's time without bluffing.  
**How.** Give the room-level answer; say 'great question, bigger than we have time for, let's take it after' for niche or unknown ones.  
**For a Staff Engineer.** In an all-hands architecture Q&A, give the one-paragraph answer and offer the deep dive to the asker afterwards.  
**Sources.** Think Faster, Talk Smarter ×1; YouTube: askvinh ×1 · evidence: first-hand 2 · situations: presenting, meeting-facilitation, exec-update

> "What the leader had missed in that moment was to focus on the information that the primary audience needed, and answer the question in a way that would be relevant to the majority" — Think Faster, Talk Smarter, Chapter 6: Focus

### D5.076 Ask short questions with one fact each · `standard`

**Rule.** If you want a real answer, keep questions short, ideally one fact per question, and keep emotion out of them.  
**Why it works.** A long multi-part question lets the other person pick the easiest piece, answer it and claim they responded; emotion looks like overcompensation and weakens your logic.  
**How.** Split compound questions into separate single-fact questions and ask them one at a time.  
**For a Staff Engineer.** When chasing a dependency team for a date, ask 'Will the API ship by March 1?' rather than a paragraph of questions they can half-answer.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: assertion 2, first-hand 1 · situations: cross-team-alignment, conflict-with-peer, incident-postmortem

> "So, if you want a response, keep the question short. Usually just one fact per question." — YouTube: JeffersonFisher, A2FlwDNiMXY [00:00]

### D5.077 Check whether your credibility can absorb 'I don't know' · `niche`

**Rule.** Judge from your reputation how a plain 'I don't know' will land, and have a fallback ready when your expertise isn't yet established.  
**Why it works.** Once people see you as credible, admitting a gap seems humble and increases trust; without that reputation, the same admission can read as incompetence.  
**How.** In settings where you haven't shown value yet, lead with what you know or a concrete follow-up rather than a bare admission.  
**Limits.** In high-stakes settings where your expertise isn't established, a plain 'I don't know' can be read as incompetence.  
**For a Staff Engineer.** In your first exec review in a new org, pair any gap with a plan; after you're known as the domain expert, a plain 'not sure' is fine.  
**Tensions.** Other 'I don't know' members recommend saying it plainly regardless of reputation.  
**Sources.** YouTube: askvinh ×2 · evidence: first-hand 2 · situations: new-role, exec-update, interview

> "There are times when it's actually quite powerful to say you don't know because it's very humane and human. But then, there are times when, like the situation you're describing, you need a fallback." — YouTube: askvinh, WVxCGgmmOmY [07:04]

### D5.078 Answer an unanswerable loaded question with the decision criteria · `niche`

**Rule.** When asked a loaded question you can't honestly answer yes or no, explain the criteria the outcome depends on instead of dodging, staying silent or flatly denying.  
**Why it works.** Silence reads as yes, vague answers invite follow-ups and assumptions, and a flat denial feels like betrayal later; the criteria are true and useful.  
**How.** Lay out what the decision turns on and what would change it.  
**For a Staff Engineer.** When engineers ask 'is our project getting cancelled?', explain what leadership is weighing rather than a reassurance you can't back.  
**Sources.** The Hard Thing About Hard Things ×1 · evidence: assertion 1 · situations: layoffs, team-crisis, 1on1-manager

> "One way to avoid these traps is to describe the analysis in the prior section" — The Hard Thing About Hard Things, THE EMOTIONAL

### D5.079 Answer directly, with a one-sentence qualifier · `niche`

**Rule.** When a clean yes or no feels too committal, answer 'yes, however...' or 'no, however...' and keep the qualifier to one sentence.  
**Why it works.** You still give a direct answer while adding the condition, avoiding vagueness and overcommitment.  
**How.** Lead with yes/no; one sentence of condition.  
**For a Staff Engineer.** 'Can we ship Friday?' 'Yes, however only without the export feature.'  
**Sources.** YouTube: alexanderlyon ×1 · evidence: assertion 1 · situations: exec-update, deadline-pressure, pushback-from-senior

> "you can say yes however or no however" — YouTube: alexanderlyon, b4kLTqbxVUU [03:04]

## 8. Recommendations, decisions and asks

_Turn analysis into a decision someone can make: a clear recommendation, explicit trade-offs and risks, and asks that are easy to say yes to._

### D5.080 Always land on a recommendation · `core`

**Rule.** Carry your reasoning to one clear, actionable recommendation with your reason; never hand over a menu of options or a list of problems, pros and cons without a 'therefore'.  
**Why it works.** Non-experts can't weigh options in your field and feel burdened by them, so a firm pick signals expertise and a higher level of contribution. A problems-only memo hands the work back and stalls the decision; points like 'attractive but hard' only make sense once the 'therefore' is stated, and properly stated problems usually imply the solutions. Deductive chains lose clarity over pages.  
**How.** Structure as options, the core tension, then 'I recommend X because Y'; for non-experts one pick plus at most a simple trade-off. Pair every listed problem with a proposed solution. Keep deduction to paragraph level: no more than four points and two 'therefores'.  
**For a Staff Engineer.** When product asks which auth vendor to use, say 'Vendor A; it costs more but saves us the SOC2 work'; end a twelve-concern risk review with 'therefore delay launch two weeks and do X'.  
**Tensions.** YouTube: JeffersonFisher favours one pick with minimal options for non-experts; YouTube: alexanderlyon lay out options and trade-offs before the recommendation.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×3; YouTube: alexanderlyon ×2; YouTube: JeffersonFisher ×1 · evidence: assertion 3, anecdote 2, first-hand 1 · situations: decision-request, design-review, written-proposal, exec-update

> "I don't think people want to train with a science nerd the same way I don't want that guy's PowerPoint on HVAC systems without a clear recommendation." — YouTube: JeffersonFisher, qeW8IeIJ--4 [15:15]

### D5.081 Ask for the decision explicitly · `standard`

**Rule.** When presenting to people who can approve, ask for their support or decision explicitly and make most slides drive an ask.  
**Why it works.** Without a direct ask, decision-makers assume you're informing them and nothing moves; raw data leaves them asking 'so what?'.  
**How.** End with a clear ask that defines what yes looks like; organise data around an action; keep pure-update slides minimal.  
**Limits.** Don't word it to create artificial pressure or put people on the spot.  
**For a Staff Engineer.** End the quarterly review with 'We need your approval for two more engineers on X by Friday'.  
**Sources.** YouTube: alexanderlyon ×1; YouTube: JeffSu ×1 · evidence: assertion 2 · situations: decision-request, exec-update

> "make sure you have a clear call to action where you directly ask them to support your project." — YouTube: alexanderlyon, 9h33mxrs1gQ [07:06]

### D5.082 Frame decisions around which goal to favour · `standard`

**Rule.** Present a decision as an explicit trade-off between goals, stating which good thing you will favour, rather than a muddled comparison of options.  
**Why it works.** Every option has drawbacks; alternatives only arise when the goal is vague. Making the goals explicit hands the decision-maker the right choice, and naming what you'll give up makes decisions easier to reach and understand.  
**How.** Structure the recommendation as 'it depends on what you want'; give one sharp pro and one sharp con per option; ask which set of new problems you actually want.  
**Limits.** Raising alternatives the reader didn't know about forces you to knock them down; a 'trade-off' that is really an implementation detail won't land.  
**For a Staff Engineer.** In a design review, write 'we favour consistency over latency' and give each option's biggest benefit and cost instead of a twelve-row pros/cons table.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×2; The Staff Engineer's Path ×1; YouTube: ALifeEngineered ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 3, first-hand 2 · situations: design-review, decision-request, written-proposal

> "One of the best ways I’ve seen to clarify trade-offs is to compare two positive attributes of the outcome you want." — The Staff Engineer's Path, Trade-offs

### D5.083 Show the alternatives you rejected and why · `standard`

**Rule.** In a proposal or decision write-up, document the alternatives you considered and rejected and the trade-offs and downsides of what you chose.  
**Why it works.** People need to feel heard and to see you did thorough research rather than picking the first option. Recorded alternatives answer 'did you think of X?' objections, show dissenters their arguments were understood, stop newcomers reopening the decision, and reduce a decision-maker's decision fatigue. Showing alternatives proves you're solving the problem rather than chasing an exciting solution. A scorecard against explicit weighted criteria makes reasoning checkable rather than trusted.  
**How.** Always include an alternatives-considered section (or one slide for decks) with why each was rejected; write down the disadvantages of the chosen option and how you reached it. Seek feedback early. If an existing internal system could plausibly do the job, send the design to its owners. For big choices, score options against explicit weighted criteria.  
**For a Staff Engineer.** In an RFC, an honest 'alternatives considered' section, including the existing platform team's system, defuses the 'why not use X?' thread in design review and avoids turf politics.  
**Sources.** The Staff Engineer's Path ×2; YouTube: JeffSu ×2; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 4, anecdote 1 · situations: design-review, written-proposal, decision-request, cross-team-alignment

> "The “alternatives considered” section is where you demonstrate (to yourself and others!) that you’re here to solve the problem and you aren’t just excited about the solution." — The Staff Engineer's Path, Alternatives considered/prior art

### D5.084 Turn data into a calibrated recommendation · `standard`

**Rule.** Don't expect data to speak for itself: interpret it, synthesise it into an explicit recommendation, and match your confidence to the strength of the analysis.  
**Why it works.** Audiences can't extract meaning from numbers fast enough live; decision-makers need the analysis distilled into what to do. Over-promising or a one-sided story undermines a fair decision and your credibility.  
**How.** Say what the data means and what to do; qualify when the data is weaker. Know your data well enough to handle unexpected questions, and show enough raw data that people can follow your reasoning.  
**Limits.** Overconfident or one-sided recommendations not supported by the data backfire.  
**For a Staff Engineer.** In a capacity-planning review, say 'Recommend buying 20% more capacity; moderate confidence, since the forecast rests on one quarter of data', with the raw chart in the appendix.  
**Tensions.** An Elegant Puzzle (An Elegant Puzzle) warns that presenting only conclusions can read as evasive and urges showing raw data, while YouTube: JeffSu treats raw data as useless without interpretation.  
**Sources.** YouTube: alexanderlyon ×3; YouTube: JeffSu ×1; An Elegant Puzzle ×1 · evidence: assertion 3, first-hand 2 · situations: exec-update, decision-request, presenting

> "recommendation should reflect the strength of your analysis." — YouTube: alexanderlyon, Qe00Ldpq8wA [29:20]

### D5.085 Align on the problem first and surface your own risks · `standard`

**Rule.** Structure proposals as problem, preferred solution, then known unknowns and tradeoffs; openly list your worries and check your design for common pitfalls.  
**Why it works.** Agreement on the problem makes buy-in easier; disclosed risks let reviewers contribute and build trust in your candor, while hidden ones become late surprises. Common blind spots (assuming novelty, under/over-scaling, deferring the hard part) make projects fail late.  
**How.** Get agreement on the problem before solution debate. Add a 'risks and concerns' section; self-review against known pitfalls before others have to.  
**For a Staff Engineer.** In a design review, write 'I'm worried about latency on the fan-out path and our inexperience with Kafka' yourself rather than letting a principal discover it.  
**Sources.** The Staff Engineer's Path ×2; The Software Engineer's Guidebook ×1 · evidence: assertion 3 · situations: design-review, written-proposal

> "don’t hide that concern: warn your reviewers and give them enough information to draw their own conclusions about it." — The Staff Engineer's Path, Risks

### D5.086 Turn a risk warning into a decision · `standard`

**Rule.** Instead of a vague warning, present a risk as a decision-ready trade-off: what can't break, who owns the call, options with costs, and when and how to review or unwind it.  
**Why it works.** A vague warning gets heard as delay by product and ignored by sales; a shaped decision gives the company something to act on and leaves a record.  
**How.** Write down: the invariant that must not break, the decision owner, two or more options each with cost, and a review/unwind point.  
**Limits.** Used for every reversible code change it becomes corporate theater; reserve it for choices that push cost or risk onto others.  
**For a Staff Engineer.** When you see a reliability or security risk in a launch plan, a one-page options memo with a named owner gets a real decision instead of 'engineering is blocking again'.  
**Sources.** YouTube: theseriouscto ×1 · evidence: assertion 1 · situations: decision-request, pushback-from-senior, written-proposal, saying-no

> "It ignores it because you handed them a warning when they needed a decision." — YouTube: theseriouscto, p8LM8RFOoSs [00:00]

### D5.087 Raise the blocking risk early · `standard`

**Rule.** If one risk could kill the whole proposal, address it right after the executive summary, not near the end.  
**Why it works.** Senior reviewers (legal, finance) won't engage with the rest of a pitch until the blocking risk is dealt with; handling it early keeps them listening.  
**How.** Identify the objection that would make a key reviewer stop reading and put your answer to it immediately after the summary.  
**For a Staff Engineer.** If security will veto a design unless data residency is solved, put the residency answer in section two of the design doc, not the appendix.  
**Sources.** YouTube: JeffSu ×1 · evidence: assertion 1 · situations: written-proposal, design-review, decision-request

> "because if we can't overcome the regulatory hurdles, the rest of the presentation is useless" — YouTube: JeffSu, ZpXN9M0WLQ4 [05:12]

### D5.088 State a clear position, then invite disagreement · `standard`

**Rule.** Build your message around one debatable sentence stating your view, and if you're forceful, go out of your way to invite pushback.  
**Why it works.** A stated point of view gives listeners something to agree or disagree with and a bottom line to remember; a clear position exposes flaws quickly and saves people guessing.  
**How.** Write the thesis as a claim, not a topic; then explicitly ask for disagreement.  
**Limits.** Fails with people who can't safely push back on someone senior.  
**For a Staff Engineer.** Open an RFC with 'We should move to event sourcing for orders' rather than 'Thoughts on order storage', then ask who thinks it's wrong.  
**Sources.** Radical Candor ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 1, assertion 1 · situations: written-proposal, design-review, presenting

> "The thesis statement does not merely introduce or announce your topic. A thesis statement summarizes your point of view that you are offering during this presentation." — YouTube: alexanderlyon, DrN6dEigW-Y [01:01]

### D5.089 State controversial decisions plainly · `standard`

**Rule.** The more controversial a decision, the more clearly and directly you should state it.  
**Why it works.** Vagueness postpones rather than avoids the argument, and people who dislike a decision are angrier without a prompt, straight story.  
**How.** Announce the decision and reasoning directly and promptly.  
**For a Staff Engineer.** When deprecating a beloved internal tool, say it outright with the date and reasons rather than hinting in a roadmap footnote.  
**Sources.** High Output Management ×1 · evidence: assertion 1 · situations: decision-request, exec-update, saying-no

> "But the argument is not avoided by our being mealy-mouthed, merely postponed." — High Output Management, Ideal Model

### D5.090 Put the single ask first and alone · `standard`

**Rule.** When you need something from a busy person, give exactly one call to action, in the first sentence and its own paragraph, with at most three bullets of context below.  
**Why it works.** Multiple asks mean the reader answers only one, usually the one you care least about, or drops the message entirely. Putting the action first lets readers act immediately and choose whether to read the background. Each message has a different job, and a message with one clear ask gets acted on.  
**How.** First paragraph: the requested action. Below it: up to three bullets of context. If a sequence of messages is needed (invite, confirmation, reminder), give each its own single ask.  
**For a Staff Engineer.** When asking a director to approve headcount or unblock a cross-team dependency, one ask per message with the decision in line one gets a faster yes than a long thread with three questions.  
**Sources.** YouTube: JeffSu ×2; The Staff Engineer's Path ×1 · evidence: assertion 2, first-hand 1 · situations: decision-request, cross-team-alignment, exec-update

> "A good Three Bullets and a Call to Action email contains (at most) three bullet points detailing the issue at hand, and one—and only one—call to action." — The Staff Engineer's Path, What Are You Asking For?

### D5.091 Make requests effortless to act on · `standard`

**Rule.** Make every ask small and self-contained: the action and effort visible upfront, the exact spot linked, every needed detail included, and whether it's blocking you.  
**Why it works.** Busy people pick up the requests needing least thought and defer anything that requires digging; every bit of searching lowers follow-through. Experienced colleagues prioritise unblocking you once they know it matters.  
**How.** Put the call to action and a time estimate in the subject; link the exact cell or comment; flag blocking status; when asking for help bring the problem, what you tried and your next step; agree how people like to be pinged; assume first that you didn't make it easy enough.  
**For a Staff Engineer.** Instead of 'please review the RFC', send 'Section 3.2 needs your sign-off on the auth change by Thursday; it's blocking the rollout'.  
**Sources.** YouTube: JeffSu ×4; The Staff Engineer's Path ×2; The Software Engineer's Guidebook ×2 · evidence: assertion 5, first-hand 2, anecdote 1 · situations: cross-team-alignment, decision-request

> "Structure your request so it’s easy to say yes to, with as little reading needed as possible." — The Staff Engineer's Path, 042.jpg Figure 6-3. A request with all of the information laid out and not much reading to do.

### D5.092 Spell out exactly what you want delivered · `standard`

**Rule.** Specify the commitment or deliverable precisely, with boundaries, examples of what you don't want, and concrete instances instead of abstractions.  
**Why it works.** If people don't know what will satisfy you, they do nothing rather than more; vague, appealing descriptions hide incompatible mental pictures, and sloppy commitments fail at the edges.  
**How.** State an operational commitment, neither overbroad nor vague. Show non-examples and concrete examples.  
**For a Staff Engineer.** When delegating an API design to another team, give an example request/response and say what's out of scope.  
**Sources.** Getting to Yes ×1; Crucial Conversations ×1 · evidence: anecdote 1, first-hand 1 · situations: cross-team-alignment, scope-negotiation

> "To help clarify deliverables, use Contrasting. If you’ve seen people misunderstand an assignment in the past, explain the common mistake as an example of what you *don’t* want." — Crucial Conversations, Does What?

### D5.093 Recommend because it solves the problem, not by knocking down alternatives · `niche`

**Rule.** Argue for your option by showing it solves the problem; raise alternatives only if the reader already has them in mind.  
**Why it works.** Showing A and B are bad doesn't prove C is good; unasked-for alternatives are noise, while known ones belong in the Complication. A criteria structure lets the reader see the comparison at a glance.  
**How.** If your choice wins on all criteria, argue around the criteria; otherwise state the main reason for your choice and against each alternative.  
**Limits.** If the problem is properly defined there are rarely real alternatives; 'show me alternatives' often means the problem isn't clear.  
**For a Staff Engineer.** In an architecture decision record, frame the choice by the criteria the org agreed on (cost, latency, operability), not a takedown of each rejected option.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×2 · evidence: assertion 2 · situations: design-review, decision-request, written-proposal

> "The reason for doing C is not that A and B are no good; the reason for doing C is that it solves the problem." — The Minto Pyramid Principle (3rd ed.), Move to the Introduction

### D5.094 End with self-evident next steps · `niche`

**Rule.** When you want the reader to act, end with a Next Steps list containing only obvious actions; put anything arguable in the body.  
**Why it works.** Obvious next actions get the decision moving immediately without reopening debate.  
**How.** Review each step: would anyone question it? If so, move it into the argued part of the document.  
**Limits.** Including steps the reader would question undermines the section (The Minto Pyramid Principle (3rd ed.)).  
**For a Staff Engineer.** Close an approved RFC with 'Next steps: create migration ticket, schedule kickoff with Data team' rather than new proposals.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×1 · evidence: assertion 1 · situations: written-proposal, decision-request

> "The only rule is that what you put in this section must be things that the reader will not question." — The Minto Pyramid Principle (3rd ed.), Stating Next Steps

## 9. Design docs, proposals and status updates

_Engineering writing that drives work: problem statements, plans, status and results reporting, written positions, and the drafting and review habits behind them._

### D5.095 Report status as outcome, confidence, risk and asks in a fixed shape · `core`

**Rule.** Write recurring status updates top-down in a short fixed format: status and slippage against plan, confidence, blockers and business risk, help needed, and a recommendation, not a list of activities.  
**Why it works.** Readers care about a few things (on track or how late, blockers, what help you need) and won't parse low-level detail. 'I worked on X' proves you were there; outcome-and-risk updates give your manager something to defend you with, read as honest when they show problems too, and make you look in control. A single proactive written update keeps stakeholders aligned without routing through a leader. A vague holding reply to an exec's status question invites drill-down and loses trust.  
**How.** Pick a shape and keep it: status colour, blockers, help needed; or one-line goal, summary of slippage vs original timeline, 'we are here' timeline, milestone table; or three metrics, three highlights, three lowlights under 300 words. Send regularly and make it the source of truth. Never reply to an exec with a placeholder.  
**Limits.** Jargon-heavy dumps of work items get ignored; some stakeholders miss async messages and still need meetings.  
**For a Staff Engineer.** A weekly migration note: 'On track (80% confidence) for June; risk: vendor API limits; ask: decision on fallback by Friday' keeps VPs from pinging you and positions you as the owner.  
**Sources.** YouTube: ALifeEngineered ×2; The Software Engineer's Guidebook ×2; YouTube: JeffSu ×2; YouTube: theseriouscto ×2; An Elegant Puzzle ×1 · evidence: first-hand 8, assertion 1 · situations: exec-update, 1on1-manager, cross-team-alignment, promo-case

> "People really only care about three things. Are we green, yellow, or red for the next delivery? If we aren't green, do we understand [music] why we're blocked and what all of the blockers are? And do you need help from me?" — YouTube: ALifeEngineered, R4ZhSoZwiyk [12:06]

### D5.096 Define the problem as a measurable gap, free of the solution · `standard`

**Rule.** Before solving or writing, state the problem explicitly (current state, what disturbed it, the undesired result, the measurable desired result, what's been tried) and phrase goals without naming the solution.  
**Why it works.** Problems arise when a structure or process is disturbed, so its history pinpoints the gap and where causes and fixes lie; without a concrete description of success you can't tell when you're done or choose between options. A goal that embeds the solution smuggles in unjustified design decisions and stops reviewers judging fit. A structured definition converts straight into an introduction.  
**How.** Lay out opening scene, disturbing event, R1 and R2, with R2 as a number or clear end state; rewrite goal statements until they name no technology, moving solution content into the design section.  
**Limits.** If you don't know what triggered the problem, don't manufacture a disturbing event.  
**For a Staff Engineer.** 'Goal: migrate to Kafka' hides the question; 'deliver events to consumers within 1s with no loss' lets design review compare Kafka with alternatives.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×3; The Staff Engineer's Path ×1 · evidence: assertion 3, anecdote 1 · situations: design-review, written-proposal, incident-postmortem

> "The last thing known by the reader is always the Complication" — The Minto Pyramid Principle (3rd ed.), Appendix C: Summary of Key Points, Chapter 8

### D5.097 Write design docs early, from a clear problem, by one author · `standard`

**Rule.** For non-trivial work, write a design doc before building: start from a clear problem statement, gather input widely, and have one person write it.  
**Why it works.** Writing exposes flawed thinking, wrong use cases and edge cases cheaply, and replaces many one-on-one explanations. A clear problem makes solutions obvious. Most people write better than they edit, so group-written docs end up muddled.  
**How.** Draft early, collect input from dependents, keep a single author.  
**Limits.** An RFC written after building becomes a tick-box exercise where feedback isn't welcome.  
**For a Staff Engineer.** When leading a cross-team change, own the RFC pen yourself while running interviews with dependent teams beforehand.  
**Sources.** The Software Engineer's Guidebook ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 1, assertion 1 · situations: design-review, written-proposal, cross-team-alignment

> "If five engineers want to understand your approach to building the system, then all five need to grab time with you. By writing the plan down instead, they can read it and ping you with questions." — The Software Engineer's Guidebook, 1. DESIGN DOCUMENTS, RFCS AND ARCHITECTURE DOCUMENTS

### D5.098 Write plans and actions as concrete end products · `standard`

**Rule.** Word every goal and action so it implies an end product you could hold, with numbers and dates, and write a plan as the ordered steps that produce those deliverables rather than questions to investigate or Tasks/Objectives/Benefits categories.  
**Why it works.** Vague verbs ('improve', 'review') conjure no image and can be met by anything; concrete end products reveal missing steps and whether the steps add up. Question lists produce unrelated answers that still need synthesis; category labels create repetition and hide which actions cause which results.  
**How.** Rewrite 'improve reliability' as 'cut P1 incidents from 6 to 2 per quarter by June'; nest steps under the deliverable they produce; order actions in time; summarise a group of actions by their direct result.  
**Limits.** Writing steps as questions doesn't avoid the problem (The Minto Pyramid Principle (3rd ed.)); steps may enable a result without guaranteeing it (The Minto Pyramid Principle (3rd ed.)).  
**For a Staff Engineer.** In a tech-strategy doc replace 'modernise the data platform' with 'all batch jobs on Airflow by Q3, legacy cron retired by Q4'.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×6 · evidence: first-hand 3, anecdote 2, assertion 1 · situations: written-proposal, exec-update, scope-negotiation, promo-case

> "To be both clear to the reader and useful to yourself in checking your thinking, the point should say something like, “I do these three things to improve profits by 10 percent by January 15.”" — The Minto Pyramid Principle (3rd ed.), Make the Wording Specific

### D5.099 Map current and future process side by side · `standard`

**Rule.** When proposing a process change, draw the current process step by step with problems under each step, draw the desired process next to it, and let the differences become your recommendations.  
**Why it works.** People close to a problem assume they know both processes and skip steps; making both visible exposes causes (data entered three times, checks too late) and every change required, which become the document's main points.  
**How.** Sketch both flows before writing; mark what goes wrong at each step.  
**For a Staff Engineer.** For a release-process proposal, show today's eight-step deploy with failure points beside the proposed four-step flow.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×4 · evidence: first-hand 2, assertion 1, anecdote 1 · situations: written-proposal, design-review, incident-postmortem

> "However, to be able to do so you need first to make sure that you your- self “see” the problem clearly." — The Minto Pyramid Principle (3rd ed.), page-251.png, Exhibit B-6 Visualize the individual processes

### D5.100 State goals with target, baseline, trend and date · `standard`

**Rule.** Write every goal or metric with its current value, target, trend and deadline, worded so there's no doubt whether it was met.  
**Why it works.** A bare number gives no sense of ambition; the four elements let an outsider judge difficulty and later success. Showing value, goal and trend together lets you scan quickly for where to dig in. Vague milestones allow self-deception and arguments at deadline time; binary, dated ones give clean feedback.  
**How.** For each goal: target, baseline, trend, time frame. Report metrics as current value / goal / trend in one place. Use specific wording and dates for key results.  
**For a Staff Engineer.** In quarterly planning or an exec review, 'p99 latency 480ms -> 250ms by end of Q3, trending down 20ms/month' beats 'improve latency'.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×1; An Elegant Puzzle ×1; High Output Management ×1 · evidence: first-hand 2, assertion 1 · situations: exec-update, written-proposal, promo-case

> "The two tests of an effective goal are whether someone who doesn’t know much about an area can get a feel for a goal’s degree of difficulty, and whether afterward they can evaluate if it was successfully achieved." — An Elegant Puzzle: Systems of Engineering Management, 3.4 Metrics and baselines

### D5.101 Report results against goals, then next steps · `standard`

**Rule.** Report results against the objectives set at the start, numbers first, then end with explicit next steps and a capped set of highlights and lowlights.  
**Why it works.** Results against pre-agreed targets read as an unbiased view of performance. Leaders want to know what results imply for decisions, not just what happened. Owners are so invested everything feels important, so recaps bloat; filtering keeps what mattered.  
**How.** Numbers first, commentary second, with a benchmark. Close with whether the project continues, why, benefits and risks. In takeaways include only what addressed the original pain point, max three highlights and three lowlights.  
**For a Staff Engineer.** A project retro for your director: targets vs. actuals, three highlights, three lowlights, and a clear 'continue / stop' recommendation.  
**Sources.** YouTube: JeffSu ×3 · evidence: assertion 2, first-hand 1 · situations: exec-update, promo-case, decision-request

> "historical or industry numbers for benchmark purposes" — YouTube: JeffSu, SfXntQxI98w [04:02]

### D5.102 Own misses plainly · `standard`

**Rule.** When a target is missed or a change fails, say so plainly in the next update, name what you'll change or try next, and drop corporate filler.  
**Why it works.** Spin like 'valuable insights will fuel further optimization' reads as evasive; owning the miss and showing what you'll change reads as confident and credible. Publicly owning a clean failure builds more trust than a quiet one.  
**How.** State the result, roll back if needed, name concrete improvements and next attempt.  
**For a Staff Engineer.** After a failed rollout, the next status says 'rollout of X failed due to Y, rolled back, retrying Tuesday with Z' - not a vague 'learnings' paragraph.  
**Sources.** YouTube: JeffSu ×1; YouTube: theseriouscto ×1 · evidence: first-hand 1, assertion 1 · situations: exec-update, incident-postmortem, being-blamed

> "it's too vague too formal like valuable insights will fuel further optimization" — YouTube: JeffSu, bkf3XBOj2PE [04:05]

### D5.103 Give status as And-But-Therefore · `standard`

**Rule.** When asked for status, say where things stand, the one problem, and what you're doing about it.  
**Why it works.** 'And' sets the scene, 'But' adds conflict that makes the listener lean in, 'Therefore' gives resolution and next step.  
**How.** Three sentences: and, but, therefore.  
**For a Staff Engineer.** 'Migration is 70% done and on budget, but the auth service is blocking, therefore I'm pairing with their lead this week.'  
**Sources.** YouTube: JeffSu ×1 · evidence: first-hand 1 · situations: exec-update, 1on1-manager

> "First, the but therefore ABT framework developed by Randy Olsen." — YouTube: JeffSu, s_765enJBy8 [07:06]

### D5.104 Open progress reviews with what changed since last time · `standard`

**Rule.** Start a progress review by recalling what you committed to or were asked to check, then present the deltas, the open problems the reviewer can help with, and next steps.  
**Why it works.** Tying the update to the stakeholder's prior request makes findings feel like answers to their question and keeps a multi-phase project coherent; focusing on deltas and open decisions uses scarce reviewer attention well.  
**How.** 'Last time you asked us to check X; we did; here's what we found.' End with specific next steps.  
**For a Staff Engineer.** In a monthly architecture checkpoint, open with 'you asked us to validate the cost model; here's the result and two decisions we need'.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×1; YouTube: JeffSu ×1 · evidence: assertion 2 · situations: exec-update, design-review

> "Progress Reviews are usually the formal communications one schedules with a client or a superior at the end of each phase of a project" — The Minto Pyramid Principle (3rd ed.), Progress Reviews

### D5.105 Tell a long effort as a journey from origin to destination · `standard`

**Rule.** When updating on a long effort, tie it to business value and show where you came from, where you are and where you're going, with what success looks like.  
**Why it works.** People forget progress and feel they're getting nowhere; showing origin next to destination makes progress visible. Why your work matters is obvious to you but not to those who rarely think about your area.  
**How.** Mark four points: where we came from, where we started together, where we are now, where we're going; define the success criterion.  
**For a Staff Engineer.** Quarterly update on a multi-year platform migration: one slide showing start, today and target state with the business payoff.  
**Sources.** The Staff Engineer's Path ×2; An Elegant Puzzle ×1 · evidence: assertion 2, first-hand 1 · situations: exec-update, presenting

> "Tell the story of where you came from as well as where you’re going." — The Staff Engineer's Path, 018.jpg Figure 2-14. Tell the story of where you were and how much progress you've made as well as where you're going.

### D5.106 Fix the structure before polishing sentences · `standard`

**Rule.** Do the structured thinking first and outline before drafting; most unclear writing comes from the order of ideas, not the style.  
**Why it works.** Style is slow to change, but structure is easy to correct; reordering ideas makes a text clear even when sentences barely change. Unclear reports usually mean the thinking happened too late. Once an idea is written down it feels finished, so a brain-dump draft tends to survive with its disjointed thinking intact.  
**How.** Work out the structure before prose. Plan only to one level below the main points, then write, then review groupings critically for loose lists and blank assertions.  
**Limits.** Over-planning the lower levels is wasteful.  
**For a Staff Engineer.** Before writing an RFC, sketch the main recommendation and its 3-4 supporting points; if a design doc reads badly, reorder it before wordsmithing.  
**Sources.** The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×2; The Minto Pyramid Principle (3rd ed.) ×2 · evidence: first-hand 3, assertion 1 · situations: written-proposal, design-review

> "The clarity of the second document comes from the pyramidal ordering of the ideas, rather than from any refinement of writing style." — The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.), The Bottom-Up Approach

### D5.107 Write headings as parallel ideas, not categories · `standard`

**Rule.** Make headings state the actual idea briefly so the table of contents reads as a summary; never use lone headings or labels like 'Background' or 'Findings', word same-level headings in parallel form, and introduce each group with the point they support.  
**Why it works.** Category labels convey no message and hide whether the content forms an argument; a lone heading implies a group that doesn't exist; parallel form signals same-kind ideas and exposes gaps; without an overview the reader can't judge what sections argue until the end. Long headings add clutter and bare numbers force lookups.  
**How.** Keep each heading to the essence of its idea; pair numbers with descriptive headings; open each group of headings with the point and ideas to come.  
**Limits.** Numbered paragraphs are meant to be read as text (The Minto Pyramid Principle (3rd ed.)) and numbering every paragraph forces renumbering (The Minto Pyramid Principle (3rd ed.)); dot-dash outlines for live progress reviews relax the at-least-two rule.  
**For a Staff Engineer.** In an RFC use 'Sharding cuts write latency by half' instead of 'Results', and 'Reduce cost / Improve reliability / Simplify ops' under an intro sentence.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×6; The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×1 · evidence: assertion 7 · situations: written-proposal, design-review

> "they will stand in the table of contents as a precis of your report" — The Minto Pyramid Principle (3rd ed.), Hierarchical Headings

### D5.108 Link document sections by restating ideas · `standard`

**Rule.** Lead into each major section with a short recap of agreed context and the tension it resolves, and after long sections summarise what they said (not what they did), carrying a key word forward.  
**Why it works.** The reader's vantage point shifts and even experts drift after a long group of points; a short story from accepted facts raises exactly the question the next section answers. Mechanical signposting adds words without reconnecting the reader, while picking up a key phrase keeps them oriented unobtrusively.  
**How.** Before each key section write two or three sentences of known context and tension; write transitions as idea statements; open the next section with a key word from the previous one.  
**Limits.** Not needed when the introduction already gave enough; simply reference it (The Minto Pyramid Principle (3rd ed.)). Overdone transitions become mechanical.  
**For a Staff Engineer.** In a long design doc, end 'Current state' with a one-line takeaway that 'Storage' picks up ('Because writes dominate, …').  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×5; The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving (3rd ed.) ×1 · evidence: assertion 4, anecdote 2 · situations: written-proposal, design-review

> "it should always contain only information that the reader already knows or will agree with you is true." — The Minto Pyramid Principle (3rd ed.), Telling a Story

### D5.109 Name the actor: active voice and explicit nouns · `standard`

**Rule.** Write with an explicit actor and strong verb for every action and replace bare 'this'/'that' with the noun, even at the cost of extra words.  
**Why it works.** Readers understand by building mental images; passive voice and vague pronouns make them guess who does what, drain momentum and hide gaps in the design or in accountability.  
**How.** Review drafts for passive constructions and vague pronouns; picture how the key nouns relate and write that simply ('Service A sends X to B'); say 'I made mistakes', not 'mistakes were made', at key moments.  
**Limits.** Occasional passive sentences are fine.  
**For a Staff Engineer.** In a design doc, 'the request is validated' hides which service validates; in a postmortem, 'I deployed the config without a canary' builds more trust than 'a config was deployed'.  
**Sources.** YouTube: alexanderlyon ×2; The Minto Pyramid Principle (3rd ed.) ×1; The Staff Engineer's Path ×1 · evidence: research 1, assertion 1, first-hand 1, anecdote 1 · situations: written-proposal, design-review, incident-postmortem

> "the key is to fight for an active voice whenever you can especially when it comes to key moments in your stories" — YouTube: alexanderlyon, p4ZmsSU8ov4 [00:00]

### D5.110 Use formatting sparingly · `standard`

**Rule.** Use headings, numbering, indentation and emphasis only where they clarify, e.g. one indented numbered list for the key supporting points.  
**Why it works.** Visual devices and emphasis work by contrast; overuse removes the contrast and adds noise. Readers absorb related points more easily when they can see they are a group, and listing exposes vague or missing items.  
**How.** Bold sparingly. In a short memo, set the grouped supporting points off as one indented, numbered list.  
**Limits.** More than one set of indented groupings per memo lessens the effect.  
**For a Staff Engineer.** In a Slack announcement or design doc, bold only the decision and the deadline, not every other phrase.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×2; YouTube: JeffSu ×1 · evidence: assertion 2, anecdote 1 · situations: written-proposal, exec-update

> "if everything is highlighted nothing is highlighted" — YouTube: JeffSu, 5hNsdH6Y2Mg [05:02]

### D5.111 Don't send the first draft: let it rest, then revise · `standard`

**Rule.** Draft important or sensitive writing early, step away, then revise for structure and for how your intent and tone will come across.  
**Why it works.** Written channels strip tone, so intent must be stated in words, and clear messages rarely come out right first time; after many passes you go blind to flaws, while time away lets you return as a different reader.  
**How.** Write for content, set it aside, then rewrite for tone; get into the emotional state the message needs before writing; get fresh readers.  
**Limits.** Continuing to edit while 'blind' can make the work worse.  
**For a Staff Engineer.** Before replying to a heated thread about your team's breaking API change, draft, wait an hour and rewrite with explicit acknowledgment; write the promo packet a week early and reread it.  
**Sources.** Crucial Conversations ×1; YouTube: alexanderlyon ×1; The Charisma Myth ×1; YouTube: NewelOfKnowledge ×1; YouTube: askvinh ×1 · evidence: first-hand 3, assertion 2 · situations: written-proposal, conflict-with-peer, promo-case, giving-feedback

> "First, write the message to get your content across. Once you have your content down, consider how your intent is coming across." — Crucial Conversations, WRITE IT TWICE

### D5.112 Get a reviewer or a dry run before going wide · `standard`

**Rule.** Have a colleague or your manager review important or high-visibility messages, and dry-run presentations with a representative audience, before releasing widely.  
**Why it works.** A reviewer catches unclear parts, tone problems and omitted contributors the author can't see, where mistakes are costly and visible; a dry run surfaces objections while fixing is cheap, and ideas that look fine on paper often sound choppy aloud.  
**How.** Draft in a shared doc and ask a trusted reviewer to comment; talk your structure through out loud early and rework on objections.  
**For a Staff Engineer.** Show your org-wide RFC to one skeptical principal and have your manager skim an exec incident summary before it goes out; rehearse the exec presentation with your manager.  
**Sources.** The Software Engineer's Guidebook ×1; High Output Management ×1; YouTube: alexanderlyon ×1; YouTube: JeffSu ×1 · evidence: assertion 2, first-hand 2 · situations: exec-update, written-proposal, presenting

> "The test operation comes in the form of a “dry run” presentation with a selected group of field sales personnel and field sales management." — High Output Management, 1 The Basics of Production — Production Operations

### D5.113 Red-team your proposal from the toughest reader's view · `standard`

**Rule.** Critique your own proposal from the specific viewpoint of its toughest reader before they see it.  
**Why it works.** Adopting a concrete opposing persona surfaces objections early so you can strengthen the work.  
**How.** Define the reader's motivations and concerns, then review as them.  
**Limits.** Generic critic personas give weak feedback.  
**For a Staff Engineer.** Before the review, reread the RFC as the security lead who blocked the last one.  
**Sources.** YouTube: JeffSu ×1 · evidence: assertion 1 · situations: written-proposal, design-review

> "Give it a detailed role with clear motivations like you are a risk averse CTO whose main concern is data security. The more specific the persona, the more insightful the feedback." — YouTube: JeffSu, 6hRO1q8vv60 [07:04]

### D5.114 Take written positions · `standard`

**Rule.** Put your positions on important contested issues, and your principles, in writing instead of voicing opinions and complaining that no one listens.  
**Why it works.** A written position is concrete, reviewable and attributable; verbal complaining and 'I told you so' earn no influence. Writing beliefs down makes them visible and chosen.  
**How.** Write a short position doc; share it with decision makers.  
**For a Staff Engineer.** Rather than grumbling in hallways about the microservices push, write a two-page position and send it to the architecture group.  
**Sources.** The Hard Thing About Hard Things ×1; YouTube: alexanderlyon ×1 · evidence: assertion 1, first-hand 1 · situations: written-proposal

> "Good product managers take written positions on important issues (competitive silver bullets, tough architectural choices, tough product decisions, and markets to attack or yield)." — The Hard Thing About Hard Things, GOOD PRODUCT MANAGER/BAD PRODUCT MANAGER

### D5.115 Write it down so it scales: self-serve docs · `standard`

**Rule.** Turn repeated explanations into docs and build shared trackers so a newcomer understands them without asking: summary and key numbers on top, each section self-explaining, deadlines impossible to miss, inputs that can't be filled wrong.  
**Why it works.** Documentation scales knowledge beyond one-off conversations; once shared you can't know who'll read it. Busy readers only look at the top and seniors want high-level status, so pre-consolidated answers make you fast and credible. Visible deadlines remove 'I didn't know'; constraints are cheaper than corrections. If people must ask where things are, the doc has failed.  
**How.** Put up front what you'd show your manager in five minutes: owner, instructions, links, key numbers; add a short explanation atop each section; link people to their section; for shared inputs add explanation and example rows and constrained choices. When asked a documentation question, fix the doc rather than answering the person.  
**Limits.** Organically grown docs get harder to keep organised.  
**For a Staff Engineer.** After explaining the deploy pipeline twice in Slack, write a page and link it; a migration tracker with a summary block and per-team deadlines saves dozens of 1:1 pings.  
**Sources.** YouTube: JeffSu ×5; YouTube: theseriouscto ×1; The Software Engineer's Guidebook ×1 · evidence: first-hand 6, assertion 1 · situations: cross-team-alignment, exec-update, written-proposal

> "tell you very few senior managers will care about all the specific details and" — YouTube: JeffSu, b3B24wl3gCQ [02:02]

### D5.116 Point-by-point formats only work if you obey the rules · `niche`

**Rule.** If you use a skimmable point format or a terse dot-dash outline, each point must directly answer the question raised by the one above, in about a dozen words, four or five per group.  
**Why it works.** These formats let a reader grasp the message from points alone, which only works if the logic is clean and the points terse. A sparse outline walked through live provokes immediate reactions so work proceeds in the intended direction.  
**How.** Keep points short and logically linked; for a live walkthrough with a small group, release information slowly to drive discussion.  
**Limits.** Most people ignore the rules and just list points, which destroys the benefit; don't use the format unless you intend to obey them.  
**For a Staff Engineer.** A bullet-only status doc for a working session should still read top-down; random bullets give the room nothing to react to.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×2 · evidence: assertion 2 · situations: meeting-facilitation, exec-update

> "If you find yourself with more than a dozen words, or more than one subject and predicate, think again." — The Minto Pyramid Principle (3rd ed.), Underlined Points

### D5.117 State evidence in the present tense · `niche`

**Rule.** Describe findings and evaluations in the present tense ('the data shows') rather than the past.  
**Why it works.** Past tense sounds like a one-off subjective result; present tense implies a lasting truth.  
**How.** Write 'the benchmark shows' instead of 'the benchmark showed'.  
**For a Staff Engineer.** In the design doc, 'the load test shows headroom of 3x' rather than 'showed'.  
**Sources.** YouTube: NewelOfKnowledge ×1 · evidence: research 1 · situations: written-proposal

> "then say the research finds rather than the research found because remember this implies transience" — YouTube: NewelOfKnowledge, 1UFIYQCMvko [09:05]

### D5.118 Assume predecessors were rational · `niche`

**Rule.** When explaining why a previous effort failed, assume those people were rational and state the cause diplomatically, without speculating aloud.  
**Why it works.** A story of dumb mistakes doesn't make sense to listeners; 'I'm guessing' sounds unsure; blaming sounds like throwing people under the bus.  
**How.** Describe the constraints that made the choice reasonable, then the cause.  
**For a Staff Engineer.** In a proposal to replace a legacy system, explain the trade-offs the original team faced before listing its flaws.  
**Sources.** YouTube: ALifeEngineered ×1 · evidence: first-hand 1 · situations: written-proposal, exec-update, new-role

> "I think just removing the I'm guessing part from the response, I think shows a little bit of like diplomacy and tact cuz you don't want to throw anybody under the bus." — YouTube: ALifeEngineered, oNxRxSE_eog [19:14]

### D5.119 Write down the why of changes and reversals · `niche`

**Rule.** Describe changes with the why, the what, scope and what's not covered, and when an approach is rolled back, write up why and share it.  
**Why it works.** Descriptions are read later to understand decisions; explicit scope prevents misunderstandings, and shared learnings turn reversals into organizational knowledge.  
**How.** Ask experienced people to critique your summaries.  
**For a Staff Engineer.** After reverting a caching rollout, post a short write-up of what failed so other teams don't repeat it.  
**Sources.** The Software Engineer's Guidebook ×2 · evidence: assertion 2 · situations: incident-postmortem, written-proposal

> "When you roll back a decision, capture the learnings on why the approach didn’t work and share them" — The Software Engineer's Guidebook, 4. SOFTWARE ARCHITECTURE THAT SHIPS — No decision is final in software engineering

### D5.120 Ask an expert to edit, not advise · `niche`

**Rule.** For high-stakes documents, ask an experienced person to edit your draft rather than just give advice.  
**Why it works.** Advice is abstract and people hear the comfortable part; line edits turn advice into a concrete result.  
**How.** Hand over the draft and ask for direct edits.  
**For a Staff Engineer.** Ask a Staff peer who has been promoted to line-edit your promo packet.  
**Sources.** Radical Candor ×1 · evidence: first-hand 1 · situations: written-proposal, promo-case

> "Don’t just ask for advice; get them to edit what you write. Advice is far too abstract." — Radical Candor, Don’t make the decision unilaterally

### D5.121 Test docs on real readers · `niche`

**Rule.** Test documents meant for many teams as you would test a product: watch real readers go through them.  
**Why it works.** Different teams come at a shared design from different angles, so different framings land with each; watching readers shows where the document fails.  
**How.** Sit with a reader from each audience while they read; note where they stall or misread, then revise.  
**For a Staff Engineer.** Before circulating an org-wide technical strategy, watch an engineer from two other teams read it; their confusion predicts the comments you'd otherwise get in review.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: anecdote 1 · situations: written-proposal, cross-team-alignment

> "Our current approach is treating reviews of our documents like user testing: watching as individuals on teams read the documents, seeing where their cursor goes, what they’re reacting to, etc." — Staff Engineer: Leadership Beyond the Management Track, Michelle Bu - Payments Products Tech Lead at Stripe

### D5.122 Write public comments as if your name were signed · `niche`

**Rule.** In public or semi-public posts, write as if your name were signed to it and check whether the comment would achieve your goal if aimed at you.  
**Why it works.** Outrageous or venting comments only confirm the reader's worst view of you and escalate polarisation.  
**How.** Before posting, reread it as the target would and ask if it moves your goal forward.  
**For a Staff Engineer.** Before replying to a provocative company-wide Slack thread about your team's outage, reread it as the person you're replying to.  
**Sources.** Difficult Conversations ×1 · evidence: assertion 1 · situations: written-proposal, conflict-with-peer

> "A useful guideline is to write as if you are signing what you’re writing, even if you aren’t." — Difficult Conversations, Social Media

### D5.123 Teach AI with examples, not adjectives · `niche`

**Rule.** When using AI or delegating writing, give real examples of good output and samples of the target voice rather than describing them, and use AI to structure brain-dumps or fix tone.  
**Why it works.** An example carries structure, length and tone at once, which a spec struggles to convey; adjectives like 'punchy' mean different things to different people. Turning loose thoughts into structure is hard and models are good at it; people often can't hear their own default tone.  
**How.** Keep a library of excellent past work products and have AI extract what makes them good. When writing in someone's voice, work from their real samples. Dictate a messy brain-dump for AI to structure; run an email through it to remove an apologetic tone.  
**Limits.** Asking a model what's annoying about your tone fails because models are sycophantic.  
**For a Staff Engineer.** Drafting a VP's org announcement, feed in three of their past posts; for your own design docs, start from the best RFC in the company.  
**Tensions.** YouTube: JeffersonFisher, see D5.124 says write important communications yourself so you can own and recall them.  
**Sources.** YouTube: JeffSu ×3; YouTube: ALifeEngineered ×1 · evidence: first-hand 3, assertion 1 · situations: written-proposal, exec-update

> "For instance, paste last month's report and say, write this month's update in the same format, and the AI will match the structure, length, and tone much more closely than even the most detailed" — YouTube: JeffSu, 9Hwanevuhd8 [17:14]

### D5.124 Write important messages yourself · `niche`

**Rule.** Write important communications yourself rather than having AI produce them if you need to own and recall the content later.  
**Why it works.** Effort produces encoding: in an MIT study, students who wrote essays with ChatGPT showed the least brain engagement and recalled their essays worst.  
**How.** Use AI for support, but draft the core of messages you'll have to defend.  
**For a Staff Engineer.** Write your own promo self-review and design rationale; you'll be questioned on them live.  
**Tensions.** YouTube: ALifeEngineered, see D5.123, YouTube: JeffSu, recommend using AI to structure and draft.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: research 1 · situations: promo-case, written-proposal

> "which one which one recalled by far the least was the one that used uh ChatGPT because it did the work for them." — YouTube: JeffersonFisher, n43LkALyK-g [35:18]

### D5.125 Reuse the best work around you, with credit · `niche`

**Rule.** Keep a folder of the best decks, docs and emails colleagues produce and use them as starting points, crediting the creators.  
**Why it works.** Reusing proven structures saves time and lifts your output to the level of the best work around you; credit makes colleagues feel recognised and builds goodwill.  
**How.** Save exemplary artefacts as you see them; adapt and credit when you reuse.  
**For a Staff Engineer.** Starting your next RFC from the best-received design doc in the org, with credit to its author, saves hours and earns an ally.  
**Sources.** YouTube: JeffSu ×2 · evidence: first-hand 2 · situations: written-proposal

> "steal those with pride in my work Google Drive I literally have a folder" — YouTube: JeffSu, 1LOlJay5Sbw [00:01]

## 10. Presentations, slides and data

_Slides support the speaker, carry takeaway titles and honest, benchmarked data; talks are prepared at the anchors and closed on purpose._

### D5.126 Slides support you; they are not your script or report · `core`

**Rule.** Make yourself the centre of a talk: slides carry only stark key points for the audience, while you say the transitions, background and rationale aloud from separate notes.  
**Why it works.** A live audience is distractible; every extra line on a slide pulls attention off the speaker and the message. Slides used as notes get crammed with text and make you turn your back to read, which kills engagement and signals a beginner.  
**How.** Keep your own keyword notes in front of you so you never read the screen; gesture toward the slide but keep facing the audience, hands resting at a home base between gestures. Do not build the deck as a self-standing written report; if people need detail, distribute a separate detailed version.  
**Limits.** Stark slides are unintelligible as a handout for people who didn't attend; decks for top management that must stand alone without a presenter are the exception. Making two versions costs time.  
**For a Staff Engineer.** For an architecture review or exec readout, present the talk yourself and send the dense design doc as the leave-behind, rather than projecting the doc.  
**Sources.** YouTube: alexanderlyon ×12; The Minto Pyramid Principle (3rd ed.) ×2; YouTube: JeffSu ×1; YouTube: askvinh ×1 · evidence: assertion 9, first-hand 4, anecdote 3 · situations: presenting, exec-update, design-review

> "The most interesting thing in the room is always you, not the slides." — The Minto Pyramid Principle (3rd ed.), Designing Text Slides

### D5.127 Title every slide with its takeaway · `core`

**Rule.** Write each slide or chart title as a declarative statement of the point it proves, so reading the titles alone tells the whole storyline.  
**Why it works.** The headline is the most-read line and executives skim; takeaway titles answer 'so what?', make the deck work even when bodies are skipped, and expose gaps or redundancy in the logic. A statement focuses viewers who would otherwise notice different things; topic labels nobody would dispute say nothing.  
**How.** Decide the question a chart answers, write the answer as its title, then pick the chart form; replace 'Q3 latency' with 'Latency doubled after the cache change'; spell out acronyms; test the deck by reading only the titles.  
**For a Staff Engineer.** In a quarterly review deck, 'Latency regressions come from two services' beats 'Latency overview'; the titles should read as an argument a VP could skim in a minute.  
**Sources.** YouTube: JeffSu ×5; YouTube: alexanderlyon ×2; The Minto Pyramid Principle (3rd ed.) ×2 · evidence: assertion 5, first-hand 3, anecdote 1 · situations: presenting, exec-update, written-proposal

> "announce the topic of your slide. That headline should state your big picture" — YouTube: alexanderlyon, Bb4SrF5ALAA [14:07]

### D5.128 Few, big, simple slides · `standard`

**Rule.** Use far fewer slides, each big and simple with one point and two or three chunks of content; for a talk of five minutes or less, try a single slide.  
**Why it works.** Crowded slides are demanding to read and pull the presenter into reading off them; many slides shift the talk onto the deck instead of on engaging listeners. People can't read and listen at once.  
**How.** Cut your usual count in half by removing every nice-to-have slide; aim for no more than one slide per minute and only the most important ~10% of content; use large fonts. Be able to present with no slides at all. When a complex slide is unavoidable, introduce it, let people read it in silence, then speak again.  
**Limits.** Dense layouts are fine as pages of a written report, just not as projected visuals.  
**For a Staff Engineer.** A five-minute update in a staff meeting or incident review usually needs one diagram, not a twelve-slide deck.  
**Sources.** YouTube: alexanderlyon ×7; YouTube: askvinh ×1 · evidence: assertion 6, first-hand 2 · situations: presenting, design-review

> "However many slides you usually use, your first step is to cut that in half. Use the "need to have" versus "nice to have" principle." — YouTube: alexanderlyon, FX7kFC1KmNE [03:06]

### D5.129 Match the deck to how it will be consumed · `standard`

**Rule.** If a deck will be pre-read or forwarded, make slides dense and self-explanatory; keep sparse, one-idea slides for talks where your voice carries the meaning.  
**Why it works.** Boards and forwarded decks are read without your voiceover, so sparse speaker slides become uninformative; for live talks, text-heavy slides are hard to read and make the speaker redundant.  
**How.** Decide upfront: document deck or speaker deck. Sparse slides: one key idea, keywords, one image or data point.  
**Limits.** Low-stakes or recorded presentations can use minimal-text slides.  
**For a Staff Engineer.** A design proposal shared to a Slack channel needs complete sentences on slides; the same content in a live tech talk needs one idea per slide.  
**Tensions.** YouTube: alexanderlyon says keep slides sparse; The Manager's Path/YouTube: JeffSu say decks that circulate must be dense and standalone.  
**Sources.** YouTube: JeffSu ×2; The Manager's Path ×1; YouTube: alexanderlyon ×1 · evidence: assertion 3, first-hand 1 · situations: presenting, exec-update, written-proposal

> "if you plan to share a deck after the presentation for example in a follow-up email assume your slides will be circulated without you and biased towards making the materials as Standalone as possible" — YouTube: JeffSu, Fwb8ypjxlXY [00:00]

### D5.130 Never show a number without its comparison · `standard`

**Rule.** Pair every metric with the baseline that makes it meaningful (history, target, peer) and scale your claim to what the data actually shows.  
**Why it works.** A lone number is uninterpretable and gets read however the viewer chooses; 10% growth is weak or strong depending on context. A comparison sets the frame and raises the natural next question. Stretching one statistic into a big conclusion leaves a visible break in logic.  
**How.** Show '30% (up from 12% last quarter)'; check the claim doesn't outrun the evidence.  
**Limits.** Comparisons mixing time frames or units (quarterly vs YTD) are invalid.  
**For a Staff Engineer.** Report '99.95% uptime vs a 99.9% SLO and 99.8% last quarter', or latency 'from 300ms to 120ms vs a 150ms SLO', in a review or promo packet.  
**Sources.** YouTube: JeffSu ×5; YouTube: alexanderlyon ×1 · evidence: assertion 4, first-hand 1, anecdote 1 · situations: exec-update, presenting, promo-case

> "never share a single data point in isolation jumping right into this BCG" — YouTube: JeffSu, nuosoMyf0eA [00:00]

### D5.131 Prefer charts and diagrams that make a point over bullets · `standard`

**Rule.** Build decks and docs mostly from charts, tables, diagrams and images that each carry a point, using text only for structure and key thoughts.  
**Why it works.** Visuals convey relationships, structure and change faster and more memorably than words; runs of look-alike bullet slides bore people; a trend line toward a goal makes the need visceral. Decorative images add nothing.  
**How.** Replace bullet lists with a diagram or chart where possible; reveal complex slides in builds; drop images that don't carry the point; respect conventions for shapes and colours.  
**Limits.** An image for no reason adds nothing; shapes or colours used against convention mislead (The Staff Engineer's Path).  
**For a Staff Engineer.** Show the dependency diagram with the failing hop highlighted, or on-call load trending toward burnout, instead of bullets.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×2; YouTube: alexanderlyon ×2; The Staff Engineer's Path ×1 · evidence: assertion 3, first-hand 2 · situations: presenting, design-review, written-proposal

> "Every image should make a point." — YouTube: alexanderlyon, oDlufxOZGfc [09:05]

### D5.132 Pick a simple chart type for the comparison you need · `standard`

**Rule.** Choose the chart from the question the data answers (bar to compare, line for trends, table for exact values, waterfall for how one number becomes another, side by side for a contrast) and avoid complex chart types.  
**Why it works.** Each chart type makes one comparison visible at a glance; a mismatched one makes people work out the relationship and focus on the wrong thing. Most audiences are overwhelmed by anything beyond a 2x2, and exotic charts exaggerate and mislead, which costs trust once noticed.  
**How.** Default to bar, line, waterfall, scatter or table; use flow or org charts for structure, pie for share of whole.  
**For a Staff Engineer.** Explain infra budget growth with a waterfall of drivers (traffic, new region, savings); show the top ten cost centres as a table with exact figures.  
**Sources.** YouTube: JeffSu ×4; The Minto Pyramid Principle (3rd ed.) ×1; YouTube: alexanderlyon ×1 · evidence: assertion 3, first-hand 2, anecdote 1 · situations: presenting, exec-update

> "complex charts can be extremely misleading for example we have a concentric circle chart showing our market share it looks way bigger than it is" — YouTube: JeffSu, xOqbp4qTHdA [00:00]

### D5.133 Give each visual one focal point · `standard`

**Rule.** Make the visual hierarchy match the argument: one focal point per chart, color used to highlight the takeaway, call-outs linking takeaways to data.  
**Why it works.** Brains spot what's out of the ordinary; one standout element directs attention, several compete. Points given equal visual weight read as equally important. The eye goes to color first and then looks for its explanation. Without explicit links, readers must match bullets to cells in a dense table.  
**How.** Highlight one element per chart and reveal multiple data sets in stages. Make the punchline visibly dominate. Use color to highlight, group and aid readability. Use numbered call-out boxes to tie takeaways to data.  
**Limits.** A deck designed to be read standalone without a presenter can justify denser slides.  
**For a Staff Engineer.** In a quarterly review slide, grey out everything except the one service whose error rate you want funded.  
**Sources.** YouTube: JeffSu ×4 · evidence: assertion 3, anecdote 1 · situations: presenting, exec-update

> "there should only be one focal point for any table chart or graph" — YouTube: JeffSu, jizZKNnx9wA [01:00]

### D5.134 Verify and source every number · `standard`

**Rule.** Verify, source and double-check every statistic in material an executive will see or quote, and have a critical reviewer hunt for contradictions.  
**Why it works.** An unsourced or slightly wrong number repeated in a board meeting damages the executive's credibility and yours. Weak or uncited figures undermine the rational appeal. Condensing and auto-generation silently drop qualifiers and context. Sections written by different authors often contradict each other, and leadership will catch it.  
**How.** Trace figures to an original credible source, name it, and use its exact metric. Check condensed or generated decks against raw data. Before a multi-team deck goes up, have a deliberately critical reviewer look for storytelling gaps and contradictions.  
**For a Staff Engineer.** Before your numbers go into a VP's quarterly review, re-pull them from the dashboard and reconcile with other teams' sections.  
**Sources.** YouTube: JeffSu ×3; YouTube: alexanderlyon ×1 · evidence: first-hand 3, assertion 1 · situations: exec-update, presenting, written-proposal

> "the CFO flags that the 400 million monthly active users statistic isn't sourced, so before Sundar can quote this in a board meeting, we're going to need to verify it." — YouTube: JeffSu, ZpXN9M0WLQ4 [06:12]

### D5.135 Storyboard decks from the argument · `standard`

**Rule.** Build a deck from your argument structure: script the introduction, give situation and complication a slide each, then the main point with numbered key points, then slides for each key point with the message as headline.  
**Why it works.** The deck then follows the same question-and-answer order as the argument, so the audience always knows which branch they're in and why each chart is there.  
**How.** Write the intro word for word, sketch slides for key points and one level below, then rehearse repeatedly.  
**For a Staff Engineer.** Before opening slide software for a migration proposal, sketch the pyramid on paper and map one slide per node.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×3 · evidence: assertion 2, first-hand 1 · situations: presenting, written-proposal

> "Slides reflect the pyramid roughly as follows: Situation points Complication points Main Point and Key Line points" — The Minto Pyramid Principle (3rd ed.), page-212.png, Exhibit 61 Use slides to emphasize the major points in the Pyramid

### D5.136 Close on purpose: signal the end, restate the point, make one ask · `standard`

**Rule.** End a talk by signalling the end, restating the key message or its significance in one sentence, making one specific ask, and finishing with a clincher, rather than trailing off or ending on Q&A.  
**Why it works.** Endings are remembered most and listeners want to know you're wrapping up; a final restatement gives anyone who missed the point a last chance, and one takeaway plus one next step gives them something to act on. Q&A tends to lower the energy; a mere recap of what you did wastes the final impression.  
**How.** Say 'in conclusion' even if it feels wooden; one-sentence takeaway, call to action second-to-last, a clincher that calls back to your opener, then stop; keep the close to 5-10% of the time. Take questions during the talk, or restate the key message after Q&A.  
**Limits.** Recapping every point slows a persuasive close; strongly emotional endings offend on topics the audience doesn't feel strongly about.  
**For a Staff Engineer.** End a roadmap review with 'So: we need two engineers for Q2. Can I have your decision by Friday?' instead of 'I guess that's it'.  
**Tensions.** The Minto Pyramid Principle (3rd ed.) (Minto) says documents usually need no concluding section; YouTube: alexanderlyon says talks should restate the main point.  
**Sources.** YouTube: alexanderlyon ×8; Think Faster, Talk Smarter ×1; The Charisma Myth ×1; The Minto Pyramid Principle (3rd ed.) ×1 · evidence: assertion 7, first-hand 3, anecdote 1 · situations: presenting, decision-request, exec-update, written-proposal

> "you have to boil down your whole presentation into one crystallized sentence" — YouTube: alexanderlyon, fBO0riisOzU [01:01]

### D5.137 Script most of it, leave room to improvise · `standard`

**Rule.** For high-value talks script about 85-90% and memorize only the anchors (opening line, thesis, preview, closing line); keep the rest flexible.  
**Why it works.** Scripting respects the audience's investment and locks in a confident start, roadmap and finish; unscripted slack lets you react to surprises.  
**How.** Memorize four sentences; leave 10-15% unscripted.  
**Limits.** 100% memorized scripts make speakers panic or ignore events when things go wrong.  
**For a Staff Engineer.** For an all-hands demo or conference talk, memorize the opener and close and rehearse the rest as talking points.  
**Sources.** YouTube: askvinh ×2; YouTube: alexanderlyon ×1 · evidence: first-hand 2, anecdote 1 · situations: presenting

> "the reason I don't script 100% is because I allowed 10 to 15% for improvisation" — YouTube: askvinh, xtyRzyjjj9g [04:03]

### D5.138 Prepare examples, analogies and visuals in advance · `standard`

**Rule.** Gather your examples, stories, analogies, quotes and a simple visual before you speak instead of hoping they come to you live.  
**Why it works.** Speakers who plan to think of examples on stage come across as thin; seemingly off-the-cuff examples are prepared. For complex topics, chunking creates multiple 'starts' and analogies and visuals cut to the essence. Structure gives the skeleton, but stories are what people remember.  
**How.** For complex topics prepare an analogy, a whiteboard sketch and a chunked breakdown; fill your outline with short stories, images and quotes.  
**For a Staff Engineer.** Explaining eventual consistency to product leads: prepare an analogy and a two-box whiteboard diagram beforehand.  
**Sources.** YouTube: alexanderlyon ×2; Think Faster, Talk Smarter ×1 · evidence: research 1, first-hand 1, anecdote 1 · situations: presenting, exec-update, design-review

> "By chunking a message, you’re in effect creating multiple starting moments, enabling your audience to stay more engaged throughout and to remember more of the overall message." — Think Faster, Talk Smarter, Dimension #3—Accessibility: “Why Is This Stuff So Complicated?”

### D5.139 End with a left hook · `niche`

**Rule.** Close a persuasive talk by broadening to what it means for the listeners and what they should do, or with an unexpected parallel or quote.  
**Why it works.** Turning your story into the audience's call to action builds momentum; a surprise at the close re-engages attention and frames the message in a larger story.  
**How.** Finish with 'what this means for you' and a next step, or a fitting unexpected element.  
**For a Staff Engineer.** End the tech-strategy talk with what each team should change next sprint.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: anecdote 2 · situations: presenting

> "And one great way to do that is to develop what some people call a left hook. That extra punch that takes the message to the next level." — YouTube: alexanderlyon, rBo_9gwkBoY [05:06]

### D5.140 One slide, one job; one slot, one topic · `niche`

**Rule.** When two slides do the same job, merge them into one with at most three points; when two unrelated topics share a slot, present them as two separate talks.  
**Why it works.** Merging without editing just adds density, and a hard limit forces you to choose what drives action; inventing connective tissue between unrelated topics muddles both.  
**How.** Edit merged slides down to three points; announce 'two separate items' rather than forcing a link.  
**For a Staff Engineer.** If your architecture-review slot also covers an unrelated hiring update, do them as two clean mini-presentations.  
**Sources.** YouTube: JeffSu ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 1, assertion 1 · situations: presenting

> "Stick with three talking points maximum." — YouTube: JeffSu, ZpXN9M0WLQ4 [09:14]

### D5.141 Keep deck style consistent and quiet · `niche`

**Rule.** Keep formatting consistent across a presentation, keep animations minimal, and invest in small visual polish.  
**Why it works.** Audiences look for patterns; changing conventions between slides forces them to relearn how to read each chart. Flashy transitions distract. Audiences judge content quality partly by presentation, so small polish raises perceived quality.  
**How.** Same highlight color, headers and sort order throughout; no or subtle-fade transitions; small touches like framing screenshots. Follow brand guidelines externally; internal decks can show personality.  
**For a Staff Engineer.** For a leadership readout, consistent colors per team across all charts let execs compare at a glance.  
**Sources.** YouTube: JeffSu ×3; YouTube: alexanderlyon ×1 · evidence: assertion 3, first-hand 1 · situations: presenting

> "be consistent with your style and format throughout the presentation" — YouTube: JeffSu, jizZKNnx9wA [03:01]

### D5.142 Never manipulate chart axes · `niche`

**Rule.** Start chart axes at zero where you can and clearly mark when you have zoomed in.  
**Why it works.** A truncated axis exaggerates change; when the audience notices, your credibility takes the hit.  
**How.** Default to zero baselines; label any zoomed axis explicitly.  
**For a Staff Engineer.** A latency chart with a truncated axis that makes a 3% win look like 50% will be caught by a sharp director and taint the rest of your review.  
**Sources.** YouTube: JeffSu ×1 · evidence: assertion 1 · situations: presenting, exec-update

> "the rule of thumb here is to months the rule of thumb here is to start from zero if you can" — YouTube: JeffSu, jizZKNnx9wA [05:04]

### D5.143 Label drafts as drafts · `niche`

**Rule.** Mark slides with status labels (Work in Progress, For Discussion, Preliminary, Illustrative) to set expectations.  
**Why it works.** A label tells reviewers how to read the slide, so rough or partial content isn't mistaken for a final claim and you aren't held to numbers you never committed to.  
**How.** Add a visible sticker to any slide with draft, approximate or illustrative content.  
**For a Staff Engineer.** Early estimates in a planning deck labeled 'Preliminary' prevent them becoming committed dates in someone else's roadmap.  
**Sources.** YouTube: JeffSu ×1 · evidence: first-hand 1 · situations: presenting, exec-update, design-review

> "use stickers to protect yourself during presentations" — YouTube: JeffSu, jizZKNnx9wA [06:04]

## 11. Stories that carry a point

_Short, concrete stories with stakes and a stated lesson make a message stick; know when a straight answer beats a story._

### D5.144 Give a story an arc and say out loud why you told it · `core`

**Rule.** Know the single point before telling a story, give it a beginning, middle and end, and connect it explicitly to this audience ('The reason I'm telling you this is…').  
**Why it works.** Without structure a story sounds like a list of facts; without an explicit link listeners think 'great story, but why are you telling me this?'. A clear point decides what to include and cut; an upfront signal tells listeners what to watch for and the closing link makes sure nobody misses it. A moral delivered as a character's line lands harder than a lecture.  
**How.** Decide what they should think, feel or do afterwards; if you can't state it, pick another story. Beginning: people, time, place, problem; middle: action; end: outcome. Sandwich: preview, story, connection; finish with the moral, not 'that's it'.  
**Limits.** A story told only for entertainment, with no point.  
**For a Staff Engineer.** Using a past outage in a design review only works if you finish with 'which is why I want a kill switch here'.  
**Sources.** YouTube: alexanderlyon ×7; YouTube: askvinh ×3 · evidence: anecdote 6, assertion 4 · situations: presenting, design-review, interview, promo-case, exec-update

> "Don't just tell stories for their entertainment value. Tell stories to make a point, and be sure the moral of the story, the lesson you want your listeners to learn, is obvious by the end." — YouTube: alexanderlyon, uMhkypFGJO4 [06:08]

### D5.145 Keep stories short: tell only the peak · `standard`

**Rule.** Shorten a story to the part around its peak emotion, peak action or the moment the lesson was learned, and cut details that don't pay off.  
**Why it works.** Stories mostly fail by being too long; listeners lose interest in setup and start wondering where you're going after about two minutes. The energy sits in the peak.  
**How.** Start near the peak like a film; compress time instead of narrating scene by scene; keep only details that connect to the ending.  
**Limits.** You can cut too far and remove important elements.  
**For a Staff Engineer.** In a promo interview, tell the incident story from the moment the database fell over, not from your onboarding.  
**Sources.** YouTube: askvinh ×9; YouTube: alexanderlyon ×1 · evidence: assertion 5, first-hand 4, anecdote 1 · situations: presenting, interview, promo-case

> "so Peak action Peak emotion and where was the main lesson Lear learned those are three ways to about a shorten the story" — YouTube: askvinh, xJBLuSHpPL0 [10:06]

### D5.146 Choose a story or a straight answer by context · `standard`

**Rule.** Tell a story when you have time and need people to feel or remember something; give a precise answer when someone needs a decision now.  
**Why it works.** Stories engage imagination and emotion so lessons stick and influence builds over time, but they obstruct a time-pressed decision; if people repeatedly drift, the setup isn't earning its time.  
**How.** Ask whether this needs to be a story at all, or whether you should just state the point confidently.  
**Limits.** Only when the situation allows for it.  
**For a Staff Engineer.** In an exec decision meeting give the number; save the customer story for the all-hands where you need people to care.  
**Sources.** YouTube: askvinh ×3 · evidence: assertion 2, first-hand 1 · situations: exec-update, presenting, decision-request

> "Sometimes the most influential thing you can do is give a straight and precise" — YouTube: askvinh, 5HfeNDleTS4 [18:11]

### D5.147 Use concrete, specific details · `standard`

**Rule.** Replace general statements with specific, concrete details, actions and dialogue so listeners can picture what you mean.  
**Why it works.** Abstractions are hard to visualise and forgettable; specifics let listeners simulate the experience, which makes the message understood and remembered.  
**How.** Show, don't tell: name people, describe what they did and said, include the sensory detail and the emotion.  
**For a Staff Engineer.** 'The checkout page took 9 seconds on a customer's phone at the airport' lands better than 'latency is a concern'.  
**Sources.** YouTube: alexanderlyon ×3; YouTube: askvinh ×3 · evidence: assertion 4, anecdote 2 · situations: presenting, promo-case, written-proposal

> "instead of just stating you had an argument show the concrete Details In Action" — YouTube: alexanderlyon, Rw8Ony2NFBI [00:00]

### D5.148 Build stories and facts around before and after · `standard`

**Rule.** Present your work's impact and key facts as change: contrast a clear before with an after, starting close to the turning point.  
**Why it works.** Change fascinates people; contrast creates tension, resolution and memorability, while a lone statistic or 'here are the outcomes' is inert. Starting near the turning point removes filler; describing the start as an absence leaves room for it to change.  
**How.** Show the before state, what you did, the outcome; phrase the starting state as a lack ('we didn't have…'); pair key numbers with their earlier state or a person affected; use last-year/this-year slide pairs.  
**For a Staff Engineer.** In a promo narrative, 'deploys took a day and failed 1 in 5 times; after the pipeline rewrite, 20 minutes and 1 in 200' beats a feature list.  
**Sources.** YouTube: alexanderlyon ×6; YouTube: NewelOfKnowledge ×2 · evidence: first-hand 5, assertion 2, anecdote 1 · situations: promo-case, interview, presenting, exec-update

> "By contrasting. So you wanna talk about what was the before state. What did it look like before you got involved, right? And then you can contrast that with what you did, right? And what the outcome was at the end." — YouTube: alexanderlyon, atJ9dkNyLXI [11:05]

### D5.149 Attach a short real story to each key claim · `standard`

**Rule.** Back each key claim or strategy statement with a short, specific real example about people, places and moments, and tell research as your own discovery.  
**Why it works.** Few presenters tell real stories, so concrete anecdotes stand out and are remembered and retold; nobody repeats 'safety is important'. Narrating research as a learning journey puts listeners into story mode, and stories are easiest to recall without notes.  
**How.** For each slide or priority find a one-minute anecdote that puts a face on it; tell studies as 'I found something surprising…'.  
**For a Staff Engineer.** Back 'we prioritise reliability' with the outage that cost a key customer, or tell how one team cut deploy time instead of citing DORA metrics.  
**Sources.** YouTube: alexanderlyon ×6 · evidence: assertion 4, anecdote 1, first-hand 1 · situations: presenting, written-proposal, cross-team-alignment

> "You could tell a short 30 second story about things that have happened to you," — YouTube: alexanderlyon, Bb4SrF5ALAA [21:11]

### D5.150 State the stakes · `standard`

**Rule.** Make clear what was at risk in your story: money, a launch, a deadline, embarrassment, failure.  
**Why it works.** Stakes make listeners care and let them extrapolate: someone who handled a $100M problem can handle their $10M one.  
**How.** Name the stakes early.  
**For a Staff Engineer.** 'The payments outage was costing $40k an hour' makes your incident leadership legible to a promo committee.  
**Sources.** YouTube: ALifeEngineered ×1; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 2 · situations: promo-case, interview, presenting

> "that's why I think it's important to put in the stakes." — YouTube: ALifeEngineered, 2_HxguGi3Ek [38:18]

### D5.151 Make the core message memorable · `standard`

**Rule.** Use one vivid theme word, a single strong image and catchy phrasing instead of clutter.  
**Why it works.** A vivid word transports listeners into your picture; an abstract one is forgotten. A single strong image attracts associations, extra effects dilute it. Sticky phrasing feels more correct; humour makes points gently.  
**How.** Pick one emotionally loaded theme word; keep demos and images simple; phrase key points catchily; use humour only if skilled.  
**Limits.** Humour is advanced; use it only if you are skilful.  
**For a Staff Engineer.** Name the reliability initiative with one vivid word people repeat, rather than 'Q3 platform improvement goals'.  
**Sources.** YouTube: alexanderlyon ×1; The 48 Laws of Power ×1; YouTube: JeffersonFisher ×1 · evidence: anecdote 2, assertion 1 · situations: presenting

> "head king said i have an idea nobody would have remembered this speech" — YouTube: alexanderlyon, zJIqYcPsgT4 [05:03]

### D5.152 Hold the payoff, but open a curiosity gap · `standard`

**Rule.** In a story or reveal, open an information gap up front and save the payoff for the end, without hyping it or dragging out the build-up.  
**Why it works.** Suspense keeps attention; once listeners know the outcome they stop caring about the journey. Announcing a 'weirdest' or 'most surprising' payoff makes them want the end, but promising it'll be funny raises the bar and makes them look for reasons it isn't. Slowing down right before the reveal, with pauses, makes it land harder; actions released after build-up feel more momentous than the same actions dribbled out.  
**How.** Signal the kind of takeaway coming ('the strangest bug I ever saw'), withhold the punchline, slow down just before it, then deliver.  
**Limits.** If the build-up takes too long, intrigue turns into impatience; overdone suspense conflicts with brevity. This is storytelling advice, not for status reports, where headlines go first (The Staff Engineer's Path, see D5.011).  
**For a Staff Engineer.** In a tech talk about a gnarly outage, start with 'this was caused by a single leap second' and let the investigation unfold before revealing how.  
**Tensions.** Conflicts with lead-with-the-answer advice (The Staff Engineer's Path, see D5.011, The Next Conversation,) outside storytelling.  
**Sources.** YouTube: askvinh ×3; YouTube: NewelOfKnowledge ×2; YouTube: alexanderlyon ×1; The 48 Laws of Power ×1 · evidence: assertion 4, anecdote 2, first-hand 1 · situations: presenting, networking, small-talk

> "don't try to do this with storytelling hold the point to the end that's what keeps them there" — YouTube: askvinh, xiZYvs1JE-I [00:00]

### D5.153 Build suspense with plans and setups · `niche`

**Rule.** Create tension by telling the audience the plan before it goes wrong, planting a confident prediction the story later breaks, and planting details that pay off.  
**Why it works.** Knowing the goal lets the audience track progress and feel the derailment; a false prediction creates suspense and a satisfying reversal; a barely-noticed setup produces an 'oh' moment and makes the story feel crafted.  
**How.** State the plan or assumption early; plant a casual detail; pay both off later.  
**For a Staff Engineer.** A postmortem talk becomes gripping when it states the rollout plan first, then shows where it broke.  
**Sources.** YouTube: NewelOfKnowledge ×3 · evidence: first-hand 2, assertion 1 · situations: presenting, incident-postmortem

> "all heists in the plan of the film are fully outlined because this ensures the audience knows exactly what the storyteller is aiming at and will feel the same level of frustration and angst when it's not achieved." — YouTube: NewelOfKnowledge, MWP8j2TvdBs [23:15]

### D5.154 Link beats with 'but' and 'therefore' · `niche`

**Rule.** Connect story beats with 'but' and 'so/therefore' instead of 'and then'.  
**Why it works.** Causal and contrastive connectors create tension and flow; 'and then... and then' sounds like a dull trip down memory lane.  
**How.** Review your story outline; replace 'and then' links with causal or contrastive ones.  
**For a Staff Engineer.** Narrating a project in an interview: 'we shipped v1, but adoption stalled, so we...' instead of a chronology.  
**Sources.** YouTube: NewelOfKnowledge ×1 · evidence: first-hand 1 · situations: interview, promo-case, presenting

> "Replace and for the word but and therefore." — YouTube: NewelOfKnowledge, MWP8j2TvdBs [31:24]

## 12. Meetings, records, channels and shared understanding

_Prepare meetings in writing, close them with written who-what-when, pick the right channel, and verify that understanding is actually shared._

### D5.155 Close every decision with a written who-what-when · `core`

**Rule.** After meetings and decisions, promptly send a short recap of decisions, actions with owners and deadlines, and open questions, and record it where people actually look.  
**Why it works.** People forget quickly and memories diverge; each missing element (owner, deliverable, deadline, follow-up) is a common reason decisions never become action. A short consistent recap is read, surfaces misunderstandings early, keeps people accountable and prevents later disputes; summaries buried in notes aren't reread.  
**How.** Spend 5-10 minutes after the meeting; split into decisions, action items and open questions with names; update the ticket, ADR or tracker, not just meeting notes; reuse the format already circulating. To restart a stalled thread: original purpose, where things stand, concrete next steps with owners.  
**For a Staff Engineer.** After an architecture sync, post decisions, owners and open questions in the channel within the hour and update the ADR; it's what people cite next month when someone claims nothing was agreed.  
**Sources.** YouTube: JeffSu ×9; Crucial Conversations ×2; High Output Management ×1; The Hard Thing About Hard Things ×1 · evidence: assertion 7, first-hand 6 · situations: meeting-facilitation, cross-team-alignment, decision-request, incident-postmortem

> "As you close your conversations with commitments, make sure you consider the following four elements (sometimes shortened to the acronym WWWF):" — Crucial Conversations, MAKE ASSIGNMENTS—PUT DECISIONS INTO ACTION

### D5.156 Check that important messages landed, in both directions · `core`

**Rule.** Don't assume an important point was received: say complex things more than one way and ask the listener to play it back, framed as checking your own clarity; as a listener, paraphrase back until you can show you understand.  
**Why it works.** What you think you said and what was received often differ, and people hide confusion to avoid looking stupid, which leads to wasted work. A replay catches gaps early; framing it as a check on your clarity removes the testing feel that triggers defensiveness.  
**How.** After a key point: 'I want to make sure I explained that clearly. What are you taking away?'; offer to simplify before they ask; as listener, paraphrase the ask and ask one or two clarifying questions.  
**Limits.** Without the preface it feels bossy or like a test; questions asked only to look engaged impress nobody.  
**For a Staff Engineer.** After agreeing an approach in a cross-team sync, ask the other tech lead to summarise what each team is now doing; after a requirements chat, paraphrase product's ask before committing your team.  
**Sources.** YouTube: NewelOfKnowledge ×2; YouTube: alexanderlyon ×2; YouTube: JeffersonFisher ×1; The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1; YouTube: askvinh ×1 · evidence: assertion 4, first-hand 3 · situations: cross-team-alignment, meeting-facilitation, 1on1-manager, giving-feedback, design-review

> "would you mind just repeating what I said back to me in your own words don't worry I'm not testing your listening skills I just want to make sure I articulated everything correctly" — YouTube: NewelOfKnowledge, i6-5CWHeAsM [52:49]

### D5.157 Send the objective, roles and a pre-read before meetings · `standard`

**Rule.** Before a meeting you own, especially a high-stakes or context-heavy one, send the purpose, the decision needed and an optional pre-read, tell each participant what you expect from them, and keep the discussion to that topic.  
**Why it works.** Advance context lets the meeting go to deciding instead of briefing; people come prepared, digest and react privately rather than blowing up over phrases, and nobody wonders why they were there. A clear objective lets senior people scan and move on. Topic drift kills productivity; parking an issue validates it without derailing. Last-minute pre-reads are often sent to make a point.  
**How.** Put the objective in the invite; trim organiser-only details; message individuals about what to prepare; explicitly park off-topic issues; in exec meetings set an agenda but let discussion run. If an invite has no agenda, ask the owner what it's for. When handed a late pre-read, distil it into takeaways before you walk in.  
**For a Staff Engineer.** Before a cross-team design review send the doc with 'Goal: decide between A and B; Priya, please cover the data-model implications', and park side debates to a follow-up thread.  
**Sources.** YouTube: JeffSu ×7; High Output Management ×2; YouTube: alexanderlyon ×2; YouTube: theseriouscto ×1; YouTube: JeffersonFisher ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 9, assertion 4, anecdote 1 · situations: meeting-facilitation, cross-team-alignment, design-review, 1on1-manager, decision-request, exec-update, giving-feedback

> "sentence around the context of the meeting one sentence on the objective" — YouTube: JeffSu, 1LOlJay5Sbw [06:05]

### D5.158 Use writing for information, meetings for decisions · `standard`

**Rule.** Deliver one-way information in writing or async review, and save live meeting time for decisions and collaboration.  
**Why it works.** Mediated communication is more efficient for information transfer; status round-robins waste time. Written review yields explicit input on risks. Silent reading time in the meeting guarantees updates get done.  
**How.** Replace spoken status rounds with silent writing/reading in a shared doc; gather proposal feedback via comments.  
**Limits.** Emotionally charged or conflict-laden topics need live conversation.  
**For a Staff Engineer.** Run design reviews as 15 minutes of silent doc reading and comments, then discussion of the open decisions.  
**Sources.** YouTube: alexanderlyon ×1; YouTube: theseriouscto ×1; Radical Candor ×1 · evidence: first-hand 2, assertion 1 · situations: meeting-facilitation, design-review

> "make decisions and collaborate meetings are great ways to do that" — YouTube: alexanderlyon, 22nWOh5ylZY [09:12]

### D5.159 Don't treat silence as agreement; write it down · `standard`

**Rule.** Confirm shared understanding explicitly in writing, including what key words like 'done' mean, rather than assuming no objections means agreement.  
**Why it works.** Colleagues may not have internalized a verbally described plan, so their silence means little; a written design is a cheap iteration that exposes misunderstandings. Each role silently means a different stage by 'done'; when the word leaks to someone who assumes 'in production', they make promises that can't be kept.  
**How.** Write the plan down and circulate it. Agree explicitly with the team what 'done' means (code complete, tested, QA signed off, deployed, client notified) before anyone uses the word.  
**For a Staff Engineer.** After a verbal alignment meeting across teams, send a written plan and ask for explicit sign-off; define 'done' before anyone tells sales a feature is shipped.  
**Sources.** The Staff Engineer's Path ×1; YouTube: theseriouscto ×1 · evidence: assertion 1, first-hand 1 · situations: cross-team-alignment, meeting-facilitation, design-review

> "Even if you’re not hearing objections when you talk about them, your colleagues may not have internalized the plan and their implicit agreement may not mean anything." — The Staff Engineer's Path, Designing

### D5.160 Check how your words landed · `standard`

**Rule.** Assume meaning lives in the listener's head: use their vocabulary, define ambiguous terms, and check how the message was actually understood.  
**Why it works.** Each listener decodes words through their own context; common words ('user', 'soon', 'quality') mean different things to different groups, and misunderstanding is the norm even with shared background.  
**How.** Define terms or keep a glossary across groups; do a quick back-and-forth on loaded words; ask for feedback rather than assuming it landed.  
**For a Staff Engineer.** When aligning finance, product and infra on 'active customer', write the definition in the doc before debating numbers.  
**Sources.** YouTube: alexanderlyon ×3; The Staff Engineer's Path ×1; Getting to Yes: Negotiating Agreement Without Giving In ×1 · evidence: first-hand 2, research 2, anecdote 1 · situations: cross-team-alignment, exec-update

> "not in the words but meaning is in us it's in our minds we supply the meaning" — YouTube: alexanderlyon, 5m_u-GSvkPE [04:07]

### D5.161 Drop 'Does that make sense?' and self-deprecating preambles · `standard`

**Rule.** Don't open with self-deprecation or end with 'Does that make sense?'; invite engagement with 'What are your thoughts?'.  
**Why it works.** Underselling primes listeners to expect a weak point and makes them reassure you first; 'Does that make sense?' signals doubt in your own clarity, can insult the listener, and gets a reflexive yes, so you get false confirmation.  
**How.** End explanations with an open question that invites their view.  
**Limits.** The intent behind 'Does that make sense?' can be respectful; other wordings check understanding better.  
**For a Staff Engineer.** After walking a review board through your proposal, ask 'What concerns do you have?' rather than 'Does that make sense?'.  
**Sources.** YouTube: JeffersonFisher ×6; The Next Conversation ×1 · evidence: assertion 7 · situations: presenting, design-review, meeting-facilitation

> "Most of the time when people are asked does that make sense we say yes because we don't want to say no because we don't want to" — YouTube: JeffersonFisher, RUuKCa4a1U0 [24:15]

### D5.162 Take notes that end in action items · `standard`

**Rule.** Take notes in almost every work conversation, structured as headline, key ideas and your action items, and review them right after.  
**Why it works.** Memory fails over weeks; notes keep commitments from falling through the cracks, keep attention from drifting, force you to sort what matters, and visible note-taking signals seriousness and commitment.  
**How.** Outline key ideas, supporting details and your own action items, skipping tangents; afterwards check what was said against the notes and send a recap when needed.  
**Limits.** Hard at first in a new context to tell major ideas from minor ones.  
**For a Staff Engineer.** After a cross-team design meeting, send a short recap of decisions and owners so promises don't quietly vanish.  
**Sources.** YouTube: alexanderlyon ×4; YouTube: JeffSu ×2; High Output Management ×1 · evidence: first-hand 7 · situations: meeting-facilitation, 1on1-manager, cross-team-alignment

> "check the Gemini transcript against the meeting notes in Notion and surface commitments that didn't make it into the notes." — YouTube: JeffSu, z9rdrNrkvDY [09:05]

### D5.163 Write your objective and questions before any meeting · `standard`

**Rule.** Before any meeting, write its topic, objective and the questions you want answered, however obvious, take notes against them, and send the notes afterwards.  
**Why it works.** A written objective gives you something to steer back to when the conversation drifts, pre-written questions ensure you get what you came for, and shared notes create a record of decisions and next steps.  
**How.** Keep a simple template per meeting: date, attendees, objective, questions, notes.  
**For a Staff Engineer.** Before a 1:1 with your skip-level, write the two things you want their read on so the 30 minutes doesn't go to small talk.  
**Sources.** YouTube: JeffSu ×2 · evidence: first-hand 2 · situations: 1on1-manager, skip-level, meeting-facilitation

> "I would actually list also the objective of this meeting. No matter how obvious it may be to make sure I don't let the conversation go off topic. I might even include some questions here that I want to ask" — YouTube: JeffSu, T0qhJdHLJTc [03:03]

### D5.164 Choose the channel for the job · `standard`

**Rule.** Pick the channel deliberately: call or meet for important asks and stalled threads; use email when you need to be tougher, want content judged, or need time to think.  
**Why it works.** Hearing a voice creates connection that makes you more persuasive, and a live conversation settles in minutes what emails drag out for days; without interpersonal cues people are less accommodating and attend more to content, and email gives time to think.  
**How.** When a thread goes nowhere, stop replying and set a short meeting with everyone on it.  
**Limits.** Texting moves fast and gives fast talkers an undeserved edge (Getting to Yes).  
**For a Staff Engineer.** When a cross-team email debate on API versioning reaches reply 15, book a 20-minute call; send the firm written position afterwards.  
**Tensions.** Getting to Yes (Getting to Yes) suggests email when you need to be tougher; YouTube: JeffersonFisher says important asks should be made by phone or in person.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: JeffSu ×1; Getting to Yes ×1 · evidence: assertion 2, research 1 · situations: cross-team-alignment, decision-request, conflict-with-peer

> "going absolutely nowhere you can click the three dots within that email and" — YouTube: JeffSu, QQKHhri48Ps [01:00]

### D5.165 Run efficient meetings and finish under time · `standard`

**Rule.** Push for prepared participants, agendas up front, full attention, and finish meetings and talks slightly under the allotted time.  
**Why it works.** Short productive meetings need prep; standard procedures stop drift. Full concentration solves things faster and is a rare signal of respect. Going over erases goodwill even for strong speakers; finishing early builds a reputation for conciseness.  
**How.** Send agendas, insist on preparation, give undivided attention, end early.  
**For a Staff Engineer.** Run the weekly architecture sync with a pre-read and hard stop at 25 minutes.  
**Sources.** YouTube: alexanderlyon ×2; The Manager's Path ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 3, first-hand 1 · situations: meeting-facilitation, presenting

> "So if you have an hour, wrap that meeting up in 55 minutes, nobody's gonna complain." — YouTube: alexanderlyon, 6pYSbdGiDYw [10:09]

### D5.166 Recover a drift by naming the goal · `standard`

**Rule.** When you lose your thread or the conversation drifts, restate the goal (or its keyword), briefly acknowledge the stumble, and continue.  
**Why it works.** Being clear about your goal gives you an anchor; naming what everyone saw removes awkwardness. A light verbal cue re-centers attention without blame, since tangents are nobody's fault.  
**How.** Say the goal's keyword or name the drift; acknowledge a freeze in one phrase.  
**For a Staff Engineer.** When an architecture discussion slides into tooling debates, 'back to the question of who owns the schema...' re-centers it.  
**Sources.** The Next Conversation ×1; Think Faster, Talk Smarter ×1 · evidence: assertion 1, first-hand 1 · situations: meeting-facilitation, presenting

> "If it gets to be a problem, the easy trick to get back on track is to use the keyword of your goal." — The Next Conversation, How to Nudge a Conversation Back into View

### D5.167 Make artifacts findable: link them everywhere · `niche`

**Rule.** Show your documents in meetings and hyperlink exact sections in every follow-up; cross-link all docs of a project.  
**Why it works.** Awareness and access, not quality, decide whether a doc gets used; removing retrieval friction saves time and gets meetings onto the material.  
**How.** Link precise sections and agenda items; never make people ask for the file.  
**For a Staff Engineer.** In every project update, link the RFC, the tracker and the decision log.  
**Sources.** YouTube: JeffSu ×2 · evidence: assertion 1, first-hand 1 · situations: cross-team-alignment, meeting-facilitation

> "a perfect spreadsheet is useless if other teammates can't easily access it or don't even know where to find it" — YouTube: JeffSu, fTIupIVKbEM [07:06]

### D5.168 Keep one source per project and separate documents by audience · `niche`

**Rule.** Keep a project's transcripts, plans and recaps in one place, and produce different documents per audience: detailed notes, a team tracker, and high-level briefings.  
**Why it works.** Much of project leadership is pulling scattered information into digestible forms; each audience needs a different level, and mixing levels makes documents useless for everyone.  
**How.** Generate briefings, timelines and FAQs from the single source.  
**Limits.** Output quality depends on sources; weak documents produce weak briefings.  
**For a Staff Engineer.** For a cross-org migration, keep a single folder and derive the exec one-pager from it rather than sending the engineering tracker upward.  
**Sources.** YouTube: JeffSu ×2 · evidence: first-hand 2 · situations: exec-update, cross-team-alignment

> "the project notes is for myself, the working spreadsheet is for the core project team and the briefing slides is for everyone else." — YouTube: JeffSu, FypvQrwvENk [07:07]

### D5.169 Keep email context summarised and in one thread · `niche`

**Rule.** When forwarding, rewrite the subject into a one-line summary and say what to expect; reply in the existing thread on a topic rather than starting new ones; read the inbox oldest first.  
**Why it works.** A bare 'FYI' forces the reader to dig for the implication; splitting a topic across threads breaks context and annoys people; reading oldest first gives you the context newer emails build on.  
**How.** Rewrite subjects when forwarding; search for an existing thread before writing.  
**For a Staff Engineer.** Forward a long vendor thread to your director as 'Vendor will slip SLA by 2 weeks: need your call on penalty' rather than 'FYI'.  
**Sources.** YouTube: JeffSu ×3 · evidence: assertion 3 · situations: exec-update, cross-team-alignment

> "button here edit subject add a one-line summary of the email content and you can" — YouTube: JeffSu, 3_6eRpTkBD8 [04:02]

### D5.170 Match email tone to its purpose · `niche`

**Rule.** Decide whether an email is for connection or formal business and write accordingly; personalize messages sent to many people.  
**Why it works.** Most people write every email formally, losing warmth where the goal is relationship. Recipient-specific details make a message feel relevant rather than spam, and a self-test catches merge errors.  
**How.** Conversational for connection, formal for business. For mass sends, personalize per recipient and send a test to yourself first.  
**Limits.** Personalized mass greetings to managers and directors purely to curry favour come across as sucking up.  
**For a Staff Engineer.** A thank-you note to a peer team after a launch should read human, not like a status report.  
**Sources.** YouTube: askvinh ×1; YouTube: JeffSu ×1 · evidence: assertion 1, first-hand 1 · situations: networking, cross-team-alignment

> "If you're writing an email for connection, make sure you keep it conversational." — YouTube: askvinh, HlY0Awdpf9U [17:05]

### D5.171 Async: acknowledge properly, batch your pings · `niche`

**Rule.** Send complete long-form async messages rather than streams of pings, and don't answer a meaningful message with only an emoji; acknowledge and say when you'll reply.  
**Why it works.** Every ping taxes focus; a full message lets people answer when ready. A thumbs-up to a meaningful prompt signals it isn't worth your effort; a short acknowledgment reassures them.  
**How.** Write one complete message. If you can't respond now, say you've seen it and when you'll reply.  
**For a Staff Engineer.** When a junior engineer posts a design question in Slack, 'saw this, will reply properly by tomorrow' beats a thumbs-up.  
**Sources.** YouTube: theseriouscto ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 1, first-hand 1 · situations: cross-team-alignment, giving-feedback

> "Every ping is a tax on the team's battery. Stop training it. Use long form messages. Let people answer when they're ready." — YouTube: theseriouscto, 9zEUaz1sPIM [01:00]

### D5.172 Use 'you' to engage, not to blame · `niche`

**Rule.** Use 'you' to make a message feel relevant to a broad audience, but avoid it where it implies the listener is at fault.  
**Why it works.** 'You' cuts through noise and personalizes content when people aren't looking for anything, but when someone already has a problem it reads as blame.  
**How.** In broad communications use 'you'; in tense or personal conversations rephrase around the problem or 'we'.  
**Limits.** Overused in personal or tense conversations, it implies blame.  
**For a Staff Engineer.** In a postmortem, 'the deploy skipped canary' instead of 'you skipped canary'.  
**Sources.** YouTube: NewelOfKnowledge ×1 · evidence: research 1 · situations: incident-postmortem, giving-feedback, presenting

> "you know what you're about to say is relevant to your audience use the word you so it gives it more of a personal feel" — YouTube: NewelOfKnowledge, OdLXrispsPA [13:08]
