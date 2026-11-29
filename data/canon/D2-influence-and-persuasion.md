# D2 — Influence and persuasion

Influence and persuasion is how a Staff Engineer gets things done without owning the people who must do them: getting a partner team to adopt an API, an exec to fund a migration, a skeptical principal to stop blocking an RFC. The sources agree that persuasion is mostly not about winning arguments. It rests on connection (people listen to those who are interested in them, warm and trustworthy), on understanding (people change only after they feel understood, and refuse for reasons that make sense to them), and on ownership (people act on conclusions they reached themselves and defend what they helped build).

A few big ideas organise the domain. Ask more than you tell: questions steer conversations and surface the real constraint. Frame every ask in the other side's interests, standards and business terms rather than your own needs. Make the problem felt before the solution, prove it with pilots and honest evidence, volunteer weaknesses, and end with one explicit next step. Carry data inside specific stories, because decisions are emotional and justified with logic. A set of research-backed levers (reciprocity, social proof, commitment, shared identity, choice framing) shape yes, and the same levers are used on you, so the domain ends with recognising them.

The main tensions are about degree and timing. Sharing ideas early and rough invites co-ownership, but fragile ideas can die in open debate, so socialise them 1:1 before a broad review. Loss framing moves decision-makers, but can also turn people away from a solution; use it for real risk, not as a default. Stories beat statistics for making people care, but a busy exec who needs an answer should get the answer first. Favours and flattery reliably create pull, but people can resent benefactors and spot insincere praise; give sincerely and without strings. Expect most real persuasion to take many conversations and a sequenced coalition, and stop when the other side tells you nothing would change their mind.

## 1. Connection before persuasion

_Warmth, goodwill and genuine interest in the other person are the ground every later influence move stands on._

### D2.001 Be interested, not interesting · `core`

**Rule.** Spend most of the conversation on the other person: open by noticing them, ask questions they enjoy answering and celebrate their wins, rather than presenting yourself.  
**Why it works.** People are mainly interested in themselves and judge a conversation by how much they got to say, so attention to them builds rapport far faster than trying to impress; people who feel heard and helped become more receptive. Focusing on how you come across pulls you out of presence, and competing with someone's news damages trust.  
**How.** Give full presence. Open by naming something obvious about their state or asking about their pressures. Ask open, forward-looking questions and follow-ups (roughly three questions per story you tell), reflect back what they say, respond to their news with curiosity rather than your own story, and share about yourself mainly later, after goodwill is built, or when asked.  
**Limits.** The interest must be sincere and two-way; turned into a one-way interrogation it feels aggressive. Compliments must be genuine. Even after good listening, people may lose interest when you start talking about yourself.  
**For a Staff Engineer.** In first meetings with stakeholders, a new skip-level or a partner team's lead, letting them talk through their problems and roadmap pressures earns more credibility than walking them through your résumé, roadmap or request.  
**Tensions.** YouTube: alexanderlyon suggests roughly equal listening and talking; YouTube: askvinh says about 80% curiosity about the other person.  
**Sources.** YouTube: askvinh ×5; YouTube: alexanderlyon ×4; How to Win Friends and Influence People (updated 2022) ×2; YouTube: JeffersonFisher ×2; Crucial Conversations ×1; The 48 Laws of Power ×1; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 7, assertion 6, anecdote 3 · situations: networking, new-role, small-talk, skip-level, 1on1-manager

> "You can make more friends in two months by becoming interested in people than you can in two years by trying to get people interested in you." — How to Win Friends and Influence People (updated 2022), 1 Do This and You’ll Be Welcome Anywhere

### D2.002 Connect before you persuade, and pair competence with warmth · `core`

**Rule.** Build connection before trying to influence; if you're very competent, add warmth cues or your ideas won't be believed.  
**Why it works.** Connection grants permission to influence and makes it feel sincere; tactics without it read as manipulation. Messages land better once people feel positively toward the messenger; then they want proof, then a push. Competence without warmth reads as cold and makes people suspicious.  
**How.** Invest in relationship first, then reduce uncertainty, then motivate action; show warmth alongside data.  
**For a Staff Engineer.** Have coffee with the new partner-team lead before sending them the RFC that changes their service.  
**Sources.** YouTube: askvinh ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1; YouTube: JeffersonFisher ×1 · evidence: research 2, first-hand 1 · situations: cross-team-alignment, new-role

> "Competence without warmth is likely to leave us feeling suspicious. No matter how good your idea is, if you can't showcase it with warmth, people will not believe it." — YouTube: JeffersonFisher, NuR8nzYtBPQ [18:08]

### D2.003 Lead with genuine goodwill · `standard`

**Rule.** Get into a state of genuine goodwill toward people and show it, including to those with no power over you.  
**Why it works.** People weigh perceived intentions heavily and goodwill shows on your face, so they read you charitably; it also lowers your neediness. Audiences reciprocate the care they sense and judge your character by how you treat helpers.  
**How.** Find three things you like about the person; speak to add value, not to win applause; treat support staff respectfully.  
**Limits.** With a cantankerous or remote person goodwill may not be enough; move to empathy and compassion.  
**For a Staff Engineer.** Treating the junior on-call engineer with the same respect as the VP during an incident is noticed and shapes how leadership trusts you.  
**Sources.** The Charisma Myth ×2; YouTube: alexanderlyon ×2 · evidence: assertion 2, first-hand 1, anecdote 1 · situations: presenting, conflict-with-peer, exec-update

> "Think of goodwill as your charisma safety net: as long as you can get into a state of goodwill, you will have the absolute best chances of getting your charisma right" — The Charisma Myth, The Right Charisma for Each Situation

### D2.004 Make them feel smart, don't try to impress · `standard`

**Rule.** Aim to make the other person feel intelligent and interesting instead of showing off your own brilliance or one-upping them.  
**Why it works.** Intelligence is central to people's vanity; feeling outsmarted is almost intolerable and invites quiet revenge. People reward whoever makes them feel good about themselves, and they become interested in those who are interested in them. An impress-them mindset makes you long-winded, self-centred and competitive, which people feel as being put down.  
**How.** Be genuinely curious: ask about their work, background, interests and how they do things; let them impress you; talk to them as an equal; never one-up their news or imply they missed something obvious. With busy, sought-after people, sincere admiration plus questions about their methods lowers the cost of saying yes to your time.  
**For a Staff Engineer.** In design reviews, correcting a peer so they feel outsmarted costs more than the bug is worth; frame the catch as a question and credit their reasoning. With senior leaders, ask how they approach problems instead of showcasing your depth.  
**Sources.** The Charisma Myth ×2; YouTube: alexanderlyon ×2; The 48 Laws of Power ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: assertion 3, first-hand 2, anecdote 1 · situations: design-review, networking, small-talk, cross-team-alignment

> "I tell all my clients: Don’t try to impress people. Let *them* impress *you,* and they will love you for it." — The Charisma Myth, Take a Compliment

### D2.005 Open work relationships with curiosity, not transaction · `standard`

**Rule.** Start new professional relationships by asking about the person and their work, not by sizing up what they can do for you.  
**Why it works.** Most people enjoy explaining their work; open questions like 'tell me about yourself' get deeper conversation than job-title exchanges, and friendliness is reciprocated, so people who like you go further for you. Transactional openers get you written off by experienced people.  
**How.** Ask about their work, priorities, life outside work; compliment something they chose to do; listen for common ground.  
**Limits.** Don't compliment appearance or things the person didn't choose.  
**For a Staff Engineer.** When joining a new org as Staff, a round of curious 1:1s about each team's priorities builds the referent power you will later need to drive cross-team changes.  
**Sources.** The Staff Engineer's Path ×1; YouTube: ALifeEngineered ×1; YouTube: JeffersonFisher ×1; YouTube: alexanderlyon ×1; YouTube: askvinh ×1 · evidence: assertion 3, first-hand 2 · situations: new-role, networking, cross-team-alignment

> "I will not remember your name but I will remember how your grandfather came into the country but that's also because I bother to ask you that question." — YouTube: JeffersonFisher, sOLSs8xDIQg [06:08]

### D2.006 Find genuine common ground beneath the surface · `standard`

**Rule.** Actively look for real similarities and shared values with the other person, especially when they seem very different, and mention them; be wary when someone else stresses similarity to you.  
**Why it works.** People like and trust those like them, but we register differences before commonalities, so available rapport goes untapped; literal matching concludes 'nothing in common' while experiences have layers that reveal shared values. Even trivial similarities produce liking and are easy to fake.  
**How.** Before meeting, focus on what you share. Ask what an activity means to them, share something personal at your own pace, and move to informal settings where guards drop. Mention real shared connections, and scrutinise others' similarity pitches.  
**Limits.** Fabricated similarities are unethical.  
**For a Staff Engineer.** With a skeptical security lead or a peer you clash with, finding that you both care about alert fatigue or on-call health gives a shared starting point for a contentious discussion.  
**Tensions.** Power: Why Some People Have It and Others Don't recommends using shared connections; Influence: The Psychology of Persuasion (New and Expanded) warns to be on guard against them.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×3; YouTube: alexanderlyon ×2; YouTube: askvinh ×2; Never Split the Difference ×1; YouTube: JeffersonFisher ×1; Power: Why Some People Have It and Others Don't ×1 · evidence: research 4, first-hand 4, assertion 2 · situations: networking, new-role, conflict-with-peer, cross-team-alignment

> "rival negotiators failed to identify and make reference to shared interests and aims 50 percent of the time—even when those commonalities were real, present, and waiting to be tapped" — Influence: The Psychology of Persuasion (New and Expanded), Similarity

### D2.007 Speak their language to build rapport · `standard`

**Rule.** Adopt the other person's vocabulary, use inclusive 'we' language, and find something real you share to build rapport.  
**Why it works.** Shared language and common bonds signal you're one of their people, which builds trust, identification and support; a shared reference lowers people's guard.  
**How.** Borrow their metaphors and terms; use 'we'; find a genuine common thing.  
**Limits.** Faking a shared interest backfires.  
**For a Staff Engineer.** With a product VP, talk in their terms (activation, churn) rather than in latency percentiles.  
**Sources.** The Charisma Myth ×1; Power: Why Some People Have It and Others Don't ×1; YouTube: JeffersonFisher ×1 · evidence: first-hand 2, research 1 · situations: small-talk, cross-team-alignment, networking

> "adjust your choice of words, your breadth and depth of vocabulary, and your expressions to suit your audience: focus on their fields of interest and choose metaphors from those domains." — The Charisma Myth, Break the Ice

### D2.008 Match their pace and volume · `standard`

**Rule.** Make small adjustments to match the other person's volume, pace, posture and energy, without imitating them.  
**Why it works.** People feel connected to those who seem similar; matching signals common ground and shared understanding, while flat or mismatched energy creates distance and makes them feel less important.  
**How.** Adjust your volume and pace toward theirs; meet excitement or frustration with similar vocal energy; keep it subtle.  
**Limits.** Overt mimicry or using it as a manipulative tactic backfires; matching anger with someone who escalates when met with force makes things worse.  
**For a Staff Engineer.** With a quiet, deliberate principal engineer, slowing down and lowering your energy in a design discussion keeps them engaged instead of overwhelmed.  
**Sources.** YouTube: alexanderlyon ×3; YouTube: askvinh ×3 · evidence: research 3, assertion 2, first-hand 1 · situations: 1on1-manager, conflict-with-peer, small-talk

> "don't mimic or imitate the other person." — YouTube: alexanderlyon, tycEIMnRpxs [06:06]

### D2.009 Match first, then lead · `standard`

**Rule.** Meet the other person's or room's energy first to get into rapport, then gradually shift toward the tone the conversation needs.  
**Why it works.** Meeting people where they are feels safe and harmonious; once in rapport they trust you and follow a gradual shift, whereas jumping straight to your energy alienates them. With a dominant person, asking a question after matching lets you steer without talking over them.  
**How.** Read the room, match its volume and pace, then move your voice step by step toward the energy you want; with a loud, dominant person, match then take direction by asking a question.  
**Limits.** Staying at their level forever means you never lead; jumping in at full energy with a calm or nervous group overwhelms them.  
**For a Staff Engineer.** Opening an incident call by matching the urgency, then deliberately slowing your voice, lets you move a panicked channel toward calm, structured work.  
**Sources.** YouTube: askvinh ×9 · evidence: first-hand 7, anecdote 1, assertion 1 · situations: meeting-facilitation, team-crisis, presenting, conflict-with-peer

> "Once you get a good read of the room, step two is to match and mirror them." — YouTube: askvinh, aA3O-mczM_8 [13:06]

### D2.010 Be generous with energy · `niche`

**Rule.** Go first with warm, positive energy in everyday interactions, and keep doing it.  
**Why it works.** People feel the energy behind words and most mirror it back; giving people a sense of being cared for creates reciprocity.  
**How.** Bring enthusiasm and warmth to routine interactions; don't let the occasional rebuff stop you.  
**Limits.** A small minority will brush you off regardless.  
**For a Staff Engineer.** Showing up energised to a dull cross-team sync makes others more willing to engage and help.  
**Sources.** YouTube: askvinh ×4; YouTube: NewelOfKnowledge ×1 · evidence: assertion 3, anecdote 1, first-hand 1 · situations: meeting-facilitation, networking

> "you must take responsibility for going first going positive and being constant in doing it" — YouTube: NewelOfKnowledge, P2pGXdqI9s4 [04:02]

### D2.011 Relationships rest on how you treat people, and fast recovery · `standard`

**Rule.** Long-term relationships depend more on how you treat people while delivering than on the deliverable; when something goes wrong, fix it fast and personally.  
**Why it works.** People return for rapport and accountability, not brilliance. A mistake quickly and personally put right is felt as special service and can earn more loyalty than no mistake.  
**How.** Keep the other person's real motivation central; respond to failures with a fast, personal fix.  
**For a Staff Engineer.** When your change breaks a partner team's pipeline, call their lead, fix it the same day and explain what you changed.  
**Sources.** YouTube: JeffersonFisher ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: first-hand 1, anecdote 1 · situations: incident-postmortem, cross-team-alignment

> "In short, problem-free may not feel as good to people as problem-freed." — Influence: The Psychology of Persuasion (New and Expanded), Personalization via Customization

### D2.012 Invest in depth of relationships over reach · `niche`

**Rule.** Aim for deep impact on specific people and use real conversations, not broad reach or likes, when a relationship matters.  
**Why it works.** Attention is not influence; people who change careers take time to understand someone's specific situation. Spoken conversation carries nuance and builds empathy; text and likes give an illusion of connection.  
**How.** Pick people to invest in deeply; call or meet in person for things that matter.  
**For a Staff Engineer.** Rather than broadcasting in big channels, spend focused 1:1 time with the three engineers you mentor and the two partner leads you depend on.  
**Sources.** YouTube: ALifeEngineered ×1; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 1, assertion 1 · situations: networking, 1on1-manager

> "I'd fallen into the Trap of confusing attention with influence" — YouTube: ALifeEngineered, Q9yTbdsL1aI [16:13]

## 2. Conversation craft: from small talk to depth

_Practical moves for starting, sustaining and deepening work conversations so relationships form before you need them._

### D2.013 Disclose to invite disclosure · `core`

**Rule.** Share something real about yourself, ups, downs and lessons included, at a modest and gradually increasing depth to invite the other person to open up, and reciprocate when they do.  
**Why it works.** Self-disclosure falls under reciprocity: a revealed confidence is almost always matched, which builds trust and closeness and shows you as a whole person rather than a role; until people feel connected they don't care much about content, and stories are sticky. Studies of doctors and teachers who share experiences show better outcomes. Pushing people to disclose makes them deflect.  
**How.** Offer a small personal detail beyond your job, a small weakness or a lesson; don't ask a question without offering your own answer; reciprocate when others share; deepen gradually, often one-on-one. Share 'scars' you have healed from, not raw 'wounds'. Check that a story is relevant, appropriate for work and fits the time and the mood of the room.  
**Limits.** It will not always be reciprocated. Avoid going too personal too fast, airing dirty laundry or disclosing as a calculated tactic; some people find depth uncomfortable. Recognise that a 'confidence' offered to you may be a move to draw yours out.  
**For a Staff Engineer.** Telling a new peer team lead 'I underestimated migrations last year and it burned me' makes it easier for them to share where their own plan is shaky; in a new role, a story about a project that went badly builds trust faster than a résumé summary.  
**Sources.** YouTube: alexanderlyon ×10; YouTube: askvinh ×6; The 48 Laws of Power ×3; YouTube: JeffersonFisher ×3; Influence: The Psychology of Persuasion (New and Expanded) ×2; Difficult Conversations ×1 · evidence: first-hand 13, anecdote 4, assertion 4, research 4 · situations: new-role, 1on1-manager, cross-team-alignment, networking, presenting

> "when a conversation partner reveals a piece of personal information, the other almost invariably provides one in return." — Influence: The Psychology of Persuasion (New and Expanded), What We Know About Diverse Neighborhoods and Friendships

### D2.014 Don't one-up, hijack or rush to advise · `standard`

**Rule.** When someone shares something, ask follow-up questions (as many as three) before offering advice or your own story, and keep any shared experience brief before handing the floor back.  
**Why it works.** Jumping to your own experience or advice steps on theirs, makes them feel unheard even when meant as common ground, and often solves the wrong problem; a follow-up shows what they said has value, and once they feel heard they are receptive to your story. Disclosure that redirects attention to you feels selfish.  
**How.** When you feel the urge to advise or relate, ask another question instead, up to three times. Ask permission before sharing yours ('can I share something similar?'), keep it short and return the conversation to them. Don't name-drop, top their story or glance at your phone.  
**Limits.** Sometimes people do want advice or shared experience; the problem is offering it too early. A one-up story, or a question asked only so you can tell your own, turns connection into competition.  
**For a Staff Engineer.** When a peer or mentee describes a painful migration or design dilemma, asking how they handled the cutover before mentioning your own keeps them an ally, and often reveals that the real problem is a stakeholder conflict rather than the schema.  
**Sources.** YouTube: JeffersonFisher ×8; YouTube: alexanderlyon ×3; YouTube: askvinh ×3; YouTube: NewelOfKnowledge ×1 · evidence: assertion 11, first-hand 4 · situations: conflict-with-peer, 1on1-manager, networking, small-talk, giving-feedback

> "avoid unintentionally one uping them that's when you put the spotlight on you" — YouTube: JeffersonFisher, n6TItOFYMqY [00:00]

### D2.015 Go deeper one step at a time · `standard`

**Rule.** Move from small talk toward depth gradually, one level at a time, going deeper only as the other person opens up and reciprocates.  
**Why it works.** People don't resist deep questions, they resist deep questions that come too soon; small talk is a low-risk probe that shows who someone is and which topics are safe, and each answered step makes the next one feel welcome. What you share first sets the depth of the reply.  
**How.** Start with a light question and an easy 'deep' question; read whether they want to go further; share something yourself at the depth you want the conversation to reach; treat depth as a gradient across meetings, not one conversation.  
**Limits.** Some people don't want to go deep or need more time; skipping levels or pushing scares them off.  
**For a Staff Engineer.** Building trust with a new skip-level or partner-team lead happens across several 1:1s; opening with 'what keeps you up at night?' in the first meeting usually lands badly.  
**Sources.** YouTube: askvinh ×4; YouTube: JeffersonFisher ×2; YouTube: NewelOfKnowledge ×2 · evidence: assertion 5, research 3 · situations: new-role, skip-level, networking, small-talk

> "We have a resistance to deep questions that move a little bit too quickly. But you can actually move fast if you ramp up the intimacy." — YouTube: JeffersonFisher, GNMJTmayIQo [06:04]

### D2.016 Ask about feelings and values, casually · `standard`

**Rule.** Ask how people feel about the facts of their life and work, what they value or have lived through, phrased as lightly as a shallow question.  
**Why it works.** Feeling and value questions invite people to say something real, which starts a real conversation and builds connection quickly; research on strong connectors found they ask 10-20 times more questions than average and go beyond facts.  
**How.** Instead of 'what did you do?' ask 'how did you feel about it?' or 'what drew you to that?'. Aim follow-ups at experiences, motivations and passions, not just facts. Keep the tone casual.  
**Limits.** Deep questions asked too quickly, before rapport has built, meet resistance.  
**For a Staff Engineer.** In a 1:1 with a new peer or report, 'what part of this project do you actually enjoy?' tells you more about how to work with them than a status question.  
**Sources.** YouTube: JeffersonFisher ×4; YouTube: NewelOfKnowledge ×1 · evidence: research 4, assertion 1 · situations: 1on1-manager, small-talk, networking, new-role

> "instead of asking you about the facts of your life ask you a question that would prompt you to talk about how you feel about your life." — YouTube: JeffersonFisher, FVzuY7-hWpE [24:12]

### D2.017 Ask about what people are doing and what lights them up · `standard`

**Rule.** Skip 'what do you do?' and 'how's work?'; ask what people are working on, looking forward to, enjoy or care about, and follow the topics that make them light up.  
**Why it works.** Stock questions produce stock one-word answers; questions about doing, plans, tastes and personally meaningful topics give people something concrete and positive to talk about, reveal who they are and surface shared interests. People remember being asked.  
**How.** Ask what they've been working on, have coming up or are excited about; draw on high-yield areas (past, habits, preferences, possibilities, or family, occupation, recreation, dreams). Notice which topics energise someone and ask more about those rather than asking about passions directly. Introduce a question with context and your own example.  
**Limits.** Marching through the areas like a checklist, or firing bare questions in a row, feels like an interrogation. Family can be sensitive; approach it roundabout and avoid topics that rile people up.  
**For a Staff Engineer.** At an offsite or a skip-level, 'what are you most looking forward to shipping?' or 'what would you build with a free quarter?' starts a real conversation where 'how's work?' gets 'busy'.  
**Sources.** YouTube: askvinh ×5; YouTube: JeffersonFisher ×4; YouTube: alexanderlyon ×4 · evidence: first-hand 7, assertion 6 · situations: small-talk, networking, skip-level

> "So, I keep these five areas in life in my back pocket. Five places that almost always reveals who somebody actually is." — YouTube: askvinh, z0_pGihLTEo [00:00]

### D2.018 Pull on the threads they offer · `standard`

**Rule.** Treat passing mentions, trailing answers and hedges like 'okay, I guess' as invitations, and ask follow-up questions about one of them instead of changing the topic.  
**Why it works.** People float topics that matter to them and steer around what they don't; cut-short endings are bids to be drawn out. A relevant follow-up shows you listened and cared, which drives liking and leads quickly to deeper subjects; moving on leaves them unheard and keeps relationships surface-level.  
**How.** Listen for words, tone, pauses, emotion and body language; pick one thread and ask several follow-ups; bring in your own experience only after.  
**For a Staff Engineer.** If a peer mentions in passing that on-call 'has been rough', or a report says the project is 'fine, I guess', ask about it; that is often the real blocker or the real reason they resist your proposal.  
**Sources.** YouTube: askvinh ×5; YouTube: JeffersonFisher ×3; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 6, assertion 2, research 1 · situations: 1on1-manager, small-talk, cross-team-alignment, giving-feedback

> "That's a thread. Now I can continue that conversation in a meaningful way instead of just going," — YouTube: askvinh, 8NgvDNiyCk0 [00:00]

### D2.019 Give hooks: answer with details and stories · `standard`

**Rule.** When a conversation isn't connecting, or you get a routine small-talk question, offer a detail or a short story the other person can pick up instead of a one-word answer or another question.  
**Why it works.** A bare fact forces the other person to do all the work and gives nothing to build on; concrete details about interests and values give several natural threads, and stories are easier to respond to than back-and-forth questions.  
**How.** Answer with the fact plus one or two interesting threads; tell a short story when questions aren't landing.  
**Limits.** Too many threads at once overwhelm; finding the right amount takes practice.  
**For a Staff Engineer.** When the VP asks 'how's it going?' at an offsite, mention the specific problem you're excited about; in a stilted first sync with a partner team, a short story about a rollout that went wrong gets them sharing theirs.  
**Sources.** YouTube: askvinh ×5; YouTube: JeffersonFisher ×2 · evidence: first-hand 4, assertion 3 · situations: small-talk, networking, new-role

> "it's much easier to relay stories a lot of times than it is to give the back and forth kind of small talk." — YouTube: JeffersonFisher, ddWwmBaLMO8 [59:38]

### D2.020 Prepare a pocket of questions and openers · `standard`

**Rule.** Before networking or events, prepare a few authentic go-to questions, openers and a short answer to 'how are you?', and set a small curiosity goal.  
**Why it works.** Running out of things to say is a preparation problem: improvising while nervous pushes you to weak defaults that fizzle. A ready line lowers the barrier to approaching people, and a small, achievable goal (ask three questions) lowers anxiety; curiosity impresses more than self-promotion.  
**How.** Memorise two to five questions you genuinely care about; keep a few go-to topics (where they're from, what fires them up, future plans); set a goal like asking three questions. Only start a question-led conversation if you have time to listen, and have exit lines ready.  
**Limits.** Questions that aren't authentic to you fall flat; if the other person signals they don't want to talk, drop it gracefully. Asking 'where are you from' in someone's own town can imply they don't belong.  
**For a Staff Engineer.** Before a conference or an all-hands mixer, having three questions about other teams' work ready makes it far easier to meet the people you will need in later cross-team work.  
**Sources.** YouTube: askvinh ×4; YouTube: alexanderlyon ×2; YouTube: JeffersonFisher ×1 · evidence: first-hand 6, assertion 1 · situations: networking, small-talk, new-role

> "pick your top five questions that you want to ask others and they have to be authentic to you, right?" — YouTube: askvinh, 8_-ZaOKBB9Y [09:04]

### D2.021 Go first in starting conversations · `standard`

**Rule.** Take responsibility for opening conversations yourself, go positive, and use the opening to learn what kind of conversation the other person wants.  
**Why it works.** Most people wait for others to start; whoever goes first sets the tone and puts others at ease. Every conversation opens with an unspoken negotiation over formality and type; paying attention reveals cues such as anxiety beneath the surface.  
**How.** Initiate consistently, open positively, and read the other person's cues before pushing your agenda.  
**For a Staff Engineer.** Introduce yourself first to the new peer staff engineer in another org instead of waiting for a reason to work together.  
**Sources.** YouTube: NewelOfKnowledge ×2; YouTube: JeffersonFisher ×1 · evidence: first-hand 1, assertion 1, research 1 · situations: networking, small-talk, new-role

> "go first, go positive, and be constant in doing it. You have to realize here it's your responsibility to start the interaction." — YouTube: NewelOfKnowledge, S-9KKCzTpo8 [00:00]

### D2.022 Remember and use people's names · `standard`

**Rule.** Treat remembering a name as a priority at the moment of introduction, anchor it with a vivid private association, and use it later in the conversation.  
**Why it works.** Most forgetting is failure to encode because attention was on your own introduction; a clear reason to remember, repetition and vivid associations give memory something to hold. Using someone's name is a subtle compliment and makes them feel seen; forgetting it costs you.  
**How.** Decide in advance why you want to remember; be fully present when the name is said; say it once or twice right away; attach a weird image, wordplay or alliteration; use it at the end.  
**Limits.** Saying the name three or more times sounds like a technique; never share the association aloud; covering a forgotten name with 'mate' or 'buddy' gets noticed.  
**For a Staff Engineer.** Remembering the names of the engineers on a partner team after one meeting makes the next cross-team ask feel personal rather than transactional.  
**Sources.** YouTube: JeffersonFisher ×4; YouTube: askvinh ×4; How to Win Friends and Influence People (updated 2022) ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 6, assertion 3, anecdote 1 · situations: networking, new-role, small-talk

> "most of us don't forget names because we can't remember them. We simply are not paying attention when the name is given to us." — YouTube: askvinh, lqdBbTDf1r8 [08:02]

### D2.023 Help people remember your name · `niche`

**Rule.** Make your own name easy to remember with a hook, and reintroduce yourself rather than quizzing people.  
**Why it works.** Common names give memory nothing distinctive and unusual ones nothing familiar; extra cues, humor and story make names stick and spare others the embarrassment of forgetting.  
**How.** Give your full name if it's common; sound out an uncommon one with a hook; reintroduce yourself at the next meeting; weave it into a story rather than testing people.  
**Limits.** Quizzing people on your name puts them on the spot.  
**For a Staff Engineer.** Reintroducing yourself with name and team at the start of a cross-org review saves senior people the awkwardness and helps them attach your work to you.  
**Sources.** YouTube: alexanderlyon ×1; YouTube: askvinh ×1 · evidence: anecdote 2 · situations: networking, new-role

> "Just reintroduce yourself. Everybody loves a reminder, right?" — YouTube: alexanderlyon, eD4KJOiIL-Q [06:11]

### D2.024 Join group conversations gracefully · `niche`

**Rule.** Join a group by asking or building on what was just said, keep a short self-introduction ready, then hand the floor back and mostly listen.  
**Why it works.** Fear of rejection is overblown: most groups welcome a polite request; referencing their topic makes entry relevant, and listening afterwards shows you're not taking over.  
**How.** Pick an open, fun-looking group; acknowledge their topic and ask to join; have a 30-60 second intro ready; hand back with a question; read faces and leave gracefully if unwelcome.  
**Limits.** A small minority will refuse; jumping in with a monologue makes you the conversation hog.  
**For a Staff Engineer.** At a conference or internal summit, joining a hallway cluster of another org's engineers this way is a cheap start to cross-team relationships.  
**Sources.** YouTube: askvinh ×5 · evidence: assertion 4, first-hand 1 · situations: networking, small-talk

> "And then the most important thing when you join is don't immediately take over the conversation." — YouTube: askvinh, u9kAe3eYFAk [00:00]

### D2.025 Propose a structured sharing prompt to skip shallow talk · `niche`

**Rule.** To get to know someone quickly, openly suggest a simple prompt (a high, a low, something interesting) and go first with a light example.  
**Why it works.** Naming your intent and offering structure removes the 'what do I say' problem and is a small act of vulnerability that invites reciprocity.  
**How.** Suggest the format, answer first with a low-stakes example.  
**Limits.** Some people overthink and freeze — keep it light and go first.  
**For a Staff Engineer.** Open a new cross-team working group with a quick high/low round so people know each other beyond titles.  
**Sources.** YouTube: askvinh ×3 · evidence: first-hand 3 · situations: small-talk, meeting-facilitation, new-role

> "So the lighter I go, the less pressure they feel." — YouTube: askvinh, SNjtVhboPy0 [00:00]

### D2.026 Keep informal invitations flowing both ways · `niche`

**Rule.** Accept some invitations you'd normally decline, and make your own invitations low-pressure with an easy way out.  
**Why it works.** Repeated no's make people conclude you don't want to come and stop asking. Removing guilt makes saying yes or no safe, so guarded people open up over time.  
**How.** Say yes occasionally; when inviting, explicitly offer an out.  
**For a Staff Engineer.** Go to the occasional team lunch of a partner org; when inviting a reserved engineer to a working group, make it clear it's optional.  
**Sources.** YouTube: NewelOfKnowledge ×2 · evidence: first-hand 2 · situations: networking, small-talk

> "Always give the person a way out and remove guilt from the interaction where you expect them to say yes." — YouTube: NewelOfKnowledge, fEOvcAsGPfU [49:50]

## 3. Questions and listening that steer

_Whoever asks the questions sets the direction; good questions, silence and attentive listening are the main steering wheel in influence conversations._

### D2.027 Ask more than you tell · `core`

**Rule.** In conversations you want to influence, ask far more questions than you make statements or give directives.  
**Why it works.** Questions set the topic of the next turn, so the asker steers the conversation without dominating airtime; they engage the other person's mind, show you value their view, and once people feel listened to they start listening to you.  
**How.** Default to a question where you would issue a statement or instruction. If someone is losing interest, stop talking, name it and ask them a question. With a counterpart who resists, use calm how/what questions so they feel in control while you set direction.  
**Limits.** There is a time and place for directly giving information and directives; the technique fails without calm, self-controlled delivery.  
**For a Staff Engineer.** In design reviews and cross-team alignment, asking 'what would have to be true for this to work?' steers the discussion more than restating your position, and keeps a skeptical peer engaged.  
**Sources.** YouTube: alexanderlyon ×3; YouTube: askvinh ×2; YouTube: JeffersonFisher ×1; Never Split the Difference ×1 · evidence: research 4, assertion 2, first-hand 1 · situations: cross-team-alignment, design-review, meeting-facilitation, conflict-with-peer

> "The number one behavior that they found was that these people tended to ask 10 to 20 times as many questions as the average person." — YouTube: JeffersonFisher, GNMJTmayIQo [02:01]

### D2.028 Use open what/how questions · `core`

**Rule.** Ask open questions that start with 'what' or 'how' instead of yes/no questions or either/or menus.  
**Why it works.** Closed questions get a one-word answer and leave nowhere to go; menus bias the answer and make the person process your ideas. Open questions let people direct the answer to what matters to them, think and talk expansively, and reveal information. In a meeting, an open how/why question gives the group a direction.  
**How.** Rephrase 'did/do/are/is/can you' openers into 'what' or 'how'. An easy closed question can start the ball rolling, then follow with open ones. Keep a few go-to open questions ready. When you receive a closed question, answer it like an open one with a short story. Mix in your own details so it is not one-way.  
**Limits.** Not a law: people usually but not always take you up on it. A string of questions with nothing shared back becomes an interrogation.  
**For a Staff Engineer.** Leading an architecture discussion with 'how would this behave under 10x load?' gets the group thinking; 'is it scalable?' gets a 'yes' and silence.  
**Tensions.** YouTube: JeffersonFisher and YouTube: alexanderlyon say avoid 'why' because it sounds accusatory; YouTube: alexanderlyon, YouTube: alexanderlyon, YouTube: askvinh and YouTube: alexanderlyon list 'why' among good open questions.  
**Sources.** YouTube: alexanderlyon ×9; YouTube: JeffersonFisher ×3; YouTube: askvinh ×3; Difficult Conversations ×1; Never Split the Difference ×1; Think Faster, Talk Smarter ×1 · evidence: assertion 15, anecdote 2, first-hand 1 · situations: meeting-facilitation, design-review, 1on1-manager, small-talk

> "Having just two words to start with might not seem like a lot of ammunition, but trust me, you can use “what” and “how” to calibrate nearly any question." — Never Split the Difference, CALIBRATE YOUR QUESTIONS

### D2.029 Ask, then stop talking · `standard`

**Rule.** Ask one good question, then stay silent and let the person answer fully, using only small cues to show you are following.  
**Why it works.** Conversations die mainly because people stop asking; question-then-silence is the core pattern of strong listeners. Most people are uncomfortable with silence and assume their answer was not enough, so they keep talking and often reveal more.  
**How.** After asking, do not fill the pause or stack a second question. Use brief back-channel cues ('uh huh') that signal engagement without taking the turn. When you want more information, wait after their answer.  
**For a Staff Engineer.** In an incident review or a hard 1:1, staying silent after 'what happened from your side?' surfaces details that a rapid follow-up would cut off.  
**Sources.** YouTube: alexanderlyon ×2; YouTube: JeffersonFisher ×1 · evidence: assertion 2, first-hand 1 · situations: incident-postmortem, 1on1-manager, giving-feedback, meeting-facilitation

> "Nine times out of 10, they keep talking. They don't like the silence." — YouTube: JeffersonFisher, e6IjHRZCT6E [28:21]

### D2.030 Ask from real curiosity, not to score points · `standard`

**Rule.** Ask questions you genuinely want answered, out of real interest, not to fish for a gotcha or to look engaged.  
**Why it works.** People can tell intent: when they sense curiosity or care they open up even to personal questions, while performative questions are detectable and don't build trust. A question whose answer you already know is really a request for confirmation and shuts dialogue down. Asking 'tell me more' signals confidence and generosity with your time.  
**How.** Check your intent before asking. Ask purposeful questions, including ones that test your own assumptions. Use 'tell me more' and real follow-ups.  
**Limits.** It fails if done to win points rather than from real interest.  
**For a Staff Engineer.** In a design review, asking a question you already know the answer to in order to expose a flaw reads as a trap; asking because you genuinely don't know how they handled failover opens the discussion.  
**Sources.** YouTube: JeffersonFisher ×2; YouTube: alexanderlyon ×1; YouTube: askvinh ×1 · evidence: assertion 3, first-hand 1 · situations: design-review, 1on1-manager, cross-team-alignment

> "But I I feel like it's not so much my questions but my intent." — YouTube: JeffersonFisher, EUB6Z6telds [12:09]

### D2.031 Listen as if you'll be tested · `standard`

**Rule.** Listen as if you'll be examined on everything said, put your next question aside, and follow up using the speaker's own words.  
**Why it works.** Expecting a test turns passive listening into active attention; planning your reply makes you miss what they give you, while follow-ups in their words show you took it in and bring out details.  
**How.** Put notes and scripts away; mirror their last words; ask follow-ups built on their phrasing.  
**For a Staff Engineer.** In stakeholder interviews for a technical strategy, repeating their exact phrase ('you said onboarding is "brutal"?') surfaces the real pain points.  
**Sources.** YouTube: JeffersonFisher ×4 · evidence: first-hand 4 · situations: 1on1-manager, cross-team-alignment, interview

> "I will almost challenge myself as if I am going to have to take an exam over everything that was just said in this conversation." — YouTube: JeffersonFisher, CQbCdKB3f9U [14:08]

### D2.032 Ask 'how do you see it differently?' not 'do you agree?' · `standard`

**Rule.** Instead of asking for agreement, ask for their thoughts or how their view differs.  
**Why it works.** 'Does that make sense?' invites polite assent and hides doubts; asking for differences signals respect and surfaces real reactions.  
**How.** Ask 'What are your thoughts?' or 'Where do you see it differently?' early and often.  
**For a Staff Engineer.** End your design walkthrough with 'Where would this break for your team?' instead of 'Any questions?'.  
**Sources.** Difficult Conversations ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 2 · situations: design-review, meeting-facilitation, cross-team-alignment

> "If you ask for agreement, people may be reluctant to share their doubts and reservations." — Difficult Conversations, Ask How They See It Differently — and Why

### D2.033 Ask questions instead of giving orders · `standard`

**Rule.** Steer people with questions and suggestions rather than direct orders.  
**Why it works.** Orders hurt pride and breed resentment; questions let people correct things themselves, own the decision, and often produce better ideas. In a large organization a leader can't forcefully steer everyone; questions prompt people to recall their commitments.  
**How.** Turn instructions into questions ('What would it take to...?') and remind people of commitments by asking about them.  
**For a Staff Engineer.** Instead of telling a team to add load tests, ask in review how they'll know the service holds at peak.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×1; The Manager's Path ×1 · evidence: anecdote 1, assertion 1 · situations: design-review, giving-feedback

> "People are more likely to accept an order if they have had a part in the decision that caused the order to be issued, and less likely to bristle at being told what to do." — How to Win Friends and Influence People (updated 2022), 4 No One Likes to Take Orders

### D2.034 Probe a questionable idea with curious questions · `standard`

**Rule.** Challenge a doubtful proposal or odd question by asking — as if trying to get to yes — rather than overruling or brushing it off.  
**Why it works.** Curious questioning often leads people to find the flaws themselves and sometimes reveals reasoning you missed. A factual question that exposes a contradiction is hard to dismiss as insubordination. Odd questions often reveal a hidden concern (their boss, past failures, ammunition to sell your idea). Questions that presume problems exist make people describe them; 'no problems, right?' makes 'no' the easy answer.  
**How.** Ask 'why do you ask?' when a question seems off-base. Ask the factual question that surfaces the inconsistency. When probing for risks, ask 'what problems have you hit?' not 'any problems?'.  
**Limits.** Leaders may still label you as against the company or close the discussion.  
**For a Staff Engineer.** In a design review, ask 'walk me through how this behaves when the queue backs up' instead of declaring the design broken; in an exec Q&A, an odd question from a VP often signals what they need to defend your project upstairs.  
**Sources.** The Manager's Path ×1; Think Faster, Talk Smarter ×1; YouTube: GPlusAnimation ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 2, anecdote 2 · situations: design-review, pushback-from-senior, presenting

> "Either way, curious interrogation of ideas can help you say no and teach at the same time." — The Manager's Path, “Help Me Say Yes”

### D2.035 Say less · `standard`

**Rule.** Answer concisely in two or three sentences and trust people to ask follow-ups instead of flooding them.  
**Why it works.** A flood of information buries the message, and over-explaining is usually self-soothing or people-pleasing; long explanations sound like you don't know the topic, while short answers invite questions.  
**How.** Give the short answer and stop. In meetings, speak in two or three short sentences and step into awkward stalls with a forward question that moves toward a decision.  
**Limits.** Asserting yourself should be about respecting everyone's time, not dominating or becoming a know-it-all.  
**For a Staff Engineer.** When an exec asks 'are we on track?', a two-sentence answer with an offer to go deeper beats a five-minute walk through every dependency.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: assertion 2 · situations: exec-update, meeting-facilitation, decision-request

> "Instead of being a waterfall, be a well." — YouTube: JeffersonFisher, qV1cdYgtJE4 [00:00]

### D2.036 Check in with open questions when words and tone don't match · `niche`

**Rule.** When checking on someone, ask open, curious questions rather than 'you're good, right?', and follow up gently if their words and tone don't match.  
**Why it works.** Closed check-ins are easy to dismiss; open ones and a non-confrontational stance give people room to decide whether to share.  
**How.** Ask 'how are you feeling about the project?' rather than a closed question. If the answer sounds off, gently name what you noticed and leave them room.  
**Limits.** Acting like a detective, interrogating, or pushing before they have warmed up shuts people down.  
**For a Staff Engineer.** After a tense design review, asking a junior engineer 'how did that land for you?' surfaces concerns a 'all good?' would miss.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: assertion 2 · situations: 1on1-manager, giving-feedback, team-crisis

> "Open-ended questions like that invite more conversation and give people room" — YouTube: alexanderlyon, Ton2wuIDmrU [03:00]

### D2.037 Join unfamiliar topics with a question · `niche`

**Rule.** When a discussion moves to a topic you know little about, contribute by naming what you know and asking a genuine question, rather than faking expertise or going silent.  
**Why it works.** A good question counts as a contribution: it engages the experts, opens new angles and includes you without requiring knowledge.  
**How.** Say what you know, what you're still working out, then ask a question that moves the discussion forward (e.g. what got them interested).  
**Limits.** Done too often it annoys people; if you're not interested at all, it may be better to leave.  
**For a Staff Engineer.** In a cross-functional meeting about billing, 'I know the data side but not the pricing rules; how do you handle mid-cycle upgrades?' keeps you credible and useful.  
**Sources.** YouTube: askvinh ×4 · evidence: assertion 3, first-hand 1 · situations: meeting-facilitation, cross-team-alignment, networking

> "Number one, I name what I know. Number two, I name what I'm still working out. And then, number three, I ask a question that moves the conversation forward." — YouTube: askvinh, Rj5W40LjspA [07:05]

### D2.038 Answer the question you want to answer · `niche`

**Rule.** You don't have to answer a question as asked; you can turn it into the question you want to answer.  
**Why it works.** Turning a backward-looking 'why' into a forward-looking 'where' moves the conversation onto ground you control and away from blame or gossip.  
**How.** When asked 'why did this go wrong?', acknowledge it and redirect: 'the more useful question is where we go from here'.  
**For a Staff Engineer.** In a post-incident exec review, steering from 'why did your team miss this?' to 'here is what changes so it doesn't recur' keeps the conversation productive instead of defensive.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: assertion 1 · situations: being-blamed, incident-postmortem, exec-update

> "you don't have to answer that. You you can answer the question you want to ask." — YouTube: JeffersonFisher, yOsRzm4CVbQ [10:09]

### D2.039 Listen beyond the words · `niche`

**Rule.** Watch faces and tone, notice unguarded moments, and debrief with a second listener after important conversations.  
**Why it works.** Close observation helps you grasp what people think and feel. People are most guarded in structured sessions; the first and last minutes, meals and interruptions reveal more. No one catches everything; a dedicated listener picks up subtext.  
**How.** Bring a colleague whose only job is to listen; compare notes afterwards; pay attention before and after the formal agenda.  
**For a Staff Engineer.** In a contentious vendor or reorg meeting, bring a peer to take notes on reactions and compare impressions afterwards.  
**Sources.** Never Split the Difference ×3 · evidence: research 1, first-hand 1, assertion 1 · situations: meeting-facilitation, cross-team-alignment

> "During a typical business meeting, the first few minutes, before you actually get down to business, and the last few moments, as everyone is leaving, often tell you more about the other side than anything in between." — Never Split the Difference, OBSERVE UNGUARDED MOMENTS

## 4. Understand their view and motives first

_Persuasion only starts once the other person feels understood and you know what they want, fear and are measured on._

### D2.040 Empty their glass: people change only after they feel understood · `core`

**Rule.** Don't make changing the other person your goal; ask questions until they have fully explained their view and feel understood, and only then offer yours, keeping your belief while softening your approach.  
**Why it works.** A mind full of its own reasoning has no room for new ideas, and arguing makes it overflow into defensiveness; people almost never change without first feeling understood, and repeated telling produces annoyance and resistance. Trying to change someone makes you argue with their story instead of listening. Once people feel completely heard they tend to reciprocate by asking what you think; assertive types especially cannot listen until they know you understood them.  
**How.** Shift your stance from 'you need to understand' to 'help me understand'. Ask curious how/where/when questions about how they came to their belief, let them say everything, acknowledge, then share your view. If someone agreed to change but repeats the behaviour, consider that they may lack the capacity right now; turn agreement into change by naming the motive and the specific things that will be done differently.  
**Limits.** Opening with 'you're wrong, why are you doing it this way?' makes it fail.  
**For a Staff Engineer.** Before pitching a rewrite to the principal who built the current system, let them walk through why it was built that way; they will be far more open to your proposal afterwards.  
**Sources.** YouTube: JeffersonFisher ×5; Difficult Conversations ×3; Never Split the Difference ×2; Crucial Conversations ×1; Difficult Conversations: How to Discuss What Matters Most ×1; Radical Candor ×1 · evidence: assertion 6, anecdote 4, first-hand 2, research 1 · situations: pushback-from-senior, design-review, conflict-with-peer, cross-team-alignment, giving-feedback, 1on1-manager

> "If I want to change your mind, I have to start with questions. Questions of getting them to pour all of their thoughts out before I can pour" — YouTube: JeffersonFisher, JTXhW_VJxoc [06:02]

### D2.041 Understand the reasons behind their position first · `core`

**Rule.** Before answering or persuading, ask what lies behind the other person's position, assuming there are good reasons, and make clear you want to understand rather than make them justify it.  
**Why it works.** Each side usually knows something the other doesn't; different views come from different information and experiences. Questions make people volunteer information that tells you what will and won't work; asking for justification triggers defense, while asking about needs and fears gets real information and shows respect.  
**How.** Ask 'why' about needs and fears in an understanding tone; in a contentious meeting ask three genuine questions before giving your view. Beforehand, work through how they might see it and what you contributed, and let it shake your certainty.  
**Limits.** If the question comes across as a demand to justify, it provokes defensiveness; used to counter rather than understand, it becomes manipulation.  
**For a Staff Engineer.** When another team rejects your API proposal, asking what problem they're protecting against often reveals a constraint (compliance, on-call load) that changes the design.  
**Sources.** Difficult Conversations ×2; Getting to Yes ×2; Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: JeffersonFisher ×1; YouTube: theseriouscto ×1 · evidence: assertion 4, anecdote 3 · situations: design-review, cross-team-alignment, conflict-with-peer, pushback-from-senior

> "If you do, make clear that you are asking not for justification of this position, but for an understanding of the needs, hopes, fears, or desires that it serves." — Getting to Yes, How do you identify interests?

### D2.042 Find their motive before you pitch · `core`

**Rule.** Before persuading anyone, work out what that person wants and why they act as they do, and frame your proposal around their goals, not what excites you.  
**Why it works.** Everyone acts for reasons that make sense to them; until you know those, persuasion is just arguing. People are moved by their own motivations — explaining why you care leaves them cold. People resist when they suspect an ulterior motive and relax when they see how it serves them. Each person is like a foreign culture; projecting your own needs doesn't bridge the gap.  
**How.** Pause and ask 'how can I make this person want to do it?'. Understand their perceived needs and don't push what isn't in their long-term interest. Be open about the concrete impact for them. Find the specific need or concern that moves each person instead of pushing head-on. Shape the message to fit where they are right now.  
**Limits.** Playing on someone's emotional weaknesses can unleash reactions you can't control.  
**For a Staff Engineer.** Before pitching an observability rewrite to the payments lead, find out what they're measured on (incident count, on-call load) and lead with that, not with how elegant the new pipeline is.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×2; YouTube: alexanderlyon ×2; The 48 Laws of Power ×2; Think Faster, Talk Smarter ×1; YouTube: askvinh ×1 · evidence: anecdote 6, assertion 1, first-hand 1 · situations: cross-team-alignment, written-proposal, decision-request

> "If you want to influence someone, stop beginning with what you want and start with what they want." — YouTube: askvinh, lqdBbTDf1r8 [01:00]

### D2.043 Listen and summarise back until they say 'that's right' · `standard`

**Rule.** Use active listening as persuasion: draw out concerns, then summarise their whole view and the feelings behind it until they confirm it.  
**Why it works.** Being heard promotes acceptance of hard decisions, and how you summarise frames the choice. Paraphrasing surfaces misunderstandings immediately. 'That's right' means the person judges your description of their world correct of their own free will, which unlocks change; 'yes' often doesn't.  
**How.** Give room, ask questions, take notes, paraphrase plus label emotions, aim for 'that's right'.  
**Limits.** 'That's right' usually takes sustained listening, not the opening minutes.  
**For a Staff Engineer.** Before arguing for your proposal in a contentious review, summarise the other team's concerns so well that they say 'exactly' — then respond.  
**Sources.** Never Split the Difference ×2; The First 90 Days ×1; The Manager's Path ×1 · evidence: assertion 2, first-hand 2 · situations: conflict-with-peer, design-review, decision-request

> "A good summary is the combination of rearticulating the meaning of what is said plus the acknowledgment of the emotions underlying that meaning (paraphrasing + labeling = summary)." — Never Split the Difference, TRIGGER A “THAT’S RIGHT!” WITH A SUMMARY

### D2.044 Map the decision as they see it · `standard`

**Rule.** Before trying to change a decision, map it from the decision-maker's side (who decides, what they think you're asking, what yes or no would cost them), then offer options or lay out pros and cons in their terms and let them decide.  
**Why it works.** People refuse because of the personal consequences they see (political support, criticism, precedent). Reframing the dispute as their own cost-benefit judgment, or offering a new option that addresses their doubts, lets them change course without conceding they were wrong or losing face; walking through what accepting an unrealistic demand would mean exposes its costs without arguing.  
**How.** List their perceived consequences of yes and no; design options that make yes cheaper; facing a powerful 'no', propose a new option instead of re-arguing; present advantages and disadvantages in terms of their goals and leave the decision to them.  
**Limits.** Don't aim for great precision; it is a human choice, not a calculation.  
**For a Staff Engineer.** If a director keeps rejecting your migration because they fear a quarter of missed feature work, propose a phased plan that protects their roadmap; if another team's deprecation breaks you, walk their lead through what it costs and gains them instead of demanding a reversal.  
**Sources.** Getting to Yes ×2; Difficult Conversations ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: anecdote 3, first-hand 1 · situations: decision-request, pushback-from-senior, scope-negotiation, conflict-with-peer, cross-team-alignment, exec-update

> "If you are trying to change their minds, the starting point is to figure out where their minds are now." — Getting to Yes, How do you identify interests?

### D2.045 Diagnose resistance before labelling an adversary · `standard`

**Rule.** When someone resists, find the reason — and check your own fear — before treating them as an opponent.  
**Why it works.** Resistance often comes from comfort with the status quo, fear of looking incompetent, threatened values or power, or loyalty to allies, and each can be addressed. Emotion often drives it; once labelled and acknowledged, people regain control and become receptive. Asking what you fear losing moves you from scarcity to learning.  
**How.** Ask which driver is at work; label their feelings until they agree; ask yourself what you're afraid of losing and whether you're fighting against or building toward something.  
**Limits.** True adversaries will oppose you no matter what.  
**For a Staff Engineer.** If a tech lead resists your proposal, check whether it threatens their team's ownership before escalating.  
**Sources.** The First 90 Days ×1; Never Split the Difference ×1; YouTube: JeffersonFisher ×1 · evidence: first-hand 2, assertion 1 · situations: conflict-with-peer, cross-team-alignment, pushback-from-senior

> "When you meet resistance, probe for the reasons behind it before labeling people as implacably opposed." — The First 90 Days, Identify Supporters, Opponents, and Persuadables

### D2.046 Meet people where they are emotionally and surface their fears · `standard`

**Rule.** Before pushing your agenda, acknowledge the other person's current emotional state and name their fears about your proposal.  
**Why it works.** Pushing an agenda on someone in a different state makes them feel unseen. The reasons people won't agree outweigh the reasons they will; labelling fears drains their power and creates safety.  
**How.** Read the room; acknowledge their state first; label fears ('it seems you're worried that…') before pitching.  
**Limits.** Fears can be layered and take several rounds to clear.  
**For a Staff Engineer.** When a team is exhausted after an incident, acknowledge it before asking them to take on the follow-up project.  
**Sources.** YouTube: askvinh ×2; Never Split the Difference ×1 · evidence: assertion 2, first-hand 1 · situations: team-crisis, cross-team-alignment, 1on1-manager

> "Meet people where they are, then lead them to where you want to go." — YouTube: askvinh, 8OzQ3FGSmoo [11:11]

### D2.047 Understand what drives a person · `standard`

**Rule.** Read people's behaviour through their goals and situational pressures, not just personality, and look beneath obvious traits.  
**Why it works.** Emotions arise from how events affect a person's goals; where they invest time and energy reveals those goals. We overestimate personality and underestimate incentives and peer opinion. Overt traits often hide the opposite need.  
**How.** Ask what the person is prioritising; watch where they spend effort; change the pressures rather than blaming character.  
**For a Staff Engineer.** If a peer lead keeps blocking your change, look at their OKRs and on-call load before concluding they're difficult.  
**Sources.** YouTube: NewelOfKnowledge ×2; The First 90 Days ×1; The 48 Laws of Power ×1 · evidence: research 2, assertion 1, anecdote 1 · situations: conflict-with-peer, cross-team-alignment

> "There is a lot of good social psychology research showing that we overestimate the impact of personality and underestimate the impact of situational pressures in reaching conclusions about the reasons people act the way they do." — The First 90 Days, Understanding Pivotal People

### D2.048 Reflect their values back · `standard`

**Rule.** Win people over by reflecting their values and feelings back and helping them reach their own conclusions, rather than imposing yours.  
**Why it works.** Being accurately understood is rare and disarming; people define success differently, pushing your definitions feels aggressive, and they own decisions they arrive at themselves.  
**How.** Listen, mirror what matters to them, and ask questions that let them reach the conclusion.  
**Limits.** Used promiscuously across very different people it reads as hollow and leaves them feeling used.  
**For a Staff Engineer.** Instead of pitching your architecture, reflect back the other team's concerns about on-call load and let them see how it helps.  
**Sources.** The 48 Laws of Power ×1; YouTube: NewelOfKnowledge ×1 · evidence: anecdote 1, assertion 1 · situations: cross-team-alignment, 1on1-manager

> "help them arrive at their own wisdom by being a soundboard for them and just reflecting what they're saying back to them in your words" — YouTube: NewelOfKnowledge, SDCUoaYjPmE [14:09]

### D2.049 Analyse the audience before you persuade · `standard`

**Rule.** Before drafting, learn your audience's interest, knowledge, attitude and the kind of evidence they find convincing.  
**Why it works.** There is no general audience. Interest sets how much you must sell value, knowledge sets the level of detail, attitude is your starting point; different audiences are moved by data, stories or demos and by harder or softer tone.  
**How.** For each audience, note what they care about, their problems, what they expect from this session, and their preferred proof and tone.  
**Limits.** There's no universal trick; the approach always depends on the situation.  
**For a Staff Engineer.** Before a quarterly architecture review, check whether the VP wants cost numbers or a demo and whether they already oppose the direction.  
**Sources.** YouTube: alexanderlyon ×2; Think Faster, Talk Smarter ×1 · evidence: assertion 2, first-hand 1 · situations: presenting, exec-update, written-proposal

> "The audience's disposition toward the topic, include their interest, knowledge and attitude." — YouTube: alexanderlyon, hYLo4xcBy6c [02:03]

### D2.050 Research the person before a high-stakes meeting · `standard`

**Rule.** Before an important conversation, research the person's priorities, accomplishments and recent news from primary sources, and prepare informed questions.  
**Why it works.** Detailed knowledge lets you anticipate what they care about and pick the right moment. Quick searches miss material facts. Experts guard their time; informed questions signal respect and get deeper answers. Successful people enjoy telling the story of how they started.  
**How.** Read primary sources; prepare questions assuming 30 minutes; never ask what you could look up; open with questions showing you know their work; invite them to tell their origin story.  
**Limits.** Deep research for every routine question wastes time; save it for high-stakes cases.  
**For a Staff Engineer.** Before your first skip-level with a new CTO, read their past talks and the latest board update and ask about a decision they made.  
**Sources.** The 48 Laws of Power ×1; How to Win Friends and Influence People (updated 2022) ×1; YouTube: JeffSu ×1; YouTube: NewelOfKnowledge ×1 · evidence: anecdote 2, first-hand 1, assertion 1 · situations: skip-level, networking, interview

> "have a list of questions prepared before you meet them and only assume you'll get 30 minutes of their time and never ask someone something you could look up on the Internet" — YouTube: NewelOfKnowledge, gevXJdqPsO8 [12:08]

### D2.051 Adapt your style to the person · `standard`

**Rule.** Tailor style, tone and approach to each person rather than treating everyone the same, and keep adapting until they understand you.  
**Why it works.** Uniform behaviour reads as condescension downward and disrespect upward. People project their own style, but odds are the other person differs, so default behaviour misfires. People signal whether they want information, connection, harmony or fun; a mismatched register creates friction. Lecturing shuts people down. Individuals vary within groups, so don't stereotype.  
**How.** Identify whether the person is analytical, accommodating or assertive, and what they want from the exchange; respond in that style; respect group customs but check assumptions about the individual; rephrase rather than debate when they don't understand.  
**For a Staff Engineer.** Give the analytical staff engineer the full benchmark doc, the director the one-line impact, and the conflict-averse peer a private heads-up.  
**Sources.** YouTube: JeffersonFisher ×1; The 48 Laws of Power ×1; The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1; Never Split the Difference ×1; YouTube: askvinh ×1; Getting to Yes ×1 · evidence: assertion 4, first-hand 1, research 1 · situations: cross-team-alignment, 1on1-manager, conflict-with-peer

> "The Black Swan rule is don’t treat others the way you want to be treated; treat them the way they need to be treated." — Never Split the Difference, WHAT TYPE ARE YOU?

### D2.052 With analytical people, bring data and invite scrutiny · `niche`

**Rule.** With detail-oriented, data-driven people, come fully prepared with facts and a step-by-step plan, avoid surprises, and invite them to check it.  
**Why it works.** They value accuracy and thoroughness, hate surprises and are skeptical; inviting scrutiny earns trust while hand-waving destroys it. Very literal people don't respond to imaginative appeals at all.  
**How.** Lead with facts; share the plan; give time to think (silence means thinking); never ask them to just trust you; skip elaborate imaginative pitches with literal thinkers.  
**For a Staff Engineer.** Send the skeptical database lead the load-test data a day before the review and ask them to poke holes in it.  
**Sources.** Never Split the Difference ×1; YouTube: askvinh ×1; The 48 Laws of Power ×1 · evidence: assertion 2, anecdote 1 · situations: design-review, cross-team-alignment

> "They care about accuracy and process. So, come prepared, respect the details, and avoid exaggeration." — YouTube: askvinh, ikbcrpowlIs [15:07]

### D2.053 Introduce change gently to stability-seekers · `niche`

**Rule.** With people who value stability, acknowledge the change and promise a comfortable pace and support instead of pushing urgency.  
**Why it works.** Pressure triggers resistance in harmony-seekers; reassurance lowers it.  
**How.** Name the shift; give a timeline and support.  
**For a Staff Engineer.** When migrating a conservative team, offer a phased plan and help.  
**Sources.** YouTube: askvinh ×1 · evidence: assertion 1 · situations: cross-team-alignment

> "They value harmony and reliability. So, slow down, listen, and avoid pushing too hard too fast." — YouTube: askvinh, ikbcrpowlIs [14:07]

### D2.054 Match persuasion to how much they care · `niche`

**Rule.** People with a stake weigh your arguments' quality; people without one go by credentials.  
**Why it works.** People process carefully only with desire and ability; otherwise they use shortcuts.  
**How.** For invested stakeholders, bring evidence; for others, lead with credibility.  
**Limits.** Even invested people use shortcuts when tired or rushed.  
**For a Staff Engineer.** For the owning team, bring benchmarks; for the exec, lead with who's endorsed it.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: research 1 · situations: exec-update, written-proposal

> "people are more likely to deal with information in a controlled fashion when they have both the desire and the ability to analyze it carefully; otherwise, they are likely to use the easier click , run approach." — Influence: The Psychology of Persuasion (New and Expanded), Simplifying by Betting the Shortcut Odds

### D2.055 Slow your judgment of others' ideas · `niche`

**Rule.** Work out the logic behind others' ideas before reacting, and decide what you yourself think before adopting someone's advice.  
**Why it works.** Quick judgments and interruptions make people feel ignored and narrow the ideas you hear; passively absorbing others' views outsources your judgment.  
**How.** Pause; reconstruct their reasoning; form your own view.  
**For a Staff Engineer.** In design review, ask 'what led you to this approach?' before critiquing it.  
**Sources.** Think Faster, Talk Smarter ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 1, first-hand 1 · situations: design-review

> "It’s easy to unintentionally squelch others’ willingness to contribute by judging them too hastily." — Think Faster, Talk Smarter, Mindset Shift #3: From “Yes, But . . .” or “No!” to “Yes, And . . .”

## 5. Autonomy and ownership: let them choose and co-own

_People resist being pushed and defend what they helped build, so protect their freedom, let them reach conclusions and invite them into the work._

### D2.056 Protect their freedom to say no · `core`

**Rule.** Explicitly affirm the other person's right to refuse, and say you aim to be understood rather than to convert them, instead of banning, commanding or pushing.  
**Why it works.** Restricting a valued freedom triggers reactance: the forbidden option becomes more attractive and believed, and commands or threats make people dig in or over-submit. People need autonomy and will fight to keep the right to refuse; removing the threat of being converted takes them out of fight-or-flight so they can actually hear your proposal. Restating freedom significantly increases compliance across many experiments.  
**How.** Say 'it's your call' or 'no is a fine answer'; open with what the conversation is for and invite them in. Share your preference and reasons rather than banning, and influence standards by example rather than lecturing. To get a rule followed, ask what gets in the way and restate its purpose for them instead of invoking authority.  
**Limits.** Direction is still valuable for people new to an area; deliver it as persuasion, not prohibition. Demanding compliance instead of granting autonomy prolongs standoffs.  
**For a Staff Engineer.** Instead of blocking a team from using a library in review, explain the risk, state your recommendation and leave the decision to them with the trade-off visible; a Staff engineer's mandates without authority usually drive the practice underground.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×4; YouTube: NewelOfKnowledge ×2; How to Win Friends and Influence People (updated 2022) ×1; Never Split the Difference ×1; YouTube: JeffersonFisher ×1; Difficult Conversations ×1 · evidence: research 4, assertion 3, anecdote 2, first-hand 1 · situations: design-review, cross-team-alignment, giving-feedback, conflict-with-peer, decision-request

> "adding to a request the words “But you are free to decline/refuse/say no” or a similar phrase, such as “Of course, do as you wish,” significantly increased compliance." — Influence: The Psychology of Persuasion (New and Expanded), Reactance Reduction

### D2.057 Win buy-in, not compliance · `core`

**Rule.** Get durable cooperation by making people want to do the thing (through reasons, merit, trust and their own stake), using the smallest pressure that works rather than force or invoked authority.  
**Why it works.** Coercion and pressure yield compliance only while you watch, breed resentment and can lead to sabotage; internalised reasons last, and someone persuaded becomes a loyal supporter. Attaching a reward they care about replaces a power struggle with self-interest, but large rewards undermine inner responsibility.  
**How.** Explain why. Show your work and earn trust instead of citing rank or someone else's name; where a task is unwanted, make the stake that benefits them explicit.  
**Limits.** Incentives can be gamed. Letting go of control can slide into abdication: you still have to break ties and make unpopular decisions.  
**For a Staff Engineer.** Saying 'the VP wants this' gets grudging compliance from another team; explaining why the migration is needed, with the data and what they gain, gets real effort.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×2; The 48 Laws of Power ×1; Radical Candor ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1; YouTube: alexanderlyon ×1 · evidence: anecdote 3, assertion 1, research 1, first-hand 1 · situations: cross-team-alignment, decision-request

> "You can make your employees give you cooperation—until your back is turned—by threatening to fire them. But these methods have sharply undesirable repercussions." — How to Win Friends and Influence People (updated 2022), 2 The Big Secret of Dealing with People

### D2.058 Let them reach the conclusion themselves · `core`

**Rule.** Instead of handing over a conclusion or a lecture, plan a short sequence of questions (or an analogy) that leads the other person to the insight, and let them do the thinking.  
**Why it works.** People act on conclusions they feel they own and resist those handed to them; telling turns it into an argument, advice raises resistance and preaching makes people defensive, while questions trigger search and leave them autonomy. Insights people reach themselves lead to lasting change. Questions only shift perspective when they are intentional; generic ones asked mindlessly go nowhere. Metaphor approaches sensitive issues without direct confrontation.  
**How.** Name the insight you want them to reach, then work backwards to two or three questions that walk from their current view toward it. Resist jumping in with solutions or being right immediately; offer an analogy that shows the problem and fix; share a lesson about yourself and let them connect the dots. If they credit you, you did too much.  
**Limits.** An insecure or immature person may refuse the realization even with all the information in front of them.  
**For a Staff Engineer.** Instead of telling a team their service won't scale, ask what happens to latency at peak and how they'd shard it; they own the redesign.  
**Sources.** YouTube: NewelOfKnowledge ×4; The 48 Laws of Power ×2; YouTube: theseriouscto ×1; Never Split the Difference ×1; Think Faster, Talk Smarter ×1; YouTube: alexanderlyon ×1 · evidence: assertion 5, anecdote 3, first-hand 1, research 1 · situations: design-review, giving-feedback, cross-team-alignment, pushback-from-senior, 1on1-manager

> "It’s about the other party convincing themselves that the solution you want is their own idea." — Never Split the Difference, KEY LESSONS

### D2.059 Co-create so others own the idea · `core`

**Rule.** Involve stakeholders, especially likely opponents and decision-makers, in shaping a proposal early, show them how their input shaped it, and let them experience the solution as theirs.  
**Why it works.** People defend what they helped build and attack what they were shut out of; they trust and implement what they helped create and dislike feeling sold. Owning the solution lets people keep their dignity, showing you care about the best outcome rather than ownership lowers perceived self-interest, and co-creation merges identities so credit can flow back to you. A powerful person adopts an idea they think is their own, and early supporters make the rest easier.  
**How.** Interview key stakeholders before writing and cite their input explicitly; share early drafts with likely critics; offer your framing as an invitation ('let's see whether this makes sense'); ask people how they'd implement it; pick up solutions they hint at, thank them when their idea meets your need, and openly back a colleague's better option.  
**Limits.** Exploring may show you are wrong, or that you deserve more than you thought.  
**For a Staff Engineer.** Pre-wiring an RFC with the team most likely to object, citing their concerns by name in the requirements and folding in their changes, turns them from blocker into co-author.  
**Tensions.** How to Win Friends and Influence People (updated 2022) (Carnegie) says to let the decision-maker take the credit, while Influence: The Psychology of Persuasion (New and Expanded) (Cialdini) says co-creation earns you more credit, not less.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×4; Difficult Conversations ×2; The Software Engineer's Guidebook ×2; Getting to Yes: Negotiating Agreement Without Giving In ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1; Never Split the Difference ×1; YouTube: NewelOfKnowledge ×1; YouTube: ALifeEngineered ×1; The 48 Laws of Power ×1; The Charisma Myth ×1 · evidence: assertion 7, anecdote 6, research 1, first-hand 1 · situations: written-proposal, cross-team-alignment, design-review, decision-request, credit-stolen, comp-negotiation

> "He snubbed the Republicans, refused to let them feel that the League was their idea as well as his, refused to let them have a finger in the pie" — How to Win Friends and Influence People (updated 2022), 9 Make People Glad to Do What You Want

### D2.060 Offer ideas as unfinished invitations · `standard`

**Rule.** Contribute ideas before they are fully formed and pitch them, especially to senior leaders, as partial and open ('I've got 60% of this'), inviting others to explore and complete them.  
**Why it works.** People judge ideas offered in meetings as complete, pass/fail, and poke holes in polished pitches because they want to add value; an 'I've got it all figured out' delivery triggers resistance even for good ideas. A partial idea makes others co-responsible and turns critics into collaborators. Waiting for perfection leaves you invisible.  
**How.** Say what share of the idea you have and invite others to complete it; frame it as 'want to explore this together?'; leave deliberate gaps; ask questions instead of pushing harder; ask execs which risks to prioritise.  
**Limits.** Too much polish backfires; a little imperfection helps.  
**For a Staff Engineer.** Bring the CTO a half-page 'three options for the storage problem: which risks matter most to you?' instead of a finished 30-page plan.  
**Sources.** YouTube: ALifeEngineered ×2; Think Faster, Talk Smarter ×2; YouTube: JeffersonFisher ×2; YouTube: theseriouscto ×1; YouTube: askvinh ×1 · evidence: assertion 5, first-hand 2, anecdote 1 · situations: exec-update, pushback-from-senior, decision-request, skip-level, meeting-facilitation, design-review

> "It's like, I have this really interesting idea. Do you think it's cool, too? And so, it's attitude." — YouTube: ALifeEngineered, aTshQwxKk4Q [02:02]

### D2.061 Share your thinking early and rough · `standard`

**Rule.** Share ideas as deliberately rough drafts before you've settled on a decision.  
**Why it works.** People find it hard to back away from a formed opinion; early feedback is easier to use, surfaces direction problems cheaply, and invites input instead of defensiveness about polished work.  
**How.** Circulate a low-fidelity sketch to get initial direction before investing.  
**For a Staff Engineer.** Post a one-page 'thinking out loud' note on a migration approach before writing the full design doc.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: JeffSu ×1 · evidence: assertion 1, first-hand 1 · situations: written-proposal, design-review

> "Circulate early, and do it before you’ve crystallized on a decision. Most folks struggle to walk back from a formed opinion" — Staff Engineer: Leadership Beyond the Management Track, Decisions

### D2.062 Protect fragile ideas before open debate · `niche`

**Rule.** Develop new ideas privately, often in 1:1s, before exposing them to tough debate, and tailor explanations to each audience.  
**Why it works.** New ideas start half-formed; brutal debate or demands for finished solutions kill them early. A safe place to sharpen them and anticipate stakeholder reactions improves their chances.  
**How.** Don't demand 'three solutions and a recommendation' too early; refine with trusted people first.  
**For a Staff Engineer.** Socialize an unconventional architecture idea with two trusted peers before taking it to the full review board.  
**Tensions.** Staff Engineer: Leadership Beyond the Management Track, see D2.061 and YouTube: JeffSu, urge sharing thinking early and rough; these say shield it from broad debate first.  
**Sources.** Radical Candor ×2 · evidence: research 1, assertion 1 · situations: design-review, 1on1-manager

> "You’re asking them to make decisions before they’ve had time to think things through. When do they get to just talk, brainstorm with you?" — Radical Candor, Be clear in your own mind

### D2.063 Give critics a real role early, and a graceful exit · `standard`

**Rule.** Invite smart critics and opponents into the problem as advisers, partners or stakeholders, before they publicly declare it hopeless, and give them a way to retreat with dignity.  
**Why it works.** Disempowered people complain because it's their only channel, and once they've gone public, consistency pressure locks them in. If accepting your invitation means admitting they're inadequate, identity defences shut it down; people push back hard against domination, while inclusion and a stake reduce stridency.  
**How.** Give real access and influence early; co-opt opponents by giving them a stake; leave face-saving exits.  
**Limits.** The role must be genuine. Some people are rebels by temperament and won't be satisfied.  
**For a Staff Engineer.** Bring the loudest skeptic of your proposal into the design work early, or ask the lead who opposed your design to own the compatibility layer.  
**Sources.** Difficult Conversations ×1; Power: Why Some People Have It and Others Don't ×1; The Hard Thing About Hard Things ×1 · evidence: assertion 2, research 1 · situations: conflict-with-peer, cross-team-alignment, design-review

> "Your invitation is more likely to be accepted if you offer the other person an appealing role in managing the problem." — Difficult Conversations, Make Them Your Partner in Figuring It Out

### D2.064 Ask senior people for advice · `standard`

**Rule.** Ask your boss and senior people for their advice ('what would you advise?') rather than their opinion; it builds a shared 'we' rather than making you look incompetent.  
**Why it works.** Giving advice puts people in a togetherness mindset and makes them feel like co-creators, merging their identity with the project; it signals you regard them highly, and askers are seen as more competent. That outweighs the fear of seeming dependent.  
**How.** Ask genuine questions about things they know and you couldn't look up, and use the input visibly; don't pay or over-reward it, which turns it into a transaction.  
**Limits.** Ethical and effective only as a genuine search for information; asking things they don't know or you could look up backfires.  
**For a Staff Engineer.** Pre-wiring a proposal with a VP or a skeptical director: 'What advice would you give me on getting this adopted?'; they are more likely to back the version they helped shape.  
**Tensions.** D2.065 (The Charisma Myth) recommends asking a skeptic for their opinion, while D2.064 says ask for advice, not opinions.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×3; YouTube: NewelOfKnowledge ×1 · evidence: research 4 · situations: written-proposal, cross-team-alignment, skip-level, 1on1-manager

> "requested consumer input must be framed as advice to the company, not as opinions about or expectations for the company." — Influence: The Psychology of Persuasion (New and Expanded), Asking for Advice Is Good Advice

### D2.065 Ask a skeptic for their opinion · `niche`

**Rule.** Win over an opponent by asking for a small favour, ideally their opinion, rather than doing favours for them.  
**Why it works.** Having helped you, they resolve the inconsistency by deciding they like you; an opinion costs nothing to give.  
**How.** Ask the skeptic for input on a specific part of your plan.  
**For a Staff Engineer.** Ask the staff engineer who opposed your RFC to review the failure-modes section.  
**Sources.** The Charisma Myth ×1 · evidence: anecdote 1 · situations: conflict-with-peer, design-review

> "Better still, ask them for something they can give without incurring any cost: their *opinion*." — The Charisma Myth, Make Them Rationalize in Your Favor

### D2.066 Build with 'yes, and' instead of rejecting · `core`

**Rule.** Respond to ideas, objections and criticism by acknowledging them and building with 'and', or offering a way around the problem, instead of negating with 'but' or a bare no.  
**Why it works.** 'But' erases what came before and makes the other side feel unheard, defensive and eager to prove their point; people defend their own ideas even against better ones. Acknowledge-then-add keeps it from becoming a contest, forces you to listen, and avoids killing ideas that look bad at first but are good.  
**How.** Restate their point, then add yours with 'and'; use 'what if we try...'; ask permission before sharing your view; when poking holes, propose a path around them; don't let debate become 'my idea vs your idea'.  
**Limits.** It requires setting your ego aside. Bad ideas still need to be recognised as bad; this is not a rule against negativity.  
**For a Staff Engineer.** When a reviewer says 'this design is too complex', reply 'yes, and the complexity buys us X; which part would you simplify first?'; 'what if we keep your queue approach and add idempotency keys?' gets further than 'that won't work'.  
**Sources.** YouTube: askvinh ×8; YouTube: JeffersonFisher ×5; Radical Candor ×2; Think Faster, Talk Smarter ×1 · evidence: assertion 12, first-hand 3, anecdote 1 · situations: design-review, receiving-criticism, pushback-from-senior, conflict-with-peer, meeting-facilitation

> "when you say yes but you negate their thought when you say yes an you're building on their thoughts" — YouTube: askvinh, JNdZYOqKc8A [00:00]

### D2.067 Invite criticism and stay firm on interests, not solutions · `standard`

**Rule.** Instead of defending your proposal, invite objections, address the practical obstacles to adoption, and when challenged restate the underlying interest rather than the specific solution.  
**Why it works.** Criticism reveals the other side's interests and real constraints; reworking the idea around them turns resistance into ingredients and gives ownership. Separating interests from means lets you stay firm without becoming positional. Ignoring adoption barriers seems insensitive and costs credibility.  
**How.** Ask 'what would stop you from adopting this?'; fold objections in; repeat the goal, not the design; accept that 'don't do this at all' may be right for the business and isn't personal.  
**For a Staff Engineer.** When your platform proposal is attacked in review, saying 'the goal is cutting deploy time in half; what would get us there for your team?' keeps the goal alive while the design changes.  
**Sources.** Getting to Yes ×2; The Software Engineer's Guidebook ×1; Think Faster, Talk Smarter ×1 · evidence: assertion 4 · situations: design-review, written-proposal, receiving-criticism, pushback-from-senior

> "When a proposal is challenged, don’t defend the proposal; rather explain again your underlying interests." — Getting to Yes, Question 8: Be persistent in pursuing your interests

### D2.068 Serve their goals first · `niche`

**Rule.** Give people mostly what they ask for, and slip in a smaller share of what you think they need.  
**Why it works.** Even as the expert you are a service provider; respecting what people want keeps them engaged and earns room to push what they need.  
**How.** Lead with their request, then add your recommendation.  
**Limits.** When what they want would cause harm, it is a hard no.  
**For a Staff Engineer.** When a product team asks for a quick API change, deliver it and attach the one hardening fix you think they need.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: cross-team-alignment

> "do about 80% of what they want to work on and 20% what I think they need to work on." — YouTube: JeffersonFisher, qeW8IeIJ--4 [50:37]

### D2.069 Frame an offer as a favour to you · `niche`

**Rule.** When offering someone an opportunity, frame their acceptance as helping you.  
**Why it works.** They receive the honour and also feel needed, which doubles the sense of being valued.  
**How.** Say 'you'd be doing me a favour if you took this on'.  
**For a Staff Engineer.** Asking a strong engineer to lead a working group, frame it as them helping you solve a problem you can't.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×1 · evidence: anecdote 1 · situations: giving-feedback, cross-team-alignment

> "he created the impression that by accepting this great honor I would be doing him a favor." — How to Win Friends and Influence People (updated 2022), 9 Make People Glad to Do What You Want

## 6. Reciprocity, appreciation and follow-through

_Giving first, recognising people sincerely and closing loops builds the goodwill you later draw on._

### D2.070 Give before you ask · `core`

**Rule.** Do genuine favours and offer something of value to people whose support you want, especially busy or senior people, before you need anything, without fuss or conditions.  
**Why it works.** Reciprocity is trained into everyone: unexpected help creates a strong urge to give back and people don't calculate exactly what they owe, so small help creates a general obligation. Requests for time cost the other person, and asking without giving can breed resentment; engagement is a deposit and requests are withdrawals. A gift given first implies equality, while a conditional reward is just a transaction. Saying 'no big deal' when thanked erases the debt and switches off reciprocity.  
**How.** Find out their goals and help early with what they're working on: comment thoughtfully on their work, share something useful, do a small favour, keep it low-key. Open meetings on their interest and let them raise your business. When thanked for a real favour, say 'happy to; I know you'd do the same'. Ask for reciprocation while a small favour is fresh.  
**Limits.** For small favours the urge to repay fades with time. If giving feels calculated it backfires badly, and indiscriminate giving loses its effect. Don't expect gratitude: people want to feel they earned success and can resent benefactors.  
**For a Staff Engineer.** Unblocking another team's review, fixing their on-call tooling issue or giving useful feedback on their RFC builds the goodwill you will draw on when you need their sign-off on your migration.  
**Tensions.** The 48 Laws of Power says people resent benefactors and don't feel grateful, which sits against Influence: The Psychology of Persuasion (New and Expanded)/Power: Why Some People Have It and Others Don't on the outsized pull of favours.  
**Sources.** The 48 Laws of Power ×7; Influence: The Psychology of Persuasion (New and Expanded) ×4; Power: Why Some People Have It and Others Don't ×1; YouTube: ALifeEngineered ×1; YouTube: JeffSu ×1; YouTube: askvinh ×1; How to Win Friends and Influence People (updated 2022) ×1; YouTube: NewelOfKnowledge ×1 · evidence: anecdote 8, research 3, assertion 3, first-hand 3 · situations: cross-team-alignment, networking, new-role

> "For those who owed him a favor, it made no difference whether they liked him or not; they felt a sense of obligation to repay him, and they did." — Influence: The Psychology of Persuasion (New and Expanded), The Rule Is Overpowering

### D2.071 Be a giver and easy to work with · `standard`

**Rule.** Enter interactions thinking about what you can offer, go slightly beyond what's owed, be low-maintenance, and stop investing in people who never reciprocate.  
**Why it works.** People are drawn to those who benefit them and avoid takers who only show up to extract something; fussy, controlling people create friction others avoid. Most people reciprocate, and gratitude deepens relationships, but expecting exact returns breeds disappointment.  
**How.** Look for small ways to help with time, attention and access; be patient, flexible and generous; overdeliver slightly and express appreciation.  
**Limits.** It must be sincere and pays off only consistently over time; some people take advantage.  
**For a Staff Engineer.** Review other teams' RFCs and answer questions in your area without keeping score; it's why they'll review your design quickly and back you later.  
**Sources.** YouTube: alexanderlyon ×6; YouTube: askvinh ×2; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: assertion 3, first-hand 3, anecdote 2, research 1 · situations: networking, cross-team-alignment

> "Real friends are givers. Friendship has to be a two-way street. In conversations and relationships, look for ways that you can be a benefit to others with your time, energy and attention." — YouTube: alexanderlyon, cfgVlx-0mnQ [08:05]

### D2.072 Make favours personal, unexpected and sentimental · `standard`

**Rule.** Make gifts and favours tailored to the person, occasional and emotionally meaningful, and meet unspoken preferences before being asked.  
**Why it works.** A personalised favour signals attention and creates more reciprocity than a generic one of equal value. Unexpected, infrequent gestures hit harder; routine giving is taken for granted. Sentiment matters more than cost. Unrequested attention feels like being truly seen. Generosity where harshness was expected softens resistance.  
**How.** Fit the favour to their current needs; keep it occasional; choose something with emotional meaning; notice and meet unspoken preferences; respond to expected conflict with generosity.  
**Limits.** Frequent giving blunts the effect, and anything resembling a bribe provokes resentment.  
**For a Staff Engineer.** Instead of generic swag, send the partner-team lead the benchmark script they mentioned wanting.  
**Sources.** The 48 Laws of Power ×4; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: anecdote 4, research 1 · situations: networking, cross-team-alignment

> "when the first gift is customized, and thereby personalized, to the recipient’s current needs or preferences." — Influence: The Psychology of Persuasion (New and Expanded), Personalization via Customization

### D2.073 When asking for support, offer value — not obligation · `standard`

**Rule.** Show the person what they gain, or let generous people display generosity; don't appeal to past favours, fairness or pity, and don't ask as a supplicant.  
**Why it works.** People are absorbed in their own needs; reminders of past help create obligation they resent. A clear future benefit motivates. For some powerful people, helping confirms their status, so a naked self-interest pitch puts them off. Offering something first makes a senior person feel they're dealing with a peer.  
**How.** Lead with the benefit to them. Read the person: with those who like to be seen as generous, ask in a way that lets them show it publicly. Bring something of value to a senior person before asking for sponsorship.  
**Limits.** Some people find naked self-interest appeals ugly — adapt to which kind of person they are.  
**For a Staff Engineer.** When asking a VP to sponsor your cross-org initiative, come with a concrete win for their org and a draft of what you'd do, not 'I helped your team last quarter'.  
**Sources.** The 48 Laws of Power ×3 · evidence: anecdote 2, assertion 1 · situations: promo-case, cross-team-alignment, skip-level

> "Instead, uncover something in your request, or in your alliance with him, that will benefit him, and emphasize it out of all proportion." — The 48 Laws of Power, LAW 13: When Asking for Help, Appeal to People's Self-Interest — Judgment / Interpretation

### D2.074 Give sincere, specific appreciation with no strings · `core`

**Rule.** Recognise people's specific strengths and contributions sincerely, senior people included, and never use praise as a lead-in to a request.  
**Why it works.** The craving to be appreciated is seldom fed, so whoever sincerely feeds it gains goodwill; high-status people get less genuine interest than you'd think. Flattery is detected and backfires, and praise followed by a request is felt as manipulation. Recognising strengths makes people proud and more willing to contribute; small specific gestures are remembered longer than competence.  
**How.** Describe the action, the feeling and the effect; name specific strengths; tell people you thought of them and value their opinion; leave a trail of small thanks; learn how each person gets their sense of importance. Don't pair praise with asks.  
**Limits.** Insincere flattery fails with discerning people; praise followed by a request becomes a transaction.  
**For a Staff Engineer.** Thank the SRE who stayed late on the incident by name in the postmortem, citing exactly what they did; thank a VP for unblocking you without attaching an ask.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×7; YouTube: JeffersonFisher ×2; Never Split the Difference ×1; YouTube: alexanderlyon ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 7, anecdote 4, first-hand 1 · situations: giving-feedback, cross-team-alignment, networking

> "The unvarnished truth is that almost all the people you meet feel themselves superior to you in some way, and a sure path to their hearts is to let them realize in some subtle way that you recognize their importance, and recognize it sincerely." — How to Win Friends and Influence People (updated 2022), 6 How to Make People Like You Instantly

### D2.075 Satisfy people's need to feel important · `standard`

**Rule.** Make people feel recognised: be genuinely impressed when they boast, grant importance to a stubborn gatekeeper, and get their name right.  
**Why it works.** The need for recognition is almost universal and whoever reliably meets it is valued. Bragging comes from insecurity; sincere grace makes people feel seen and they trust you. A gatekeeper digging in often gets importance from asserting authority; once it is granted they no longer need to win. Getting a hard name right signals rare respect.  
**How.** Respond to boasts with sincere interest; when someone digs in on authority, stop arguing and acknowledge their expertise; learn to pronounce difficult names.  
**Limits.** Recognition can create a demand larger than you want to meet; the appreciation must be meant.  
**For a Staff Engineer.** When a change-advisory-board owner blocks you on procedure, acknowledge their expertise in what has broken before, then ask what would satisfy them.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×2; The 48 Laws of Power ×1; YouTube: JeffersonFisher ×1 · evidence: anecdote 3, assertion 1 · situations: pushback-from-senior, conflict-with-peer, small-talk

> "But as soon as his importance was admitted and the argument stopped and he was permitted to expand his ego, he became a sympathetic and kindly human being." — How to Win Friends and Influence People (updated 2022), 1 You Can’t Win an Argument

### D2.076 Thank helpers specifically and close the loop · `standard`

**Rule.** Within days of being helped, thank people personally and visibly, saying what difference their help made, and save your own favours for those who show up for you.  
**Why it works.** Detailed appreciation makes people feel important and gives them a vested interest in your success, turning one-off helpers into supporters; recalling their past investment strengthens future support. People who were never thanked remember it and stop responding. Polite asks and an apology when you impose turn a last-minute request into goodwill.  
**How.** Circle back after help with an update and thanks; thank them publicly and to their manager; play up the effort or reputation they invested. Ask politely and apologise if you skip their queue. Before granting a favour, check how much the person has been there for you.  
**Limits.** Used as a shortcut to fake caring, insincerity is detected.  
**For a Staff Engineer.** After the infra team expedites your quota request, tell them how the launch went and thank them in the launch channel and to their manager; they become repeat supporters.  
**Sources.** The Charisma Myth ×2; How to Win Friends and Influence People (updated 2022) ×2; YouTube: JeffSu ×1; YouTube: GPlusAnimation ×1; The Staff Engineer's Path ×1 · evidence: assertion 3, first-hand 2, anecdote 2 · situations: networking, cross-team-alignment, promo-case, deadline-pressure

> "Give them as much credit as you can. Make them feel that they own your success and they will feel driven to help you continue to succeed." — The Charisma Myth, You Become a Magnet for Praise as Well as Envy

### D2.077 Follow up on what they told you · `standard`

**Rule.** Remember what people told you, do what you said you'd do after the conversation, and ask about it next time.  
**Why it works.** People judge whether you listened by what you do afterwards; when nothing happens they conclude you didn't. Most people are distracted and forgetful, so remembering a concern proves your interest was genuine, and follow-ups are by definition about what they want to talk about.  
**How.** Note key details after conversations; close the loop explicitly and act; open the next conversation by asking about them, mixing in your own statements.  
**Limits.** Only firing questions turns into an interrogation.  
**For a Staff Engineer.** After a team raises build-time pain, report back two weeks later on what you changed; ask a skip-level about the reorg concern they raised last month.  
**Sources.** YouTube: alexanderlyon ×6 · evidence: assertion 5, first-hand 1 · situations: cross-team-alignment, 1on1-manager, skip-level, networking

> "number one proof of good listening is the action you take after the" — YouTube: alexanderlyon, 6jeUWhn-7HU [05:05]

### D2.078 Follow up specifically after a meeting · `niche`

**Rule.** Within a day of an important interaction, send a short, specific, no-ask follow-up that frames what it meant.  
**Why it works.** A specific detail proves you listened and turns a transaction into a shared memory; giving first with no strings triggers reciprocity.  
**How.** Reference a concrete detail; offer help before asking for anything.  
**Limits.** Generic or transactional follow-ups ('I helped you, now help me') backfire.  
**For a Staff Engineer.** After a skip-level, send a two-line note referencing the problem they mentioned and a link that helps.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: askvinh ×1 · evidence: first-hand 1, assertion 1 · situations: networking, skip-level

> "Within 24 hours of meeting somebody new, send them a follow-up message." — YouTube: askvinh, YPnbERnTCkI [12:09]

### D2.079 Act on generous impulses right away · `niche`

**Rule.** When you feel like thanking or helping someone, do it immediately instead of postponing.  
**Why it works.** Generous impulses fade if postponed, and 'after this busy week' never comes; small spontaneous gestures cost little and are remembered.  
**How.** Send the appreciative message or make the call as soon as you think of it.  
**For a Staff Engineer.** When a junior's PR description impresses you, message them and their manager now, not at review time.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 1, assertion 1 · situations: networking, giving-feedback

> "And when you have them, the whole idea is just do it." — YouTube: JeffersonFisher, -vmapZxDk8E [50:27]

## 7. Credibility and trust

_People weigh the message by the messenger: honesty, scrupulous claims, admitted weaknesses and openness to being persuaded make your arguments land._

### D2.080 Build trust capital · `core`

**Rule.** People listen to you in proportion to how much they trust you; build a track record of being honest, fair, competent and caring, and stay open to being influenced yourself.  
**Why it works.** Trust comes from title, tenure, expertise, track record and visibility; positional power and demonstrated knowledge are distinct reasons to comply and stack. Repeated hits make you trustworthy enough that an unwelcome message still gets considered, and that reputation leads to roles with formal power. Mutual trust is non-zero-sum: two trustworthy people can influence each other far more than two dishonest ones. First impressions of honesty are hard to overturn.  
**How.** Keep commitments; be fair; be visibly right and caring repeatedly; show your expertise when making requests; establish honesty early; let others' good arguments move you; build a supportive network.  
**Limits.** Honesty displayed as a tactic turns into distrust if seen through.  
**For a Staff Engineer.** Months of accurate incident calls are what let you say 'this launch date is unsafe' and be heard; admitting a peer's point changed your design makes them more willing to accept your pushback next time.  
**Sources.** The Software Engineer's Guidebook ×1; YouTube: JeffersonFisher ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1; The 48 Laws of Power ×1; Difficult Conversations ×1; Getting to Yes ×1 · evidence: assertion 2, anecdote 2, first-hand 1, research 1 · situations: exec-update, new-role, pushback-from-senior, cross-team-alignment, conflict-with-peer

> "She defines trust as the sum of credibility, reliability, and authenticity; divided by the perception of self-interest." — The Software Engineer's Guidebook, Earn “trust capital”

### D2.081 Keep claims within your evidence · `core`

**Rule.** Never stretch, round up or exaggerate a claim beyond what your evidence supports, and earn credibility from concrete results you have lived, shared with humility.  
**Why it works.** Listeners notice when evidence doesn't support the claim; once they catch even a small falsehood or stretched statistic they discount everything else, and faked competence gets spotted. Credibility needs knowledge and track record, but without humility it repels; being a living example of your message is hard to argue with. Selling something subpar creates hesitation in you and a bad deal for them.  
**How.** Report statistics exactly and cite your sources; speak from what you've personally done; say 'we' not 'I'; say 'I don't know' rather than claim knowledge you lack; promise only what you can deliver. Judge others' claims by their evidence too.  
**Limits.** False humility works no better than bragging.  
**For a Staff Engineer.** Say 'p50 improved 18% in staging' rather than 'roughly 20% faster'; when arguing for a new incident process, cite the outage you personally led and what you measured.  
**Sources.** YouTube: alexanderlyon ×8; Radical Candor ×1; Difficult Conversations ×1 · evidence: assertion 4, anecdote 3, first-hand 3 · situations: presenting, exec-update, design-review, promo-case

> "Focus on your expertise and past accomplishments. Be humble and invoke a “we” not an “I” whenever possible. Bragging doesn’t work, but neither does false humility." — Radical Candor, Credibility

### D2.082 Volunteer weaknesses and risks, then your strongest point · `core`

**Rule.** Disclose genuine drawbacks, risks and alternatives before you're asked, then follow with the strength that outweighs them; never claim zero risk or perfection.  
**Why it works.** Admitting a drawback signals you describe reality rather than serve yourself, so later claims are believed, and the next favourable point is processed most deeply. Nobody trusts perfection: claims of total correctness or 'no risk' set off skepticism and get everything after them discounted. Decision-makers will ask about costs anyway, so volunteering them earns credit as a careful thinker.  
**How.** Open with the real weakness, then pivot to your best argument. Present options or upsides and downsides, then your recommendation. With risk or compliance reviewers, name realistic risks and a simple plan for each. When facts are against you, say so, then explain what actually matters.  
**Limits.** Works only when the negative comes first; don't open with a list of everything wrong. A staged concession used deceptively is manipulation.  
**For a Staff Engineer.** In a design proposal, state 'this adds a new dependency' up front, then show the latency win; in a launch review with security, list the three real risks and mitigations instead of saying the change is safe.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×4; YouTube: alexanderlyon ×3; YouTube: JeffersonFisher ×2; YouTube: theseriouscto ×1 · evidence: research 4, assertion 4, first-hand 1, anecdote 1 · situations: written-proposal, design-review, decision-request, exec-update, incident-postmortem, promo-case, 1on1-manager, being-blamed, presenting

> "Ward & Brenner (2006) confirmed that an acknowledge-a-negative strategy is effective only when the negative occurs first." — Influence: The Psychology of Persuasion (New and Expanded), Notes: Chapter 5: Authority

### D2.083 Earn trust through actions, never through traps or claims · `standard`

**Rule.** Build trust by what you consistently do; don't demand it, don't set traps to catch people, and don't make offers you won't keep.  
**Why it works.** People read your behaviour as your real message and believe actions over words. Being caught manoeuvring or springing a trap destroys trust far more than the point was worth. Lines like 'you have to trust me' read as guilt-based control. Empty phrases ('let me think about it', 'we should get together') claim goodwill with no follow-through and erode trust in your word.  
**How.** If you already know something, say so instead of trapping someone into a lie. Never ask for trust; let a track record earn it. Only make offers and promises you intend to follow through on; say no plainly rather than stall.  
**Limits.** Trap-setting is for genuinely adversarial settings, not ongoing working relationships.  
**For a Staff Engineer.** When you suspect a team misreported an incident timeline, show the data you have rather than letting them dig in; and never tell a peer team 'just trust me' on a migration — show the plan and the milestones you hit.  
**Sources.** YouTube: JeffersonFisher ×3; The 48 Laws of Power ×1; YouTube: alexanderlyon ×1 · evidence: assertion 4, anecdote 1 · situations: conflict-with-peer, incident-postmortem, cross-team-alignment, saying-no

> "yeah, I think a core tenant for me is behavior is a language." — YouTube: JeffersonFisher, ynZdw_p2KlY [38:22]

### D2.084 State your view as your view · `standard`

**Rule.** State conclusions clearly and concretely, but as your opinion rather than as fact, and genuinely ask for the other view.  
**Why it works.** The more absolute you sound, the more others resist; opinions stated as fact provoke 'says who?'. Owning the view invites consideration, keeps it two-way, and shows you're not threatened. Committing to a concrete position surfaces disagreement early instead of hiding it.  
**How.** Use 'I think' or 'my view is'; be clear enough to leave no room for interpretation; after sharing, ask for their view and be ready to reshape your story; commit to a position in writing rather than staying vague.  
**Limits.** Never fake uncertainty (or certainty) to manipulate.  
**For a Staff Engineer.** In a design doc, 'I recommend Postgres over Dynamo because...; I'd like to hear if I'm missing something' is both decisive and open.  
**Sources.** Crucial Conversations ×2; YouTube: NewelOfKnowledge ×2; Difficult Conversations ×1; Radical Candor ×1; YouTube: JeffersonFisher ×1; The Staff Engineer's Path ×1 · evidence: assertion 7, anecdote 1 · situations: design-review, written-proposal, conflict-with-peer, pushback-from-senior

> "Speaking in absolute and overstated terms does not increase your influence; it decreases it." — Crucial Conversations, Talk Tentatively

### D2.085 Change your mind for reasons, not pressure · `standard`

**Rule.** Hold strong opinions but be open to persuasion: yield only to reasons, never to anger or pressure, and when persuaded change openly and explain the logic.  
**Why it works.** Neither party can force the other to believe something; anger is not evidence. Yielding only to reasons keeps you credible and immune to pressure, and presenting your reasoning keeps a change from looking like a concession. Decisions are made with incomplete information, and people cling to decisions to avoid uncomfortable truths, confusing consistency with integrity.  
**How.** Form a clear position early to drive progress, then update it when new information appears. Say explicitly that you are open to being persuaded but you decide when. Watch for yourself and others locking in a decision just as reason starts to threaten it.  
**Limits.** Changing your mind can genuinely inconvenience people who built plans around your yes.  
**For a Staff Engineer.** In a design review, "I'm open to changing this if you can show the latency data, but not because the deadline is close" keeps the discussion on evidence; if the data convinces you, say so and why.  
**Sources.** Difficult Conversations ×1; Getting to Yes ×1; YouTube: ALifeEngineered ×1; YouTube: NewelOfKnowledge ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: assertion 2, first-hand 2, anecdote 1 · situations: design-review, pushback-from-senior, decision-request

> "I’m open to persuasion, but I’m not yet persuaded. And I’m the one who determines when I am." — Difficult Conversations, What Might Help (Colin’s Story)

### D2.086 Handle challenges to your expertise without defensiveness · `standard`

**Rule.** When your expertise is challenged in front of others, acknowledge the apparent contradiction instead of getting defensive or condescending.  
**Why it works.** Observers judge credibility by how you handle the challenge; defensiveness and jargon read as ego, while conceding what is valid makes your view more believable.  
**How.** Acknowledge the point plainly, explain without jargon, and stay calm.  
**For a Staff Engineer.** When a VP questions your estimate in a planning review, 'fair, that does look inconsistent with the last project; here's the difference' strengthens your standing.  
**Sources.** The Next Conversation ×1 · evidence: first-hand 1 · situations: pushback-from-senior, receiving-criticism, exec-update, design-review

> "He took my question as a challenge to his expertise, and he got defensive. His defensiveness, in turn, made his opinion look less believable." — The Next Conversation, Chapter 11 Defensiveness

### D2.087 Keep credibility inside your domain · `standard`

**Rule.** Expert credibility only carries weight where people see you as an expert; outside it, say your view is uninformed and defer to practitioners.  
**Why it works.** People defer to experts without fully understanding why, but only on topics where they trust that person's knowledge; confident opinions without direct experience add noise and cost credibility.  
**How.** Notice when you leave your hands-on area; say so plainly and cite trusted practitioners instead of predicting.  
**Limits.** Stretching authority into other areas gets you ignored and erodes trust in your core expertise.  
**For a Staff Engineer.** A backend Staff engineer weighing in on mobile UX should say 'outside my area, I'd defer to the mobile leads' to keep weight on the backend calls that matter.  
**Sources.** YouTube: ALifeEngineered ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 2 · situations: design-review, exec-update, cross-team-alignment

> "I'm not necessarily going to take their expert advice once it goes outside of their area of expertise." — YouTube: alexanderlyon, tsGFTnihtSg [03:02]

### D2.088 Use multiple, impartial experts · `standard`

**Rule.** Back recommendations with several independent experts, judge experts by what they gain from your agreement, and test your own view against disagreeing experts.  
**Why it works.** Agreement among multiple authorities reads as more reliable than one idiosyncratic opinion; impartial experts persuade more, and a conceded minor drawback can buy credibility for a bigger claim. A 'fact' three sources agree on can collapse with a fifth.  
**How.** Cite several independent sources; watch for small concessions used to sell big claims; seek out experts who disagree and don't trust your opinion until it has survived refutation.  
**Limits.** People with long-standing commitment to their current approach move only modestly even then.  
**For a Staff Engineer.** Citing benchmarks from three independent teams supports a database choice better than one vendor's whitepaper.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×2; YouTube: NewelOfKnowledge ×1 · evidence: research 2, assertion 1 · situations: written-proposal, design-review, decision-request

> "Audiences trust and follow the advice of a set of experts more than that of any one of them (Mannes, Soll, & Larrick, 2014)." — Influence: The Psychology of Persuasion (New and Expanded), Reader’s Report 5.3

### D2.089 Argue cleanly and probe others' fallacies · `standard`

**Rule.** Keep straw men, exaggeration and other fallacies out of your own case, and when someone uses one on you, such as a false either-or, ask a follow-up question that tests it.  
**Why it works.** Feeling righteous justifies dirty tactics, but each one increases resistance and damages relationships; fallacies hide missing evidence and smart listeners conclude you didn't prepare. A fallacy rarely survives one specific question, and most real situations have more than the two options an either-or framing offers.  
**How.** Check your argument for straw man, bandwagon, red herring, ad hominem, false either-or, slippery slope, false cause and hasty generalisation. When someone misrepresents you, restate what you actually said. Ask 'are those really the only two options?' or 'what would a third path look like?'.  
**Limits.** Some cause-effect chains are real; a slippery slope is a fallacy only when unsupported.  
**For a Staff Engineer.** When told 'either we rewrite or we live with the outage', ask what an incremental fix would look like; when a peer says 'so you want to rewrite everything', calmly restate the scoped proposal you made.  
**Sources.** YouTube: alexanderlyon ×5; Crucial Conversations ×1 · evidence: assertion 4, anecdote 2 · situations: design-review, conflict-with-peer, pushback-from-senior, decision-request, written-proposal

> "the harder we try and the more forceful and nasty our tactics, the greater the resistance we create, the worse the results, and the more battered our relationships." — Crucial Conversations, How Did We Get Like This?

### D2.090 Persuade without announcing it · `niche`

**Rule.** Don't announce that you're going to prove your point; offer your strongest arguments softly and leave the judgment to the listener.  
**Why it works.** Announcing proof implies you're smarter than the listener and arouses opposition before you start; deferential framing avoids high-pressure resistance and credits their judgment.  
**How.** Present evidence and questions rather than declaring you'll show they're wrong; introduce your best point with 'you may want to consider...'.  
**For a Staff Engineer.** Open a design debate with 'here's what the load test showed; you'll judge better than me, but the numbers suggest...' rather than 'let me prove why your approach fails'.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×2 · evidence: assertion 1, anecdote 1 · situations: design-review, pushback-from-senior, cross-team-alignment

> "Never begin by announcing, “I am going to prove so-and-so to you.” That’s bad. That’s tantamount to saying: “I am smarter than you are. I am going to tell you a thing or two and make you change your mind.”" — How to Win Friends and Influence People (updated 2022), 2 A Sure Way of Making Enemies—and How to Avoid It

### D2.091 Say plainly 'this is important to me' · `niche`

**Rule.** When you need someone to trust you on an unusual request, say explicitly that it matters to you.  
**Why it works.** Explicitly marking something as personally important is rare and taken seriously.  
**How.** Use the phrase sparingly for the asks that matter.  
**For a Staff Engineer.** Tell your manager 'this mentoring program is important to me' when asking for time to run it.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: 1on1-manager, decision-request

> "is a different higher caliber of communication." — YouTube: JeffersonFisher, -vmapZxDk8E [45:24]

### D2.092 What you say becomes who you are seen as · `niche`

**Rule.** Expect people to take what you write or say as your real view, even when they know you were asked to say it.  
**Why it works.** A statement of belief triggers an automatic assumption that the speaker means it, and how others see you then shapes how you see yourself.  
**How.** Be deliberate about positions you voice publicly, since they will stick to you.  
**For a Staff Engineer.** If you present a decision you argued against, people will attribute it to you; frame it as the group's decision.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: research 1 · situations: presenting, written-proposal

> "Unless there is strong evidence to the contrary, observers automatically assume someone who makes such a statement means it." — Influence: The Psychology of Persuasion (New and Expanded), The Magic Act

### D2.093 Change perceptions with surprising action · `niche`

**Rule.** To change how someone sees you, act in a way that contradicts what they expect.  
**Why it works.** A surprising action that breaks their stereotype persuades more than words.  
**How.** Identify what they expect from you and deliberately do the opposite in a visible way.  
**For a Staff Engineer.** If a product team sees platform as the 'department of no', proactively unblocking their launch does more than any reassurance.  
**Sources.** Getting to Yes: Negotiating Agreement Without Giving In ×1 · evidence: anecdote 1 · situations: conflict-with-peer, cross-team-alignment

> "Perhaps the best way to change someone’s perceptions is to send them a message different from what they expect." — Getting to Yes: Negotiating Agreement Without Giving In, Perception

## 8. Building the case: problem, their gain, evidence

_A persuasive proposal makes the problem felt, speaks in the other side's interests and standards, and proves itself with evidence and pilots._

### D2.094 Make the problem undeniable before the solution · `core`

**Rule.** Before recommending anything, make the audience feel the specific problem your idea solves, and spend most of your persuasive effort establishing it with facts.  
**Why it works.** The problem creates the motivation to adopt a solution; a recommendation without it has no pull, and if you underplay it listeners ask 'why?' and stay where they are. Naming a challenge or surprising fact first raises questions so the answer feels relevant and urgent. People commit to fixing problems they already acknowledge; organisations still succeeding are in denial, and data and impartial outside voices pierce optimism where an opinion can't.  
**How.** Open with the felt need: a pain point people have already voiced, a surprising fact, or metrics on the trend. Contrast what the system looks like now, what it must be doing to produce the bad result, and what it should look like. Bring outside voices if needed. Only then present the recommendation.  
**Limits.** Arguments from purity or elegance sound like personal preference rather than a shared problem. Treating a not-yet-crisis like a crisis with radical surgery triggers resistance.  
**For a Staff Engineer.** In a design doc or RFC, open with the incident data, the failed-deploy trend or the complaints teams already raised, and get agreement that it's a problem before showing the architecture you like.  
**Sources.** YouTube: alexanderlyon ×4; Think Faster, Talk Smarter ×1; The 48 Laws of Power ×1; Staff Engineer: Leadership Beyond the Management Track ×1; The Minto Pyramid Principle (3rd ed.) ×1; The First 90 Days ×1 · evidence: assertion 5, anecdote 3, first-hand 1 · situations: written-proposal, design-review, presenting, decision-request, exec-update

> "The reason they all talk about the problem first, is to create the motivation to adopt the solution." — YouTube: alexanderlyon, ofzSmLTPIdo [08:07]

### D2.095 Frame the ask as their gain · `core`

**Rule.** When asking for something, lead with what the other person gets and how your request serves their goals, spelled out simply and concretely, and push only for outcomes where both sides gain.  
**Why it works.** Everyone is mainly interested in their own wants and problems; requests framed around your needs meet friction, signal insecurity and make readers feel small. Every concession feels like a loss, but an ask aligned with their success is easy to give; people comply willingly when the action brings recognition, importance or gain, while threats breed resistance. A quantified benefit signals importance and gives them something to cite; enthusiasm for a cause fades, tangible self-interest secures commitment. One-sided proposals are manipulation and fail over time.  
**How.** Before the ask, list what they care about, predict their answer and understand the cost of their unsolved problem. Put their gain in the first lines, ideally in business numbers, and how it makes them look good. Make saying yes low-effort, scale the promised payoff to the cost you're asking, and when asking for investment show the with- and without-support paths side by side.  
**Limits.** If it slides into steering someone toward something that benefits only you, it is no longer legitimate. A side-by-side comparison is only as persuasive as its numbers are accurate.  
**For a Staff Engineer.** Asking a partner team to adopt your library or API works better framed as 'this removes your on-call pages for X and gives you a metric for your OKR' than 'we need adoption numbers for our roadmap'.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×6; YouTube: JeffSu ×3; YouTube: JeffersonFisher ×2; Power: Why Some People Have It and Others Don't ×1; YouTube: alexanderlyon ×1; The 48 Laws of Power ×1; Never Split the Difference ×1; The Staff Engineer's Path ×1; Getting to Yes ×1 · evidence: assertion 8, anecdote 6, first-hand 2, research 1 · situations: cross-team-alignment, decision-request, written-proposal, exec-update, 1on1-manager

> "So the only way on earth to influence other people is to talk about what *they* want and show them how to get it." — How to Win Friends and Influence People (updated 2022), 3 “He Who Can Do This Has the Whole World with Him. He Who Cannot Walks a Lonely Way”

### D2.096 Anchor on their standards, precedent and stated concerns · `core`

**Rule.** Base your proposal on standards, data, precedent and what the other side has already said, chosen or treats as fair, and yield only to principle, not pressure.  
**Why it works.** People want to stay consistent with their past statements, decisions and self-image, and are bound by their own rules; what their worldview deems fair (the market, experts, precedent, best practice) carries authority over them. Once they affirm a standard, your request becomes their principle and a yes feels like a foregone conclusion; shared evidence turns 'my opinion vs yours' into 'what the data shows' and lets them agree without losing face. Showing your plan serves their concern removes the opposition.  
**How.** Identify their reference points of fairness and authority; open with a question about a standard they can't say no to, or a shared principle, then show what it requires. Point to earlier decisions, policies or commitments your request follows from; when support wavers, remind them they chose it. Use data to push back and refuse to move without good reasons.  
**Limits.** Existing criteria may themselves be unjust and need challenging. Trying to convince colleagues their values are wrong backfires, and pointing out a gap between their actions and stated beliefs can read as a gotcha.  
**For a Staff Engineer.** Pointing out that the proposed rollout violates the reliability SLO the org itself adopted, or framing a launch-gate exception in the error-budget terms the SRE org already uses, persuades far more than arguing it's risky in your opinion.  
**Sources.** Getting to Yes ×3; Never Split the Difference ×2; Getting to Yes: Negotiating Agreement Without Giving In ×1; The Charisma Myth ×1; YouTube: JeffSu ×1; Difficult Conversations ×1; Radical Candor ×1; Think Faster, Talk Smarter ×1; YouTube: JeffersonFisher ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: assertion 5, anecdote 4, first-hand 3, research 1 · situations: saying-no, pushback-from-senior, scope-negotiation, decision-request, cross-team-alignment, written-proposal, conflict-with-peer

> "Few things facilitate a decision as much as precedent. Search for it." — Getting to Yes, Make their decision easy

### D2.097 Translate technical work into business risk and money · `core`

**Rule.** Frame tech debt, refactoring and architecture changes in terms executives decide on (money, delivery speed, reliability, risk and customer impact) tied to a concrete business pain.  
**Why it works.** Executives and product decide on cost, risk and value and are choosing between your investment and revenue features; they hear 'tech debt' as unnecessary delay and don't act on 'code smell', but do act on dollars, lost engineer hours and the risk of public disaster. Numbers in business units make an engineering concern comparable with other investments, and aspirational arguments collapse when someone asks what the business gets. Talking in risk also gives you leverage to push back on bad feature ideas.  
**How.** Avoid vocabulary like 'refactor'. Name the business capability, the expensive constraint it relieves and the evidence; measure time lost to workarounds and firefighting and convert it to money; show that fixing late costs far more; bring delivery time, outage and bug data into business decisions; use analogies like a maxed-out credit card. If there's no business pain, there's probably no case.  
**Limits.** If the business impact is much smaller than ongoing projects, fit the work around them or do it on the side; with no pain point there is probably no case for a large change. Overdone, quantification turns into testing every trivial variation and losing the bigger goal.  
**For a Staff Engineer.** Instead of 'we need to refactor the billing service', say 'each billing change costs 3x engineer-weeks and we had two revenue-impacting incidents last quarter'; when a VP asks what the rewrite buys, answer in fleet cost and Sev1s, not 'it's the right thing to do'.  
**Sources.** YouTube: theseriouscto ×10; The Software Engineer's Guidebook ×2; YouTube: ALifeEngineered ×2; The Manager's Path ×1; The Staff Engineer's Path ×1 · evidence: assertion 12, first-hand 3, anecdote 1 · situations: exec-update, written-proposal, decision-request, promo-case, design-review

> "Technical debt isn't a technical conversation. It's a financial one. Developers lose the argument every damn time because they try to talk about some code smell or architectural purity." — YouTube: theseriouscto, fvqD83ffMnw [08:05]

### D2.098 Prove it with a pilot or working example · `core`

**Rule.** When arguing stalls, or before trying to persuade everyone, pilot the change with one or two teams or build a working example, and let the results make the case.  
**Why it works.** A small trial is cheaper than an org-wide persuasion campaign; real data convinces the wider org and surfaces what people actually need to understand. Risk-averse stakeholders discount enthusiasm and dismiss abstract radical plans, while tangible results are the antidote to fear; a concrete better version makes people envision their own improved state, creating desire talk couldn't. A demand you disagree with can be accepted once as a bounded pilot, preserving the relationship while creating evidence.  
**How.** Pick a willing pilot team, support it closely, collect data, then design the org-wide messaging; with skeptics, get results first and present them as proof; build a demo or migrate one service and show the before/after.  
**Limits.** Don't pilot solutions that don't address an actual top bottleneck. Even after proof, deep fear may persist and stakeholders may attach conditions.  
**For a Staff Engineer.** Before proposing org-wide trunk-based development or a new deploy tool, run it with one team or service for a quarter and bring the deploy-frequency numbers to the eng staff meeting.  
**Sources.** YouTube: askvinh ×3; The Software Engineer's Guidebook ×1; Staff Engineer: Leadership Beyond the Management Track ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: first-hand 4, assertion 1, anecdote 1 · situations: cross-team-alignment, written-proposal, pushback-from-senior, design-review

> "It can be daunting to persuade a whole engineering organization to trial a CDE. But do you really need to do this? It can be much more efficient to trial a CDE solution on one or two teams, and gather feedback." — The Software Engineer's Guidebook, Cloud development environments

### D2.099 Lower the cost of saying yes · `core`

**Rule.** Make the change or request as easy as possible: do the extra work yourself, make the first step trivial, and package it ready to act on.  
**Why it works.** The key to convincing people is making it easy; friction and ambiguity stall adoption. A pre-scoped proposal fits straight into a backlog. Reducing the effort of a request raises the chance and speed of a response. Completing an easy first step creates a sense of commitment that carries people through heavier later steps.  
**How.** Have the pushing team automate, specify exactly what each team must do, and make the new way the default; package proposals with engineering and product work outlined; link people to the exact place to give input; make step one very easy to start and finish.  
**Limits.** If the new way only works by forcing teams through hoops, it won't stick. Make suggestions only once you understand the business, product and stakeholders.  
**For a Staff Engineer.** For a library deprecation, ship codemods and auto-generated PRs to each team instead of a wiki page asking them to migrate.  
**Sources.** The Staff Engineer's Path ×1; The Software Engineer's Guidebook ×1; YouTube: JeffSu ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: first-hand 2, assertion 1, research 1 · situations: cross-team-alignment, written-proposal

> "In general, lean toward having the team that’s pushing for the migration do as much extra work as possible, rather than relying on every other team to do more." — The Staff Engineer's Path, Make the work easier

### D2.100 Sell by solving a problem they already feel · `standard`

**Rule.** Treat persuasion as a skill worth doing well, and do it by helping people solve a problem they actually have rather than pushing your offering.  
**Why it works.** Most opportunities sit on the other side of getting a yes. Pitches feel sleazy when you lack belief, rapport or evidence, or push a solution onto something that isn't their problem. People resist being sold to but readily adopt what solves their own problems; they like to feel they are buying. Ideas absorbed gradually from someone who respects them get adopted.  
**How.** Build rapport and show evidence first; offer your solution only for a felt need. Build the relationship before you ask and never condescend. Don't reject 'selling' as beneath you.  
**Limits.** If the goal is bad or you sell without integrity, the persuasion is tainted.  
**For a Staff Engineer.** Rather than evangelising your new framework in every review, find the team currently in pain over the problem it solves and help them; adoption spreads from there.  
**Sources.** YouTube: alexanderlyon ×2; How to Win Friends and Influence People (updated 2022) ×1; The 48 Laws of Power ×1 · evidence: first-hand 2, assertion 1, anecdote 1 · situations: written-proposal, cross-team-alignment, interview

> "you're trying to shove a solution into what isn't yet a problem for them." — YouTube: alexanderlyon, n9CsQzZaxn0 [14:08]

### D2.101 Sell the same initiative differently to each stakeholder · `standard`

**Rule.** Keep one core message but frame it for each audience's priorities so every group sees what's in it for them.  
**Why it works.** People support changes that solve their own problems; a single abstract argument ('tech debt is bad') persuades few. Assuming 'this matters to me, so it should matter to you' fails; common ground with what they already care about works. Understanding what each stakeholder wants lets you predict their positions and avoid needless opposition.  
**How.** Find what matters most to each stakeholder and build around it. In multi-audience messages, address each group directly in turn. Mix logic, principles and emotion per person. Drop side initiatives that only provoke opposition to your main goal.  
**For a Staff Engineer.** Pitch a shared build-system migration as faster CI to product engineers, lower cost to the infra director and fewer flaky releases to the release manager — one plan, three framings.  
**Sources.** YouTube: alexanderlyon ×3; The Manager's Path ×1; Power: Why Some People Have It and Others Don't ×1; YouTube: askvinh ×1; The First 90 Days ×1 · evidence: assertion 4, anecdote 2, first-hand 1 · situations: cross-team-alignment, written-proposal, exec-update

> "I sold the idea by focusing on the different impact this would have on individual team members." — The Manager's Path, BEING A TECH LEAD (Caitie McCaffrey)

### D2.102 Fit the proposal to the company's current priorities and pace · `standard`

**Rule.** Tie proposals to what the company needs right now and to how it moves: frame cleanup as customer impact, and match incremental vs fully-planned framing to the org's pace.  
**Why it works.** Priorities shift with company stage; a proposal that ignores the current crisis or the always-on goals (staying alive, keeping the product working) looks out of touch. Product owners respond to customer needs, not hygiene. Fast orgs are repelled by two-year migrations; deliberate ones distrust proposals that haven't considered the whole plan.  
**How.** Link foundational work to user stories, upcoming features, bug reports or outage actions; check what the company is worried about this quarter; in fast orgs offer an incremental path with immediate value, in slow ones a complete plan.  
**For a Staff Engineer.** Pitch the build-system migration to a fast-moving org as 'week one cuts CI time 30%' with later phases optional, rather than a full two-year roadmap.  
**Sources.** The Staff Engineer's Path ×3 · evidence: assertion 3 · situations: written-proposal, scope-negotiation, cross-team-alignment

> "If you’re somewhere that moves like lightning, you’ll want an incremental path that shows value immediately. In a more deliberate environment, you’ll need to show that you’ve thought through the whole plan." — The Staff Engineer's Path, Fast change or deliberate change?

### D2.103 Use data on problem size and real incidents to fund prevention · `standard`

**Rule.** Win support for proactive work by showing data on the size of the problem, and use a real incident to turn 'we could fail' into 'we did fail'.  
**Why it works.** 'We've got a problem' leaves leaders unable to judge size; concrete data makes the case credible. Before a disaster, perceived likelihood and impact are low; a real outage gets an emotional response and makes the cost-versus-prevention trade-off obvious.  
**How.** Dig into data showing the scope of the problem before asking; after an incident, connect it explicitly to the investment you already believed in as an ROI story.  
**Limits.** Without data, even a correct argument may not land until something actually breaks.  
**For a Staff Engineer.** In the postmortem for a cascading failure, tie the action items to the load-shedding project you proposed last quarter, with the cost of the outage beside its price.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: first-hand 2 · situations: incident-postmortem, exec-update, decision-request

> "Now, for the things that I want to be proactive and I focus a lot on what data can I get so that I can make a credible case that will resonate with people." — YouTube: ALifeEngineered, _ToZs0OVAUs [15:12]

### D2.104 Make the status quo not an option · `standard`

**Rule.** Convince opponents that standing still isn't possible, so the debate shifts to what kind of change.  
**Why it works.** People who think resistance can preserve the status quo resist; once change looks inevitable, they compete to shape it.  
**How.** Show why the current state can't continue before discussing solutions.  
**For a Staff Engineer.** Show the end-of-life date for the current database version before debating which replacement to pick.  
**Sources.** The First 90 Days ×1 · evidence: assertion 1 · situations: cross-team-alignment, decision-request

> "Once people perceive that change is going to happen, the game often shifts from outright opposition to a competition to influence what sort of change will occur." — The First 90 Days, Understanding Pivotal People

### D2.105 Pose the hard problem before the solution · `standard`

**Rule.** When presenting your work or a proposal, state the hard problem and why it has stayed unsolved before revealing your solution.  
**Why it works.** Showing why a problem is hard raises its perceived difficulty, so the solution looks more valuable; experienced engineers instinctively try to solve a posed problem and, when they can't, credit whoever did. Solutions alone are often underwhelming.  
**How.** Describe the problem and the barriers; say you solved it; hold back the how unless asked.  
**For a Staff Engineer.** In a promo packet or demo, framing 'cross-region consistency without a global lock, which three teams had failed at' makes the solution land.  
**Sources.** YouTube: ALifeEngineered ×2; Think Faster, Talk Smarter ×1 · evidence: first-hand 2, anecdote 1 · situations: promo-case, presenting, written-proposal

> "if you give the problem but say, "Hey, I solved this problem." instead of saying how you solved the problem and I can't immediately come up with the solution, then automatically I'm thinking this guy's a pretty clever dude." — YouTube: ALifeEngineered, HotPesCSypw [00:00]

### D2.106 Back each point with distinct evidence, not insistence · `standard`

**Rule.** Support every point with concrete evidence right after you state it, and lengthen a case by stacking different pieces of evidence under one clear point rather than by repeating the point or pressing harder.  
**Why it works.** Assertions like 'you really need to do this' rarely persuade, and forcefulness doesn't read as articulate; like a lawyer, you must support every plank of the case. One claim backed by several distinct examples builds momentum, while bouncing between points scatters it and restating the same reason sounds long-winded.  
**How.** Keep the point and reason short; expect support to take most of your time; follow each claim with data, a case, a named company, a hypothetical or customer feedback.  
**For a Staff Engineer.** Arguing for a caching layer: one claim (latency is our top churn driver), then three distinct proofs (survey, support tickets, competitor benchmark), instead of repeating that it's critical.  
**Sources.** YouTube: alexanderlyon ×7 · evidence: assertion 7 · situations: design-review, decision-request, pushback-from-senior, presenting, written-proposal

> "each one of your points should have support behind it, not just your" — YouTube: alexanderlyon, Qe00Ldpq8wA [10:10]

### D2.107 Trust behaviour data over hypothetical answers · `niche`

**Rule.** Don't rely on what people say they would do in a hypothetical; prefer evidence of what they actually do.  
**Why it works.** People mispredict how messages will affect them, but decision-makers often trust self-reports more than experiments.  
**How.** Run a small experiment or look at actual usage before trusting survey answers.  
**For a Staff Engineer.** Back a developer-experience proposal with adoption data from a pilot rather than a survey of what engineers say they'd use.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: first-hand 1 · situations: written-proposal, decision-request

> "park officials weighted visitors’ subjective responses to hypothetical questions more heavily than our experimentally based empirical evidence" — Influence: The Psychology of Persuasion (New and Expanded), Notes: Chapter 4: Social Proof

## 9. Shaping the pitch: sequence, objections and the ask

_Start where the audience already stands, move them one step at a time, deal with objections before they harden, and end with an explicit ask._

### D2.108 End with one explicit, easy next step · `core`

**Rule.** Decide in advance the single action you want, state it explicitly (as the destination at the start and the ask at the end), and make it a clear, low-pressure invitation.  
**Why it works.** Audiences won't pick up hints; information alone gets heard and forgotten, and persuasion is defined by the shift in the audience. Convinced listeners often want to act but don't know how, so an easy step turns agreement into action before momentum fades; too many asks make people give up, and artificial pressure feels manipulative.  
**How.** Say up front how you want the conversation to end; design the whole talk toward one step that can be done on the spot; end every work talk with it, framed as an invitation.  
**Limits.** Don't use pressure, 'deal is off the table' framings or a huge commitment. Recapping all the main points tends to slow a persuasive talk.  
**For a Staff Engineer.** End an architecture presentation with 'can each team lead confirm a migration slot by Friday?' or 'I need a decision on X by Friday', not a summary slide or 'let me know your thoughts'.  
**Sources.** YouTube: alexanderlyon ×7; YouTube: JeffersonFisher ×1 · evidence: assertion 5, first-hand 3 · situations: presenting, decision-request, exec-update

> "to inform I almost always want them to take a next step" — YouTube: alexanderlyon, 85gg_pgij4I [08:04]

### D2.109 Start from ground they already accept · `standard`

**Rule.** If you expect resistance, open with a goal, belief or premise the audience already holds and build toward your claim step by step, introducing the contested part only after agreement.  
**Why it works.** If you jump ahead of listeners with a claim that doesn't match their sense of reality, they stop following; agreed premises carry them along. Opening with a desirable outcome gets agreement on the goal first, and a thesis framed as 'I believe what you believe' is hard to reject without rejecting their own commitments.  
**How.** List what the audience already believes; lead with the shared benefit or value; add one step at a time toward your claim.  
**For a Staff Engineer.** In a contentious review, open with 'we all want on-call to stop being miserable' or 'we all agree churn spiked after the last two outages' before introducing the ownership change or reliability freeze.  
**Sources.** YouTube: alexanderlyon ×2; Think Faster, Talk Smarter ×1 · evidence: assertion 2, anecdote 1 · situations: design-review, pushback-from-senior, presenting, cross-team-alignment, decision-request

> "you can't jump way out in front of them in some irrational way they just won't" — YouTube: alexanderlyon, tzD34XFnfsg [02:01]

### D2.110 Move people one step at a time · `standard`

**Rule.** Aim to move someone a step or two toward your view and get each step accepted before pitching the next.  
**Why it works.** Attitudes sit on a scale; a story from A to B lands only with people already at A. On topics people care about, the range they'll accept is narrow. Each accepted step becomes a new reference point.  
**How.** Pitch the first step only; set realistic goals; start with shared diagnosis, then options, then criteria; recognise your own hot buttons.  
**For a Staff Engineer.** Get agreement that the monolith's deploy times are a problem before you mention microservices.  
**Sources.** YouTube: alexanderlyon ×2; The Staff Engineer's Path ×1 · evidence: assertion 2, research 1 · situations: cross-team-alignment, design-review

> "A compelling story to take people on a journey from A to B will only work if they’re actually at A." — The Staff Engineer's Path, Work on your story

### D2.111 Keep proposals within what the org sees as reasonable · `standard`

**Rule.** Keep proposals current but within the range your organization currently considers reasonable; build standing before pushing unconventional ideas.  
**Why it works.** Ideas too far ahead of the audience fail to land and cost the author credibility; ambition works only inside what people accept. Standing makes people listen.  
**How.** Gauge what's thinkable now; stage radical ideas in steps; earn credibility before pushing the unconventional.  
**Limits.** Outdated ideas look ridiculous too; being too forward-thinking means no one understands you.  
**For a Staff Engineer.** Rather than proposing to rewrite everything in a new language, propose one bounded service as a trial.  
**Sources.** The 48 Laws of Power ×2; The Staff Engineer's Path ×1 · evidence: assertion 2, anecdote 1 · situations: written-proposal, design-review

> "Be aware of what your organization will accept, and don’t take on an unwinnable battle." — The Staff Engineer's Path, Be reasonable

### D2.112 Get objections on the table early · `standard`

**Rule.** Name the objections they're probably thinking, ask 'aside from that, anything else?', and say exactly which part of their reasoning doesn't make sense to you yet.  
**Why it works.** Voicing their unspoken concerns shows understanding and surfaces them quickly; asking for anything else gets the full list before you respond. Naming the specific gap, after acknowledging what does make sense, invites them to fill it instead of both sides restating whole positions.  
**How.** Open with 'You're probably worried about X.' Then 'Aside from that, anything else?' When stuck, acknowledge the parts that make sense and point to the one piece that doesn't.  
**For a Staff Engineer.** Presenting a controversial design, the Staff Engineer opens by naming the migration cost concern and asks what else worries reviewers before defending anything.  
**Sources.** YouTube: JeffersonFisher ×1; Difficult Conversations ×1 · evidence: assertion 1, anecdote 1 · situations: design-review, presenting, conflict-with-peer

> "Aside from that, aside from what you just said, anything else that I should know about?" — YouTube: JeffersonFisher, 9HFKnPiYxWQ [11:08]

### D2.113 Critique your ask before you make it · `standard`

**Rule.** Before asking for a decision, write down what the decision-maker's toughest critic would say, and get your argument critiqued.  
**Why it works.** Decision-makers are constrained by how they'll be criticized; rehearsing that criticism shows what they need to say yes. Spotting weaknesses early lets you fix them before the decision-maker finds them.  
**How.** List the strongest objections and how the decider would defend the choice; have a colleague attack your case, especially for resource asks.  
**For a Staff Engineer.** Before asking for two headcount for a platform team, have a peer play the finance-minded VP and poke holes in your ROI.  
**Sources.** Getting to Yes ×1; YouTube: JeffSu ×1 · evidence: assertion 2 · situations: decision-request, written-proposal, exec-update

> "Write out a sentence or two illustrating what the other side’s most powerful critic might say about the decision you are thinking of asking for." — Getting to Yes, Make their decision easy

### D2.114 Repeat your core message in varied words · `standard`

**Rule.** Focus on a few core themes and repeat them, varying the wording, until people echo them back.  
**Why it works.** Familiarity breeds liking and repetition makes claims feel true (fluency). Listeners are half-distracted, so a point said once is usually missed. Identical phrasing exposes the persuasion and provokes backlash.  
**How.** Pick one to three themes; restate them in each meeting and doc with different phrasing.  
**Limits.** Don't repeat everything or talk in circles. Repetition during unpleasant contact backfires, and the same effect makes misinformation stick.  
**For a Staff Engineer.** Restate the same two architecture principles in every design review and update until teams start citing them back.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×2; The First 90 Days ×1; YouTube: askvinh ×1 · evidence: research 3, anecdote 1 · situations: presenting, cross-team-alignment, exec-update

> "The art of effective communication is to repeat and elaborate core themes without sounding like a parrot." — The First 90 Days, Crafting Influence Strategies

### D2.115 Give a reason with every request · `standard`

**Rule.** Attach a 'because' to requests, and on complex issues draw the reason from the other person's own values.  
**Why it works.** People like reasons; 'because' triggers an autopilot rule to comply even when the reason is weak. A reason grounded in their worldview carries authority.  
**How.** Say 'Could you review this today, because the release cut is tomorrow?'.  
**Limits.** The hollow-reason effect is shown for small requests; it's not shown for larger ones.  
**For a Staff Engineer.** When asking another team to prioritise your fix, give the reason in their terms (their SLO), not just 'because we need it'.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1; Never Split the Difference ×1; Think Faster, Talk Smarter ×1 · evidence: research 3 · situations: cross-team-alignment, decision-request

> "Research studies have shown that people respond favorably to requests made in a reasonable tone of voice and followed with a “because” reason." — Never Split the Difference, RELIGION AS A REASON

### D2.116 Ask for help specifically and make it easy · `standard`

**Rule.** State your ask up front, name the specific strength you need, show what you've tried, and minimise the effort to help.  
**Why it works.** Vague 'can you help me?' hands people homework. Linking your need to their unique talent makes them more willing. Showing what you tried signals initiative and gives a starting point. Friction is the main reason cross-team asks stall. A specific request, even if declined, usually prompts a useful alternative.  
**How.** Name the person's relevant expertise, state what you need, list what you've done, and do the setup work so their contribution is quick.  
**For a Staff Engineer.** When you need a database expert from another org to review your schema, send the doc with the three specific questions and what you've ruled out, not 'got time to chat?'.  
**Sources.** YouTube: JeffSu ×3; YouTube: JeffersonFisher ×2 · evidence: assertion 3, first-hand 2 · situations: cross-team-alignment, networking

> "when you combine somebody's unique talent with your needs they're much more willing to help you" — YouTube: JeffersonFisher, -SkwjjeQoDk [00:00]

### D2.117 Inoculate against counterarguments · `niche`

**Rule.** Raise and refute weak versions of the counterarguments you expect before opponents make the strong ones.  
**Why it works.** Exposure to a refuted weak form builds resistance when the strong form arrives later.  
**How.** List the objections you'll face, address each briefly in your proposal or talk before others raise them.  
**For a Staff Engineer.** Add an 'alternatives considered' section that addresses the obvious objections before the review meeting.  
**Sources.** The First 90 Days ×1 · evidence: assertion 1 · situations: written-proposal, design-review

> "Presenting and decisively refuting weak forms of expected counterarguments immunizes audiences against the same arguments when they’re advanced in more potent forms." — The First 90 Days, Crafting Influence Strategies

### D2.118 When the room is against you, name it and anchor on a shared goal · `niche`

**Rule.** Facing a hostile room, say their opposition out loud, anchor on a specific common goal, then state why you must raise this.  
**Why it works.** People love to correct statements, so 'I know you're all against this' makes them insist internally they're not; a specific shared goal earns a first agreement.  
**How.** Name the opposition, get agreement on the shared goal, explain your reason.  
**Limits.** Saying 'don't take this the wrong way' guarantees they will.  
**For a Staff Engineer.** Presenting a deprecation to teams who depend on the old service: 'I know most of you don't want this migration. We all want fewer pages at 3am — here's why I'm raising it.'  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: assertion 1 · situations: presenting, pushback-from-senior, cross-team-alignment

> "So, you lead you lead with the I know you're all against me on this. >> Automatically, everybody's going to go, "No, we're not." in the in their head." — YouTube: JeffersonFisher, xzLNnK0k4F4 [14:14]

### D2.119 Don't drop your idea at the first sign of resistance · `niche`

**Rule.** When you sense resistance mid-pitch, slow down, finish the idea, and invite other views instead of abandoning it.  
**Why it works.** People over-weight the first raised eyebrow or shift in a chair, which may just be confusion or processing.  
**How.** Keep going calmly, complete the argument, then ask for perspectives.  
**For a Staff Engineer.** If a director frowns halfway through your migration proposal, finish the case and ask 'what concerns do you have?' rather than backpedalling.  
**Sources.** YouTube: askvinh ×1 · evidence: assertion 1 · situations: pushback-from-senior, design-review, decision-request

> "Once you commit to sharing an idea, commit to completing the idea." — YouTube: askvinh, 9Uzvqk4Q4LM [13:14]

### D2.120 Define your idea by contrast · `niche`

**Rule.** Make your idea stand out by setting it against the prevailing or opposing view: 'not X, but Y'.  
**Why it works.** People grasp what something means when it is set against what it is not; the first half sets a reference point and the second presents your idea as the improved alternative.  
**How.** Write one balanced sentence contrasting the status quo with your proposal.  
**For a Staff Engineer.** 'Not another platform team, but a paved road teams opt into.'  
**Sources.** The 48 Laws of Power ×1; YouTube: alexanderlyon ×1 · evidence: anecdote 2 · situations: presenting, written-proposal

> "the speaker's representing their idea is the new-and-improved way" — YouTube: alexanderlyon, qFRciL2P4s4 [16:19]

## 10. Stories, emotion and identity

_Decisions are made emotionally and justified logically, so carry data inside stories, show rather than tell, and speak to who people are._

### D2.121 Wrap the point in a specific story · `core`

**Rule.** To change how people think, tell a concrete story about a specific person, with a problem, tension and resolution, that leads to your point, instead of stacking facts or just telling them what to do.  
**Why it works.** A bare instruction rarely changes beliefs or behaviour; memory is episodic and fades to gist, so stories engage emotion and attention and are remembered far better than data points. Listeners see themselves in a story, while a big number registers in the head but rarely moves the heart; naming how people felt moves the message from head to heart. The opening narrative frames how everything after it is interpreted, and when perception lags reality, a crisp story grounded in facts lets people update.  
**How.** Pick one concrete experience that illustrates the consequence; put the key facts inside it with a clear problem, rising tension and resolution; use vivid language and say how people felt; invest in the opening framing; then land the point. When your team is undervalued, tell a simple concrete story about its actual assets.  
**Limits.** When time is short and a direct answer is needed, give the answer instead of a story.  
**For a Staff Engineer.** Open a reliability proposal or promo packet with the on-call engineer paged five times in one night or the outage caused by skipped canaries, with the numbers inside the story, rather than a list of metrics or a policy memo.  
**Tensions.** YouTube: askvinh notes a direct answer beats a story when time is short.  
**Sources.** YouTube: alexanderlyon ×5; YouTube: askvinh ×3; Think Faster, Talk Smarter ×1; The Minto Pyramid Principle (3rd ed.) ×1; The Hard Thing About Hard Things ×1; The 48 Laws of Power ×1 · evidence: first-hand 4, research 3, assertion 3, anecdote 2 · situations: presenting, written-proposal, exec-update, promo-case, cross-team-alignment

> "I believe that you only have influence when you're able to influence the way people think, the way people feel, the way people behave, and shift their beliefs." — YouTube: askvinh, PY-QiUZBFlw [02:02]

### D2.122 Pair each number with a human example · `standard`

**Rule.** Support each main point with both data and human material (a named, concrete example), alternate them rather than stacking statistics, and plan appeals to logic, emotion and credibility deliberately.  
**Why it works.** Pure logic informs but doesn't move; pure emotion inspires but prompts 'how big is this really?'. Specifics (a person, an action, a place) let listeners picture the situation, consecutive facts lose impact, and alternating keeps the message fresh. Different people are moved by different grounds, so covering data, principles and meaning removes reasons to say no; crediting sources builds credibility.  
**How.** For each key number add a short example of a real person in the situation; plan reason (data), emotion (stories, before/after) and credibility (experience, common ground); save the most striking item for the opener or close.  
**Limits.** Too many statistics in a row lose impact.  
**For a Staff Engineer.** In a promo packet or proposal, pair 'p99 latency fell 40%' with the specific customer escalation that stopped, or the chart with 'last Tuesday a support engineer spent four hours…'.  
**Sources.** YouTube: alexanderlyon ×9; YouTube: askvinh ×2; The First 90 Days (Updated and Expanded) ×1 · evidence: assertion 9, first-hand 3 · situations: presenting, written-proposal, promo-case, exec-update

> "Within each bucket, be sure you bounce back and forth between these two types of supporting materials." — YouTube: alexanderlyon, 7BgneOP6eDk [29:20]

### D2.123 Decisions are emotional — engage feelings, not just logic · `standard`

**Rule.** Address people's emotions, not only their reason, because the act of deciding is driven by feeling and logic follows.  
**Why it works.** People reason toward a choice with logic but the decision itself is governed by emotion; the fast emotional system shapes the slow logical one. An emotional, story-driven framing is more compelling than piling up charts. Moving emotions lowers resistance.  
**How.** Frame questions and proposals for the gut reaction first; show the concrete personal impact rather than abstract practicality.  
**For a Staff Engineer.** In an exec update on a risky dependency, a concrete scenario of a customer outage lands harder than a risk matrix.  
**Sources.** Never Split the Difference ×2; Think Faster, Talk Smarter ×1; The 48 Laws of Power ×1 · evidence: research 3, anecdote 1 · situations: exec-update, presenting, written-proposal

> "Emotion is a necessary element to decision making that we ignore at our own peril." — Never Split the Difference, NO SUCH THING AS FAIR

### D2.124 Teach through your own experience, not lectures · `standard`

**Rule.** To introduce an idea or correct someone, tell what you learned and struggled with (or make someone else the hero) instead of lecturing, so you embody the message.  
**Why it works.** Lecturing and repeating feel preachy and create resistance; 'you know what I've learned?' invites curiosity, and when the speaker embodies the message the audience believes it is achievable. Being the hero of your own story can feel assertive, and crediting someone else softens it. An indirect analogy lets people accept an uncomfortable conclusion before realising it is about them; lived experience gives credibility generated content cannot fake.  
**How.** Explain the idea through a story from your experience, including what went wrong, tied to the listener's situation; deliver uncomfortable messages through an analogy; keep a weekly log of real work moments to draw stories from.  
**For a Staff Engineer.** When a senior peer insists on a pattern that bit you before, say 'here's what I learned when we tried that on X'; when introducing a new RFC practice, tell the story of the project where skipping one cost you a quarter.  
**Sources.** YouTube: askvinh ×3; YouTube: alexanderlyon ×2; Radical Candor ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 3, anecdote 2, first-hand 2 · situations: conflict-with-peer, giving-feedback, pushback-from-senior, presenting, meeting-facilitation

> "Look for the stories that demonstrate that you are a living example of your message." — YouTube: alexanderlyon, weAvMF7ymz4 [06:04]

### D2.125 Bridge every story to the listener's situation, fast · `standard`

**Rule.** Explicitly state why a story matters to the listener and land that relevance within two or three minutes.  
**Why it works.** Listeners keep asking 'how is this relevant to me?'; they can't infer an unspoken point, so stories without one get a 'cool story' reaction and seem self-indulgent. Even statistics become interesting once relevant.  
**How.** Start with why it matters before the what and how. Close each story with a bridge line or question that invites listeners to see themselves in it. Check the link is logical.  
**Limits.** A link from story to lesson that doesn't make sense undermines the point.  
**For a Staff Engineer.** In an all-hands talk about migration lessons, tie each war story to 'this is what it means for your team's Q3 plan'.  
**Sources.** YouTube: askvinh ×7 · evidence: assertion 5, anecdote 1, first-hand 1 · situations: presenting, exec-update

> "If you just connected your story to that point, it creates more clarity in that" — YouTube: askvinh, 3QeIHVM4M3I [00:00]

### D2.126 Show it, don't explain it · `standard`

**Rule.** Make people experience an important point through a concrete story, image, metaphor, number, demo or prop instead of arguing it in plain words.  
**Why it works.** Images are processed more deeply and emotionally than language and leave little room for counter-argument; plain talk and tables invite debate and boredom, and having to explain puts you on the defensive. Something people see conveys the point instantly, and people remember what they participate in.  
**How.** Translate numbers into something concrete; use a sensory metaphor, a visual or a live demo; use the actual setting where possible; if you involve the audience physically, tie it directly to the point and keep it comfortable.  
**Limits.** A metaphor with the wrong emotional tenor works against you; awkward or random activities shift attention to discomfort. Symbols make people think more seriously rather than guarantee agreement.  
**For a Staff Engineer.** Run the slow build live in the review, or replay the failing request and show the flame graph, rather than describing the bottleneck.  
**Sources.** YouTube: alexanderlyon ×3; The 48 Laws of Power ×2; The Charisma Myth ×2; YouTube: askvinh ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: anecdote 7, research 1, assertion 1 · situations: presenting, design-review, exec-update, decision-request

> "Presidents rated as charismatic, such as Franklin Delano Roosevelt and Abraham Lincoln, used twice as many visual metaphors in their inaugural addresses as did those rated as noncharismatic." — The Charisma Myth, Get Graphic

### D2.127 Evoke their emotion, don't display yours · `standard`

**Rule.** To move people, acknowledge and evoke their feelings rather than expressing your own passion.  
**Why it works.** Your connection to a cause doesn't move people who are exhausted or threatened; acknowledging their state opens them up. What persuades is the listener's emotional response; visible speaker emotion often leaves them unmoved, and a matter-of-fact delivery can move more.  
**How.** Name what the audience is feeling; deliver the emotional material plainly and let them react.  
**Limits.** Aiming for anger is possible but not recommended.  
**For a Staff Engineer.** When asking a burnt-out team to take on another migration, start by acknowledging their on-call load, not by telling them how excited you are.  
**Sources.** Radical Candor ×1; YouTube: alexanderlyon ×1 · evidence: anecdote 1, first-hand 1 · situations: presenting, team-crisis, cross-team-alignment

> "The listener’s emotions, not the speaker’s" — Radical Candor, Emotion

### D2.128 Bring genuine enthusiasm and energy · `standard`

**Rule.** Deliver proposals with real enthusiasm and treat how you make people feel as part of what you deliver.  
**Why it works.** Visible excitement is contagious; lukewarm mentions don't create desire. Personal enthusiasm convinces more than a pitch. People remember how you made them feel more than facts; inspiration makes people want to learn and help.  
**How.** Say why you personally are excited; bring energy and encouragement deliberately; explain the process and leave time for questions when moving someone to commit.  
**For a Staff Engineer.** When recruiting engineers to your initiative, say what personally excites you about it rather than reciting the roadmap.  
**Sources.** YouTube: askvinh ×3; How to Win Friends and Influence People (updated 2022) ×1; An Elegant Puzzle ×1 · evidence: first-hand 3, anecdote 1, assertion 1 · situations: presenting, hiring

> "we often think that the only thing we have to offer the other person we're talking to is the information, the knowledge, or our technical abilities, you're wrong." — YouTube: askvinh, 8_-ZaOKBB9Y [25:09]

### D2.129 Frame around what is lost · `standard`

**Rule.** Frame proposals around the concrete loss of not acting, choosing words deliberately, since loss looms larger than equal gain.  
**Why it works.** Loss aversion: people take bigger risks to avoid a loss than to get an equal gain, and decision-makers weigh potential losses heavily, especially under uncertainty; small word choices like 'keep' vs 'not lose' change decisions.  
**How.** Spell out what the organisation concretely loses without the change; test alternative wordings.  
**Limits.** Highlighting risk or loss can also turn people away from a solution; the same fact stated as success can be more appealing.  
**For a Staff Engineer.** 'Without this investment we lose the ability to ship to EU customers' moves an exec more than 'this unlocks EU growth'.  
**Tensions.** Think Faster, Talk Smarter (Think Faster, Talk Smarter) says frame benefits as gains because loss framing can turn people off, against Influence: The Psychology of Persuasion (New and Expanded), Never Split the Difference, YouTube: NewelOfKnowledge.  
**Sources.** Never Split the Difference ×2; Influence: The Psychology of Persuasion (New and Expanded) ×1; YouTube: NewelOfKnowledge ×1; Think Faster, Talk Smarter ×1 · evidence: research 3, assertion 2 · situations: exec-update, decision-request, written-proposal

> "people are intensely motivated to make choices designed to avoid losing something of value—to a much greater extent than choices designed to obtain that thing." — Influence: The Psychology of Persuasion (New and Expanded), Scarcity: The Rule of the Few

### D2.130 Invoke the identity you share · `standard`

**Rule.** Frame goals and wins as 'we', place yourself inside the audience's in-group, and bring the shared team, mission or background to mind just before an ask or in an ongoing dispute.  
**Why it works.** People say yes most readily to someone they see as one of them: inside a shared identity, members blur self and other and give more trust, help and forgiveness. Commonalities create unity merely by being brought to mind, and the effect depends on how salient the identity is at that moment; loyalty to the 'we' gives a reason to change, while threats push people away and logic gets dismissed.  
**How.** Use 'we did it'; reference the shared team, mission or customer at the start of the conversation; frame recommendations as what you'd advise your own team; redefine the in-group to include you when an audience leans to an opponent.  
**Limits.** A family-style frame works only when believable given what they know about you; many shared-identity effects fail or are short-lived.  
**For a Staff Engineer.** Opening a cross-org ask with 'as fellow platform people…' or 'we're both on the hook for the reliability OKR' makes the request an in-group favour and can soften a turf war.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×6; YouTube: alexanderlyon ×2; Power: Why Some People Have It and Others Don't ×1 · evidence: anecdote 4, research 4, first-hand 1 · situations: cross-team-alignment, conflict-with-peer, presenting, team-crisis, networking

> "He doesn't inspire and motivate us by talking about how he did it. He talks genuinely about how we all did it." — YouTube: alexanderlyon, DtaBf3tSTlQ [22:18]

### D2.131 Give them a reputation to live up to · `standard`

**Rule.** Before a request or hard conversation, name a genuine positive quality or identity you know the person has and want them to show ('I know I can count on you', 'you care about doing this right').  
**Why it works.** Being credited with a trait ties identity to matching behaviour, so people act to live up to it, and a noun identity ('be a reviewer') motivates more than a verb. It also removes their fear of being judged as a bad person, so they don't spend the conversation defending their character. Positive recognition is rare, so it makes you stand out.  
**How.** Base the trait on something you have actually observed, say it specifically, then raise the issue or request; frame the request as an identity; let key people be first to hear it.  
**Limits.** Overdoing it weakens your position and ungrounded claims cost credibility. The noun-identity study was done on young children, so apply it to adults with care.  
**For a Staff Engineer.** 'You've always been the one who cares about backwards compatibility' can get a partner lead to honour the migration plan; 'I know you hold a high bar on reliability' lets a peer hear feedback about missed alerts without defending themselves.  
**Sources.** YouTube: JeffersonFisher ×8; YouTube: NewelOfKnowledge ×2; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: assertion 9, research 2 · situations: giving-feedback, conflict-with-peer, decision-request, cross-team-alignment

> "Sadat was successful because he got others to act in his interests by giving them a reputation to uphold." — Influence: The Psychology of Persuasion (New and Expanded), The Magic Act

### D2.132 Appeal to their self-image and reputation · `standard`

**Rule.** To change someone's behavior, appeal to the noble motive they want to see in themselves or to how their position looks to others, not to your own interest or feelings.  
**Why it works.** People like to see themselves as fair and unselfish and act on a good-sounding motive; ego-driven people care little about your feelings but a lot about their reputation, so invoking an outside audience lets them change course while saving face.  
**How.** Frame the ask around fairness, keeping their word, or protecting others; with a self-focused person, show how the change makes them look better.  
**Limits.** Nothing works with everyone.  
**For a Staff Engineer.** Moving a territorial tech lead is easier framed as 'this will make your team look great at the platform review' than 'this is blocking me'.  
**Sources.** YouTube: JeffersonFisher ×2; How to Win Friends and Influence People (updated 2022) ×1 · evidence: anecdote 1, first-hand 1, assertion 1 · situations: conflict-with-peer, pushback-from-senior, toxic-boss

> "But all of us, being idealists at heart, like to think of motives that sound good. So, in order to change people, appeal to the nobler motives." — How to Win Friends and Influence People (updated 2022), 10 An Appeal That Everybody Likes

### D2.133 Offer a cause people can believe in · `standard`

**Rule.** Give people a bold vision with a purpose beyond yourself, delivered with conviction — especially when they are under pressure or have an unmet need.  
**Why it works.** People can't tolerate long doubt and crave something solid; visible conviction reassures. Stress and felt needs create demand for someone to show the way.  
**How.** Name the problem people feel and a compelling solution; sell the vision, not yourself.  
**Limits.** It can inspire fanatical belief and disastrous decisions; a following that sees through an empty cause turns hostile.  
**For a Staff Engineer.** During a reliability crisis, a Staff engineer who names the problem and lays out a clear path gains followers fast; the same pitch in calm times gets less traction.  
**Sources.** The 48 Laws of Power ×1; The Charisma Myth ×1; YouTube: alexanderlyon ×1 · evidence: anecdote 2, research 1 · situations: team-crisis, presenting, cross-team-alignment

> "There are some problems, some unmet need in the followers' lives, and the charismatic leader comes along and offers a compelling the solution." — YouTube: alexanderlyon, kI5va5ptQgM [04:06]

### D2.134 Make a vision inspiring, with a path and a push · `standard`

**Rule.** Tie a vision to what people find meaningful, describe it vividly, pair the pull of the vision with clear push (goals, metrics), and give it a concrete path.  
**Why it works.** A goal states a target; a vision describes how it will feel and taps intrinsic motivation (contribution, growth, belonging, results). Motivation without a path can backfire into discouragement. Go-getters respond to inspiring futures, cautious people to clear expectations; fear alone is draining, so pair push with pull.  
**How.** Anchor the vision in people's motivators; add steps — engage the right people, plan, measure, adapt. Tune the mix of push and pull to people and situation.  
**Limits.** Wanting something badly without a path can be inversely correlated with achieving it.  
**For a Staff Engineer.** A technical vision doc should describe what engineering feels like in two years, and also list the milestones and metrics that get there.  
**Sources.** The First 90 Days ×2; The First 90 Days (Updated and Expanded) ×1; YouTube: JeffersonFisher ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 3, anecdote 1, research 1 · situations: written-proposal, presenting, team-crisis

> "Launching twelve rockets in ten years is a goal; putting a man on the moon and returning him safely to Earth by the end of the decade, as President John F. Kennedy put it, is a vision." — The First 90 Days, Articulate Your Vision

### D2.135 A shared threat briefly unites opposed groups · `niche`

**Rule.** Pointing to a common external threat makes opposed groups see each other as one.  
**Why it works.** A mutual adversary recasts both groups as one, automatically.  
**How.** Frame the shared threat (competitor, outage risk) when bringing rival teams together.  
**Limits.** Often doesn't work, and the effect is short-lived unless reinforced.  
**For a Staff Engineer.** Framing two feuding teams' migration around a looming compliance deadline can temporarily align them.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: research 1 · situations: conflict-with-peer, cross-team-alignment

> "traditionally opposed groups become united by a mutual enemy." — Influence: The Psychology of Persuasion (New and Expanded), What We Know About the Types of Connections That Lead to Feelings of Unity

## 11. Influence levers: social proof, commitment and choice framing

_Research-backed levers that shape yes: what peers do, what people have committed to, and how options and asks are framed._

### D2.136 Show that people like them already do it · `core`

**Rule.** Persuade with evidence that many similar peers already do what you propose, which can beat appeals to self-interest, and frame non-compliers as a small minority.  
**Why it works.** People judge correct action by what others do; similar others give the best evidence that an action is valid, feasible and acceptable, and seeing many do it removes doubt that the benefit is attainable. The more people seen acting, and the closer the relationship, the stronger the effect. Big absolute numbers can make a small rate look widespread, so naming the majority who comply turns social proof your way.  
**How.** Use examples from teams like theirs, not distant authorities; show 'many' rather than one; tell people how they compare with directly comparable peers; say 'most teams already do X', not 'too many teams don't'.  
**Limits.** Partial or fake social proof fools people; manufactured evidence is manipulation.  
**For a Staff Engineer.** To drive adoption of a new on-call practice, lead with 'eight of the twelve product teams already run it' and the sister teams' results rather than citing a Google SRE book.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×8 · evidence: research 8 · situations: cross-team-alignment, written-proposal

> "Employees are more likely to engage in information sharing if they see it modeled by fellow coworkers than by managers." — Influence: The Psychology of Persuasion (New and Expanded), Similarity: Peer-suasion

### D2.137 Social proof works best under uncertainty · `standard`

**Rule.** Expect people to follow others most when they are unsure or the situation is unfamiliar; to get something new adopted, make early adopters visible.  
**Why it works.** Uncertainty makes people look to others' actions to decide what's correct; newcomers and infrequent participants rely on it most, especially when surrounded only by similar others. People with confident, settled preferences largely ignore it.  
**How.** Use peer adoption for new or ambiguous choices; for experienced people with settled views, bring other evidence.  
**Limits.** Without objective cues, crowds can follow each other into absurd behaviour.  
**For a Staff Engineer.** Showcase early adopters when rolling out a new internal platform to teams that have never used one; don't expect it to sway veteran engineers with strong preferences.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×3 · evidence: research 2, anecdote 1 · situations: cross-team-alignment, new-role

> "In general, when we are unsure of ourselves, when the situation is unclear or ambiguous, when uncertainty reigns, we are most likely to accept the actions of others" — Influence: The Psychology of Persuasion (New and Expanded), Uncertainty: In Its Throes, Conformity Grows

### D2.138 Show momentum, not how common the problem is · `standard`

**Rule.** Use social proof that pulls the right way: show progress and growing adoption, match examples to the audience, and never complain about how many people do the wrong thing.  
**Why it works.** A lament about frequency normalises the behaviour. A rising minority signals where the majority is heading. People don't want to be the holdout when a progress chart heads to zero. A mismatched example implies a different decision process they then copy.  
**How.** Publish burn-down graphs; cite honest growth trends; pick examples from similar teams.  
**Limits.** A graph showing nobody is doing the work backfires; without honest growth evidence, rethink the idea.  
**For a Staff Engineer.** Post a weekly chart of services migrated, not 'only 12 of 80 teams have bothered'.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×3; The Staff Engineer's Path ×1 · evidence: research 2, first-hand 1, anecdote 1 · situations: cross-team-alignment, presenting

> "within the lament “Look at all the people who are doing this undesirable thing” lurks the undercutting message “Look at all the people who are doing it.”" — Influence: The Psychology of Persuasion (New and Expanded), The Big Mistake

### D2.139 Get commitments active, written and public · `core`

**Rule.** Ask people to write down and publicly state their commitments, freely chosen, and get respected people to commit visibly; recognise when commitment is used to lock you in.  
**Why it works.** Active, public, effortful and freely chosen acts are hard to deny, so people align self-image and behaviour with them; they live up to what they've put on paper and defend public stands to avoid looking inconsistent, and generate their own reasons that can outlast the original incentive. People follow respected others. External rewards weaken ownership.  
**How.** Have people write their own commitments and make them visible; let them choose freely; recruit respected people to commit publicly; avoid asks that clash with someone's values or prior commitments. Watch for low-ball moves where the original reason is withdrawn after you commit.  
**Limits.** Used deceptively (low-ball) it exploits people. Public stands harden people even when accuracy should beat consistency, and asking people to reverse themselves triggers resistance.  
**For a Staff Engineer.** Have each team lead write their migration date into the shared planning doc or tracker themselves during the meeting; it gets far more follow-through than a verbal 'we'll try'.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×9; The First 90 Days ×1 · evidence: research 8, anecdote 2 · situations: cross-team-alignment, meeting-facilitation, decision-request

> "they should be active, public, effortful, and freely chosen." — Influence: The Psychology of Persuasion (New and Expanded), Hearts and Minds

### D2.140 Get an explicit spoken yes, and treat hedges as no · `standard`

**Rule.** Turn instructions into direct questions ('Will you own this?') and wait for a spoken yes; treat 'you're right' or 'I'll try' as signs there is no real buy-in yet.  
**Why it works.** A small spoken yes makes the person responsible in their own eyes and becomes part of their self-image, so failing to act would feel inconsistent; research shows it sharply raises follow-through. 'You're right' ends talk without agreement and 'I'll try' hedges. But making an outside approval a gate on someone's important goal triggers reactance.  
**How.** End with 'Can you own the follow-up with security?' or 'Will you have this by Friday?' and pause for the answer; probe hedges by asking what would stop them and getting a date. Avoid making peers' important goals depend on your approval.  
**Limits.** Public commitment reduced pursuit only when the goal was important and a partner's approval was required.  
**For a Staff Engineer.** After an incident review, get each action-item owner to say 'yes, I've got it' aloud; when a lead says 'we'll try to migrate this quarter', ask what would stop them.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×4; Never Split the Difference ×1 · evidence: research 3, anecdote 1, assertion 1 · situations: incident-postmortem, meeting-facilitation, cross-team-alignment, decision-request

> "He told his receptionists to stop saying, “Please call us if you change your plans,” and to start asking, “Will you please call us if you change your plans?” and to wait for a response." — Influence: The Psychology of Persuasion (New and Expanded), Reader's Report 7.3

### D2.141 Commitment breeds consistency — use reasons and predictions · `standard`

**Rule.** Once people take a stand they feel pressure to act consistently with it; getting them to state their reasons or predict their behaviour strengthens follow-through.  
**Why it works.** People want to be and look consistent; it's socially rewarded and saves effort. Self-generated reasons said aloud become commitments. Predicting the socially desirable answer works as a commitment they then honour.  
**How.** After someone agrees, ask why they chose to. Ask 'will you be able to review this by Friday?' to get a prediction.  
**Limits.** Automatic consistency often makes people act against their interest when circumstances change.  
**For a Staff Engineer.** When a peer team agrees to adopt your API, ask them what made them choose it and write that down in the decision doc — they're more likely to follow through.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×3 · evidence: research 2, anecdote 1 · situations: cross-team-alignment, decision-request

> "this reader’s tactic was masterful because it didn’t simply commit customers to their choice; it also committed them to the reasons for their choice." — Influence: The Psychology of Persuasion (New and Expanded), Reader's Report 7.1

### D2.142 Start with a small, active yes · `standard`

**Rule.** Begin with a small, easy request or agreement to make a larger related ask feel like the consistent next step — and watch for this being done to you.  
**Why it works.** A small active step changes how people see themselves, which generalises to bigger asks. Once someone says no, pride holds them to it; a chain of yeses builds momentum. A small enough ask gets past resistance.  
**How.** Ask for a tiny first commitment (a pilot, a review of one doc). Get early agreement on shared facts before the contentious part. Be careful agreeing to trivial requests yourself.  
**For a Staff Engineer.** Ask a skeptical team to try your tool on one service for a sprint before proposing org-wide adoption.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×3; YouTube: NewelOfKnowledge ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: research 3, assertion 1, anecdote 1 · situations: cross-team-alignment, decision-request

> "Burger and Caldwell (2003) show how even trivial commitments can lead to self-concept change." — Influence: The Psychology of Persuasion (New and Expanded), Notes: Chapter 7: Commitment and Consistency

### D2.143 Put the commitment in front of people when they act · `standard`

**Rule.** Remind people of commitments and values at the moment of action, or build the cue into the workflow, rather than relying on memory.  
**Why it works.** Good intentions fail mainly because competing details crowd the commitment out of mind; a reminder restores it. Recalling past consistent actions strengthens the related identity. Cues at the point of action and automation don't depend on anyone remembering.  
**How.** Place reminders, checklists or automation where the behaviour happens. Ask people to recall times they acted on the value.  
**For a Staff Engineer.** Instead of reminding teams in Slack about the review checklist, put it in the PR template or a CI check.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×2; The Staff Engineer's Path ×1 · evidence: research 2, anecdote 1 · situations: cross-team-alignment

> "Even better, have an automated system do the right thing so humans don’t have to." — The Staff Engineer's Path, Robots and reminders

### D2.144 Offer a few shaped options · `standard`

**Rule.** Give decision-makers two or three shaped options rather than an open question or a long list, frame decisions as reversible experiments, and recognise when someone narrows your choices.  
**Why it works.** Choice overload leads to inaction (six options sold ten times more than twenty in the jam study); a narrow range comforts and hides what was left out. People who feel they choose feel in control and own the outcome. Win-lose framings stall while broader issue sets enable trades, and seeing a choice as reversible reduces fear of getting it wrong.  
**How.** Narrow to two or three options before asking; narrow the issue to avoid precedent fears or broaden it to enable trades; call it a trial with a review date. When given options, ask what was left out.  
**Limits.** Limiting others' options can also limit what you learn; options rigged so every choice serves only you is manipulation.  
**For a Staff Engineer.** Ask your VP to pick between two costed staffing plans or two vendors with a recommendation, rather than 'what should we do?' or a ten-row comparison; propose a new review process as a one-quarter experiment.  
**Sources.** The 48 Laws of Power ×2; YouTube: NewelOfKnowledge ×2; The First 90 Days ×1 · evidence: assertion 3, anecdote 1, research 1 · situations: decision-request, exec-update, scope-negotiation

> "If you’re asking someone to support something that could be seen as setting an undesirable precedent, it might best be framed as a highly circumscribed, isolated situation independent of other decisions." — The First 90 Days, Crafting Influence Strategies

### D2.145 Make your key consideration salient at decision time · `standard`

**Rule.** Draw attention, at the moment of decision, to the genuine factor you most want weighed; busy people decide on whatever is most prominent and treat what they focus on as important.  
**Why it works.** Under overload people fall back on one usually-reliable cue, and known facts drop out when other considerations compete; people automatically assume that what holds their attention deserves it, so a focused attribute gets more weight.  
**How.** Lead with the criterion that favours your case; restate the key fact at the decision point; avoid under-positioning valuable work; notice when others steer attention this way.  
**Limits.** Experts judge on features, not cues; fabricated cues become exploitation and invite retaliation.  
**For a Staff Engineer.** Put the one-line reliability risk at the top of the steering committee's decision slide; in a build-vs-buy review, notice whether the room is opening on licence cost or time-to-market.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×4 · evidence: assertion 2, research 2 · situations: decision-request, exec-update, design-review

> "The thing most likely to guide a person’s behavioral decisions isn’t the most potent or instructive aspect of the whole situation; instead, it’s the one that is most prominent in consciousness at the time of decision." — Influence: The Psychology of Persuasion (New and Expanded), ROMANTIC PARTNERSHIPS

### D2.146 Ask no-oriented questions · `standard`

**Rule.** Phrase requests and de-escalating questions so the cooperative answer is 'no' ('Would it be unreasonable to...?', 'Are you against...?').  
**Why it works.** People feel safer saying no than yes, and yes-seeking reads as a trap; a no-oriented question lets them agree while feeling in control, and framing the request as reasonable makes refusing it look unreasonable. Working out the double negative forces a pause that breaks momentum, and a one-line no-question to someone who's gone silent triggers loss aversion and gets a reply.  
**How.** Turn 'Can you...?' into 'Would it be unreasonable to...?' or 'Are you against trying X?'. For ghosting, send 'Have you given up on this project?'. Instead of 'Can you calm down?', ask 'Is it unreasonable to talk about this without raised voices?'.  
**Limits.** Positive versions ('Is it reasonable to...?') invite a 'no' that works against you. Institutions may resist adopting it even when it performs better.  
**For a Staff Engineer.** To unstick a stalled cross-team request, message the other lead 'Would it be unreasonable to add us as reviewers on schema changes?' or 'Is it a bad idea to put this on next sprint?'.  
**Sources.** YouTube: JeffersonFisher ×11; Never Split the Difference ×3 · evidence: assertion 7, anecdote 4, first-hand 3 · situations: cross-team-alignment, decision-request, conflict-with-peer, team-crisis

> "You're asking questions that sound so reasonable that to not agree with you would make the other person look unreasonable." — YouTube: JeffersonFisher, K3-N5PwGpcI [14:13]

### D2.147 Ask lightly: 'What's the chance...?' · `standard`

**Rule.** Make routine asks in a playful, low-pressure form like 'What's the chance you could...?' that invites the other person to be the hero, and treat it as a real question they can refuse.  
**Why it works.** Indirect, non-demanding phrasing is easy to say and hear; people like giving more than expected when cast as helper, and even a no leaves warmth. An order ('I'll need you to') removes choice and turns a fair boundary into a power struggle. If you don't ask, you don't get.  
**How.** Ask often, lightly. Use it to get past stalemates. If refused, respect a reasonable boundary.  
**Limits.** The follow-up 'So you're telling me you're powerless?' adds pressure and can feel manipulative or aggressive; use it only lightly, if at all.  
**For a Staff Engineer.** Ask another team's lead 'what's the chance you could look at our PR this week?' rather than escalating or demanding.  
**Sources.** YouTube: JeffersonFisher ×9 · evidence: first-hand 6, anecdote 2, assertion 1 · situations: cross-team-alignment, decision-request

> "You may not get exactly what you want, but you're creating a playful, open connection with someone." — YouTube: JeffersonFisher, 3eeKboL2Fn4 [23:17]

### D2.148 Order matters: the contrast effect · `niche`

**Rule.** People judge each item against what they saw just before, so sequence what you present deliberately.  
**Why it works.** Perceptual contrast: after a large option, the next seems smaller than it is, without anyone noticing the structure.  
**How.** Present the larger scope or cost before the one you recommend; watch for the trick when others use it.  
**Limits.** Reversing the order works against you.  
**For a Staff Engineer.** Show the full rewrite estimate before your incremental plan so the plan's cost reads as modest.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×2 · evidence: research 1, assertion 1 · situations: decision-request, scope-negotiation, comp-negotiation

> "the same thing—in this instance, room-temperature water—can be made to seem very different depending on the nature of the event preceding it." — Influence: The Psychology of Persuasion (New and Expanded), Jujitsu

### D2.149 Use honest scarcity · `niche`

**Rule.** Emphasise what is genuinely unique about your offer and what would be lost by missing it; never invent scarcity.  
**Why it works.** Scarcity applies to unique features and combinations, not just counts, so honest uniqueness carries the value boost without deception.  
**How.** Name the distinctive feature and the cost of passing it up.  
**Limits.** False limited-number claims are deceptive.  
**For a Staff Engineer.** When pitching a platform investment, explain that this is the only window before the vendor contract renews.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: assertion 1 · situations: written-proposal, decision-request

> "First, identify a feature of your product or service that is unique or so uncommon that it can’t be obtained elsewhere at the same price or at all." — Influence: The Psychology of Persuasion (New and Expanded), Limited Numbers

### D2.150 Exclusive information persuades more · `niche`

**Rule.** Information people believe is exclusive or not generally available is valued and acted on more than the same information shared widely.  
**Why it works.** Scarcity applies to messages as well as goods: limited access makes people want a message more and view it more favourably, sometimes before they have even heard it.  
**How.** When information genuinely is new or not widely known, say so ('this hasn't been shared broadly yet'). Recognise the same effect when someone frames their pitch to you as insider information.  
**Limits.** Only works honestly when the exclusivity is real.  
**For a Staff Engineer.** When briefing a VP on a finding from your investigation that no one else has yet, note that it's fresh — it gets more attention than the same point buried in a broadcast doc.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×2 · evidence: research 2 · situations: exec-update, 1on1-manager

> "we will find a piece of information more persuasive if we think that we can’t get it elsewhere." — Influence: The Psychology of Persuasion (New and Expanded), Censorship

### D2.151 Let evidence appear incidentally · `niche`

**Rule.** Information persuades more when people don't think it is meant to persuade them.  
**Why it works.** Overt persuasion triggers resistance; information met in a non-persuasive context is taken at face value.  
**How.** Let evidence of demand or success surface naturally (in a status update, a demo) rather than as a pitch.  
**For a Staff Engineer.** Mentioning in a weekly update that three teams already adopted your tool persuades more than a dedicated pitch deck.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: research 1 · situations: exec-update, cross-team-alignment

> "people are more likely to be persuaded by information, including social-proof information, when they think it is not intended to persuade them" — Influence: The Psychology of Persuasion (New and Expanded), People Power

### D2.152 Link yourself to things your audience already likes · `niche`

**Rule.** Associate yourself and your proposals with things your audience already feels good about, because feelings transfer by association.  
**Why it works.** Feelings toward one thing spill over to whatever is repeatedly paired with it, mostly unnoticed, even when the link isn't logical.  
**How.** Connect your proposal to an initiative or success the audience values.  
**Limits.** Only works for people whose history with the linked thing is positive.  
**For a Staff Engineer.** Present your tooling project as an extension of last year's well-loved CI speedup.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: research 1 · situations: written-proposal, exec-update

> "An innocent association with either bad things or good things will influence how people feel about us." — Influence: The Psychology of Persuasion (New and Expanded), Conditioning and Association

### D2.153 Make asks over food · `niche`

**Rule.** Bring snacks to buy-in meetings and make important asks during or after a shared meal.  
**Why it works.** Good feeling from food attaches to ideas and people encountered at the same time; reciprocity makes participants more inclined to back your ideas.  
**How.** Schedule key asks over lunch; bring coffee to meetings where you need support.  
**Limits.** It can look try-hard; unpleasant surroundings reverse the effect.  
**For a Staff Engineer.** Pitch the cross-team on-call rotation over a team lunch rather than in a cold calendar slot.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1; YouTube: JeffSu ×1 · evidence: research 1, first-hand 1 · situations: meeting-facilitation, decision-request

> "he found that his subjects become fonder of the people and things they experienced while they were eating." — Influence: The Psychology of Persuasion (New and Expanded), Conditioning and Association

### D2.154 Let a peer's experience carry your point in a group · `niche`

**Rule.** In a group, draw out one person's experience that supports your position, let it set the theme, and keep returning to it.  
**Why it works.** A peer's lived experience voiced in front of others persuades better than your own assertion and gets others relating to it.  
**How.** Ask a specific person to share their relevant experience; reference that theme repeatedly.  
**For a Staff Engineer.** In a planning meeting, ask the engineer who was paged three times last week to describe it before you propose the reliability sprint.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: meeting-facilitation, cross-team-alignment

> "you kind of get to use that person as a as a voice almost as a megaphone to influence the other people's opinion" — YouTube: JeffersonFisher, GNMJTmayIQo [29:19]

## 12. Coalitions, skeptics and the long game

_Real organisational persuasion happens across many conversations: sequence allies, use trusted messengers, run a fair process, and know when to persist or stop._

### D2.155 Sequence coalition building · `core`

**Rule.** Secure the right ally first, use 1:1s to learn and shape positions and convert fence-sitters, then lock in commitment in the group.  
**Why it works.** Each respected ally makes the next easier; prominent early supporters make later invitations flattering. Writing scales but targeted conversations convert the undecided. Different reasons for neutrality need different levers. Bruised skeptics stop undermining when their earlier work is used and credited. Articulate people shape what others think.  
**How.** Circulate a written proposal, then talk 1:1 with those on the fence and update; trade with the indifferent, educate the undecided, show momentum to fence-sitters; credit skeptics' prior work; keep expressive people on side.  
**For a Staff Engineer.** Before the architecture council, get the most respected principal on board, meet each undecided lead 1:1, then use the council only to confirm.  
**Sources.** The First 90 Days ×2; Power: Why Some People Have It and Others Don't ×1; The Software Engineer's Guidebook ×1; The Staff Engineer's Path ×1; The 48 Laws of Power ×1 · evidence: anecdote 4, assertion 2 · situations: cross-team-alignment, written-proposal, decision-request

> "But the participants in a serious negotiation often aren’t willing to make their final concessions and commitments unless they’re sitting face-to-face with others, and that is when group meetings are particularly effective." — The First 90 Days, Crafting Influence Strategies

### D2.156 Expect minds to move over many conversations · `core`

**Rule.** Don't try to convert someone in one exchange; make the first conversation about understanding, and expect to move them a few notches over repeated, respectful conversations.  
**Why it works.** Trying to convert someone triggers resistance and stops listening; people defend ideas like territory and don't drop beliefs in two sentences, least of all when belittled. Once someone has emptied out, the emotion burns off and they become receptive, and repeated low-threat contact lets them move while staying free to choose.  
**How.** Set the goal as understanding plus a small shift; listen without trying to fix or persuade in the moment; leave a real choice; return to the topic over weeks or months; never belittle.  
**Limits.** Listeners may simply not be convinced. A quick put-down ('How could you possibly think that?') never changes a mind.  
**For a Staff Engineer.** Shifting an org off a legacy framework or platform is a months-long series of conversations with each holdout, not one decisive RFC debate; treat the first meeting as listening.  
**Sources.** YouTube: JeffersonFisher ×6; Difficult Conversations ×1; YouTube: alexanderlyon ×1 · evidence: assertion 6, first-hand 2 · situations: cross-team-alignment, pushback-from-senior, conflict-with-peer, written-proposal

> "It's typically it it might take conversation after conversation over 6 months or a year before you can change somebody's mind." — YouTube: JeffersonFisher, fHyrJQ2vnyk [15:09]

### D2.157 Win key skeptics by hearing them first, and persisting politely · `standard`

**Rule.** Let an important skeptic speak first and fully, agree with valid concerns, ask what it would take, then reframe, and keep engaging politely over several conversations rather than arguing bluntly or writing them off.  
**Why it works.** People who feel ignored resist, and aggrieved people become receptive only after they feel heard; calm acceptance de-escalates, and asking for conditions turns a rejection into a concrete commitment. Buy-in for big change rarely happens in one conversation; politeness carries care and persistence carries the challenge, which works where open confrontation is uncomfortable.  
**How.** Let them go first; acknowledge what's right; ask 'what would it take for you to give this a chance?'; reframe weaknesses as the reason the opportunity exists; keep returning to the conversation respectfully until they join.  
**For a Staff Engineer.** When a principal engineer threatens to block your RFC, meet them one-on-one, let them lay out every objection, ask what evidence would earn a trial, and follow up across several 1:1s; writing them off creates a permanent opponent.  
**Sources.** The Hard Thing About Hard Things ×2; YouTube: askvinh ×2; The Charisma Myth ×1; Radical Candor ×1 · evidence: first-hand 6 · situations: pushback-from-senior, design-review, cross-team-alignment

> "I listened very carefully and replied, “I agree with every single one of those issues. However, Mark Cranney is a sales savant." — The Hard Thing About Hard Things, TAKE CARE OF THE PEOPLE, THE PRODUCTS, AND THE PROFITS—IN THAT ORDER

### D2.158 Pre-wire executive presentations · `standard`

**Rule.** Before presenting to executives, get feedback from peers, stakeholders and one attending executive so nothing surprises the room.  
**Why it works.** Aligning stakeholders beforehand removes surprises; peers who have presented to these execs know what works. An early draft to an attending exec surfaces their preferences and objections and makes them a co-owner. The person who invited you knows the audience and is motivated because your talk reflects on them.  
**How.** Circulate the doc to peers and stakeholders; send an early draft to one attending exec and ask what to change; ask the inviter or team lead for audience intelligence and draft review.  
**For a Staff Engineer.** Send your platform-strategy doc to the VP's chief of staff and one director a week before the staff meeting, and fold in their objections.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2; YouTube: alexanderlyon ×1 · evidence: assertion 2, first-hand 1 · situations: exec-update, presenting, decision-request

> "send an early draft to an executive attending the meeting and ask them what to change." — Staff Engineer: Leadership Beyond the Management Track, Mistakes to avoid

### D2.159 Route messages and introductions through trusted third parties · `standard`

**Rule.** When a message or ask would meet resistance coming from you, let someone the target already trusts carry it or vouch for you.  
**Why it works.** A message from an unsuspected or trusted source avoids the resistance it would meet coming from you directly. A trusted intermediary lends credibility and spares you looking pushy; turning down a request that names a mutual friend feels like rejecting the friend. Information people gather from others is more convincing than your pitch.  
**How.** Point people to others who can vouch for you or your proposal instead of making the claims yourself. Approach a powerful person through someone they already know. If you have no connection, create a natural reason to contact them, such as attending their talk and following up on what you learned.  
**Limits.** Using a third party to stay hidden as the source edges into manipulation; if it is discovered, it costs trust.  
**For a Staff Engineer.** To get a skeptical director to consider your platform proposal, have a respected tech lead on their team who has piloted it share the results, rather than pitching it cold yourself.  
**Sources.** The 48 Laws of Power ×2; Influence: The Psychology of Persuasion (New and Expanded) ×1; How to Win Friends and Influence People (updated 2022) ×1; YouTube: JeffSu ×1 · evidence: anecdote 2, research 1, first-hand 1, assertion 1 · situations: cross-team-alignment, networking, written-proposal

> "Phoning or calling on a prospect and being able to say that Mr. So-and-so, a friend of his, felt he would benefit by giving you a few moments of his time is virtually as good as a sale 50 percent made before you enter." — Influence: The Psychology of Persuasion (New and Expanded), Liking for Profit

### D2.160 Use messengers from inside their group · `standard`

**Rule.** When resistance is emotional or tied to group identity, or you need to mobilise a group, have the message carried by a liked, respected person from inside that group rather than adding more facts or appealing as an outsider.  
**Why it works.** Beliefs not reached by reasoning aren't dislodged by reasoning; liking for a communicator supplies a competing feeling, while expert authority can have no effect. People say yes far more to requesters within their existing unities, and local voices feel like 'us'. In identity-fused groups, criticism of the group feels like a personal attack.  
**How.** Recruit a respected insider in each team to champion the change and have them ask those close to them; avoid framing it as criticism of their team.  
**Limits.** A liked messenger backing the opposing view pulls people away just as strongly.  
**For a Staff Engineer.** When a team is attached to their homegrown system, or you need teams to adopt a new library, have an engineer they respect make the case from inside rather than citing benchmarks or emailing all teams yourself.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×5 · evidence: research 4, anecdote 1 · situations: cross-team-alignment, conflict-with-peer

> "to change feelings, counteract them with other feelings; and liking for a communicator offers a useful source of such feelings." — Influence: The Psychology of Persuasion (New and Expanded), Liking

### D2.161 Arm the person who must sell it internally · `standard`

**Rule.** Identify the one person who has to carry your proposal to their own side or to decision-makers not in the room, and give them a short, retellable story and the arguments they need.  
**Why it works.** You can't persuade an abstraction like 'the company'; decisions are made by a person who must sell them internally. A well-structured story sticks and survives retelling, busy people tune out information but listen to stories, and trust in the person can outweigh a weak idea.  
**How.** Identify the decision maker and their constraints; open with a brief story tied to their problem rather than features; keep the structure simple enough to repeat; equip them with talking points.  
**For a Staff Engineer.** When another org must approve your API change, write the summary their director can forward to their VP; when pitching your manager, give them a three-sentence version for their staff meeting.  
**Sources.** Think Faster, Talk Smarter ×1; YouTube: NewelOfKnowledge ×1; YouTube: askvinh ×1; Getting to Yes ×1 · evidence: anecdote 3, assertion 1 · situations: cross-team-alignment, decision-request, 1on1-manager, exec-update, promo-case

> "If entrepreneurs tell a well-crafted story, it will more likely stick with those hearing it, and they in turn will have an easier time repeating it so that it sticks with their listeners." — Think Faster, Talk Smarter, Enhance “Stickiness”

### D2.162 Run a fair decision process · `standard`

**Rule.** Tell people how a decision will be made, have genuinely open debate, decide clearly, explain the rationale, then expect full support — and never fake consensus.  
**Why it works.** People support decisions they disagree with if they felt heard and got a plausible rationale; a charade of consensus breeds cynicism. When knowledgeable people hang back to back the likely winner, decisions are made on less information. People won't execute well on decisions they aren't persuaded of; logic alone ignores feelings and authority alone doesn't establish credibility.  
**How.** Make sure the decider is in the room. Voice your view during discussion instead of waiting to see which side wins. After deciding, persuade the executors by addressing their emotions, establishing credibility and sharing the logic.  
**Limits.** Leaning only on emotion slides into manipulation. Organisations that reward waiting for the superior's view produce bad decisions.  
**For a Staff Engineer.** For an architecture decision across teams, publish the decision process and decider up front, make sure dissent is aired in the review, then write up the rationale so the losing side can commit.  
**Sources.** The First 90 Days ×1; High Output Management ×1; Radical Candor ×1; YouTube: JeffSu ×1 · evidence: assertion 2, research 1, anecdote 1 · situations: decision-request, design-review, cross-team-alignment, meeting-facilitation

> "Don’t engage in a charade of consensus building—an effort to build support for a decision already made. This rarely fools anyone, and it creates cynicism and undercuts implementation." — The First 90 Days, Lead Decision Making

### D2.163 Know when to stop persuading · `standard`

**Rule.** When someone keeps pushing or you keep losing, ask what, if anything, would change their mind; if the answer is nothing, stop, bring new evidence before reopening, or take the idea to a more receptive audience.  
**Why it works.** The answer exposes hidden concerns or shows the position no longer rests on evidence, so you can stop spending effort where one conversation won't help. Past failures leave discouragement, so without a credible new reason no one engages; some audiences are temperamentally hostile while elsewhere the same idea can thrive.  
**How.** Ask 'is there a reason I haven't heard?' and 'what would you need to hear to change your mind?', and ask yourself the same. If nothing could, say so and exit calmly. Gather evidence it will go differently before re-fighting a lost battle, or move to another forum.  
**For a Staff Engineer.** In an endless design-doc thread, 'what evidence would change your view?' either surfaces a testable criterion or tells you to escalate; if a VP has rejected your proposal twice and nothing would change their mind, pilot it with a team elsewhere.  
**Sources.** YouTube: JeffersonFisher ×3; Difficult Conversations ×2; The Staff Engineer's Path ×1; The 48 Laws of Power ×1 · evidence: assertion 5, anecdote 2 · situations: pushback-from-senior, conflict-with-peer, design-review, decision-request, cross-team-alignment

> "Is to is to use the question, what would you need to hear to change your mind?" — YouTube: JeffersonFisher, _J3e4DMuyuM [44:34]

### D2.164 Ration your objections · `niche`

**Rule.** Save objections for the one or few that truly matter.  
**Why it works.** Constant objecting signals ego; one well-chosen objection carries weight.  
**How.** Pick the most important concern and raise only that.  
**For a Staff Engineer.** In design reviews, one sharp objection about data loss beats ten nitpicks.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: design-review, pushback-from-senior

> "It's my rule if I really want to have one objection the whole trial." — YouTube: JeffersonFisher, qx5qkiupPBk [12:07]

### D2.165 Don't let a fast proposal railroad the room · `niche`

**Rule.** Don't let a vocal minority push a decision by proposing fast and treating dissent as 'raising a problem'; open the floor by asking for alternatives.  
**Why it works.** Asking 'any objections?' before people have processed a proposal makes speaking up feel negative, so the decision passes but leaves most people resentful.  
**How.** Instead of 'any objections?', ask 'what alternatives should we consider?' and give people time.  
**For a Staff Engineer.** When facilitating an architecture decision, asking for alternatives before a vote prevents a loud senior from steamrolling quieter teams who then quietly don't comply.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: assertion 1 · situations: meeting-facilitation, decision-request

> "you might win the battle as they say but lose the war" — YouTube: alexanderlyon, QutaEUel57M [07:04]

### D2.166 Frame change as continuity and expect backlash · `niche`

**Rule.** Present a new idea as building on tradition, replace anything you remove with new routines, and expect to be blamed for downstream pain.  
**Why it works.** Familiar forms reassure, so change meets less resistance; a void is more frightening than a bad history. Reforms have uncontrollable knock-on effects and dissatisfaction attaches to whoever is most identified with the change.  
**How.** Keep familiar names and rituals while changing substance; fill gaps immediately; plan for backlash before launch.  
**For a Staff Engineer.** When retiring the old review process, keep its name and slot and introduce the new format inside it; prepare for complaints aimed at you.  
**Sources.** The 48 Laws of Power ×3 · evidence: anecdote 3 · situations: cross-team-alignment

> "The man who initiates strong reforms often becomes the scapegoat for any kind of dissatisfaction." — The 48 Laws of Power, LAW 45 / Interpretation

### D2.167 Group enthusiasm cuts both ways · `niche`

**Rule.** Enthusiasm spreads in groups and drowns out individual doubt — and a disillusioned group turns harder than any individual, so watch for doubt.  
**Why it works.** Crowds are more emotional and less critical; contagion that builds devotion also spreads anger once the illusion breaks.  
**How.** Recognise group pressure when you're in it; if you lead on enthusiasm, watch for sparks of doubt and adapt.  
**Limits.** If the group sees through you, you face an angry crowd.  
**For a Staff Engineer.** An all-hands hype about a reorg can silence objections — but if it fails to deliver, the backlash is collective.  
**Sources.** The 48 Laws of Power ×2 · evidence: anecdote 2 · situations: presenting, team-crisis

> "If at any moment the group sees through you, you will find yourself facing not one deceived soul but an angry crowd that will tear you to pieces as avidly as it once followed you." — The 48 Laws of Power, LAW 27 - Reversal

## 13. Defence: recognise influence used on you

_The same levers can be pointed at you; knowing them lets you separate the feeling of obligation, liking or urgency from the merits of the ask._

### D2.168 Recognise favours used as hooks · `standard`

**Rule.** Accept favours in good faith, but recognise when gifts or favours are offered to create obligation, and judge the later request on its merits rather than on what you feel you owe.  
**Why it works.** Reciprocity works below awareness: owing feels unpleasant and being seen as ungrateful has a social cost, so people over-repay, and the giver picks both the gift and the form of repayment ('first they give, then they take'). Relabelling a favour as a tactic removes its pull.  
**How.** When a request follows a favour, separate the two and evaluate the request alone; ask whether the favour was a tactic; decline favours from people you don't want to be beholden to and pay your own way.  
**Limits.** Rejecting all favours causes friction.  
**For a Staff Engineer.** If a vendor or another team's lead offers help right before asking you to back their platform, evaluate the platform decision as if the help had never happened.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×4; The 48 Laws of Power ×2; YouTube: NewelOfKnowledge ×1 · evidence: anecdote 3, assertion 2, research 2 · situations: saying-no, cross-team-alignment, comp-negotiation

> "A small initial favor can produce a sense of obligation to agree to a substantially larger return favor." — Influence: The Psychology of Persuasion (New and Expanded), The Rule Can Trigger Unequal Exchanges

### D2.169 Recognise influence tactics aimed at you · `standard`

**Rule.** Watch for persuasion tactics used on you: a scaled-down proposal after an extreme one, staged or one-sided popularity, and rigid consistency with your earlier words.  
**Why it works.** Prior extreme proposals create contrast and a felt obligation to give something back; social proof can be manufactured or selectively sampled; automatic consistency saves effort, which is exactly why others can trigger it.  
**How.** Judge a proposal on its own merits and ask someone who did not see earlier pitches. Discount displays of popularity that could be staged. Keep consistency as a default but notice when it is being exploited.  
**Limits.** Dropping consistency entirely would be disastrous.  
**For a Staff Engineer.** When a team offers a 'smaller' version of an over-scoped request, or cites 'everyone agrees', evaluate it fresh.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×3 · evidence: anecdote 2, assertion 1 · situations: decision-request, scope-negotiation

> "only LaRue had not been present at the prior two meetings, where Liddy had outlined his much more ambitious programs." — Influence: The Psychology of Persuasion (New and Expanded), Reciprocal Concessions, Perceptual Contrast, and the Watergate Mystery

### D2.170 Listen critically to pitches from people with a stake · `standard`

**Rule.** When someone is selling you something, examine their central argument, support and omissions, and judge the offer separately from how much you like them.  
**Why it works.** People with a stake tell only their side. Liking can be produced through many unconscious routes (similarity, compliments, association) that can't be blocked one by one, so noticing unusual liking is the practical defence.  
**How.** Identify the core claim, its support and what's left out. If you like a counterpart more than the situation warrants, treat that as a warning and evaluate the deal on its merits.  
**Limits.** Overcorrecting into disliking the person is unfair and against your interest.  
**For a Staff Engineer.** When a vendor or a charismatic peer pitches a tool, write down their actual claim and evidence before the meeting's warmth decides for you.  
**Sources.** YouTube: alexanderlyon ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: assertion 2 · situations: design-review, decision-request

> "So what are they saying? What are they not saying? What's their central argument? How are they supporting their argument with details?" — YouTube: alexanderlyon, 22gzvSindTU [03:04]

### D2.171 Flattery works even when you know it's flattery · `standard`

**Rule.** Recognise that praise makes you like the giver even when it's untrue or clearly motivated, and that others use it to build influence.  
**Why it works.** Responses to compliments are automatic; praise generates liking regardless of accuracy or ulterior motive. A compliment is a gift that triggers reciprocity, and recipients prefer to believe it.  
**How.** When someone praises you before an ask, separate the warmth from the request.  
**For a Staff Engineer.** If a peer compliments your design right before asking you to take on their migration, evaluate the ask on its own.  
**Tensions.** Power: Why Some People Have It and Others Don't (Power) says use more flattery than feels natural; How to Win Friends and Influence People (updated 2022), see D2.074 (How to Win Friends) says never flatter, only sincere appreciation.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1; Power: Why Some People Have It and Others Don't ×1 · evidence: research 2 · situations: cross-team-alignment, networking

> "this tendency held true even when the men fully realized that the flatterer stood to gain from their liking of him." — Influence: The Psychology of Persuasion (New and Expanded), Compliments

### D2.172 Check authority before deferring · `standard`

**Rule.** Before deferring to titles or trappings, check whether the expertise is real and relevant.  
**Why it works.** Symbols trigger automatic deference.  
**How.** Ask 'is this person expert on this question?'  
**Limits.** Authorities usually do know; don't become blanket resistant.  
**For a Staff Engineer.** A VP's opinion on database choice merits checking against the data.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×2 · evidence: research 2 · situations: pushback-from-senior, design-review

> "The first question to ask when confronted with an authority figure’s influence attempt is, Is this authority truly an expert?" — Influence: The Psychology of Persuasion (New and Expanded), Authoritativeness

### D2.173 Recognise when commitment, not evidence, is holding a belief · `standard`

**Rule.** Test each reason for sticking with a choice by asking whether it alone would have led you to make it; and read a sudden push to win converts as a sign of doubt.  
**Why it works.** Committed decisions generate new justifications after the fact, so they survive even after the original reason is gone. When evidence undercuts a heavily held belief, people seek social agreement to prop it up.  
**How.** For your own decisions, ask 'knowing what I know now, would this reason alone have made me choose it?'. Notice when someone intensifies recruiting support as evidence turns against them.  
**For a Staff Engineer.** Before defending a two-year-old architecture choice in a review, check whether the original reasons still hold or you're defending sunk cost; a colleague lobbying everyone harder for a failing project is often a sign they doubt it too.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×3 · evidence: research 1, first-hand 1, anecdote 1 · situations: design-review, decision-request

> "They hadn’t created the decision; the decision had created them." — Influence: The Psychology of Persuasion (New and Expanded), Heart-of-Hearts Signs

### D2.174 Recognise the big-ask-then-retreat move · `niche`

**Rule.** A larger request turned down, followed by a smaller one, feels like a concession and creates pressure to concede back; know it as an asker and recognise it when used on you.  
**Why it works.** Reciprocity covers concessions as well as favours, so retreating to a smaller request obliges the other person to agree.  
**How.** If a big ask is refused, offer a smaller, real one. When a smaller request follows a refused big one, judge it on its own merits.  
**Limits.** The pull isn't strong enough for everyone; an obviously extreme first request is seen as a trick.  
**For a Staff Engineer.** If a PM first asks for a quarter of your time and then 'just two weeks', evaluate the two weeks on its own.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×2 · evidence: first-hand 1, research 1 · situations: saying-no, scope-negotiation

> "One way to increase the chances I will comply is first to make a larger request of me, one that I will most likely turn down. Then, after I have refused, you make the smaller request that you were really interested in all along." — Influence: The Psychology of Persuasion (New and Expanded), Rejection Then Retreat

### D2.175 Recognise the low-ball · `niche`

**Rule.** Watch for an attractive offer that gets your agreement and then has its sweetener removed or a cost added before the deal is sealed.  
**Why it works.** Once committed and having built new reasons for the choice, people rarely back out even when the deal has turned bad.  
**How.** When terms change after you agreed, re-evaluate as if the new deal were the first offer.  
**For a Staff Engineer.** If the role's promised scope or level shrinks after verbal acceptance, re-decide from scratch.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: research 1 · situations: comp-negotiation, new-role

> "an advantage is offered that induces a favorable purchase decision. Then, sometime after the decision has been made, but before the bargain is sealed, the purchase advantage is deftly removed." — Influence: The Psychology of Persuasion (New and Expanded), Growing Legs to Stand On

### D2.176 Recognise competition and scarcity fever · `niche`

**Rule.** When competing with rivals for something scarce, set your limit beforehand and be most wary as the competition heats up.  
**Why it works.** Newly scarce or contested things feel like losses and get valued far above their worth; a competing bidder turns a hesitant decision-maker into an eager one.  
**How.** Decide your maximum before bidding. When you feel urgency rising because of rivals, pause and check against your limit. Be alert to invented rivals.  
**Limits.** Fabricated rivals are a manipulative sales tactic; this entry is for defence.  
**For a Staff Engineer.** When a recruiter says other candidates are close to signing, check whether that urgency is changing what you'd accept.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×3 · evidence: anecdote 2, research 1 · situations: comp-negotiation, interview

> "extreme caution is advised whenever we encounter the devilish construction of scarcity plus rivalry." — Influence: The Psychology of Persuasion (New and Expanded), Competition for Scarce Resources: Foolish Fury

### D2.177 Spot manufactured alliance · `niche`

**Rule.** Showing that you are on someone's side is one of the strongest drivers of compliance, so be wary when someone stages being your ally.  
**Why it works.** A perceived teammate with your welfare in mind is viewed very favourably, especially when you're in trouble; professionals point out, amplify or fake this alliance.  
**How.** When someone conspicuously 'fights for you' against their own boss or team, check what they gain.  
**For a Staff Engineer.** A vendor or internal team lead who claims to be 'pushing back on their leadership for you' may be setting up an ask.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: anecdote 1 · situations: scope-negotiation, cross-team-alignment

> "it gives the suspect the idea that there is someone on his side, someone with his welfare in mind, someone working together with him, for him." — Influence: The Psychology of Persuasion (New and Expanded), Contact and Cooperation

### D2.178 Check claimed commitments · `niche`

**Rule.** When someone says you committed to something and holds you to it, verify whether you actually agreed.  
**Why it works.** Consistency pressure works from an asserted commitment as well as a real one.  
**How.** Check notes before accepting the claim.  
**For a Staff Engineer.** If a PM says 'you already agreed to deliver this by Q2', check the meeting notes before going along.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: research 1 · situations: scope-negotiation, pushback-from-senior

> "widespread attempts by fraud artists to get—or sometimes just claim—an initial small commitment from a target and then to extract funds by holding the target accountable for it." — Influence: The Psychology of Persuasion (New and Expanded), AGE
