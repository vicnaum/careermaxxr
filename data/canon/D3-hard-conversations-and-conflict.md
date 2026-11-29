# D3 — Hard conversations and conflict

For a Staff Engineer, hard conversations are the daily cost of influence without authority: telling a peer team their design won't scale, raising a partner's repeated misses, absorbing a director's anger in an incident review, answering a jab in a design review, apologising for the outage you caused. Your technical judgement only lands if you can say the uncomfortable thing early, keep the relationship, and stay steady when the other person doesn't.

A few ideas organise the domain. First, avoidance is a decision with compounding costs, so raise what matters early, one issue at a time, with a goal you control (understand and be understood, not 'make them admit it'). Second, people can't hear you until they feel heard: go in to learn, restate their view, name and acknowledge feelings, and remember that acknowledging is not agreeing. Third, the story you tell about their motives is a guess: speak to impact and behaviour, look for your own contribution, and frame the conflict as both of you against the problem. Fourth, under heat, don't match escalation: slow down, pause, ask a question instead of firing back, and move tense threads off text. Finally, own your mistakes fast and specifically, and close every hard conversation with commitments.

The main tensions are about calibration. Sources split on how much to soften: most say deliver bad news fast and plainly and skip the compliment sandwich, a minority prefer slower, warmer delivery; choose speed for verdicts and a softer opening for sensitive topics. They split on public vs private: address a raised voice or serial interrupter privately afterwards versus answer public disrespect in the room; the deciding factors are whether others were harmed in front of the group and the power gap. They split on whether to name an emotion explicitly or acknowledge it without a label (labels can start a debate), on whether to justify a boundary or say it once, and on scripting versus a map of signposts. A large share of the tactical material on jabs, manipulators and gaslighting comes from a single YouTube source (Jefferson Fisher); treat it as a well-tested toolkit for the moment, but lean on the book-based principles (curiosity, contribution, shared purpose, safety) for anything that has to last.

## 1. Decide whether and when to raise it

_Avoidance has compounding costs, so raise what matters early, pick your battles, and choose the real issue and a good moment._

### D3.001 Avoiding a hard conversation is a decision with costs · `core`

**Rule.** Treat silence as a choice with consequences: count the slow, compounding costs of not raising an issue, and if it is still on your mind the next day, raise it.  
**Why it works.** The costs of engaging are vivid and immediate; the costs of avoidance (festering resentment, a fraying relationship, missed promotions) build invisibly. If you don't talk it out you act it out: resentment leaks as snapping, withholding information or quicker accusations. Each tolerated miss makes an even-keeled conversation harder until you judge the person rather than the work, and you end up apologising for the delay instead of addressing substance. Ignoring a request leaves the other person to invent a worse reason.  
**How.** List the costs of silence and the benefits of talking. Notice when you're avoiding messages, admit the real reason (dreading their reaction), and reply now, leading with the avoided part. Decline unwanted requests explicitly instead of ignoring them.  
**Limits.** It's a calculation, not an obligation to raise everything.  
**For a Staff Engineer.** If a partner team keeps slipping commitments or you've been sitting on a comment that a peer's design won't meet the SLO, raise it this week, while it's still about the work, rather than letting it surface as a launch blocker.  
**Sources.** YouTube: JeffersonFisher ×3; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×1; Difficult Conversations ×1; Radical Candor ×1; Crucial Conversations ×1; YouTube: alexanderlyon ×1; The Next Conversation ×1 · evidence: assertion 7, first-hand 2 · situations: conflict-with-peer, giving-feedback, saying-no, 1on1-manager

> "Many of us prefer to avoid short-term pain, even if it results in greater pain down the road." — Difficult Conversations, How Do I Know I’ve Made the Right Choice?

### D3.002 Raise friction early, while it's small · `core`

**Rule.** Raise misunderstandings, irritations and small friction early and briefly, in a direct conversation, before assumptions about motives harden.  
**Why it works.** The delay does most of the damage: undiscussed problems turn into gossip, mistrust and resentment, and silence builds an exaggerated villain story that leaks into your tone. We tend to assume people act against us on purpose when usually they had no idea. Small misunderstandings compound like technical debt, time spent fuming and working around a problem is a real cost, and venting to third parties reinforces your one-sided story while the work stalls.  
**How.** If something still bothers you after a night's sleep, raise it. Have a short direct chat about the specific incident soon after it happens; spend a few minutes clarifying now instead of saying 'I'm fine'.  
**For a Staff Engineer.** If a peer keeps merging over your review comments or their API change keeps breaking your team, have the five-minute conversation the first time rather than building a case for the quarterly review.  
**Sources.** Crucial Conversations ×4; Difficult Conversations ×2; YouTube: JeffersonFisher ×2; YouTube: alexanderlyon ×1; YouTube: theseriouscto ×1 · evidence: assertion 5, first-hand 2, research 2, anecdote 1 · situations: conflict-with-peer, cross-team-alignment, giving-feedback, 1on1-manager

> "The earlier you raise an issue, catch a misunderstanding, or ask a question to clarify intentions, the sooner you clear it up and move on. The longer you let things fester, the bigger the problem becomes." — Difficult Conversations, Spend Seven Minutes Now and Save Seven Hours Later

### D3.003 Lean into hard conversations; they deepen relationships · `standard`

**Rule.** Don't put off difficult conversations: working relationships only go as deep as the hard conversations you're willing to have, so treat them as chances to build trust.  
**Why it works.** Surface-level conversations produce surface-level relationships. Avoidance leads to backpedalling and walking on eggshells. Getting through a hard moment builds a track record that the relationship survives difficulty, so people trust each other more. A structured approach lowers the emotional cost of starting.  
**How.** Go after the conversation rather than postponing it. Use a structure to get past conflict aversion. Instead of trying to fix the whole relationship, aim to improve just the next conversation and approach it to learn rather than prove.  
**For a Staff Engineer.** Raise the friction with the peer architect who keeps overriding your team's choices now, in a 1:1, rather than routing around them for another quarter.  
**Sources.** YouTube: JeffersonFisher ×11; Difficult Conversations: How to Discuss What Matters Most ×1; An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: assertion 13 · situations: conflict-with-peer, 1on1-manager, cross-team-alignment

> "It it's this idea that if you want to have a deeper relationship, then you have to have a deeper tolerance for difficult conversations." — YouTube: JeffersonFisher, 3eeKboL2Fn4 [48:31]

### D3.004 Stop waiting for the perfect moment · `standard`

**Rule.** Don't postpone a needed hard conversation waiting for the right moment; delay only for real reasons: a threat to your safety, being too flooded to think, or not knowing what you want to achieve.  
**Why it works.** There is only now and not now. Avoiding today's discomfort trades it for compounding consequences: problems stack up, untold truths grow, and the other person later asks why you didn't say it earlier. Ordinary nerves don't stop you from saying something well; flooding or having no goal does.  
**How.** Check: am I unsafe, flooded, or unclear on my goal? If none applies, schedule it now.  
**Limits.** Delaying is fine when safety is at risk, you are too dysregulated to function, or you don't yet know what you want.  
**For a Staff Engineer.** Telling your manager the project is slipping two weeks earlier is far cheaper than explaining at the deadline why you didn't.  
**Sources.** YouTube: JeffersonFisher ×4 · evidence: first-hand 2, assertion 2 · situations: 1on1-manager, giving-feedback, deadline-pressure

> "There is not a right time. There is only now and not now." — YouTube: JeffersonFisher, YmezpHIFmeE [02:00]

### D3.005 Pick your battles · `core`

**Rule.** You don't have to join every argument or correct every lapse: decide consciously what you'll let go and save real pushback for the issues and people that matter.  
**Why it works.** Accepting every invitation to argue drains energy and changes nothing; some people argue for sport, and making a battle of everything exposes your buttons. Nitpicking dilutes important messages and costs credibility, while letting real crossings slide normalises them. Energy spent winning unimportant points is wasted, and events often persuade better.  
**How.** Before engaging, ask whether the issue and the person matter to your goals long-term. Sort matters of taste from real standards: widen tolerance for the first, narrow it for the second. Handle small violations lightly. On the big calls, treat the other person as a co-judge working out what's right.  
**Limits.** If the person is open-minded and you enjoy the discussion, there is no need to avoid it.  
**For a Staff Engineer.** Let naming nits and tool-preference threads go; spend your credibility on missing rollback plans and the architectural calls that matter.  
**Sources.** YouTube: JeffersonFisher ×6; Radical Candor ×1; YouTube: NewelOfKnowledge ×1; The 48 Laws of Power ×1; Getting to Yes: Negotiating Agreement Without Giving In ×1; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×1 · evidence: assertion 9, first-hand 1, anecdote 1 · situations: conflict-with-peer, design-review, giving-feedback, saying-no, cross-team-alignment

> "You don't have to attend every argument you're invited to." — YouTube: JeffersonFisher, WMx5MaAysPg [00:00]

### D3.006 Decide deliberately whether to raise an issue or let it go · `standard`

**Rule.** Speak up when a feeling won't fade, the issue will recur, or the relationship matters; let it go when it's a one-off or would only make you feel better.  
**Why it works.** Unaddressed slights and small irritations repeat and build resentment, and your self-respect wears down each time; but issues raised only for self-relief rarely help, and one-off frustrations cost goodwill for no future benefit.  
**How.** Weigh the long-term cost of silence against the short-term discomfort. If raising it, do so straight away and briefly.  
**For a Staff Engineer.** A teammate's recurring habit of merging without review is worth raising now; one annoying comment from a contractor leaving next week probably isn't.  
**Tensions.** Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) and YouTube: JeffersonFisher favour letting go when only self-relief is at stake; YouTube: NewelOfKnowledge and YouTube: NewelOfKnowledge say never let recurring irritations slide.  
**Sources.** YouTube: NewelOfKnowledge ×3; YouTube: JeffersonFisher ×2; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×1 · evidence: assertion 5, anecdote 1 · situations: conflict-with-peer, giving-feedback

> "is what I'm about to say going to make the relationship better or is it only to make me feel better?" — YouTube: JeffersonFisher, QhiShuS0AL8 [00:00]

### D3.007 Find the real issue beneath the surface one · `standard`

**Rule.** Admit to yourself what's really bothering you; when a small behaviour keeps angering you or the same argument recurs, look for the deeper issue, its consequences and the first emotion, and raise that.  
**Why it works.** Fear of conflict tempts you to argue a safe surface issue (a proxy war) while the real concern simmers; proxy fights never settle anything. Growing anger means the real issue hasn't been raised. The behaviour is rarely the problem; its consequences are, and people substitute a safer concern or secondary emotion.  
**How.** Privately name the real concern; separate incident, pattern and relationship; ask what the consequences are; then decide deliberately whether, when and how to raise it, and whether this is really your hill to die on.  
**Limits.** Demanding the deeper reason from someone else rarely works.  
**For a Staff Engineer.** If you're nitpicking a peer's PR naming, ask whether the real issue is that they redesigned your service without consulting you, and raise that instead.  
**Sources.** YouTube: JeffersonFisher ×3; Crucial Conversations ×2; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×2; YouTube: NewelOfKnowledge ×1 · evidence: assertion 5, anecdote 3 · situations: conflict-with-peer, design-review, giving-feedback

> "Most of the time we end up having a lot of proxy wars." — YouTube: JeffersonFisher, ynZdw_p2KlY [20:08]

### D3.008 Pick the one issue that matters · `standard`

**Rule.** Before a hard conversation, untangle the separate issues and choose the one that stands between you and what you really want, boiled down to one sentence.  
**Why it works.** Emotion pushes you to grab the obvious or most charged issue, so you go after the wrong target and end up having the same conversation repeatedly. Rising emotion, skepticism despite agreement and repeated conversations signal you're on the wrong topic. Mixed issues cross-contaminate the discussion.  
**How.** List the issues, ask what you want for yourself, the other person and the relationship, and pick the issue blocking that. When several compete, agree which to discuss first; letting them choose shows you care.  
**Limits.** Rushing under time pressure or strong feelings is when people miss the real issue.  
**For a Staff Engineer.** Before confronting a peer about missed commitments, decide whether the real issue is the misses or that they keep promising your team's capacity to execs.  
**Sources.** Crucial Conversations ×4; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×2 · evidence: assertion 3, anecdote 3 · situations: conflict-with-peer, 1on1-manager, giving-feedback

> "Third, you have to be concise. You have to distill the issue to a single sentence. Lengthy descriptions of violated expectations only obscure the real issue." — Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook), Confronting the Right Issue

### D3.009 One issue per conversation · `standard`

**Rule.** Keep each hard conversation, meeting or message to one issue and go deep, parking others explicitly.  
**Why it works.** Piling on issues dilutes all of them, wears the other person down, and they retain none of it; a single focus allows depth and a sense of progress. Swatting away an old grievance someone raises signals you haven't heard them.  
**How.** State the one topic up front. If they bring up the past, acknowledge it and park it for a named later time.  
**For a Staff Engineer.** In a 1:1 about a report's code quality, don't also fold in punctuality and meeting behaviour; schedule those separately.  
**Sources.** YouTube: JeffersonFisher ×6; The Next Conversation ×1 · evidence: assertion 7 · situations: giving-feedback, 1on1-manager, meeting-facilitation

> "When you have too many issues in a conversation and you want to talk about everything all at once you're talking about nothing." — YouTube: JeffersonFisher, FFWiaR9JEyI [1:08:41]

### D3.010 On repeats, raise the pattern, not the latest incident · `standard`

**Rule.** When a problem recurs, talk about the pattern (and if needed the relationship), not the latest or easiest incident, and don't get pulled into debating today's excuse.  
**Why it works.** We pick the latest incident because we remember its details and think we can win it, but each instance usually has a plausible excuse, so arguing about it lets the pattern go unchallenged. Repeats damage trust, and treating each as new teaches nothing.  
**How.** Name the pattern explicitly ('this is the third time') and the change needed, without 'you always', and redirect from the single-instance excuse back to it.  
**Limits.** Discussing only the pattern when the real concern is the relationship leaves you stuck; moving to 'pattern' after a second occurrence can feel premature.  
**For a Staff Engineer.** Instead of arguing about one late design doc, raise with the peer that reviews have slipped on the last four projects.  
**Sources.** Crucial Conversations ×3; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×3; YouTube: JeffersonFisher ×1 · evidence: assertion 6, anecdote 1 · situations: conflict-with-peer, giving-feedback

> "When faced with a high-stakes, emotional conversation, we have a bias for choosing the topic we think we can win with." — Crucial Conversations, WHY WE USUALLY CHOOSE THE WRONG TOPIC

### D3.011 Pick the moment and book the time; don't ambush · `standard`

**Rule.** Give a hard conversation dedicated time proportional to its stakes, at a moment the other person can take it in, with a heads-up rather than springing it on them.  
**Why it works.** You may have stewed on the issue for hours while they arrive with a fraction of their bandwidth; ambushing triggers defensiveness. People under time pressure, caught off guard, exhausted or charged can't engage, and the same message lands differently in chaos than in calm.  
**How.** Propose a specific near-future slot in a setting built for reflection, such as a 1:1. If the moment is bad, bookmark the topic. Don't stack heavy conversations back-to-back, and pause a debate that has run out of energy.  
**Limits.** Don't let 'a better time' slide into never.  
**For a Staff Engineer.** Rather than raising a peer's repeated review blocking at the end of standup or in the incident channel at 2am, book a 30-minute 1:1 and say what it's about.  
**Sources.** YouTube: JeffersonFisher ×7; Radical Candor ×2; The Next Conversation ×1; Difficult Conversations ×1 · evidence: assertion 7, first-hand 4 · situations: giving-feedback, conflict-with-peer, 1on1-manager, incident-postmortem, meeting-facilitation

> "Or when I'm trying to have a conversation with you on my time frame, not yours." — YouTube: JeffersonFisher, 3eeKboL2Fn4 [20:14]

### D3.012 Not ready? Say so and name a time · `standard`

**Rule.** If you're angry, flooded, distracted or caught off guard, say the topic matters and propose a specific later time instead of having it out now or half-listening.  
**Why it works.** Being ambushed means you engage emotionally misaligned; half-attention signals the issue doesn't matter and damages the conversation more than a delay. Deferring calmly keeps your composure and credibility, and even ten minutes lets you regain balance.  
**How.** Say 'This matters and I want to do it properly. Can we talk at 4?'  
**Limits.** Avoiding the conversation without saying so reads as stonewalling; name your readiness and commit to a time.  
**For a Staff Engineer.** When a stakeholder corners you after an incident demanding answers, 'I'll have a clear picture by 3pm; let's talk then' protects both the answer and your credibility.  
**Sources.** YouTube: JeffersonFisher ×8; Difficult Conversations ×2; YouTube: NewelOfKnowledge ×1 · evidence: assertion 9, first-hand 1, anecdote 1 · situations: deadline-pressure, incident-postmortem, being-blamed, receiving-criticism, pushback-from-senior, 1on1-manager

> "So when you are mad that's generally not the best time to do it." — YouTube: JeffersonFisher, Y-WLP_NnD3I [1:27:04]

### D3.013 Frame a hard topic as an ongoing conversation · `niche`

**Rule.** Take time pressure off a hard topic by saying it can continue over days or weeks rather than needing a decision now.  
**Why it works.** Demanding resolution in one sitting raises tension; removing the deadline releases the pressure so both sides can engage.  
**How.** Say 'We don't need to solve this today; I want to start the conversation.'  
**For a Staff Engineer.** Useful when raising a contentious re-architecture with another team: starting a conversation lands better than demanding a decision.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: assertion 2 · situations: cross-team-alignment, conflict-with-peer

> "When you release the time, it's like the pressure valve goes off." — YouTube: JeffersonFisher, YmezpHIFmeE [29:20]

### D3.014 Speak up even when nobody else does · `standard`

**Rule.** Raise ethical or risk concerns early and plainly even if nobody else seems bothered; others' silence isn't evidence you're wrong.  
**Why it works.** When nobody speaks up, each person thinks they are the only one bothered and decides 'this is just how business is done'; peer pressure and authority push people to act against their judgement and rationalisation takes over.  
**How.** Name the concern early and calmly rather than waiting for others.  
**For a Staff Engineer.** If a design quietly cuts a privacy or safety corner, or a launch risk bothers you, say so in the review even if nobody else has.  
**Sources.** YouTube: alexanderlyon ×1; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×1 · evidence: research 2 · situations: design-review, pushback-from-senior

> "if people can't or won't talk ethics in the here and now, it'll be hard for them to catch ethical concerns or problems while those problems are still small and resolvable." — YouTube: alexanderlyon, drWWKqn8PuQ [08:07]

### D3.015 Speak up at the classic project failure points · `niche`

**Rule.** Speak up when scope or schedule is unrealistic, a partner is slacking, or the sponsor isn't leading.  
**Why it works.** Cross-functional projects usually fail because people go quiet at these moments; failures surface later as overruns and low morale.  
**How.** Name these issues as soon as you see them.  
**For a Staff Engineer.** Tell the sponsor early that the date is unrealistic rather than letting it slip silently.  
**Sources.** Crucial Conversations ×1 · evidence: research 1 · situations: deadline-pressure, scope-negotiation

> "in those organizations where people were able to candidly and effectively speak up about these concerns, the projects were less than half as likely to fail." — Crucial Conversations, Improve Your Organization

### D3.016 Missed the moment? Schedule the follow-up · `niche`

**Rule.** If you didn't speak up in time, book a follow-up with a clear goal and tie your point to a value they hold rather than a complaint.  
**Why it works.** A need delivered as a complaint is easy to dismiss; anchoring it in a value they hold (honesty, speaking up) makes it legitimate to hear.  
**How.** Request a short meeting with a stated purpose; open by linking your point to a value they've expressed.  
**For a Staff Engineer.** After staying silent while a peer misrepresented their team's work in a review, the Staff Engineer books a follow-up framed around the shared value of accurate status.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: assertion 1 · situations: conflict-with-peer, 1on1-manager

> "it it it's saying I'm tying this conversation to a value rather than a complaint." — YouTube: JeffersonFisher, Ba-yZ3XUa8Y [16:16]

## 2. Prepare yourself: goal, motive and state

_Before you speak, set a goal you control, check your motive, regulate yourself and prepare a map rather than a script._

### D3.017 Set a goal you control · `core`

**Rule.** Go into a hard conversation with a concrete ask and a small goal within your control (understand them, be understood, state your piece), not a demand for an apology or total agreement.  
**Why it works.** Goals that depend on the other person, like getting an apology or a change of mind, are out of reach, so the gap makes you frustrated and combative and makes every conversation feel like failure, which encourages avoidance. Conversations with no purpose drift and invite 'what's your point?'; knowing your goal keeps you on course when emotions rise.  
**How.** Before starting, write down your ultimate ask and what better-than-now looks like, for both outcome and relationship. Define what you'll do or say regardless of their reaction; know your stress responses and script the first sentence. Aim to reduce anxiety and improve the odds, not to eliminate fear.  
**Limits.** Expecting one conversation to fix everything sets you up for disappointment.  
**For a Staff Engineer.** Before a 1:1 with a skeptical director, set the goal as 'state the risk clearly with data and understand their top objection', not 'get approval today'.  
**Sources.** YouTube: JeffersonFisher ×6; Difficult Conversations: How to Discuss What Matters Most ×1; The Next Conversation: Argue Less, Talk More ×1; Difficult Conversations ×1; Crucial Conversations ×1; Getting to Yes: Negotiating Agreement Without Giving In ×1 · evidence: assertion 8, first-hand 2, anecdote 1 · situations: pushback-from-senior, conflict-with-peer, giving-feedback, 1on1-manager, skip-level

> "rehearse your opening line. I need to share something important with you, and I'm afraid that if I do, this is going to happen." — YouTube: JeffersonFisher, TD8BMEb41H8 [00:00]

### D3.018 Judge success by how you showed up, not by their reaction · `core`

**Rule.** Raise an issue because it matters, and define success as having expressed your view clearly and in line with your purpose, not as winning, changing them or controlling their reaction.  
**Why it works.** If success depends on their reaction, fear makes you avoid the issue and needing to win escalates disagreement. You cannot force change, and tying success to their behaviour cedes control; once you state consequences and detach, the outcome becomes their responsibility and the power struggle ends. Self-knowledge and belief that your view matters carry further than eloquence.  
**How.** Ask 'what do I really want, for me, them and the relationship, long term?'. Set the goal as 'state it assertively and respectfully', share your view and reasoning, then let it stand and let go of the decision.  
**Limits.** One good conversation won't end future conflict; expect more.  
**For a Staff Engineer.** When a peer team refuses your API change, state clearly what it will cost their roadmap, document it, and stop pushing; in an architecture debate, make your case clearly once and commit to the decision process.  
**Sources.** Difficult Conversations ×4; YouTube: alexanderlyon ×2; YouTube: JeffersonFisher ×1; Crucial Conversations ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 5, anecdote 4 · situations: conflict-with-peer, design-review, cross-team-alignment, pushback-from-senior, 1on1-manager

> "I want to reframe your goal as not about winning, but about communicating assertively and respectfully. If you've done that, then you win every time." — YouTube: alexanderlyon, odcJ1g82jUc [01:01]

### D3.019 Expect grudging acceptance, not thanks · `standard`

**Rule.** Say the hard thing clearly and let the other person own their reaction; the realistic best case is annoyance plus reflection, not gratitude.  
**Why it works.** Hoping for an immediate thank-you sets you up for disappointment and makes you avoid the talk. No amount of tact makes a hard message painless, and sitting on it lets resentment build and denies them the chance to fix things. Trying to both deliver the message and control their reaction leads you to soften and spin it.  
**How.** Split the roles: your job is to say the truth clearly, theirs is to decide what to do with it. Set your success bar at 'they heard it', not 'they liked it'.  
**For a Staff Engineer.** When telling a team their service is the reliability bottleneck, plan for defensiveness in the room and judge success by whether the remediation work gets picked up later.  
**Sources.** YouTube: JeffersonFisher ×2; Difficult Conversations: How to Discuss What Matters Most ×1 · evidence: first-hand 2, assertion 1 · situations: giving-feedback, conflict-with-peer

> "And when you're choosing not to tell them, you're deciding for them that they can't handle it, and that's That's not your job." — YouTube: JeffersonFisher, Q7Y7iYmo0mU [12:11]

### D3.020 Regulate yourself before you engage · `core`

**Rule.** Calm yourself before a hard conversation and focus on controlling yourself, not the other person or the narrative.  
**Why it works.** Arriving angry invites anger back, and real conversations rarely follow your rehearsed script; when they don't, losing control escalates further. Disagreement is felt as a threat, pushing you to force agreement with a clever comeback. When triggered, you can't reach skills learned in calm states, so managing your self-talk comes first. Rehearsing your arguments drowns out the other person.  
**How.** Settle before you walk in; don't script how they'll respond. In the moment, manage what you say to yourself, aim to keep the relationship rather than win, and put your full attention on the other person.  
**For a Staff Engineer.** Before confronting a peer team about a breaking change that caused your outage, cool down first so you can listen instead of delivering a prepared indictment.  
**Sources.** YouTube: JeffersonFisher ×5; Never Split the Difference ×1 · evidence: assertion 4, first-hand 1, research 1 · situations: conflict-with-peer, incident-postmortem, being-blamed

> "You don't want to go into the conversation mad and heated because you're just asking for the other person to be mad and heated." — YouTube: JeffersonFisher, hNM9hMZpEn0 [1:05:05]

### D3.021 Control yourself first, then speak with confidence, then connect · `standard`

**Rule.** Run hard conversations in the order control (yourself), confidence (assertive voice), connection (understanding); when one goes badly, diagnose which was missing.  
**Why it works.** The instinct is to control the other person, which loses your own composure; without self-control nothing else lands, without confidence you won't say what's needed, and without connection the relationship suffers. Having a concrete plan gives a sense of control that stops frustration building into an outburst. Treating reactions as choices rather than automatic, and dropping 'I had no choice', returns that control.  
**How.** Before speaking, regain composure; then say it assertively; then acknowledge and seek understanding. Prepare tools for known triggers (e.g. a dominating talker) so you don't stew.  
**For a Staff Engineer.** Before a tense calibration discussion, plan how you'll respond to the predictable pushback so you stay composed and still make the case.  
**Sources.** YouTube: JeffersonFisher ×3; YouTube: alexanderlyon ×2 · evidence: assertion 4, first-hand 1 · situations: conflict-with-peer, calibration, pushback-from-senior

> "it's a framework that if the conversation's not going well, most likely one of those three are are missing." — YouTube: JeffersonFisher, I3MoeA49SyE [1:07:48]

### D3.022 Take the long view in a heated moment · `standard`

**Rule.** Before and during a hard conversation, picture looking back on it in six months or a year and ask whether you'll be proud of how you behaved.  
**Why it works.** In the moment a single exchange feels like everything, which makes flippant, bridge-burning replies easy. Conversations don't really end: people replay them for a long time and you will keep dealing with this person. The future view shifts focus to reputation and the relationship, and judging yourself by your own conduct keeps you consistent since you can't control them.  
**How.** Ask "Will I be proud of this in a year?" and think about the next conversation you'll have with this person, then act on that rather than winning now.  
**For a Staff Engineer.** When tempted to score a point against a peer in a heated incident review, remember you'll need their team's cooperation on next quarter's roadmap.  
**Sources.** YouTube: JeffersonFisher ×8 · evidence: assertion 8 · situations: conflict-with-peer, incident-postmortem, being-blamed

> "Am I going to be proud of who I was in this conversation? Am am I going to be proud of what I said?" — YouTube: JeffersonFisher, hNM9hMZpEn0 [21:28]

### D3.023 Catch your motive drifting toward winning · `standard`

**Rule.** In a heated moment, especially when certainty makes you push harder, stop and ask 'what am I acting like I want?' versus 'what do I really want?'.  
**Why it works.** Under pressure your motive degrades before your behaviour does, from solving the problem to winning, saving face or punishing, and others pick up the bad intent. Strong conviction makes you feel you own the truth and push harder, which creates more resistance.  
**How.** Treat rising force and difficulty speaking tentatively as a signal. Pause, look at your behaviour as a neutral observer would, name the game you're playing, admit mixed motives, and reset to curiosity.  
**Limits.** Rushed through, the questions get answered insincerely ('I want to win').  
**For a Staff Engineer.** Halfway through an architecture debate, noticing you're repeating yourself louder to prove the other lead wrong is the moment to ask a question instead.  
**Sources.** Crucial Conversations ×6; Difficult Conversations ×1 · evidence: anecdote 3, assertion 3, first-hand 1 · situations: design-review, conflict-with-peer

> "The fastest way to free yourself of a hurtful motive is to simply admit you’ve got it. When you name the game, you can stop playing it." — Crucial Conversations, Refocus Your Brain

### D3.024 Check whether the conflict is really in you before confronting · `standard`

**Rule.** Before a hard conversation, check why you're having it and whether the friction comes from your own identity needs, an older trigger or an argument you've rehearsed in your head.  
**Why it works.** Venting feels good for minutes but feeds antagonism and rarely changes the other person. Sometimes the conflict is internal, and imagined arguments trigger a real stress response so you arrive halfway through a fight they don't know exists. A service or curiosity motive shifts your wording toward a helpful case.  
**How.** Ask 'what do I want for them and for us?' and what older cause might sit behind an outsized reaction. Check motives with them rather than deciding them in your head; work out identity issues that are only yours privately.  
**Limits.** Expecting one tough conversation to fix a difficult person leads to disappointment.  
**For a Staff Engineer.** Before confronting a peer who now leads a migration you started, check whether it's about the project or your sense of ownership.  
**Sources.** YouTube: JeffersonFisher ×4; Difficult Conversations ×3 · evidence: first-hand 4, anecdote 2, assertion 1 · situations: conflict-with-peer, 1on1-manager, giving-feedback

> "So, if you can end the conversation on how I can serve that person on the other side. How can I serve them?" — YouTube: JeffersonFisher, L3dID9caPxQ [44:31]

### D3.025 Prepare for hard conversations quickly and realistically · `standard`

**Rule.** Decide first whether a conversation should happen, then prepare with a quick routine that anticipates the other person's reactions, and correct your sense of how long it will take.  
**Why it works.** Starting with 'can I succeed?' brings up failure images and leads to silence. Reactions you have anticipated, including what they would mean about you, do not knock you off balance. A habitual prep checklist turns dwelling into planning. Hard conversations feel many times longer than they are, which feeds avoidance.  
**How.** Ask 'should this happen?' before 'how?'. Run a short prep checklist, including the worst reaction and its meaning for your identity. Afterwards check the real duration.  
**For a Staff Engineer.** Before telling a peer their service is causing repeated incidents, a five-minute prep (likely defensiveness, what it would mean about you) makes the talk short and steady.  
**Sources.** Difficult Conversations ×3; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×1 · evidence: assertion 3, anecdote 1 · situations: conflict-with-peer, giving-feedback

> "If you’ve already considered the identity implications of how they might react, you are far less likely to be knocked off balance in the moment." — Difficult Conversations, Prepare for Their Response

### D3.026 Prepare and rehearse hard conversations · `standard`

**Rule.** Do most of the work before you speak: know what you want and won't accept, write out what you'll say, and rehearse it aloud with someone safe.  
**Why it works.** Head rehearsal without groundwork leaves you rambling face to face so the listener can't tell what you need. With topic, motives and emotions right, the words come naturally. Writing and role-play in a confident posture build the state and fluency you need under pressure.  
**How.** Get clear on your ask. Write a script, role-play with someone playing the difficult person, and debrief with a support person before and after. For meetings, pre-write a few questions or comments to drop in.  
**For a Staff Engineer.** Before telling your manager you won't take on a second on-call rotation, write the three sentences you'll lead with and practice them with a trusted peer.  
**Sources.** YouTube: JeffersonFisher ×5; The Charisma Myth ×1; Crucial Conversations ×1 · evidence: assertion 7 · situations: 1on1-manager, saying-no, comp-negotiation, meeting-facilitation

> "Well, a lot of the problem is they're waiting till they're talking to figure out what they want to say." — YouTube: JeffersonFisher, IhIKHmymr38 [02:03]

### D3.027 Prepare a map, not a script · `standard`

**Rule.** Prepare a high-stakes conversation with a few signposts (the outcome you want, the outcome they want, likely friction points) and work on regulating yourself, rather than scripting the exchange.  
**Why it works.** Scripts collapse when the other person says something unexpected, leaving you thinking and speaking at once; performing your next line makes you miss what they reveal and sound manufactured. A clear end goal survives surprises, and an unregulated body makes any words come out defensive.  
**How.** Write down both desired outcomes, the friction points and the few points you must cover; spend the rest of your prep calming yourself so you can listen.  
**For a Staff Engineer.** Before a scope negotiation with a VP, know your target outcome and their likely objections rather than memorising lines.  
**Tensions.** D3.026 recommends writing a script and rehearsing it aloud; these advise against scripting the exchange beyond the opening and key points.  
**Sources.** YouTube: JeffersonFisher ×3; YouTube: askvinh ×1 · evidence: first-hand 3, assertion 1 · situations: decision-request, scope-negotiation, giving-feedback, conflict-with-peer, pushback-from-senior, saying-no

> "The issue with that approach is the moment the conversation moves in a direction you didn't anticipate, the script collapses and now you're stuck trying to think and speak at the same time." — YouTube: askvinh, 8LNYkTVk9BU [03:02]

### D3.028 Write the hard message down first · `standard`

**Rule.** Write out the hard message before delivering it, wait until you're calm, and put boundaries or important positions in writing afterwards.  
**Why it works.** Writing turns dread into a plan, discharges emotion, sharpens wording and commits you to the difficult part so you don't backpedal mid-conversation. Spoken statements drift in memory; a written note is a fixed record both can point back to.  
**How.** Draft the key sentences, wait a day, revise, anticipate objections, check it's worth raising, then book a private slot. Follow up with a short written recap.  
**Limits.** Delivering in public without established trust backfires.  
**For a Staff Engineer.** Before confronting a peer about taking credit or a flawed design, write the exact sentence, revise next day, and send a recap of the agreed decision afterwards.  
**Sources.** YouTube: JeffersonFisher ×2; YouTube: alexanderlyon ×1; YouTube: NewelOfKnowledge ×1; Radical Candor ×1 · evidence: first-hand 3, assertion 2 · situations: conflict-with-peer, giving-feedback, saying-no, credit-stolen

> "I have never regretted waiting another 24 hours to talk." — YouTube: alexanderlyon, hAxCpAnV3-E [04:04]

### D3.029 See the three layers of a hard conversation · `standard`

**Rule.** Break a difficult conversation into what happened, the feelings involved, and what it threatens about each person's self-image, and don't pretend to keep it 'strictly business' when feelings are the real issue.  
**Why it works.** Every difficult conversation contains all three layers and people make predictable errors in each; seeing the structure shows where it is stuck. Unaddressed feelings leak in anyway and outlast the conversation, leaving the core issue unresolved.  
**How.** Before and during the talk, ask: what is the factual dispute, what are we each feeling, and what does this say about who we are? Address the layer that is actually stuck.  
**Limits.** Sometimes discussing feelings is more than you want to take on or doesn't feel safe; it can be right to let some go.  
**For a Staff Engineer.** A dispute over whose service caused an outage may really be about a senior engineer feeling their competence is questioned; address that, not just the timeline.  
**Sources.** Difficult Conversations: How to Discuss What Matters Most ×2 · evidence: first-hand 1, anecdote 1 · situations: conflict-with-peer, incident-postmortem, being-blamed

> "Every difficult conversation involves grappling with these Three Conversations, so engaging successfully requires learning to operate effectively in each of the three realms." — Difficult Conversations: How to Discuss What Matters Most, Each Difficult Conversation Is Really Three Conversations

### D3.030 Diagnose what is going wrong in the conversation · `niche`

**Rule.** Treat misunderstanding as normal and diagnose it: sort people problems into perception, emotion and communication, make differing perceptions explicit without blame, and when stalled, ask which stage you're stuck at.  
**Why it works.** People start from different perceptions, so misunderstanding calls for more communication, not alarm. Sorting the problem shows whether to test assumptions, let people vent or improve communication; stating perceptions frankly lets both take each other seriously. A short sequence of self-questions turns 'this is going badly' into a specific fix.  
**How.** Apply the diagnosis to yourself too. Lay out each side's perception openly. When stuck, check topic, motive, story, safety, stating, exploring and next action.  
**Limits.** Surfacing perceptions only works if neither side blames the other.  
**For a Staff Engineer.** When a cross-team planning meeting keeps going in circles, ask whether it's a perception gap (different data), an emotional one, or just unclear communication.  
**Sources.** Getting to Yes: Negotiating Agreement Without Giving In ×2; Crucial Conversations: Tools for Talking When Stakes Are High (Third Edition) ×1; YouTube: alexanderlyon ×1 · evidence: assertion 3, research 1 · situations: cross-team-alignment, conflict-with-peer, meeting-facilitation

> "it is useful to think in terms of three basic categories: perception, emotion, and communication." — Getting to Yes: Negotiating Agreement Without Giving In, Disentangle the relationship from the substance; deal directly with the people problem

### D3.031 Sort and rework feelings before sharing them · `standard`

**Rule.** Before a hard conversation, identify what you actually feel (including positive or ambivalent feelings), re-examine the story behind it, then state the feeling rather than a judgment.  
**Why it works.** Feelings disguise themselves and get translated into accusations. Feelings follow thoughts, so updating your story genuinely shifts them. Stating only anger invites anger back; adding appreciation or hurt adds depth and changes the conversation.  
**How.** Write down the full range of what you feel, check your story against their side, then share 'I feel X and also Y' rather than 'You are Z'.  
**For a Staff Engineer.** Before confronting a peer who took over your project, notice you also respect their speed; saying both makes the talk far less adversarial.  
**Sources.** Difficult Conversations ×3 · evidence: assertion 2, anecdote 1 · situations: conflict-with-peer, credit-stolen

> "By putting the broader spectrum of his feelings into the conversation, Brad has changed the nature of the conversation. It’s no longer a battle of anger." — Difficult Conversations, 2. Express the Full Spectrum of Your Feelings

### D3.032 Label your venting · `standard`

**Rule.** If you need to vent, say so up front and keep it separate from problem-solving; don't vent to third parties instead of talking to the person.  
**Why it works.** Complaining about something the other person already knows resolves nothing and reads as an attack; labelling it tells them they just need to hear you out without defending. Venting to a third party puts them in the middle with a partisan, outdated story.  
**How.** Say 'I just need to vent for a minute, no need to fix it' or ask permission to be messy. If you vent to someone else, use it to plan the real conversation and report back.  
**Limits.** The other person may not want to be vented at.  
**For a Staff Engineer.** Tell your manager 'I want to vent about the reorg for two minutes before we problem-solve' rather than letting it sound like a complaint about them.  
**Sources.** YouTube: JeffersonFisher ×5; Difficult Conversations ×1 · evidence: assertion 6 · situations: 1on1-manager, conflict-with-peer

> "If you need to vent, tell them that you're going to vent." — YouTube: JeffersonFisher, CQbCdKB3f9U [46:39]

### D3.033 Listen to your inner voice without drowning in it · `niche`

**Rule.** During hard conversations, notice your internal commentary and act on it when it says something is off, rather than suppressing it.  
**Why it works.** Every conversation has two dialogues, with the other person and with yourself. While absorbed in your inner voice you're at best half listening, but suppressing feelings throws away useful signals; you can't manage thoughts you don't notice.  
**How.** Get to know your commentary (defending, hurt, rehearsing); when it flags a real problem, voice it.  
**Limits.** Not when your own feelings drown out what the other person is saying.  
**For a Staff Engineer.** If something feels off while a peer walks through their rollout plan, note it and raise it rather than nodding along.  
**Sources.** Difficult Conversations ×1; Think Faster, Talk Smarter ×1 · evidence: assertion 2 · situations: conflict-with-peer, design-review

> "Quite often in conversations, we’ll hear ourselves say “That doesn’t feel right” or “There’s something more going on here.”" — Think Faster, Talk Smarter, Step #3—Grace

### D3.034 Get more direct by asking where you've been vague · `niche`

**Rule.** To become more direct, admit you've been unclear and ask others where, then write down what you've been afraid to say.  
**Why it works.** Others see your blind spots, and asking shows accountability; your list of fears marks the topics you've been vague about.  
**How.** Ask 'where have I been unclear with you?'; list the things you've avoided saying.  
**For a Staff Engineer.** Ask your manager or a peer lead where your design feedback has been too hedged to act on.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: assertion 1 · situations: 1on1-manager, giving-feedback

> "Is there anything I've been unclear about that you'd like me to be more direct with?" — YouTube: JeffersonFisher, r5JpRpz7KRw [45:32]

### D3.035 Be authentic, but considered · `niche`

**Rule.** Say how you actually feel rather than faking calm or agreement, but authenticity is your considered response, not your first reaction.  
**Why it works.** Pretending turns the conversation into a performance; your first response is usually reactive, and your real position appears after thought.  
**How.** Pause, then say what you genuinely think.  
**For a Staff Engineer.** If you're confused by a proposal, say so instead of nodding, after a moment to frame it.  
**Tensions.** YouTube: JeffersonFisher stresses not faking calm; YouTube: askvinh stresses not saying the first thing - complementary rather than opposed  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: askvinh ×1 · evidence: assertion 2 · situations: design-review, conflict-with-peer

> "you say that, "Yeah, I I totally understand. That makes sense." when inside you're really confused." — YouTube: JeffersonFisher, mcDWAdDNqII [06:07]

## 3. Open the conversation well

_The first lines set the tone: name the topic and destination, state good intent, defuse the predictable misreadings and skip the long run-up._

### D3.036 Open by naming the topic and where you want to end up · `core`

**Rule.** Start a hard conversation with a direct framing line that names the topic, the purpose and how you'd like it to end, instead of small talk, hedging or 'we need to talk'.  
**Why it works.** Not knowing where a talk is going triggers fear and defensiveness and makes the listener guess or jump to solutions. Naming the destination removes uncertainty, tells them when it's over, keeps you from rambling, and makes it harder for a dominant personality to drag the conversation elsewhere; whoever defines the purpose controls the narrative.  
**How.** Say 'I want to talk about the on-call rotation; I'd like us to leave with an agreed swap plan', or 'I need to tell you something about the launch', lower and slower. State what's out of scope; if it drifts, name what the conversation is for. Alternatively ask 'Can I share something that might help?'.  
**Limits.** If either person breaks the frame by bringing in other issues, the structure collapses; delivered with intensity it reads as aggressive.  
**For a Staff Engineer.** Open a tense 1:1 with a peer with 'I'd like to settle who owns the API and leave with one change we both try; the reorg is out of scope today.'  
**Sources.** YouTube: JeffersonFisher ×19; YouTube: alexanderlyon ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: assertion 18, anecdote 2, first-hand 1 · situations: conflict-with-peer, giving-feedback, 1on1-manager, meeting-facilitation, saying-no

> "Two, you tell them how you want to feel at the end of the conversation. That's the key." — YouTube: JeffersonFisher, FVzuY7-hWpE [32:14]

### D3.037 Ask for the conversation by naming the topic and the time it needs · `standard`

**Rule.** Don't send 'we need to talk' or 'got a second?'; name the specific topic, how much time it needs, and ask when they can meet.  
**Why it works.** A vague summons triggers fear of the unknown: the person imagines the worst, can't focus and arrives defensive. Underestimating time leaves them focused on getting out. Naming topic and size lets them prepare; pleasantry buffers and 'I hate to bother you' signal low confidence.  
**How.** Say 'I'd like 30 minutes to discuss my promo timeline; does Thursday work?'. For serious topics, schedule a few days out with a preview; then give it undivided attention.  
**Limits.** If a decision is truly urgent, don't wait; unnecessary in casual settings.  
**For a Staff Engineer.** Message your director 'Need 20 minutes this week about the Q3 plan risk' rather than 'quick chat?'.  
**Sources.** YouTube: JeffersonFisher ×12; The Next Conversation ×1 · evidence: assertion 12, first-hand 1 · situations: 1on1-manager, comp-negotiation, promo-case, decision-request, giving-feedback

> "I I'd like to talk to you about my salary. when's the best time we can visit?" — YouTube: JeffersonFisher, NM6_hl2D9Jc [1:21:59]

### D3.038 Get explicit agreement to the frame · `standard`

**Rule.** After stating the topic and desired outcome, get the other person's spoken agreement before you start; it works like a contract that keeps you both on track.  
**Why it works.** A 'yes' up front acts as an invisible contract people are reluctant to break; it confines the conversation to one issue, gives a shared destination, and makes off-topic tangents visibly out of bounds. Offering the choice to opt in removes the power struggle.  
**How.** Ask 'Does that sound okay?' and wait for the yes. You can also talk about the conversation itself ('I'd like to try something; are you open to it?').  
**Limits.** Setting a frame only after they say something you dislike is unfair; the frame binds you too (The Next Conversation).  
**For a Staff Engineer.** At the start of a contentious alignment meeting, getting everyone to agree 'we're deciding the storage layer, not the API' gives you a fair way to park tangents.  
**Sources.** YouTube: JeffersonFisher ×7; The Next Conversation ×1 · evidence: assertion 5, first-hand 2, anecdote 1 · situations: meeting-facilitation, cross-team-alignment, giving-feedback

> "Number one, you're going to begin with telling them what you want to talk about. Number two, you tell them, and this is the most important, how you want to end the conversation, what you want to walk away from." — YouTube: JeffersonFisher, nNAvD_XM4ps [01:00]

### D3.039 Open a hard conversation with reassurance and a frame · `standard`

**Rule.** Start a hard conversation by saying the relationship is safe, labelling it as hard, and naming the specific topics, instead of small talk or a long run-up.  
**Why it works.** Open loops and buried leads create a vacuum the listener fills with anxious speculation, defensiveness or fixing. Saying how it will end and narrowing the topics removes the fear of losing the relationship and keeps the talk from drifting forever.  
**How.** Open with something like: 'We're fine. This is a hard one, and I'm confident we can work it out. I want to talk about two things: X and Y.' Then get to the point.  
**For a Staff Engineer.** In a 1:1 with a report whose design was rejected, start with 'Your standing here isn't in question; I want to talk about how the review went and what to change for v2.'  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: assertion 3 · situations: giving-feedback, 1on1-manager, conflict-with-peer

> "I'm telling you this because I know we can handle it." — YouTube: JeffersonFisher, W7XQXXL_sk0 [24:19]

### D3.040 Signal good intent in a sentence, then be clear · `standard`

**Rule.** Open critical feedback or a hard conversation by briefly stating what you want for both of you (that you want to help, that you may be wrong), then name the issue.  
**Why it works.** When people are unsure of your intent they assume the worst; framing the talk only around their behaviour signals criticism. A sentence of care lowers defensiveness enough for direct challenge to land, even with a near-stranger, and builds trust itself.  
**How.** Say 'I want this project to succeed and I want us to keep working well together; something is getting in the way', then the specific feedback.  
**Limits.** It doesn't guarantee they won't get defensive later; you may need to return to it.  
**For a Staff Engineer.** Before telling a peer from another org their RFC misses a failure mode: 'I want this to get approved and I may be missing context, but...'.  
**Sources.** Radical Candor ×2; Crucial Conversations ×1 · evidence: assertion 2, first-hand 1 · situations: giving-feedback, conflict-with-peer, design-review

> "When you start the conversation by sharing your good intent, you lay the foundation for safety." — Crucial Conversations, Share Your Good Intent

### D3.041 Skip the small talk and say why you are telling them · `standard`

**Rule.** Open a hard conversation by thanking them for their time and stating your reason for raising it ('I'm telling you this because...'), not with pleasantries.  
**Why it works.** Small talk followed by a pivot feels like an ambush and makes the bad news more jarring; long warm-ups are really fear and blur the point. Stating your motive up front frames how the content is heard and usually gets a matching response, unlike 'I like you, but...' where the 'but' cancels the first half. Telling them you trust them to handle it makes directness feel like respect rather than something to fret over.  
**How.** Thank them for making time, then say 'I'm telling you this because I care / because I want us aligned', and get to the point. Signal that you trust them to handle it instead of apologising in advance for upsetting them.  
**For a Staff Engineer.** In a 1:1 to tell a peer their design has a serious flaw, skip the weekend chat and open with 'Thanks for the time. I'm raising this because I want this launch to land.'  
**Sources.** YouTube: JeffersonFisher ×7 · evidence: assertion 6, first-hand 1 · situations: giving-feedback, conflict-with-peer, 1on1-manager

> "But if I start with I'm telling you this because I care about you. I'm telling you this because I know you can handle it." — YouTube: JeffersonFisher, L3dID9caPxQ [56:39]

### D3.042 Admit a little of your nerves · `standard`

**Rule.** Briefly name your nerves, or that your thoughts aren't fully formed, at the start of a hard conversation instead of masking them.  
**Why it works.** Perfection isn't relatable but struggle is: people root for someone who admits nerves and become more cooperative. It breaks the ice, gets the unspoken fear into the open, signals the topic is serious and frames the talk as evolving so you don't need a perfect script.  
**How.** One sentence: 'I've been dreading this conversation' or 'My thoughts aren't fully formed; will you hear me out?'. Say you're raising it because you trust you can both handle it, then move to the topic.  
**Limits.** Reveal a little, not a lot; fake vulnerability used as a jab ('I struggle to understand how you could possibly...') fails.  
**For a Staff Engineer.** Opening a 1:1 with a peer whose design you need to block with 'Honestly, this is awkward for me to bring up' lowers defences more than a polished script.  
**Sources.** YouTube: JeffersonFisher ×7; YouTube: NewelOfKnowledge ×1 · evidence: assertion 6, anecdote 2 · situations: conflict-with-peer, giving-feedback, 1on1-manager

> "vulnerability is wonderful in conversation because it naturally removes people's defenses." — YouTube: JeffersonFisher, Ov_coMj1DuQ [1:12:46]

### D3.043 Open with the neutral 'third story' · `standard`

**Rule.** Open by describing the problem as a neutral observer would, as a difference between your views, and invite them to work on it with you.  
**Why it works.** Starting from your own story, where they're the problem, is heard as accusation and gets a counterattack. A description both can sign on to legitimises both stories. It doesn't mean giving up your view; it separates substance from the relationship, and views often shift after exploring both.  
**How.** Say 'We see the rollout differently: you prioritise speed, I'm worried about rollback. Can we figure it out together?'  
**Limits.** Even a good neutral opening won't stop all defensiveness; be ready to keep going.  
**For a Staff Engineer.** Opening a disagreement with another staff engineer as 'we have two reasonable views on the data model' keeps it about the design.  
**Sources.** Difficult Conversations ×3 · evidence: assertion 2, anecdote 1 · situations: conflict-with-peer, design-review, cross-team-alignment

> "Notice that you began the conversation from inside your story. Where he’s the problem." — Difficult Conversations, Step Three: Start from the Third Story

### D3.044 Your approach sets how defensive they get · `standard`

**Rule.** When someone gets defensive, look first at how you opened; the tone and framing you use is the tone you get back.  
**Why it works.** How sharply you come at someone largely decides whether they open up or guard. Openings framed from your own story imply they are the problem. Communication style is contagious: calm, rational speech draws out the same, emotional speech invites emotion, and openness invites openness because people perform when they fear speaking.  
**How.** Check your opening line for the implicit judgment it carries before you say it. Open in the calm, non-blaming tone you want back, and be open yourself to lower the other person's fear of speaking.  
**Limits.** Some people get defensive no matter what; a good approach lowers the odds, and polite wording alone doesn't fix an opener that is still your story.  
**For a Staff Engineer.** Before raising a reliability concern with another team's lead, rewrite 'your service keeps breaking us' into a neutral shared-problem opener.  
**Sources.** YouTube: NewelOfKnowledge ×2; YouTube: JeffersonFisher ×1; Difficult Conversations ×1; YouTube: alexanderlyon ×1 · evidence: assertion 5 · situations: conflict-with-peer, giving-feedback, cross-team-alignment

> "when somebody gets defensive with you, what I need you to first think of is, okay, I I need to to first take a moment to retool how I approach that question" — YouTube: JeffersonFisher, d1_LIMbYiTk [03:04]

### D3.045 Expect pushback after a good opening; get curious, don't defend · `standard`

**Rule.** Blame, even implied, triggers defence, and people may still attack after a good opening; don't defend yourself yet, listen with curiosity.  
**Why it works.** Accused people defend themselves with emotion, interruptions and finger-pointing instead of learning. They are still inside their own story where you are the problem, which is normal; defending early locks both into opposing positions.  
**How.** Expect the counterattack, let it pass, and ask about their view before stating yours again.  
**For a Staff Engineer.** When a peer reacts to your review comment with 'you never understood this system', ask what you're missing before correcting the record.  
**Sources.** Difficult Conversations ×2 · evidence: anecdote 1, assertion 1 · situations: conflict-with-peer, receiving-criticism, being-blamed

> "That’s normal, and you don’t need to defend yourself right now. You can later, if you feel you need to." — Difficult Conversations, Step Three: Start from the Third Story

### D3.046 Open with a concerned question, not a verdict · `standard`

**Rule.** When you raise a problem with someone's behaviour, open with a question that shows concern and addresses the underlying issue, not a conclusion about the incident.  
**Why it works.** The first sentence sets the direction of the whole exchange; leading with a verdict and no curiosity triggers defensiveness. Bad behaviour is often a symptom with a cause you can't see; asking protects the relationship.  
**How.** Ask 'Hey, things seemed off in the meeting; is everything okay?' before saying the thing. Lead with the pain or pressure behind the behaviour rather than the 'spilt milk'.  
**Limits.** Sometimes the person really is just a jerk; the source still prefers erring on the side of the best assumption.  
**For a Staff Engineer.** Instead of telling a tech lead 'you've been dismissive in reviews', ask how the deadline pressure is landing on them, then raise the review behaviour.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: first-hand 1, anecdote 1, assertion 1 · situations: giving-feedback, conflict-with-peer, 1on1-manager

> "This boss failed because he led with criticism and critique rather than any show of concern." — YouTube: JeffersonFisher, feflT5dNucM [05:03]

### D3.047 Say their worst thoughts about you first · `standard`

**Rule.** Before a mistake, unwelcome news or a hard request, voice the negative things they might think of you, as predictions rather than denials.  
**Why it works.** Running toward the problem defuses their judgement before it hardens; spoken aloud, the accusations sound exaggerated so the other side tends to contradict them, and lowered expectations make the real news land better. Denying a negative ('I don't mean to offend you') primes it.  
**How.** Write the list beforehand. Open with 'You're probably thinking I dropped the ball and should have flagged this weeks ago...', then deliver and let them respond.  
**Limits.** Phrased as a denial it backfires; used to anchor a low offer it is a negotiation tactic, so be wary when someone does it to you before a lowball.  
**For a Staff Engineer.** Telling your director 'you may feel I should have raised this slip sooner, and you'd be right' takes the heat out of the delay conversation.  
**Tensions.** YouTube: JeffersonFisher advises stating what you are NOT trying to do, while YouTube: JeffersonFisher and YouTube: NewelOfKnowledge warn that denial-style phrasing primes the negative.  
**Sources.** Never Split the Difference ×2; YouTube: NewelOfKnowledge ×2; YouTube: JeffersonFisher ×2 · evidence: first-hand 2, assertion 2, anecdote 2 · situations: exec-update, deadline-pressure, conflict-with-peer, scope-negotiation, 1on1-manager, giving-feedback

> "the principle here is run to trouble soon as you've made a mistake or messed up apologize straight away and label the negative as intensely as you" — YouTube: NewelOfKnowledge, kuaZze8lvrE [15:11]

### D3.048 Predict the bad reading instead of disclaiming it · `standard`

**Rule.** Drop 'Don't take this the wrong way, but' and trailing qualifiers; say it straight, or predict the reading ('This will probably sound blunt').  
**Why it works.** A disclaimer primes the very reading it denies and 'but' erases what came before; people like to correct you, so naming the reading you fear makes them push back against it. A trailing 'I think?' takes back the certainty you just gave.  
**How.** Name the label you fear ('You might think this is coming on too strong'), then say it, and end statements with a full stop.  
**For a Staff Engineer.** Before flagging a senior peer's design flaw, say 'This may sound like nitpicking' rather than 'no offence, but'; in an exec update, 'We should delay the launch' carries.  
**Sources.** YouTube: JeffersonFisher ×8; Never Split the Difference ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 10 · situations: giving-feedback, design-review, exec-update, pushback-from-senior, presenting

> "But just has a way of deleting everything you said before." — YouTube: JeffersonFisher, 9e8607EfUP4 [00:00]

### D3.049 Use 'don't / do' to clear up a misread intent · `standard`

**Rule.** When someone misreads your purpose, say what you don't intend, then what you do, without diluting your message; use it in advance when you can predict the misreading.  
**Why it works.** The 'don't' part addresses the misunderstanding that broke safety; arguing over the misunderstanding deepens it. Heading off a predictable misreading prevents the breach, and naming the feeling an unwelcome answer may cause and ruling out the feared motive stops them filling in the worst explanation.  
**How.** 'I don't want you to think I'm unhappy with your work; I do want to talk about the deadline.' For unwelcome answers, name the likely feeling, say what it's not about, and leave the door open.  
**Limits.** It doesn't fix genuinely different purposes. Used to apologise or water down your view, it defeats the purpose.  
**For a Staff Engineer.** Before critiquing a peer's RFC: 'This isn't about whether the project should happen; it's about the rollout plan.'  
**Sources.** Crucial Conversations ×3; YouTube: JeffersonFisher ×1 · evidence: assertion 3, anecdote 1 · situations: design-review, giving-feedback, saying-no

> "Contrasting is a don’t/do statement that fixes misunderstandings" — Crucial Conversations, Contrast to Fix Misunderstandings

### D3.050 Fix their read of your intent, not the message · `niche`

**Rule.** When people get defensive, it's usually because of why they think you're saying something, not what you say; restore their trust in your intent and respect rather than watering down the message.  
**Why it works.** Listeners speculate whether a message signals disrespect or malicious intent; when they trust your motives and respect, they can absorb even harsh feedback.  
**How.** Address the perceived intent and respect directly, then keep the content intact.  
**Limits.** If you actually do have a bad intent toward them, they are reading you correctly; fix your own motives first.  
**For a Staff Engineer.** If a team bristles at your design-review critique, clarify that you want their launch to succeed and respect the work, rather than softening the technical concern into nothing.  
**Sources.** Crucial Conversations ×1 · evidence: assertion 1 · situations: giving-feedback, design-review, conflict-with-peer

> "People never become defensive about what you’re saying (the content of your message). They become defensive because of why they think you’re saying it (the intent)." — Crucial Conversations, STEP OUT. MAKE IT SAFE. THEN STEP BACK IN

### D3.051 Protect their face: affirm value and autonomy before the hard part · `standard`

**Rule.** Before a request or criticism, affirm the person's competence and value and minimise imposition by acknowledging their autonomy.  
**Why it works.** A request or criticism threatens self-image (wanting to be respected) and freedom from imposition; threatened people resist. Explicit appreciation removes the threat and makes people more conciliatory. Autonomy, appreciation, affiliation, role and status drive most emotions in negotiations.  
**How.** Appreciate them genuinely first, offer flexibility, and watch for which of the five concerns you might be trampling.  
**For a Staff Engineer.** When asking a senior peer to rework their design, acknowledge their depth on the system and offer options on how and when.  
**Sources.** YouTube: alexanderlyon ×2; Getting to Yes ×1; Getting to Yes: Negotiating Agreement Without Giving In ×1 · evidence: research 2, anecdote 1, assertion 1 · situations: giving-feedback, design-review, cross-team-alignment

> "If I were to use positive face (politeness) I would build them up and show them that I respect and esteem them." — YouTube: alexanderlyon, Oc9t48GI0JA [03:00]

### D3.052 Open hard conversations by affirming value · `niche`

**Rule.** Start a critical conversation by sincerely affirming the person's worth and track record.  
**Why it works.** People remember beginnings and endings most; early reassurance of worth lowers fear, and defensiveness is mostly fear and insecurity.  
**How.** Open with genuine recognition of their value before the criticism.  
**For a Staff Engineer.** When telling a strong senior their latest project missed the mark, open by noting what their record shows about them, so they hear the rest as a correction, not a verdict.  
**Tensions.** YouTube: JeffersonFisher, see D10.041 say compliments before bad news sound fake.  
**Sources.** The Charisma Myth ×1 · evidence: research 1 · situations: giving-feedback

> "If you start your criticism with a positive beginning, it will affect the rest of the experience." — The Charisma Myth, Critical Delivery

### D3.053 Ask permission to think out loud · `niche`

**Rule.** At the start of a hard conversation, state the goal and ask permission to say things messily without needing an immediate response.  
**Why it works.** A stated goal puts both on the same team; permission removes pressure to rebut every half-formed point, so you can get it all out first.  
**How.** Say 'I want us to fix X; can I get this out messily and you don't need to respond yet?'.  
**For a Staff Engineer.** Use it in a skip-level when you're raising a vague concern about team direction you haven't fully formed.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: assertion 2 · situations: 1on1-manager, skip-level, conflict-with-peer

> "I need permission from you to say things even if they don't make sense" — YouTube: JeffersonFisher, hNM9hMZpEn0 [50:53]

### D3.054 Set norms for the room, not demands on the person · `niche`

**Rule.** To invite candour before a tense meeting, describe the space ('this is a room where we can be transparent') instead of telling the person 'I need you to be honest'.  
**Why it works.** A demand implies you don't trust them; talking about the room is impersonal, applies to both of you and gives a roadmap, so people relax their defences and almost always agree.  
**How.** Open with a shared norm about the conversation rather than a request aimed at them.  
**For a Staff Engineer.** Opening a postmortem with 'This is a blameless room; we're here to understand the system' gets more candour than asking the on-call engineer to be honest.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: assertion 2 · situations: incident-postmortem, meeting-facilitation

> "Rather than trying to define the person, define the space." — YouTube: JeffersonFisher, 8eSxCeQZ1N4 [40:37]

### D3.055 Chunk hard conversations: facts, feelings, fixes · `niche`

**Rule.** Break a hard conversation into chunks: facts first, then feelings, then fixes.  
**Why it works.** Trying to explain everything in one breath piles pressure on the outcome; small segments give quick wins that build confidence.  
**How.** Plan the three segments and move through them in order.  
**For a Staff Engineer.** Telling a peer their team's service caused an outage: agree the facts, acknowledge frustration, then discuss fixes.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: assertion 1 · situations: conflict-with-peer, giving-feedback, incident-postmortem

> "break the conversation down into bite-sized chunks if you try to explain the whole situation and one breath it puts way too much pressure on the outcome" — YouTube: JeffersonFisher, 7-wpWjeytzc [00:00]

### D3.056 Have hard conversations side by side · `niche`

**Rule.** Hold difficult conversations while walking, outside or over food rather than across a table.  
**Why it works.** Facing the same direction feels collaborative; walking releases nervous energy, removes forced eye contact and gives a clear end; eating slows the pace.  
**How.** Suggest a walk or coffee for the tough talk.  
**For a Staff Engineer.** Take a struggling peer for a walk to discuss their stalled project instead of a conference room.  
**Sources.** Radical Candor ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 2 · situations: 1on1-manager, conflict-with-peer, giving-feedback

> "walking and looking in the same direction often feels more collaborative than sitting across a table and staring each other down." — Radical Candor, Walk, don’t sit

## 4. Listen until they feel understood

_Go in to learn, make them feel heard before you argue, and ask open questions that draw out their reasoning._

### D3.057 Go in to learn, not to prove · `core`

**Rule.** Enter a disagreement or hard conversation aiming to learn their story and why they see it differently, expressing your view and solving together, rather than delivering a verdict or proving them wrong.  
**Why it works.** The harder you push to prove someone wrong, the more firmly they hold their view and the less information they give you. A message-delivery stance triggers defence and a battle of competing messages; a win-purpose produces 'why can't they see it', while an understanding-purpose produces useful questions. Honest curiosity lowers defences, reveals what you misunderstood and turns a contest into an exchange.  
**How.** Before criticising a view, ask why they hold it and ask yourself 'where is this coming from, what can I learn?'. Write three purposes beforehand: what to learn, what to share, what to solve together. You don't have to counter every opinion; respond to feelings as well as facts, and check your ego.  
**Limits.** What you share depends on context and relationship.  
**For a Staff Engineer.** When another team pushes back on your migration plan, open by asking what they're worried about and why before defending the plan; you'll often find the constraint you missed.  
**Sources.** YouTube: JeffersonFisher ×14; Difficult Conversations ×5; YouTube: askvinh ×2; The Manager's Path ×1; The Next Conversation: Argue Less, Talk More ×1; Difficult Conversations: How to Discuss What Matters Most ×1 · evidence: assertion 17, first-hand 7 · situations: conflict-with-peer, design-review, cross-team-alignment, pushback-from-senior

> "When you disagree with something, stop to ask why. Not every disagreement is an undermining of your authority." — The Manager's Path, Correcting a Culture of Fear

### D3.058 Aim to be understood, not to extract an admission · `core`

**Rule.** Lower the goal of a disagreement from 'they admit I'm right' or 'they apologise' to mutual understanding, and expect a real change of mind to take several conversations.  
**Why it works.** 'Admit I'm right' is a bar almost nobody clears in one sitting; deep beliefs are tied to identity, and demanding an admission backs people into a corner. Feeling understood builds the trust that lets views shift over time. A quick 'you're right' is usually a brush-off: people agree in theory without owning the conclusion.  
**How.** Ask how they saw it and share how you saw it, talk about impact rather than insisting they concede, and move to next steps without requiring a confession. Treat 'you're right' as a sign you don't yet have real buy-in.  
**Limits.** Pushing evidence hard can drive the person closer to their original position.  
**For a Staff Engineer.** Shifting a principal engineer's long-held stance is a multi-month campaign of 1:1s, not one RFC thread; in a blameless postmortem, focusing on how each side saw events gets to fixes faster than pressing someone to own the mistake.  
**Sources.** YouTube: JeffersonFisher ×6; Difficult Conversations: How to Discuss What Matters Most ×1; Never Split the Difference ×1; Difficult Conversations ×1 · evidence: assertion 7, anecdote 1, first-hand 1 · situations: cross-team-alignment, conflict-with-peer, pushback-from-senior, incident-postmortem

> "And instead, you have to see that if you want to change someone's mind, you better be ready to have multiple conversations." — YouTube: JeffersonFisher, h5OXKVZgknk [52:35]

### D3.059 Say you're not trying to change their mind · `standard`

**Rule.** Tell the other person explicitly that you don't need to change their mind; you want to understand them and be understood, and show that you do.  
**Why it works.** Removing the pressure to concede grants autonomy and removes their need to defend, which relieves fight-or-flight and paradoxically makes them more open. Connection needs both understanding and visible acknowledgement: understanding they can't see doesn't register.  
**How.** Say 'I'm not trying to change your mind, I just want to understand where you're coming from' (or 'want you to understand where I'm coming from'), then reflect what you understood and check it landed.  
**For a Staff Engineer.** When another senior engineer has dug into a technology choice, or at the start of a cross-team alignment meeting, lowering the stakes this way often gets them to engage with your data.  
**Sources.** YouTube: JeffersonFisher ×6; The Next Conversation: Argue Less, Talk More ×1 · evidence: assertion 5, first-hand 2 · situations: conflict-with-peer, pushback-from-senior, cross-team-alignment, design-review

> "because now you have given me autonomy and agency and respect to have my own opinion so now I'm actually open to changing it" — YouTube: JeffersonFisher, x48578Nmt1M [52:38]

### D3.060 Restate their view to their satisfaction before giving yours · `core`

**Rule.** Before making your case, listen fully and paraphrase the other side's position, as fairly as they would, until they agree you've got it; when they won't listen to you, listen to them first.  
**Why it works.** People who don't feel understood keep re-arguing and can't take in your view; visible receptiveness is a major driver of influence when views are opposed and is reciprocated. Once they know you understand, they can't dismiss your disagreement as misunderstanding, and listening reveals the real concerns you need to address.  
**How.** Listen without interrupting, acknowledge instead of 'yes, but', restate their case and ask 'what did I miss?', then say where and why you differ. If your feelings are too strong to listen, say a one-line headline of your reaction first. With people who don't reciprocate, agree up front that you'll each hear the other out.  
**Limits.** Only works if you're genuinely open; used as a technique to manipulate it feels robotic. You can't force people to listen, and they may still not be persuaded.  
**For a Staff Engineer.** In a contentious design review, open with 'let me make sure I have your concern right...' and get a yes before you argue; the room stops relitigating and starts listening.  
**Sources.** Difficult Conversations ×8; Getting to Yes: Negotiating Agreement Without Giving In ×2; Getting to Yes ×2; How to Win Friends and Influence People (updated 2022) ×2; YouTube: JeffersonFisher ×2; YouTube: JeffSu ×1; YouTube: NewelOfKnowledge ×1; Think Faster, Talk Smarter ×1; The Next Conversation ×1; Never Split the Difference ×1; Crucial Conversations ×1 · evidence: assertion 10, anecdote 8, research 4 · situations: design-review, conflict-with-peer, pushback-from-senior, cross-team-alignment, meeting-facilitation, decision-request

> "If you can put their case better than they can, and then refute it, you maximize the chance of initiating a constructive dialogue on the merits and minimize the chance of their believing you have misunderstood them." — Getting to Yes: Negotiating Agreement Without Giving In, Communication

### D3.061 Paraphrase and check, both ways · `standard`

**Rule.** Prove you're listening by restating the essence of what they said in your own shorter words and asking if you got it right; after a hard message of your own, check it was actually received.  
**Why it works.** In tense conversations people suspect you're waiting to talk and repeat themselves when they see no sign their point landed. A paraphrase lets them correct you, removes their need to repeat, and once confirmed they're far more likely to listen. Emotional or preoccupied listeners often miss a conflict-laden message.  
**How.** Paraphrase ('So the main risk you see is...'), check ('Did I get that right?'), correct until they say yes; park their point if needed and finish yours. After your hard message, ask them to play it back in their own words.  
**Limits.** Rote formulas or mechanical repetition sound robotic; asking someone to restate your request can feel condescending; used to interrogate it backfires.  
**For a Staff Engineer.** In a contentious RFC review, paraphrase the blocker's objection and get confirmation before responding; after telling a peer team their launch is blocked, ask what they'll change.  
**Sources.** YouTube: JeffersonFisher ×3; Difficult Conversations ×2; YouTube: NewelOfKnowledge ×2; YouTube: alexanderlyon ×1; Crucial Conversations ×1; YouTube: askvinh ×1; High Output Management ×1; Think Faster, Talk Smarter ×1 · evidence: assertion 6, research 2, anecdote 2, first-hand 2 · situations: design-review, conflict-with-peer, being-interrupted, giving-feedback, pushback-from-senior

> "once I repeat back what I heard you say, ask if I got it right. Did Did I hear you correctly?" — YouTube: JeffersonFisher, GNMJTmayIQo [18:12]

### D3.062 Mirror their key words to draw them out · `standard`

**Rule.** Repeat back the last one to three key words they said as a soft question, then stay silent and let them elaborate.  
**Why it works.** Hearing their own words reflected proves you listened and invites them to go deeper, often revealing more; a direct 'what do you mean by that?' sounds like a challenge. Open how/what questions make people volunteer information, and a mirror lets pushy people hear themselves and soften without losing face.  
**How.** Pick the single thread that stood out, echo it with a rising tone ('...too risky?'), then wait. Summarise with a metaphor when you've got it.  
**Limits.** Done constantly it sounds robotic; it fails if you follow it with more talk; not the tool for genuinely inappropriate topics.  
**For a Staff Engineer.** When a VP says 'this needs to be done by Friday', a calm 'By Friday?' and silence often surfaces the real constraint.  
**Sources.** Never Split the Difference ×4; YouTube: JeffersonFisher ×4; YouTube: askvinh ×4; The Next Conversation: Argue Less, Talk More ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 6, first-hand 4, anecdote 3, research 1 · situations: pushback-from-senior, design-review, deadline-pressure, 1on1-manager, interview, scope-negotiation, cross-team-alignment

> "Ask someone, “What do you mean by that?” and you’re likely to incite irritation or defensiveness. A mirror, however, will get you the clarity you want while signaling respect and concern for what the other person is saying." — Never Split the Difference, HOW TO CONFRONT—AND GET YOUR WAY—WITHOUT CONFRONTATION

### D3.063 Don't compose your reply while they're talking · `standard`

**Rule.** Listen fully instead of planning your response while the other person is still speaking; wait until they finish.  
**Why it works.** You can't build a response and take in what's being said at the same time, like reading a letter while writing the reply. Rehearsing a rebuttal makes you miss information and mischaracterize their point, shows on your face, and tells them your words matter more than theirs.  
**How.** Let them finish their thought, don't finish their sentences, ask clarifying questions, then form your reply.  
**For a Staff Engineer.** When fielding pushback in a design review, listening to the whole objection before answering avoids rebutting a point nobody made.  
**Sources.** YouTube: JeffersonFisher ×5; YouTube: alexanderlyon ×4; The Charisma Myth ×1; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 6, assertion 5 · situations: design-review, receiving-criticism, conflict-with-peer, 1on1-manager

> "Like you can't read that letter and write a response at the same time. Well, that's what we do all the time." — YouTube: JeffersonFisher, Wg2d1dQgEF4 [37:31]

### D3.064 Don't interrupt, especially someone raising a criticism · `standard`

**Rule.** Don't interrupt others - even enthusiastically - and let a critic finish completely before correcting any facts.  
**Why it works.** Being cut off always produces a twinge of resentment; raising an issue is a vulnerable act, and interrupting or fact-checking leaves them unheard, which enlarges and prolongs the conflict.  
**How.** Hold corrections until they have fully offloaded; let others interrupt you without fighting for the turn.  
**For a Staff Engineer.** When a peer team lays out complaints about your service, let them finish before disputing the incident count.  
**Tensions.** The Charisma Myth (Charisma Myth) says let others interrupt you without fighting; YouTube: JeffersonFisher, see D3.321 and YouTube: alexanderlyon, see D6.143 say call out or hold the floor.  
**Sources.** The Charisma Myth ×1; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 1, assertion 1 · situations: receiving-criticism, conflict-with-peer

> "listen just to understand which means don't interrupt do not refute their arguments and do not correct facts" — YouTube: NewelOfKnowledge, VJFa_mmW-gw [03:03]

### D3.065 Let an upset person empty out before you respond · `core`

**Rule.** When someone is angry or has a grievance with you, let them say everything without interrupting, rebutting or fixing, before you offer anything.  
**Why it works.** A full glass can't take in new thoughts; people can't hear your view until they've emptied out their own. Nobody stays at peak anger long, and venting to an attentive listener releases emotion. Interrupting says your words matter more and keeps the anger trapped; 'yeah, but' erases the acknowledgment. Emotion lingers physically even after logic has shifted, so give them time even after the concern is addressed.  
**How.** Listen quietly, ask questions until you understand the complaint precisely, ask 'Anything else?', and drop 'no, but'. Then ask them to repeat key points and ask factual questions, which engage analytical thinking. If needed, return to the topic once they've settled.  
**Limits.** Venting is risky if it provokes an emotional counter-reaction that escalates into a quarrel (Getting to Yes: Negotiating Agreement Without Giving In).  
**For a Staff Engineer.** When a partner team lead calls to complain about your service's outage, let them finish completely before you explain root cause or remediation.  
**Sources.** YouTube: JeffersonFisher ×5; YouTube: NewelOfKnowledge ×2; The Charisma Myth ×1; Getting to Yes: Negotiating Agreement Without Giving In ×1; How to Win Friends and Influence People (updated 2022) ×1; Crucial Conversations ×1 · evidence: assertion 8, first-hand 2, anecdote 1 · situations: incident-postmortem, being-blamed, conflict-with-peer, cross-team-alignment

> "just when you think that they're done you can ask anything else and they'll either have something else or they'll be done and then you can address the point" — YouTube: JeffersonFisher, jAYlzwIWfkw [00:00]

### D3.066 Ask one question, then listen with short turns · `standard`

**Rule.** Ask a good open question, then mostly listen: brief acknowledgements, pauses and silence, without judging, one-upping, advising or telling your own similar story.  
**Why it works.** Being heard tells people they're not alone; each bad listening habit moves the spotlight to you so they feel unheard. A question followed by silence is the core pattern of good listeners, and filler talk wears people out.  
**How.** Keep your turns short ('That sounds rough', 'Then what happened?'), cap yourself at three or four sentences, and be comfortable with silence.  
**For a Staff Engineer.** In a 1:1 where someone is frustrated about a reorg, or in a skip-level, ask one question and let them talk before offering any context.  
**Sources.** YouTube: alexanderlyon ×3; YouTube: JeffersonFisher ×2; YouTube: askvinh ×2 · evidence: first-hand 4, assertion 3 · situations: 1on1-manager, skip-level, team-crisis, conflict-with-peer, networking

> "Great listeners are not eager to take their own big talking turn or to jump in with a story to match your story." — YouTube: alexanderlyon, -To0iomoXYw [05:04]

### D3.067 Ask what and how, not why · `core`

**Rule.** To understand someone, especially when you disagree, ask open what/how/when/where questions instead of 'why' or closed yes/no questions.  
**Why it works.** 'Why' implies blame, questions the person rather than the decision, and demands justification, so people get defensive or clam up. What gathers information and how asks about process, both inviting thought and the story behind the position, which surfaces the underlying need. Closed does questions end the conversation with a yes or no.  
**How.** Rephrase 'Why did you choose X?' as 'What made X the best option?' or 'How did you land on X?'; 'How come...?' is a softer alternative. Avoid conclusions posing as questions ('Just to be clear, you're telling me...'). Aim to understand rather than to prove.  
**Limits.** 'Explain to me how X' used as a disguised challenge shuts people down like 'why'. Asking about feelings can sound like playing psychologist unless you share your own first.  
**For a Staff Engineer.** In design reviews, 'what constraints pushed you toward eventual consistency?' gets better answers than 'why didn't you use transactions?'.  
**Sources.** YouTube: JeffersonFisher ×7; YouTube: NewelOfKnowledge ×2; The Next Conversation ×1; YouTube: JeffSu ×1 · evidence: assertion 8, first-hand 2, anecdote 1 · situations: design-review, conflict-with-peer, incident-postmortem, 1on1-manager

> "Why is seeking justification? And we don't like when somebody asks me to justify my position. Feels like you're questioning my autonomy." — YouTube: JeffersonFisher, K3-N5PwGpcI [05:04]

### D3.068 Don't open a confrontation with 'why' · `standard`

**Rule.** Don't start a grievance or confrontation with 'Why did you...?', a 'you' statement, or telling people what they think or feel; ask about what happened instead.  
**Why it works.** 'Why did you do that?' lands as a challenge to autonomy and competence and triggers a defensive 'because I wanted to' before any real discussion. Sentences that start with 'you' feel like an attack, and telling people what they feel invites contradiction.  
**How.** Open with 'What happened with...?' or 'Walk me through...' and describe your own experience.  
**For a Staff Engineer.** In an incident review, 'what led to the config change?' gets a story; 'why did you push that change?' gets a defence.  
**Sources.** YouTube: JeffersonFisher ×6 · evidence: assertion 6 · situations: incident-postmortem, giving-feedback, conflict-with-peer

> "What you don't want to do is start off with a why, like pushing the why question." — YouTube: JeffersonFisher, CQbCdKB3f9U [45:37]

### D3.069 Don't cross-examine; ask only to learn · `standard`

**Rule.** Don't use chains of leading questions to prove a point to people you work with; ask a question only if you genuinely want to learn, and share contrary observations as yours.  
**Why it works.** Questions that are really arguments are recognised as traps and make people feel prosecuted; they win the point and damage the relationship.  
**How.** State your contrary observation as your own and ask how they see it, assuming they've thought about it and have a different story.  
**Limits.** Cross-examination works in adversarial settings like a courtroom, not between people who need each other.  
**For a Staff Engineer.** In a postmortem, 'Did you check the dashboard? And you didn't page anyone?' is cross-examination; 'I saw the alert fired at 2:10 - what did it look like from your side?' is learning.  
**Sources.** YouTube: JeffersonFisher ×4; Difficult Conversations ×2 · evidence: first-hand 4, assertion 2 · situations: incident-postmortem, design-review, conflict-with-peer

> "Like I'm using my questions to prove my point for me." — YouTube: JeffersonFisher, CQbCdKB3f9U [55:50]

### D3.070 Ask probing questions with a curious tone · `niche`

**Rule.** Deliver tough, evidence-probing questions with curiosity and composed body language so you sound like you want to understand, not cross-examine.  
**Why it works.** Probing questions read as blunt; tone decides whether you're helping or putting someone on the hot seat. Others usually share the concern.  
**How.** Soften your voice, lean in with interest, and frame it as wanting to understand.  
**Limits.** Sounding like a lawyer puts people on the defensive.  
**For a Staff Engineer.** In design reviews, ask 'What data gave us confidence in that?' with genuine curiosity.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: assertion 2 · situations: design-review, meeting-facilitation

> "Soften tough" — YouTube: alexanderlyon, tycEIMnRpxs [13:10]

### D3.071 Probe reasoning with a label, not a gotcha question · `niche`

**Rule.** To learn why someone said something, say 'It sounds like you have a reason for saying that' rather than 'What makes you say that?', and never disguise a conclusion as a clarifying question.  
**Why it works.** What is behind a statement matters more than the statement; a label invites the reason and gets a straight, low-effort answer, while a 'what' question forces effortful deliberation. A restatement that sets up a gotcha ('just to be clear, you're telling me...') is heard as positioning and escalates.  
**How.** Use 'Seems like there's a reason behind that' and wait. If you want to check understanding, ask genuinely, not to trap them.  
**For a Staff Engineer.** When a staff peer says 'this migration will never work', 'Sounds like you've seen something that makes you say that' surfaces the real risk faster than cross-examining.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: assertion 2, first-hand 1 · situations: design-review, cross-team-alignment, conflict-with-peer

> "if I say what makes you say that the word what causes you to stop and think you're going to go into indepth thinking which means you may not have the energy to answer" — YouTube: JeffersonFisher, jC30mx2ozLI [25:19]

### D3.072 Ask about what was left unsaid · `niche`

**Rule.** Ask about impact, exceptions and emotion the speaker didn't mention, and follow up on strong emotions with real questions rather than a platitude.  
**Why it works.** What's left out often holds the strongest feelings or the more useful angle; a quick 'that sucks' misses the chance to connect.  
**How.** Ask 'how did that affect you?' or 'any exceptions?'; ask a few follow-ups when emotion shows.  
**For a Staff Engineer.** When a report mentions in passing that the reorg was 'fine', ask how it's affected their team.  
**Sources.** Think Faster, Talk Smarter ×1; YouTube: askvinh ×1 · evidence: first-hand 1, assertion 1 · situations: 1on1-manager, giving-feedback

> "We can remark on what we just heard and clarify the speaker’s meaning by asking about something they omitted." — Think Faster, Talk Smarter, Step #2—Make Space for Reflection

### D3.073 Trade the data behind conclusions · `standard`

**Rule.** When you disagree, stop trading bottom-line conclusions; share the information behind yours and ask for the observations behind theirs.  
**Why it works.** Each conclusion makes sense only within the person's own story, so trading conclusions transfers no information; your data is often invisible to them, and their concrete data reveals hidden criteria you can act on.  
**How.** Ask 'What have you seen that leads you there?' and share 'Here's what I've seen'.  
**For a Staff Engineer.** When your manager says you're 'not operating at staff level', ask for the concrete observations behind it.  
**Sources.** Difficult Conversations ×2; Difficult Conversations: How to Discuss What Matters Most ×1 · evidence: anecdote 2, assertion 1 · situations: receiving-criticism, promo-case, design-review

> "it helps to ask them to be more explicit about their reasoning and their vision." — Difficult Conversations, Ask for More Concrete Information

### D3.074 Protect your own view while listening · `standard`

**Rule.** Treat listening as a deliberate choice, and protect your own position while doing it: if you over-empathize, hold hard conversations in stages; if you can't listen, voice your own strong feelings first.  
**Why it works.** Listening costs time and energy and can soften your resolve, but refusing to listen forfeits information that improves strategy and messaging. Empathic people immersed in the other side's view can adopt their solution and leave without saying what they wanted. Buried emotions keep pulling attention back to your own grievance.  
**How.** Decide consciously whether listening is worth it here. If you tend to over-empathize, postpone decisions until you have reconnected with your own view, and split the conversation into sessions. If you notice you can't attend to them, name your own feeling first so your attention is freed.  
**For a Staff Engineer.** In a cross-team negotiation over ownership, after a long session hearing the other team's constraints, defer the decision to a follow-up so you don't concede your team's needs in the moment.  
**Sources.** Difficult Conversations ×3 · evidence: assertion 3 · situations: cross-team-alignment, scope-negotiation, conflict-with-peer

> "you may need to put limits and guardrails on the decisions you make while immersed in others’ perspectives." — Difficult Conversations, Deciding to Listen — or Not

### D3.075 Show empathy instead of claiming it · `standard`

**Rule.** Build real empathy by imagining yourself in their exact situation, and acknowledge with 'I can see how...' or 'I hear you' rather than 'I understand' or 'I get it'.  
**Why it works.** People spot fake listening by its stock lines; 'I understand how you feel' overclaims, invites 'no you don't' and makes people more defensive, while visible attention is believed. 'I can see how' signals you stood in their shoes and find their view reasonable from there.  
**How.** Ask yourself how you'd feel in their place; face them fully, reflect back what they said, give them room to talk, and use 'I can see how...' to acknowledge before responding.  
**Limits.** Treating empathy as a set of tactics makes it hollow.  
**For a Staff Engineer.** When a teammate's project gets cancelled, think through what losing six months of work means for their promo case before you speak; to a frustrated PM, 'I can see how the delay looks like we deprioritised you'.  
**Sources.** YouTube: JeffersonFisher ×4; YouTube: alexanderlyon ×3; YouTube: NewelOfKnowledge ×1 · evidence: assertion 7, first-hand 1 · situations: 1on1-manager, team-crisis, conflict-with-peer, receiving-criticism, giving-feedback

> "To be genuine, you have to mentally and emotionally put yourself in the other person's shoes." — YouTube: alexanderlyon, dPhbEP_BRXw [03:03]

### D3.076 The more powerful side does the listening work · `standard`

**Rule.** When you hold more power, seniority or majority status, put extra effort into understanding the other side, and open the conversation if there's a rift.  
**Why it works.** Power gaps make the less powerful feel unheard; the lone member of a group faces more risk. Exclusion is often unintentional.  
**How.** Acknowledge their perspective before explaining your decision.  
**For a Staff Engineer.** As Staff, reach out first to the junior who seems shut out of design discussions.  
**Sources.** Difficult Conversations ×2; YouTube: JeffersonFisher ×1 · evidence: assertion 3 · situations: conflict-with-peer

> "Acknowledging feelings well is crucial in any relationship, but can be particularly important when you are higher in the hierarchy, or have more power than the other person." — Difficult Conversations, The Importance of Acknowledgment

### D3.077 Visibly take the other side's perspective · `niche`

**Rule.** Take the other person's perspective and let them know you have tried.  
**Why it works.** Perspective-taking increases self-other overlap, making you want to help them; knowing someone tried to take our view creates a feeling of being on the same side, so goodwill flows both ways.  
**How.** Say what you understand of their situation and constraints before stating yours.  
**Limits.** The effect often fades quickly unless reinforced with repeated attention.  
**For a Staff Engineer.** Before pushing a platform migration on a product team, show you've understood their launch pressure; they'll be more willing to find room.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×2 · evidence: research 2 · situations: cross-team-alignment, conflict-with-peer

> "The finding that recognizing that another has taken our perspective prompts us to feel greater solidarity with that person was obtained in six separate experiments by Goldstein, Vezich, & Shapiro (2014)." — Influence: The Psychology of Persuasion (New and Expanded), Notes: Chapter 8: Unity

### D3.078 Step outside the agenda to connect · `niche`

**Rule.** When someone resists the agenda, set the formal conversation aside and ask about them as a person.  
**Why it works.** Setting titles and the transaction aside lowers defences, builds rapport and shows you what actually matters to them.  
**How.** Pause the agenda item and ask a genuine personal question about how things are for them.  
**For a Staff Engineer.** If an owning team keeps stonewalling your integration request, take their lead for coffee and ask about their roadmap pressures before discussing the request.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: cross-team-alignment, conflict-with-peer

> "So, what's your biggest What's been your biggest struggle this year? Like, what are you What are you chewing on?" — YouTube: JeffersonFisher, zTKJDNEW8i8 [04:03]

### D3.079 Don't one-up someone's struggle · `niche`

**Rule.** Don't answer someone's difficulty by comparing burdens ('you think that's hard?'); each person is the only judge of their own effort.  
**Why it works.** We see our own load and not others', so each side (employee vs boss) believes it has it hardest; one-upping deepens the divide.  
**How.** Acknowledge their difficulty without bringing yours into it.  
**For a Staff Engineer.** When a junior engineer says on-call was brutal, don't counter with your war stories; acknowledge it.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: giving-feedback

> "the number one mistake that a boss makes is wanting to launch into the oh, you think that's hard? Oh, you think you have a lot on your plate?" — YouTube: JeffersonFisher, J6V3oPNBrac [14:09]

## 5. Read and acknowledge emotion

_Feelings drive the visible behaviour; name them, acknowledge them before solving, and remember acknowledging is not agreeing._

### D3.080 Name the emotion you see · `core`

**Rule.** When someone is upset, goes quiet or pushes back, name the emotion or dynamic you observe ('it seems like...', 'it sounds like...') instead of dismissing it, arguing or asking an accusing question.  
**Why it works.** Visible behaviour is driven by an underlying emotion; naming it moves it into the open, shows you understand, validates without agreeing and shifts the brain from threat to reasoning. A label is a tentative observation, so people correct a wrong one and tell you what's really going on. Answering emotion with logic leaves them unheard; telling them their feeling is unjustified escalates.  
**How.** State the label as an observation, not a question and not starting with 'I'; then pause and move to facts. Label negatives to defuse them and positives to reinforce them. Don't avoid it for fear of being wrong.  
**Limits.** A badly crafted label (phrased as a question or with 'I') makes people more defensive; logic is still needed, just not first.  
**For a Staff Engineer.** When a stakeholder blows up about a slipped launch, 'it sounds like this delay puts you in a tough spot with your VP' lowers the heat before you discuss options.  
**Tensions.** YouTube: JeffersonFisher, see D12.026 and YouTube: JeffersonFisher, (JeffersonFisher) warn against 'I can tell you're angry'; Think Faster, Talk Smarter, see D3.081 (Think Faster, Talk Smarter) warns naming the emotion can trigger a debate about the label and suggests acknowledging without naming.  
**Sources.** YouTube: NewelOfKnowledge ×6; YouTube: askvinh ×4; Never Split the Difference ×3; YouTube: JeffersonFisher ×1 · evidence: assertion 7, research 3, first-hand 3, anecdote 1 · situations: conflict-with-peer, being-blamed, giving-feedback, 1on1-manager, team-crisis, cross-team-alignment

> "if you can read other people's emotions turn those emotions into words and then say them back to the person you'll deescalate conflict and build intimacy within a matter of seconds" — YouTube: NewelOfKnowledge, kuaZze8lvrE [00:00]

### D3.081 Acknowledge feelings before solving · `core`

**Rule.** When someone is upset, venting or reacting to a decision, acknowledge the feeling explicitly before giving information, advice, silver linings or a fix, even when the decision won't change.  
**Why it works.** An upset person won't take in information or work on the problem until they feel their state has been seen; every expressed feeling carries unspoken questions (Do you understand? Do you care?) and keeps leaking until answered. Solutions and silver linings tell people not to feel what they feel; someone with a high stress response isn't open to persuasion until they feel safe. When two people are having different kinds of conversation (emotional vs practical) they don't connect.  
**How.** Notice whether the conversation is practical, emotional or social and match it. Name and validate the feeling, invite their reaction, keep asking and listening until the real issue surfaces, ask if they want help, then move to facts and options. With habitual victim-players, acknowledge neutrally without agreeing.  
**Limits.** Offering solutions to someone having an emotional conversation leaves them more upset; naming the emotion explicitly can backfire into a debate about the label.  
**For a Staff Engineer.** When a team lead is furious their launch slipped because of your platform change, or a peer's design lost to yours, give them room to react before walking through the timeline or rationale.  
**Tensions.** Think Faster, Talk Smarter says acknowledge without naming the emotion; Getting to Yes: Negotiating Agreement Without Giving In says make emotions an explicit topic.  
**Sources.** YouTube: JeffersonFisher ×6; Difficult Conversations ×5; YouTube: alexanderlyon ×2; Radical Candor ×1; Getting to Yes: Negotiating Agreement Without Giving In ×1; Think Faster, Talk Smarter ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 11, anecdote 2, research 2, first-hand 2 · situations: conflict-with-peer, team-crisis, giving-feedback, 1on1-manager, design-review, saying-no, layoffs, cross-team-alignment, incident-postmortem

> "acknowledged before they're going to take any information or advice" — YouTube: alexanderlyon, 22nWOh5ylZY [08:11]

### D3.082 Acknowledging feelings is not agreeing · `core`

**Rule.** Validate that someone's feelings and view are real and understandable while still holding your position, decision or expectations.  
**Why it works.** The fear that acknowledging anger obligates you to concede is what makes people avoid feelings; separating understanding from agreement lets you listen calmly. When people don't feel believed they escalate; once recognised they self-regulate and can accept disagreement. Both people's emotions can be valid at once, which takes the contest out.  
**How.** Say your understanding out loud ('So from where you sit, this felt like...'), then 'and the decision stands'. Treat their perception as their reality for now, keep both stories in view, and empathise without absorbing their turmoil.  
**Limits.** Hard-line counterparts may read it as soft; if there's no room for both people's feelings, rethink the conversation.  
**For a Staff Engineer.** When a team is upset their project got cut in planning, or a peer's proposal is rejected in review, say back why it matters to them without reopening the decision.  
**Sources.** YouTube: JeffersonFisher ×7; YouTube: alexanderlyon ×6; Difficult Conversations ×2; Crucial Conversations ×1; Difficult Conversations: How to Discuss What Matters Most ×1; How to Win Friends and Influence People (updated 2022) ×1; Never Split the Difference ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 11, first-hand 9 · situations: conflict-with-peer, saying-no, design-review, layoffs, pushback-from-senior, giving-feedback

> "Empathy is not agreement. You can empathize with someone" — YouTube: alexanderlyon, Kgi3GGKfC5c [04:00]

### D3.083 Reflect the feeling, briefly and precisely · `standard`

**Rule.** When someone shares a difficulty, name the big-picture emotion you hear in a short, plain, accurately nuanced statement, then go quiet and hold off advice until they feel heard.  
**Why it works.** Simple reflection makes people feel understood, builds trust and lets them see their experience at arm's length, which brings clarity. Therapist-style analysis creates distance, and oversimplified reflections ('you feel bad') sound obvious. Early solutions go in one ear and out the other; people want clarity more than advice.  
**How.** Say 'Sounds like you're really discouraged' and stop. Match their level of nuance and build your emotional vocabulary. If they're torn, reflect both sides of their conflict and let them keep talking.  
**Limits.** Using it to steer or reframe them, or as a clever tactic, feels insincere. Natural fixers find it hard not to advise early. Accusatory tone stops people exploring their contradictions.  
**For a Staff Engineer.** When a senior engineer tells you they're thinking of leaving after a failed promo, reflect 'You feel the work wasn't seen' before discussing options.  
**Sources.** YouTube: alexanderlyon ×7; YouTube: NewelOfKnowledge ×1 · evidence: assertion 6, first-hand 1, research 1 · situations: 1on1-manager, giving-feedback, team-crisis

> "A good reflective statement simply restates or offers back exactly what you believe the other person is saying." — YouTube: alexanderlyon, Loh8nYQdOCQ [07:04]

### D3.084 Empathize, then help shift perspective · `standard`

**Rule.** When someone vents to you, first make them feel understood and then help them shift perspective; don't only validate, and don't jump straight to advice. Choose listeners who do the same for you.  
**Why it works.** Pure empathy invites retelling and reliving the event, spiralling into co-rumination; advice before feeling understood reads as a put-down and is rejected.  
**How.** Reflect their feeling, then ask a question that opens a different angle. When you need to vent, pick someone who will do both, or run the process on yourself.  
**Limits.** Always answering with quick advice to make people stop talking costs relationships.  
**For a Staff Engineer.** When a teammate vents about a reorg, acknowledge the frustration, then ask what they'd want to influence in the new structure.  
**Sources.** YouTube: NewelOfKnowledge ×3 · evidence: research 1, first-hand 1, assertion 1 · situations: 1on1-manager, team-crisis

> "what you want to do in order to avoid the pitfalls of getting stuck in co- rumination is combine the extremes of just being empathic and only validating people's emotions with just being practical and cold and rational" — YouTube: NewelOfKnowledge, njwwfKUKNGQ [07:08]

### D3.085 Never tell people how to feel · `standard`

**Rule.** Don't say 'calm down', 'don't take it personally' or 'no offense, but'; hear the feeling and acknowledge or share it instead.  
**Why it works.** An instruction about how someone should feel triggers resistance and usually escalates the emotion; forbidding an emotion makes it more likely and negates feelings that are legitimately personal. Anger often covers disappointment, and saying you feel it too builds connection.  
**How.** Listen, or acknowledge ('This is clearly a big deal', 'I'm frustrated too'). With close colleagues, agree a supportive signal plus an offer of help instead of 'chill out'.  
**For a Staff Engineer.** On an incident bridge, 'let's all calm down' usually backfires; acknowledging the impact and stating the next step works better.  
**Sources.** YouTube: JeffersonFisher ×4; Radical Candor ×1 · evidence: assertion 3, first-hand 2 · situations: incident-postmortem, team-crisis, 1on1-manager, conflict-with-peer, layoffs

> "Most of which it has to do with them trying to tell you what to do." — YouTube: JeffersonFisher, W7XQXXL_sk0 [11:11]

### D3.086 Stay present with someone who is upset · `standard`

**Rule.** When someone is sad or struggling, stay with them and label their emotion instead of pulling away or rushing to reassure.  
**Why it works.** Pulling back, looking away or going quiet makes a distressed person feel more alone. Reassurance ('don't worry, it'll be fine') tells people to stop feeling and is itself a withdrawal; staying calmly present shows their emotion hasn't scared you off.  
**How.** Stay physically and verbally present, name what they seem to feel, and resist 'it'll be fine'.  
**Limits.** Anger is different: there the risk is matching it, so hold a boundary instead.  
**For a Staff Engineer.** When a teammate breaks down after a layoff announcement, sitting with them and saying 'this is really hard' helps more than reassurance about the roadmap.  
**Sources.** YouTube: JeffersonFisher ×2; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 3 · situations: layoffs, team-crisis, 1on1-manager

> "don't reassure them just hold the space for them and label their emotions back to them" — YouTube: NewelOfKnowledge, PkRk834-Txg [16:12]

### D3.087 Show grounded connection, not blank calm · `niche`

**Rule.** In a heated or emotional conversation, stay engaged and stable while showing some of your own feeling, instead of going expressionless.  
**Why it works.** Calm displayed as no reaction reads as indifference and leaves the other person feeling unmet; visible, self-aware engagement shows you're invested. Being the steady anchor who slows down, stays put and listens makes you safe and trustworthy, which gets them to open up.  
**How.** Slow the pace, stay present, listen and validate; name what you feel ('this matters to me too') rather than going flat.  
**Limits.** Calm as an inner state is still good; the warning is against calm that shows up as no reaction.  
**For a Staff Engineer.** When an engineer is upset about a reorg in a 1:1, a stable but visibly engaged response lands better than a poker face.  
**Sources.** YouTube: JeffersonFisher ×4 · evidence: assertion 4 · situations: 1on1-manager, team-crisis, conflict-with-peer

> "But sometimes in certain circumstances calmness shows an indifference to what's really happening." — YouTube: JeffersonFisher, W7XQXXL_sk0 [14:12]

### D3.088 Read signals beyond words and name the mismatch · `standard`

**Rule.** Watch tone, word choice and body language as well as words; when they don't match what's said, gently name the mismatch and invite the real view.  
**Why it works.** Words are filtered while tone and body react instantly, so small shifts leak feelings the words hide; people deny feelings to be polite and closed questions like 'are you okay?' get 'I'm fine'. A soft label lets them feel seen without admitting it head-on and surfaces hidden objections.  
**How.** Compare against the person's baseline and trust clusters of signals over a single cue. Say 'it seems like this doesn't sit well' and leave space; give explicit permission to tell you the truth.  
**Limits.** Takes effort and is hardest with familiar people; done obnoxiously it backfires; the 7-38-55 figures mainly apply to forming attitudes, not all communication.  
**For a Staff Engineer.** When an exec says 'sounds fine' while frowning at the cost slide, or a partner lead says 'sure' with crossed arms, ask about the concern before treating it as a commitment.  
**Sources.** YouTube: askvinh ×6; YouTube: NewelOfKnowledge ×4; YouTube: JeffersonFisher ×2; Never Split the Difference ×2; Radical Candor ×1 · evidence: assertion 7, first-hand 6, research 1, anecdote 1 · situations: design-review, 1on1-manager, exec-update, cross-team-alignment, meeting-facilitation, scope-negotiation, presenting, decision-request

> "You notice the inongruence in the other person. You then deliver a label and then you help the person solve the" — YouTube: NewelOfKnowledge, hZWLA55h48w [17:14]

### D3.089 Suppressed feelings leak; raise them or watch for the mismatch · `standard`

**Rule.** Assume unspoken feelings show anyway through tone, sarcasm, faces and proxy arguments; raise a recurring problem rather than suppress it, and notice when others' words and nonverbals don't match.  
**Why it works.** People are poor at spotting factual lies but good at sensing withheld emotion; suppressed or faked emotion uses different facial muscles and leaks out, contaminating the exchange without being addressed. A mismatch between what is said and how stands out and can read as sarcasm or dishonesty.  
**How.** If something keeps bothering you, bring it up directly. When someone's tone contradicts their words, calmly describe what you observe so they can talk it out.  
**Limits.** If your tone suggests you won't like what they say, naming the mismatch confirms their need to stay silent.  
**For a Staff Engineer.** If you're quietly resentful that a peer team keeps dumping on-call load on you, it will surface as sarcasm in planning; raise it explicitly instead.  
**Sources.** Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×1; Difficult Conversations ×1; YouTube: alexanderlyon ×1; Crucial Conversations ×1 · evidence: research 3, assertion 1 · situations: conflict-with-peer, giving-feedback, 1on1-manager

> "Studies show that while few people are good at detecting factual lies, most of us can determine when someone is distorting, manufacturing, or withholding an emotion." — Difficult Conversations, Unexpressed Feelings Can Leak into the Conversation

### D3.090 Read what isn't being said and check your guess aloud · `standard`

**Rule.** Listen past people's words to the hesitation, repetition and unspoken feelings beneath them, then voice your guess so they can confirm or correct it.  
**Why it works.** The real conflict usually lives in what both people think and feel but don't say; people speak indirectly because the real thing feels risky. Without nonverbal cues (remote or written) you can't see safety problems, so you have to request the missing data; a refusal to say more is itself a signal.  
**How.** Watch for what they repeat, where they get stuck, cracks in the voice. Ask 'How are you reading this?' in written threads. If they want to speak but don't feel safe, voice your best guess of what they're thinking. Only ask how things are if you're ready to hear the answer, and make it safe not to answer.  
**Limits.** Voicing their unspoken fear yourself is for when nothing else has worked and you have a strong idea of what they think; telling a defensive person 'you can trust me' backfires.  
**For a Staff Engineer.** When a team lead goes quiet on your RFC thread, a DM asking 'How is this landing for your team?' surfaces the objection before it becomes a veto.  
**Sources.** Crucial Conversations ×3; YouTube: askvinh ×2; YouTube: NewelOfKnowledge ×1; YouTube: JeffersonFisher ×1; Difficult Conversations: How to Discuss What Matters Most ×1; Difficult Conversations ×1 · evidence: assertion 4, anecdote 4, first-hand 1 · situations: cross-team-alignment, 1on1-manager, written-proposal

> "Most people listen to reply. Socially intelligent people listen to decode." — YouTube: NewelOfKnowledge, 8c1olo8d59g [04:03]

### D3.091 Voice their likely concern and let them correct you · `standard`

**Rule.** Surface the elephant in the room by voicing your best guess at their unspoken doubt or hidden reason, then wait.  
**Why it works.** People find it easier to correct a wrong guess than volunteer a truth, and in correcting you they reveal the hidden constraint or interest. Decision-makers often hold doubts they can't voice; naming them accurately earns trust and can change the outcome.  
**How.** Say 'You might be worried this will slip like the last migration' or 'It seems like budget is what's holding this up', then stop.  
**Limits.** Risky in public or on-the-record settings.  
**For a Staff Engineer.** In a funding pitch for a platform rewrite, say 'You're probably thinking this is another rewrite that never finishes'; with a stalled partner team, guess 'seems like headcount is the blocker?'.  
**Sources.** Think Faster, Talk Smarter ×1; YouTube: JeffersonFisher ×1; Never Split the Difference ×1; YouTube: NewelOfKnowledge ×1 · evidence: anecdote 2, assertion 2 · situations: decision-request, exec-update, cross-team-alignment, presenting, scope-negotiation

> "People are much more comfortable correcting falsities than they are divulging truths." — YouTube: JeffersonFisher, NzqDtgt1ZT4 [00:00]

### D3.092 Read disagreement that isn't spoken · `niche`

**Rule.** In indirect cultures and teams, look for disagreement in body language, word choice, silence and informal settings.  
**Why it works.** Disagreement is still communicated, just not explicitly; people expecting open pushback misread silence as agreement and miss the real signal.  
**How.** Watch for hedged language and silence; follow up one-on-one or informally to check real views.  
**For a Staff Engineer.** If a remote team goes quiet after your design proposal, follow up privately with their lead before taking silence as approval.  
**Sources.** Difficult Conversations ×1 · evidence: anecdote 1 · situations: cross-team-alignment, design-review

> "The communication is there — it’s just translated into a culturally appropriate language or place." — Difficult Conversations, 6. Isn’t this a very American approach? How does it work in other cultures?

### D3.093 Address both the issue and how people feel treated · `standard`

**Rule.** Most hard work conversations hold two problems, the business issue and the relationship; address both, for example by each asking 'what do you need from me?'.  
**Why it works.** Every exchange carries content and a relational message. Unspoken feelings drive raised voices, curt emails and withdrawal, so substance can't be solved while the relationship is damaged. Stating needs explicitly and hearing the other's replaces guessing with a concrete agenda.  
**How.** Name both layers. Sit down with the person and each answer 'what do you need from me?', listening fully to the answer.  
**For a Staff Engineer.** With a peer tech lead you keep clashing with over ownership, schedule a 1:1 that covers the boundary question and the friction itself.  
**Sources.** YouTube: alexanderlyon ×2; Difficult Conversations ×1 · evidence: assertion 1, first-hand 1, research 1 · situations: conflict-with-peer, cross-team-alignment

> "what really solved our knots knots knots professionally and later on personally" — YouTube: alexanderlyon, xb3HFK2Gngk [17:07]

### D3.094 Feelings belong in work conversations · `standard`

**Rule.** Raise relevant feelings at work, even irrational-seeming ones, in acceptable language and framed around a business goal or better working relationship.  
**Why it works.** Unacknowledged feelings, not feelings themselves, hurt productivity; emotion is needed to form preferences and assess risk. A feeling you tell yourself not to have stays active and leaks out; hiding it behind a professional front creates inner conflict, and saying it often clears the air. Framing feelings as data serving a shared goal makes them legitimate.  
**How.** Say 'I'll be honest, I've been frustrated about how decisions get made here, and I want us to work better together.' Preface with uncertainty if needed.  
**Limits.** Sharing feelings can be risky depending on what, when and how, especially in cultures that read it as weakness.  
**For a Staff Engineer.** Telling your manager 'I've felt sidelined in the platform decisions and want to fix that' is more useful than silently disengaging.  
**Sources.** Difficult Conversations ×3; YouTube: NewelOfKnowledge ×1 · evidence: assertion 2, research 1, anecdote 1 · situations: 1on1-manager, conflict-with-peer

> "it’s important to use language that is acceptable and to make clear up front that the point of any discussion involving feelings is to further a business goal or improve a relationship." — Difficult Conversations, Shouldn’t Business Decisions Be Made “Rationally,” on the Merits? (preceding section)

### D3.095 Describe feelings calmly instead of acting them out · `standard`

**Rule.** Talk about your emotions in a composed, specific way rather than venting; write the angry message, then don't send it.  
**Why it works.** Being emotional and expressing emotion are different; a calm description conveys more and provokes less. Shouting, crying or eye-rolling make you look out of control and undermine the message. A sharp written rebuke makes the recipient justify themselves and condemn you back.  
**How.** Draft the angry email to vent, delete it, then say 'I'm frustrated about X' in a level voice.  
**For a Staff Engineer.** After a dismissive exec comment on your proposal, write the furious reply in a scratch file, then go to your 1:1 and calmly say what bothered you.  
**Sources.** Difficult Conversations ×2; How to Win Friends and Influence People (updated 2022) ×1 · evidence: assertion 2, anecdote 1 · situations: receiving-criticism, pushback-from-senior, toxic-boss

> "crying, screaming, pouting, eye-rolling, or foot stomping — will often make you appear out of control, weak, or unprofessional." — Difficult Conversations, Shouldn’t Business Decisions Be Made “Rationally,” on the Merits? (preceding section)

### D3.096 Shift culture with low-risk feelings · `niche`

**Rule.** Shift a feelings-averse culture by sharing low-risk feelings: appreciation, enthusiasm, pride, admitted confusion.  
**Why it works.** These are rarely rebuffed and read as invitations to joint problem-solving; others copy the example.  
**How.** Start with appreciation or admitted confusion.  
**For a Staff Engineer.** Admitting confusion about your scope in a staff sync invites others to raise theirs.  
**Sources.** Difficult Conversations ×1 · evidence: assertion 1 · situations: 1on1-manager

> "Expressing authentic appreciation for work done by your colleagues or subordinates is rarely rebuffed. Sharing enthusiasm for a new project or pride in a job well done is almost always welcome." — Difficult Conversations, Shouldn’t Business Decisions Be Made “Rationally,” on the Merits? (preceding section)

### D3.097 Separate facts from feelings · `niche`

**Rule.** Ask whether a claim is a fact or a feeling, voice your own concerns as feelings or fears, and in arguments about the past address present feelings before facts.  
**Why it works.** A claim framed as a feeling can't be twisted into a factual dispute; emotional claims are often fears dressed as facts, and labelling them removes the false-fact ground confusion tactics rely on. Disputing 'that's not what happened' escalates, while acknowledging current hurt and asking curious 'what' questions keeps both sides calm enough to learn.  
**How.** Ask 'Is that a fact or how it feels?'; say 'My worry is...' rather than 'It's a fact that...'. For disputes about history, acknowledge how they feel now, then explore with 'what' questions.  
**For a Staff Engineer.** When a peer says 'it's a fact your team always ships late', asking whether that's a fact or a feeling turns an accusation into a discussion of specific releases.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: assertion 2, first-hand 1 · situations: conflict-with-peer, being-blamed

> "Whenever you voice things as a feeling rather than as a fact, there's far less chance of somebody being able to use confusion onto you" — YouTube: JeffersonFisher, hNM9hMZpEn0 [31:39]

### D3.098 Defuse hostility with sympathy and cheap gestures · `niche`

**Rule.** Sincerely sympathise with an upset person's feelings, and use low-cost gestures such as an apology, before getting to substance.  
**Why it works.** Most people crave sympathy; validating that their feelings make sense removes the need to fight for recognition. Acts that cost little can have a large emotional effect; an apology can calm things without admitting fault.  
**How.** Acknowledge the feeling first; offer a small apology or concession where it costs you little.  
**For a Staff Engineer.** When a partner team is furious about a breaking change, open with 'sorry this landed on you with no warning' before explaining the migration path.  
**Sources.** Getting to Yes: Negotiating Agreement Without Giving In ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: assertion 1, anecdote 1 · situations: conflict-with-peer, incident-postmortem, cross-team-alignment

> "An apology may be one of the least costly and most rewarding investments you can make." — Getting to Yes: Negotiating Agreement Without Giving In, Emotion

### D3.099 Ration questions for a drained person · `niche`

**Rule.** When someone is mentally depleted, ask only the few most important questions and schedule the rest.  
**Why it works.** A depleted person feels routine questions as demands or a pop quiz, and 'I don't know' feels like failing, so they get defensive or shut down.  
**How.** Ask at most a few; agree a time for the rest.  
**Limits.** Things that need a decision can't be deferred forever — set the follow-up time.  
**For a Staff Engineer.** After an all-night incident, don't hit the on-call lead with ten postmortem questions; ask two and book a slot.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: first-hand 2 · situations: incident-postmortem, team-crisis, 1on1-manager

> "We have a three question rule. That means after three questions, we're stopping it. It can wait. So that means we prioritize the questions." — YouTube: JeffersonFisher, CQbCdKB3f9U [06:03]

### D3.100 Pull a flooded person back with a process question · `niche`

**Rule.** Ask a logical, process-type question to move an emotionally flooded person back into analytical thinking.  
**Why it works.** Flooded people struggle with logic; answering forces a switch to reasoning and often deflates the accusation.  
**How.** Ask 'what happened first?' or 'what would need to be true for that?'.  
**For a Staff Engineer.** When a partner team lead erupts that your change broke them, ask 'which deploy did you first see errors after?'.  
**Tensions.** YouTube: NewelOfKnowledge, see D3.080 says to address emotion before facts when someone leads with emotion.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: assertion 1 · situations: being-blamed, conflict-with-peer

> "It's hard for people when they're emotionally flooded to answer logical questions." — YouTube: JeffersonFisher, K3-N5PwGpcI [07:06]

### D3.101 Adapt to lower emotional awareness · `niche`

**Rule.** When someone has less emotional awareness than you, adapt how you communicate instead of resenting them for not feeling what you feel.  
**Why it works.** Emotional awareness varies by default and with neurodivergence; a 'how dare you not understand' mindset blocks connection, while adapting gets the message across.  
**How.** Be more explicit about feelings and needs; don't expect them to read cues.  
**For a Staff Engineer.** If a brilliant peer misses that their review comments hurt, tell them explicitly rather than stewing.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: assertion 2 · situations: conflict-with-peer, giving-feedback

> "It just means you need to adapt your style of how you're communicating." — YouTube: JeffersonFisher, Btv0zajM3pc [12:12]

### D3.102 Read emotional cues and show you noticed · `niche`

**Rule.** Build emotional intelligence: know how your emotions shape behaviour, listen on every channel, dial up warmth when you see defensiveness, and show people they matter.  
**Why it works.** EQ predicts performance; low-EQ leaders misread situations and lose people. Close listening shows how your words land so you can repair damage most people never notice. Visible goodwill pulls a defensive person back to a positive frame, and undivided attention makes people feel valued.  
**How.** Watch tone, word choice and expression; address hurt you notice even if unvoiced; when defensiveness appears, warm up; give full attention.  
**For a Staff Engineer.** If an engineer's tone flattens after your review comment, follow up privately; catching that early prevents a lasting grudge.  
**Sources.** YouTube: alexanderlyon ×2; YouTube: askvinh ×1; The Charisma Myth ×1 · evidence: assertion 3, research 1 · situations: giving-feedback, 1on1-manager, design-review

> "you start to notice vocal cues visual cues the way people are structuring their sentences specific words that people are choosing to use over others" — YouTube: askvinh, -yoEl1Zd-lo [00:00]

## 6. Check your story: intent, impact and contribution

_Between what they did and how you feel is a story you made up; treat intent as a guess, speak to impact, and look for your own part._

### D3.103 Ask why a reasonable person would do this · `core`

**Rule.** Before acting on anger or suspicion, ask 'what story am I telling myself?' and 'why would a reasonable, decent person do this?', and generate a few alternative explanations.  
**Why it works.** Storytelling is so fast we don't notice it; anger fills missing context with the worst villain story, often in black-and-white terms that repeat old insecurities. Villain stories license mistreatment, and your own reactions can provoke the behaviour you describe. Giving your brain the puzzle cools emotion and keeps you in dialogue.  
**How.** Pause, name your assumption, write two or three alternative stories, and share only the reasonable core concern rather than every judgment you've accumulated.  
**Limits.** Some people really are behaving badly; this isn't meant to excuse genuine wrongdoing, only to open the possibility of missing context.  
**For a Staff Engineer.** When another team ships a breaking change or silently deprioritises your dependency, consider what pressure or exec mandate they might be under before writing the escalation.  
**Sources.** Crucial Conversations ×6; YouTube: askvinh ×2; YouTube: JeffersonFisher ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 6, first-hand 3, anecdote 1 · situations: conflict-with-peer, cross-team-alignment

> "The moment when most people become furious, we need to become curious." — YouTube: askvinh, 7c4Rmdwf-hk [00:00]

### D3.104 Don't infer bad intent from bad impact · `core`

**Rule.** Notice you judge yourself by intentions and others by impact; when someone's behaviour hurts you, catch the motive you're adding and generate generous, believable alternatives before reacting.  
**Why it works.** When hurt, we read the hurt back as their goal, our guesses skew negative and we over-attribute to character. A character label colours all their later actions and kills curiosity, and suspicious readings make you miss shifts toward agreement. Villain stories often start right after our own small lapses.  
**How.** Ask 'maybe they had a bad day, are overwhelmed, scared, or conflict-avoidant?'; assume an innocent mistake you might make yourself and respond with a calm, factual note. If you can't yet see them positively, say so and ask for help regaining perspective.  
**Limits.** This is not 'always assume good intentions': sometimes people mean harm, and a generous reading doesn't make the behaviour okay.  
**For a Staff Engineer.** When a peer ships a breaking change, treat it as one incident, not proof they're careless, and ask rather than escalating to their director as if it were sabotage.  
**Sources.** Difficult Conversations ×4; YouTube: JeffersonFisher ×4; Crucial Conversations ×2; Getting to Yes: Negotiating Agreement Without Giving In ×1; The Next Conversation ×1; YouTube: askvinh ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 8, first-hand 4, anecdote 2 · situations: conflict-with-peer, cross-team-alignment, being-blamed, incident-postmortem

> "We feel hurt; therefore they intended to hurt us. We feel slighted; therefore they meant to slight us." — Difficult Conversations, We Attribute Intentions Based on the Impact on Us

### D3.105 Treat their intent as a guess; speak to impact · `core`

**Rule.** You know the impact on you but not their intentions; raise the impact and share any assumption about motive as a hypothesis to check, not an accusation.  
**Why it works.** The mind automatically turns behaviour into a story with motives that feels like fact on little evidence. Accusing someone of bad intent makes them feel falsely accused and defend or attack; you can't win a debate about their mind, and the impact remains. A statement of impact is hard to dispute and gets heard; a flagged hypothesis invites their view.  
**How.** Before the talk, separate: what did they do, what was the impact on me, what am I assuming they intended. In the talk, say 'When X happened, the impact on me was Y. The story I'm telling myself is Z; is that right?'  
**Limits.** Don't pretend you have no assumptions. Voicing the story as a complaint hoping they'll fix it adds fuel; it works best with someone you trust. With accumulated evidence of bad intent, that suspected intent becomes the issue, still to be tested.  
**For a Staff Engineer.** When a peer presented your design at staff sync without credit, say 'I felt invisible in that meeting; my guess was you wanted to own it. Was that it?'  
**Sources.** Difficult Conversations ×5; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×1; Getting to Yes: Negotiating Agreement Without Giving In ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 5, anecdote 2, research 1 · situations: credit-stolen, conflict-with-peer, being-blamed

> "But here’s the problem: while we care deeply about people’s intentions toward us, we don’t actually know what their intentions are. We can’t. Other people’s intentions are invisible to us." — Difficult Conversations, We Leap to Intentions

### D3.106 Acknowledge impact before explaining your intent · `standard`

**Rule.** When you've hurt someone or are accused of meaning harm, acknowledge the impact on them first, then explain what you intended, instead of leading with your good intentions.  
**Why it works.** An accusation bundles 'you meant it' with 'I'm hurt'; answering the first ignores what they came to discuss. Good intent doesn't undo the effect, and protesting it shifts the topic to your character and sounds like an excuse. Admitting your motives were mixed keeps a challenge from knocking you off balance.  
**How.** Listen past the accusation to the feelings, say 'I see that landed badly; here's what I'll do', then say what you intended, honestly.  
**For a Staff Engineer.** When accused in a retro of 'deliberately blocking' a team's launch, first acknowledge the cost of the delay to them, then explain the security finding.  
**Sources.** Difficult Conversations ×5; Difficult Conversations: How to Discuss What Matters Most ×2; YouTube: JeffersonFisher ×1 · evidence: assertion 4, anecdote 4 · situations: being-blamed, receiving-criticism, conflict-with-peer, incident-postmortem

> "Well-intentioned people have bad impacts on one another all the time, and merely clarifying our intentions rarely causes the other person to “feel fine.”" — Difficult Conversations, The Second Mistake: Assuming Good Intentions Erase Bad Impact

### D3.107 Explain bad behaviour by situation and need, not character · `standard`

**Rule.** Treat difficult or 'irrational' behaviour as a sign of circumstances, an unmet need, a missing skill or information you don't have, not as proof of who the person is.  
**Why it works.** Attributing behaviour to character ('lazy', 'difficult', 'crazy') is usually inaccurate, turns a solvable problem into an unfixable one and lets us avoid it. Most 'irrational' behaviour is a rational response to a skewed perception, hidden constraint or unknown interest.  
**How.** Assume 'good person, bad day' first; ask why they think their behaviour is justified and trace their reasoning with follow-ups.  
**Limits.** Understanding doesn't relieve them of responsibility; anomalies are only cues, and research on the attribution error is mixed.  
**For a Staff Engineer.** When a director suddenly opposes a migration everyone agreed on, or a reviewer seems obstructive, ask what changed or what burned them before writing them off.  
**Sources.** YouTube: alexanderlyon ×4; Difficult Conversations ×2; Radical Candor ×2; YouTube: JeffersonFisher ×2; Getting to Yes ×1; Never Split the Difference ×1 · evidence: first-hand 5, anecdote 3, research 2, assertion 2 · situations: conflict-with-peer, pushback-from-senior, cross-team-alignment, giving-feedback

> "We tend to collapse a bad thing or a bad behavior into a bad person. And we do that so fast without realizing it." — YouTube: JeffersonFisher, qLYtTEgOOzY [03:02]

### D3.108 Assume they carry context you can't see · `standard`

**Rule.** Assume the person in front of you has pressures, history and information you don't, and get curious before judging their behaviour.  
**Why it works.** People have privileged access to their own constraints and carry hours-old events into conversations; we act as if we know everything relevant about them, which leads to misjudgment and needless conflict. Asking what it's like to be them makes you calmer and more understanding, even if your guess is wrong.  
**How.** Ask yourself 'What would it be like to be them right now?' instead of 'What's their problem?'. Ask questions about their day and situation rather than defending against what they said.  
**Limits.** Hard to do when you are stressed or exhausted yourself.  
**For a Staff Engineer.** When another team's lead is curt about your request, they may be under a reorg or a deadline you don't know about; asking about their situation often reveals the real constraint.  
**Sources.** YouTube: JeffersonFisher ×6; YouTube: alexanderlyon ×2; Difficult Conversations: How to Discuss What Matters Most ×1 · evidence: assertion 6, research 2, anecdote 1 · situations: cross-team-alignment, conflict-with-peer, 1on1-manager

> "rather than assuming we already know everything we need to, we should assume that there is important information we don’t yet have. It’s a good bet to be true." — Difficult Conversations: How to Discuss What Matters Most, We Each Know Ourselves Better Than Anyone Else Can

### D3.109 Find out what happened in their world before reacting to a miss · `standard`

**Rule.** Before treating a failure or repeated miss as disrespect, find out what was going on for the other person, then work out a plan together.  
**Why it works.** You usually don't know the cause; assuming bad intent turns a solvable issue into an attack that makes them close up, while curiosity gets them talking. From inside someone else's pressures, their choice often looks understandable. Shouting and 'shoulds' get short-term effort but make people avoid the subject; acknowledging their emotion and building a concrete plan makes mistakes safe to raise.  
**How.** Ask what happened before you judge. Imagine their circumstances as yours. Acknowledge the emotion, then agree an improvement plan without flattering or glossing over the problem.  
**Limits.** If it's truly deliberate disrespect, curiosity isn't enough; set an assertive boundary. Validation must not slide into soothing their ego or ignoring the issue.  
**For a Staff Engineer.** When a mentee misses a design-doc deadline twice, asking what's been in the way often reveals an overloaded on-call rotation rather than a motivation problem.  
**Sources.** YouTube: JeffersonFisher ×2; How to Win Friends and Influence People (updated 2022) ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 3, anecdote 1 · situations: giving-feedback, 1on1-manager, deadline-pressure

> "So, you always have to have a pause to understand what's what's really happening in their world." — YouTube: JeffersonFisher, CQbCdKB3f9U [48:39]

### D3.110 Swap judgment for curiosity · `standard`

**Rule.** When frustrated with someone, replace judgments like 'how can they be so selfish?' with curiosity about how their view could make sense.  
**Why it works.** Certainty about their story shuts you out of it; you can't be curious and judgmental at once. Curiosity displaces ego reactions, reveals what you don't know, and is reciprocated.  
**How.** Ask what they are trying to do, what they value, and what they need. When curiosity fades, remind yourself how little you actually know about their view.  
**For a Staff Engineer.** Before escalating a blocking review from another team, ask their lead what constraints they're working under.  
**Sources.** YouTube: askvinh ×2; Difficult Conversations: How to Discuss What Matters Most ×1; Difficult Conversations ×1; The Manager's Path ×1 · evidence: anecdote 2, assertion 2, first-hand 1 · situations: conflict-with-peer, cross-team-alignment

> "Certainty locks us out of their story; curiosity lets us in." — Difficult Conversations: How to Discuss What Matters Most, Move from Certainty to Curiosity

### D3.111 Check the filters behind your own reaction · `standard`

**Rule.** Before judging someone, examine the information, implicit rules, baseline and self-interest behind your own reaction.  
**Why it works.** We form views so fast we don't see what drives them; background, culture, triggers and status shape what we hear, and self-interest biases what we notice while making us more certain. Labelling someone 'rude' often reflects our baseline, not objective fact.  
**How.** Ask what you know, what you're assuming, what standard you're comparing them against, and whether you're reacting to their intent or your filter.  
**For a Staff Engineer.** Calling a peer 'pedantic' in reviews may reflect your lower bar for test coverage; when evaluating a competing design, remember your stake in your own.  
**Sources.** Difficult Conversations: How to Discuss What Matters Most ×2; YouTube: alexanderlyon ×2 · evidence: assertion 2, anecdote 1, research 1 · situations: conflict-with-peer, design-review, giving-feedback

> "But Jack won’t know they’re different unless he first considers what rules underlie his own story about what happened." — Difficult Conversations: How to Discuss What Matters Most, What’s Your Story?

### D3.112 Assume peers who disagree mean well · `niche`

**Rule.** Assume peers who disagree are trying to do their best for the organization, and treat working through such disagreements as core to driving change.  
**Why it works.** Change initiatives stall when people assume they're right and opponents are self-interested; implementation forces disagreements about priorities and measures. Different functions value different things, so disagreement is often style, not malice; absence of trust is a fundamental team dysfunction.  
**How.** Look for the legitimate value behind a peer's position; adapt to their style; invest in the hard conversations change requires.  
**For a Staff Engineer.** When the product lead keeps rejecting your reliability work, assume they're optimizing for a real customer commitment and ask about it rather than labelling them short-sighted.  
**Sources.** Difficult Conversations: How to Discuss What Matters Most ×1; The Manager's Path ×1 · evidence: first-hand 1, assertion 1 · situations: conflict-with-peer, cross-team-alignment

> "you also have to put aside the idea that they’re acting in irrational or self-interested ways when they disagree with you or do things you don’t like." — The Manager's Path, Senior Peers in Other Functions

### D3.113 Retrace the story behind a reaction · `niche`

**Rule.** When someone reacts strongly, remember you're joining at the end of their reasoning - trace back from feelings to story to what they observed; and look for evidence against your own story about them.  
**Why it works.** Their outburst has a history you missed; retracing it curbs your defensiveness and gets to where it can be resolved. Hardened attributions make you notice confirming behaviour and dismiss even peace offerings.  
**How.** Ask what they saw and what they concluded. Once you've got someone 'figured out', deliberately look for disconfirming evidence.  
**For a Staff Engineer.** If you've decided a peer is territorial, notice when they actually offer help on your project instead of reading it as a land grab.  
**Sources.** Crucial Conversations ×1; Difficult Conversations ×1 · evidence: assertion 1, anecdote 1 · situations: conflict-with-peer

> "When we help others retrace their path to its origins, not only do we help curb our reaction, but we also return to the place where the feelings can be resolved" — Crucial Conversations, Encourage Others to Retrace Their Path

### D3.114 Your picture of the other side is shallower than you think · `niche`

**Rule.** Assume your view of opponents in a passionate disagreement is a caricature, and that you understand people across identity differences less than you believe.  
**Why it works.** Strong conviction flattens opponents into cartoons we can dismiss, as they do to us. Differences in life experience are hard to imagine, and those in the dominant group systematically underestimate them.  
**How.** Treat your model of the other side as a hypothesis and ask about their experience.  
**For a Staff Engineer.** When the infra team seems 'obstructive', assume you don't yet know their constraints and go ask.  
**Sources.** Difficult Conversations ×1; Difficult Conversations: How to Discuss What Matters Most ×1 · evidence: assertion 1, anecdote 1 · situations: conflict-with-peer, cross-team-alignment

> "the more passionate we are about the issues that matter most to us, the more likely we are to have a cartoonish view of those who see things differently." — Difficult Conversations, We Can Do Better

### D3.115 An outsized reaction means the issue is elsewhere · `standard`

**Rule.** When someone lashes out or reacts far more strongly than the trigger warrants, treat it as information about what's going on for them and get curious instead of fighting the surface point.  
**Why it works.** A jump from level one to level ten signals a conversation in their head you weren't part of: stress from elsewhere, insecurity, old wounds or what you represent. Taking it as a verdict on you triggers defence; seeing it as their state replaces retaliation with empathy and finds the real issue.  
**How.** Don't match the intensity; ask a caring question ('Rough day?', 'What's really going on?'), acknowledge the feeling, and redirect the anger toward its actual source.  
**Limits.** The spike may come from a genuine sore spot; don't label every outburst manipulation.  
**For a Staff Engineer.** If a PM or peer explodes over a minor API change or review comment, asking what else is going on often reveals pressure from their own leadership that you can help with.  
**Sources.** YouTube: JeffersonFisher ×12; YouTube: GPlusAnimation ×5; YouTube: askvinh ×2; The Next Conversation: Argue Less, Talk More ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 8, first-hand 8, anecdote 5 · situations: conflict-with-peer, team-crisis, deadline-pressure, giving-feedback, incident-postmortem

> "they're having a conversation in their head that you weren't invited to." — YouTube: JeffersonFisher, PuwnX2rBf7k [16:12]

### D3.116 Treat escalation as a threat signal and calm it before solving · `standard`

**Rule.** Read a raised voice or outburst as a sign the person feels threatened, and de-escalate the emotion before proposing any solution.  
**Why it works.** Escalation comes from a perceived physical or psychological threat; answering in kind adds fuel. People cannot problem-solve while flooded, so solutions only land once emotion has come down.  
**How.** Look for the trigger instead of answering the surface attack. Acknowledge their feelings, ask open questions and let them vent, then ask what solution they see. A question that requires thought (especially about concrete stakes) pulls them back into reasoning better than any statement.  
**For a Staff Engineer.** In an incident call where a stakeholder is shouting, acknowledge the impact and ask what they most need in the next hour before walking through the fix.  
**Sources.** The Next Conversation: Argue Less, Talk More ×1; The Next Conversation ×1; YouTube: JeffersonFisher ×1; YouTube: NewelOfKnowledge ×1; YouTube: askvinh ×1; YouTube: theseriouscto ×1 · evidence: assertion 6 · situations: incident-postmortem, team-crisis, conflict-with-peer

> "ask them questions to give them the opportunity to take what's known as an emotional breath tell me more about what you're feeling shut up after that and let them talk" — YouTube: askvinh, ZDPTJFe4gPI [00:01]

### D3.117 The stated complaint is rarely the real issue · `standard`

**Rule.** Look past a surface complaint or recurring topic to the feeling or need underneath, and address that instead of disputing details.  
**Why it works.** Arguments surface over trivial triggers while the real grievance (feeling excluded, unappreciated, wanting attention or recognition) sits underneath; solving only the surface lets it return as a new argument, and contesting details becomes a memory contest.  
**How.** Keep asking 'What am I missing?' and 'What else?' without 'yeah, but' until everything is on the table, then meet or redirect the need.  
**Limits.** Sometimes the feeling is irrelevant to the purpose or setting.  
**For a Staff Engineer.** A peer who keeps nitpicking your API contracts may feel excluded from the design; an engineer raising the same tooling complaint may want recognition; inviting them in or giving ownership ends the loop.  
**Sources.** YouTube: JeffersonFisher ×8; Difficult Conversations ×1 · evidence: first-hand 5, assertion 3, anecdote 1 · situations: conflict-with-peer, cross-team-alignment, 1on1-manager, giving-feedback

> "In 99.9% of the time, what is spoken is rarely the true issue. It's only a symptom of it." — YouTube: JeffersonFisher, ho7BNUrXm5M [00:00]

### D3.118 Address the need under the opinion · `standard`

**Rule.** When you deeply disagree, don't argue the opinion; find and acknowledge the need or threat beneath it.  
**Why it works.** An opinion is the tip of the iceberg. Underneath is usually a need for safety or control, or fear of change, and disagreement itself feels like a threat to autonomy, competence, reputation or status. Arguing the opinion entrenches people because nobody holds an opinion in order to be wrong; acknowledging the need de-escalates.  
**How.** Ask yourself which threat this is setting off for them (and for you). Ask questions that surface the need ('What worries you most about this?') and respond to that rather than to the stated position.  
**For a Staff Engineer.** A team resisting a migration is often protecting on-call safety or control over their roadmap; addressing that need moves them more than arguing the architecture.  
**Sources.** YouTube: JeffersonFisher ×4 · evidence: assertion 4 · situations: cross-team-alignment, conflict-with-peer, design-review

> "You don't have to share their opinion to have a valuable conversation. What you have to do first is identify the need." — YouTube: JeffersonFisher, h5OXKVZgknk [17:10]

### D3.119 Look for your own contribution · `core`

**Rule.** In any recurring problem or strained relationship, even with a genuinely difficult person, find and acknowledge your own contribution early, including what you avoided raising, and change it.  
**Why it works.** Blame requires certainty that they're at fault and you aren't; contribution asks what made the outcome likely and shows where you have leverage, because your own behaviour is the only part you control. People notice others' bad behaviour but not their own eye rolls; labelling someone difficult lets you off the hook. Owning your part up front removes it as a weapon.  
**How.** Use role reversal or a neutral observer to see your part; acknowledge it early; raise their part as joint contribution aimed at next time. Owning yours doesn't negate theirs.  
**Limits.** Never imply a victim deserved it; the other person may seize on your admission, especially in abusive dynamics; you may give up on a relationship that keeps doing damage.  
**For a Staff Engineer.** In a postmortem with a partner team, open with 'we didn't flag the schema change early enough' before their missing validation; if you clash with several PMs, look at how you push back.  
**Sources.** Difficult Conversations ×10; YouTube: JeffersonFisher ×2; Crucial Conversations ×2; YouTube: NewelOfKnowledge ×1 · evidence: assertion 8, anecdote 5, first-hand 2 · situations: incident-postmortem, conflict-with-peer, being-blamed, cross-team-alignment, receiving-criticism

> "Identifying what you are doing that puts you at risk, or that perpetuates a situation tells you where you have leverage to change the system. It’s empowering." — Difficult Conversations, Misconception #3: Exploring Contribution Means “Blaming the Victim”

### D3.120 Map contributions instead of assigning blame · `standard`

**Rule.** Replace 'who is to blame?' with 'how did each of us, and the organisation, contribute, and what can each change?'.  
**Why it works.** Blame looks backward, evokes fear of punishment and forces either-or answers, so energy goes into self-defence; contribution looks forward. Blame urges usually come from stress or fear of looking like the one who failed. Mapping structure and leadership as well reveals the action-reaction loop and what to address.  
**How.** List what each party did or didn't do; share the concrete triggers of your reaction. When wrongly blamed, ask 'Is that a fact?' and move to 'What do we do now?'.  
**Limits.** Joint contribution is often but not always the case; abuse is not a joint system, and after trauma or systemic disadvantage 'contribution' is likely to be heard as blame.  
**For a Staff Engineer.** In a cross-team incident, lay out your team's part, the org's unclear ownership and theirs, then move to fixes.  
**Sources.** Difficult Conversations ×4; Difficult Conversations: How to Discuss What Matters Most ×1; YouTube: askvinh ×1; YouTube: JeffersonFisher ×1 · evidence: anecdote 5, first-hand 1, assertion 1 · situations: incident-postmortem, being-blamed, conflict-with-peer

> "In the worlds of both work and personal relationships, too often we deal in blame when our real goals are understanding and change." — Difficult Conversations, Contribution Is About Understanding, and Looks Forward

### D3.121 Narrate your reaction and ask for help understanding · `standard`

**Rule.** Raise a hurt or grievance by narrating the story you're telling yourself, owning it as yours, and asking the person to help you see what you're missing.  
**Why it works.** Framing the reaction as living in you rather than a verdict on their intent removes the accusation and turns it into a shared problem; it lets them correct your interpretation. A learner's frame works especially well upward where you have less power. First-person material comes easily even when you're thrown off.  
**How.** Build rapport first; say 'When X happened, the story I told myself was Y - help me understand what I'm missing.' Frame it as protecting their interests, or as seeking advice. When the boss sets a negative tone, raise it with a respected colleague, framed as wanting to be part of the solution.  
**Limits.** Depends on the manager being serious about managing well; raising it when the leader sets the tone is an uphill battle.  
**For a Staff Engineer.** With a manager who keeps skipping you on key threads: 'I noticed I wasn't on the launch thread and I told myself it was a trust thing - what am I missing?'  
**Sources.** YouTube: JeffersonFisher ×4; How to Win Friends and Influence People (updated 2022) ×1; YouTube: alexanderlyon ×1 · evidence: assertion 3, anecdote 1, first-hand 1, research 1 · situations: 1on1-manager, toxic-boss, conflict-with-peer

> "Whenever you narrate out your reaction, they won't assume that you are trying to internalize their intention and they won't feel attacked." — YouTube: JeffersonFisher, cF0T2igr8MU [00:00]

### D3.122 Defensiveness protects an identity · `standard`

**Rule.** When someone (or you) fights feedback, look at what accepting it would mean for their self-image, not only at whether it's true.  
**Why it works.** People argue facts because the other view threatens an all-or-nothing self-story ('good people never let others down'); addressing that threat lowers the need to deny.  
**How.** Ask 'what would it mean for you if this were true?'; for yourself, trace the belief behind your defensiveness and reinterpret it so the options aren't only denial or 'I'm terrible'.  
**Limits.** Reinterpretation has limits; you can't make things up, and deep trauma may constrain it.  
**For a Staff Engineer.** A senior engineer resisting feedback that their service caused the outage may be protecting 'I'm the reliable one'; name that they're still trusted before discussing the cause.  
**Sources.** Difficult Conversations ×2 · evidence: anecdote 2 · situations: giving-feedback, receiving-criticism

> "As we know, one reason people argue about what happened is that the other person’s view threatens their identity." — Difficult Conversations, What Might Help (Peter’s Story)

### D3.123 Read defensiveness correctly · `standard`

**Rule.** Don't mistake disagreement for defensiveness, and don't take someone's defensiveness as proof the topic is undiscussable.  
**Why it works.** Defensiveness is a posture, not a position: people can agree defensively or disagree calmly. It signals the person feels unsafe, not that the issue can't be addressed; retreating to silence costs the relationship its honest feedback. Calling someone defensive just because they disagree makes things worse.  
**How.** When someone pushes back, check whether it's disagreement or a threat response. If it's defensiveness, restore safety and try again rather than dropping the topic.  
**For a Staff Engineer.** If a tech lead bristles at your review comment, restore safety (reaffirm shared goals) and come back to it instead of quietly letting a real risk slide.  
**Sources.** Crucial Conversations ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 2 · situations: giving-feedback, conflict-with-peer, design-review

> "Just because they disagree with you does not mean that they are defensive of you" — YouTube: JeffersonFisher, d1_LIMbYiTk [22:25]

### D3.124 Ask what a pushy strong personality needs · `niche`

**Rule.** Don't take a strong personality's pushing personally; ask yourself what they need right now, and channel that energy toward the task.  
**Why it works.** Strong personalities often don't realise how strongly they come across, and pushing often covers a hidden need for security, confidence or control. When they feel seen and useful, the energy goes to the work instead of the power struggle.  
**How.** Silently ask 'What does this person need right now?'; publicly value their strength and point it at the task.  
**For a Staff Engineer.** Giving a forceful tech lead explicit ownership of the risky part of a project often converts their pushback into drive.  
**Sources.** YouTube: JeffersonFisher ×5 · evidence: assertion 3, first-hand 2 · situations: conflict-with-peer, meeting-facilitation

> "the question that I like to ask myself is, what does this person need? What do they need? What are they needing in this moment?" — YouTube: JeffersonFisher, ci7TYNiPJ1U [04:01]

### D3.125 Look for fear behind a boss's rigidity · `niche`

**Rule.** When a boss turns rigid or aggressive about your proposal, ask what they're worried about - and notice when your own fear is making you over-explain.  
**Why it works.** Aggression often comes from fear of losing face or failing; surfacing the concern lets you design it away. On your side, fear of losing status pushes you to defend too hard, hedge and over-explain.  
**How.** Ask about their worries instead of pushing harder; recognise your defensiveness as fear and slow down.  
**Limits.** Standing up harder or naming the dynamic may escalate with a fearful boss (Difficult Conversations).  
**For a Staff Engineer.** When your director stonewalls the rewrite proposal, ask 'what would worry you most if we did this?'  
**Sources.** Difficult Conversations ×1; The Next Conversation: Argue Less, Talk More ×1 · evidence: anecdote 1, assertion 1 · situations: pushback-from-senior, decision-request

> "Rather than dig in and oppose the boss more firmly, as the group had been doing, the consultant recommended that Matamba and his colleagues ask their boss what he is worried about" — Difficult Conversations, What Helped (Matamba’s Story)

### D3.126 Stop trying to change people who work differently · `niche`

**Rule.** Accept colleagues who work differently from you as they are, instead of trying to change them.  
**Why it works.** Much miscommunication comes from frustration at who people are; when you aren't trying to change them or bracing for their reaction, there is nothing to manage and communication opens up.  
**How.** Notice when you are bracing against someone's style; drop the goal of changing them and work with how they operate.  
**For a Staff Engineer.** A peer tech lead who thinks out loud and rambles in meetings won't change; plan around it rather than fighting it each time.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: conflict-with-peer, cross-team-alignment

> "when you're not trying to change people and when you're no longer afraid of people's reactions you actually create the space for open communication because there's nothing to manage" — YouTube: JeffersonFisher, x48578Nmt1M [50:37]

### D3.127 Treat style differences as differences, not right vs wrong · `niche`

**Rule.** Treat clashes in style or preference, such as connection vs autonomy or openness vs privacy, as normal tensions to negotiate.  
**Why it works.** Each person waits for the other to adopt 'the right way', resentment grows; people rarely share preferences, so friction appears even in good relationships. Naming the gap enables compromise.  
**How.** Name the difference and negotiate a middle.  
**For a Staff Engineer.** If a partner prefers async docs and you prefer meetings, agree a hybrid rather than arguing which is correct.  
**Sources.** Difficult Conversations ×1; YouTube: alexanderlyon ×1 · evidence: anecdote 1, first-hand 1 · situations: conflict-with-peer, cross-team-alignment

> "successful relationships, whether in our personal life or with our colleagues at work, are built on the knowledge that in intersections there is no one to blame. People are just different." — Difficult Conversations, 3. Intersections

### D3.128 Make implicit 'shoulds' and decision rules explicit · `niche`

**Rule.** In conflict, state your unspoken rules about how people should behave and invite theirs; if good-faith listening fails, name the decision rule they're using.  
**Why it works.** Hardened rules collide unseen; spelled out, a bad decision rule is obviously unworkable.  
**How.** Say 'My assumption is that X; what's yours?' Later, name the rule without attributing intent.  
**Limits.** Use the naming move only after persistent good-faith listening fails.  
**For a Staff Engineer.** When a peer escalates every disagreement, name 'it feels like whoever escalates fastest wins'.  
**Sources.** Difficult Conversations: How to Discuss What Matters Most ×1; Difficult Conversations ×1 · evidence: anecdote 2 · situations: conflict-with-peer, cross-team-alignment

> "But when you find yourself in conflict, it helps to make your rules explicit and to encourage the other person to do the same." — Difficult Conversations: How to Discuss What Matters Most, We Apply Different Implicit Rules

### D3.129 Get them to own the problem before solving it · `niche`

**Rule.** When confronting a serious problem, move the person from denial and blame to ownership before trying to solve, and help them find an identity-preserving way to see their part.  
**Why it works.** Owning the problem is emotional and hardest; once it exists, the solution is an easier intellectual step. Acknowledging a contribution threatens identity and takes time; people who've lost heart miss small signs of openness.  
**How.** Expect stages: ignore, deny, blame others, own, solve. Be patient and watch for their first small overtures.  
**Limits.** Things often stick at blaming others; if they don't move, fall back on positional authority.  
**For a Staff Engineer.** In a postmortem where an owning team keeps blaming upstream, help them find the part they control before discussing fixes.  
**Sources.** High Output Management ×1; Difficult Conversations ×1 · evidence: assertion 2 · situations: giving-feedback, incident-postmortem

> "the move from blaming others to assuming responsibility constitutes an emotional step, while the move from assuming responsibility to finding the solution is an intellectual one, and the latter is easier." — High Output Management, The Blast

## 7. Disagree without making it a contest

_Contradiction entrenches people; offer your view as a perspective, agree where you can, and turn the fight into a shared problem._

### D3.130 Telling people they are wrong makes them dig in · `core`

**Rule.** Don't try to argue, prove or pressure someone out of a view they hold; direct contradiction hardens it.  
**Why it works.** Being told you're wrong attacks intelligence, pride and identity (beliefs are often inherited or emotional, not reasoned), so people defend themselves instead of reconsidering. Piling on proof raises the dissonance and drives them closer to their original position. Even a won argument leaves resentment, and people drift back.  
**How.** Never say 'you're wrong' in words, tone or look. Show rather than argue your point; work inside their frame and redirect gradually. Treat resistance as defence of self-esteem and give them a face-saving route to change their mind. Where you can, treat them as fair-minded and let them propose a fair settlement.  
**Limits.** Handing people authority to settle fairly will be exploited by a minority.  
**For a Staff Engineer.** When a peer team is attached to their architecture, a design review that 'proves' it wrong usually entrenches them; demonstrate with a spike or data and leave them room to arrive at the change themselves.  
**Sources.** The 48 Laws of Power ×4; How to Win Friends and Influence People (updated 2022) ×3; YouTube: JeffersonFisher ×2; The Next Conversation ×1 · evidence: anecdote 5, assertion 4, first-hand 1 · situations: design-review, conflict-with-peer, cross-team-alignment

> "For you have struck a direct blow at their intelligence, judgment, pride, and self-respect. That will make them want to strike back. But it will never make them want to change their minds." — How to Win Friends and Influence People (updated 2022), 2 A Sure Way of Making Enemies—and How to Avoid It

### D3.131 Don't try to win the argument; untangle it together · `core`

**Rule.** Treat a disagreement as a knot to untangle together, not a contest; winning usually costs more than the point.  
**Why it works.** Winning often means the last word or the hurtful line; you get contempt, awkward silence, an apology to make and lost trust, and you still have to work with them. If you win they resent you and stay convinced; if you lose, you lose. Forced wins feel like a slot-machine payout that hides the steady loss of goodwill, as people start avoiding or appeasing you. Both sides pulling only tightens the knot.  
**How.** Aim to understand the issue underneath. Ask 'what am I missing?' to find the snag or miscommunication. Acknowledge their side and apologise early if you said something harsh.  
**Limits.** Leaders used to issuing directives carry that mode into relationships where it doesn't work.  
**For a Staff Engineer.** A Staff engineer who wins every review debate becomes the person teams route around; the influence you need next quarter is worth more than this thread.  
**Sources.** YouTube: JeffersonFisher ×27; How to Win Friends and Influence People (updated 2022) ×1; The Next Conversation: Argue Less, Talk More ×1 · evidence: first-hand 16, assertion 13 · situations: conflict-with-peer, design-review, cross-team-alignment

> "the ones that you win will obscure how much you lose" — YouTube: JeffersonFisher, jC30mx2ozLI [37:30]

### D3.132 Disagree with your perspective, not a verdict on theirs · `core`

**Rule.** Frame disagreement as how you see it ('I see it differently', 'I think that's wrong') rather than as a judgement that they are wrong.  
**Why it works.** 'I disagree' or 'you're wrong' is heard as an attack on status and competence ('respectfully' doesn't help). You can only speak with authority about your own thoughts and feelings; claims about who's right or what they intended invite dispute. Perspective language contests nothing they own and often makes them ask what you see.  
**How.** Say your views differ and compare paths. Use tentative phrasing and 'I think that's wrong' instead of 'you're wrong'; acknowledge where their view would be right. State your position briefly without piling on justification. On contested points, a small doubt ('I could be wrong, but...') prevents digging in.  
**Limits.** Not meant for plainly false factual claims. Hedging everywhere erodes confidence; use it selectively. If they have no interest in listening, switch to ending the argument.  
**For a Staff Engineer.** In code or design review, 'I'd lean toward X here because...' lands better than 'this is wrong', especially with a senior author.  
**Tensions.** YouTube: JeffersonFisher says to state your position without justification; Difficult Conversations, see D3.139/Difficult Conversations, see D3.060 (Difficult Conversations) say to explain the basis of your view and where you differ.  
**Sources.** YouTube: JeffersonFisher ×6; Crucial Conversations ×1; Difficult Conversations: How to Discuss What Matters Most ×1; Difficult Conversations ×1; How to Win Friends and Influence People (updated 2022) ×1; The Next Conversation ×1; Radical Candor ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 10, anecdote 3 · situations: design-review, conflict-with-peer, pushback-from-senior

> "Instead, opt for phrases that signal viewpoints, not verdicts." — The Next Conversation, Use your vantage point

### D3.133 Argue for your position, don't refute theirs · `standard`

**Rule.** When you disagree, make the affirmative case for your view (or add 'it is also...') instead of attacking theirs.  
**Why it works.** Refuting turns the exchange into a debate, which rarely feels respectful and raises the odds of hostility and relationship damage. Adding your view lets both stand side by side, so they have nothing to defend.  
**How.** Lay out why your option works; avoid point-by-point rebuttal of their option. Use additive phrasing ('and it is also true that...') rather than contradiction.  
**For a Staff Engineer.** When competing proposals exist, write up the strengths of yours rather than a takedown of the other team's doc.  
**Sources.** YouTube: alexanderlyon ×2; YouTube: JeffersonFisher ×1 · evidence: assertion 3 · situations: design-review, written-proposal, conflict-with-peer

> "hostile. The wise move is to put your efforts into making your affirmative" — YouTube: alexanderlyon, HnfA6LLHJic [33:28]

### D3.134 Disagree with low emotion · `standard`

**Rule.** State disagreement with as little emotion and attitude as possible; aim passion at problems and use a soft, firm voice when correcting an individual.  
**Why it works.** A snappy or aggravated tone reads as disrespect and invites escalation; aimed at a person, loud passion becomes yelling and feels mean, while composed delivery keeps focus on content.  
**How.** Lower volume and slow down when the target is a person; save energy for the problem.  
**For a Staff Engineer.** When you think a peer's design is wrong, a flat, calm 'I disagree, here's why' gets the argument heard instead of the tone.  
**Sources.** YouTube: alexanderlyon ×2; YouTube: JeffersonFisher ×1 · evidence: anecdote 2, first-hand 1 · situations: conflict-with-peer, giving-feedback, design-review

> "it's very important to communicate yourself with as little attitude as possible. Keep your emotions in check and stay composed." — YouTube: alexanderlyon, odcJ1g82jUc [05:02]

### D3.135 Both can be true: use the 'and' stance · `standard`

**Rule.** Refuse the either-or framing: say both views (or your own mixed thoughts) can be true at once, joined with 'and', instead of a bare 'no' or a winner-takes-all position.  
**Why it works.** Holding both realities lowers win/lose stakes, lets you stand firm without dismissing what matters to them, and gives both permission to disagree. A flat rejection invites the wrong inference and removes their chance to address your concern; simplifying a jumble of thoughts makes you harsher than you mean.  
**How.** Say explicitly that their concern is valid and so is yours, or 'I like X, and I'm worried about Y', then work from there.  
**For a Staff Engineer.** 'Reliability matters and shipping this quarter matters' reframes an SRE-vs-product fight; 'the API is clean, and I'm worried about migration cost' keeps the door open with a peer.  
**Tensions.** D3.135 conflicts with The Next Conversation, see D5.049 / YouTube: JeffersonFisher, (keep declines very short).  
**Sources.** Difficult Conversations ×2; YouTube: JeffersonFisher ×1; Getting to Yes ×1 · evidence: anecdote 2, assertion 2 · situations: conflict-with-peer, cross-team-alignment, design-review, saying-no

> "If the other person is setting up a choice between what you think and what they think, between how you feel and how they feel, you can reject that choice by moving to the And Stance." — Difficult Conversations, The “You-Me” And

### D3.136 Join with 'and', not 'but' · `core`

**Rule.** Don't link praise, acknowledgement or willingness to a hard point with 'but' or 'however'; use 'and', or pause and start the next thought fresh.  
**Why it works.** Listeners treat everything before 'but' as setup to be discounted, so the acknowledgement sounds hollow, only the negative lands and they put up a wall; 'I'm willing to talk, but...' sounds like refusal. 'And' keeps both statements true, sounds confident and collaborative, and they can't frame you as hostile. Pausing and expressing respect before your view keeps a disagreement from becoming an argument.  
**How.** Say 'You did X well, and I also want us to fix Y' or 'I value this project, and I can't take it on this quarter'. To disagree: pause, express respect for the person or their view, pause, then state your position. Apply it to boundaries and apologies too.  
**Limits.** Removing 'but' doesn't fix the rest of the message, and it doesn't work as a sneaky technique to score points.  
**For a Staff Engineer.** In a review, 'The migration plan is solid, and the rollback section needs a dry run' lands better than '...solid, but...'.  
**Tensions.** YouTube: NewelOfKnowledge instead recommends saying the negative first and ending on the positive, because of recency and negativity bias.  
**Sources.** YouTube: JeffersonFisher ×14; YouTube: alexanderlyon ×5; How to Win Friends and Influence People (updated 2022) ×2; YouTube: NewelOfKnowledge ×1; Getting to Yes ×1 · evidence: assertion 19, first-hand 4 · situations: giving-feedback, design-review, saying-no, pushback-from-senior, scope-negotiation

> "So, if I say, I'm willing to talk, but not like this, that but deletes I'm willing to talk." — YouTube: JeffersonFisher, Wg2d1dQgEF4 [16:09]

### D3.137 Agree at a higher level when details heat up · `core`

**Rule.** When an argument turns into a fight over specifics, step up a level and say what you genuinely agree with or have learned (that the concern is fair, the topic matters, they've taught you something) without conceding the substance.  
**Why it works.** Much of the push behind a heated point is a need to be acknowledged; point-by-point rebuttal becomes tit-for-tat. Hearing 'I agree', 'that's helpful' or 'I've learned something' tells them they've been heard and casts them as a contributor or teacher rather than an opponent, so they stop defending and lower their voice.  
**How.** Use 'That's a fair concern', 'I agree this is worth sorting out', 'I've learned something here: I hadn't considered X'. Agree with what's true in a competing option rather than attacking it. Avoid flat contradictions like 'That's not true'.  
**Limits.** Only say it if true; insincere agreement is manipulation. If you slide into agreeing with everything, they'll keep coming back with it.  
**For a Staff Engineer.** When a peer lead nitpicks your RFC line by line, 'you're right that operability is the real risk here' often lowers the temperature enough to discuss the actual trade-off.  
**Sources.** YouTube: JeffersonFisher ×29; How to Win Friends and Influence People (updated 2022) ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: assertion 16, first-hand 14, anecdote 1 · situations: design-review, conflict-with-peer, incident-postmortem, cross-team-alignment, meeting-facilitation, receiving-criticism

> "Ways that I even like to I explain that is I might say, "I agree, but I go macro, not micro."" — YouTube: JeffersonFisher, h5OXKVZgknk [20:10]

### D3.138 Explicitly invite disagreement · `core`

**Rule.** Tell people outright they may disagree with you, mean it, and argue your own view only as hard as you invite challenge to it.  
**Why it works.** Many people feel they're not allowed to disagree, so real objections stay hidden and 'agree to disagree' ends the talk passively. Granting permission surfaces them. Without challenge you can't test your view. Asking for understanding rather than agreement on a decision takes the fight out of it.  
**How.** Invite challenge in words and tone; never 'nobody disagrees, do they?'. When people seem unconvinced but silent, argue against your own position to model dissent. Frame differences as different approaches, not flaws in the person. Instead of 'let's agree to disagree', acknowledge their perspective or say you understand. When you need cooperation, ask them to understand the decision while respecting their right to disagree.  
**Limits.** Withholding your opinion to avoid shutting others down is a false choice; do both.  
**For a Staff Engineer.** As the senior voice in a review, your proposal silences juniors by default; say 'I want someone to poke holes in this' and play devil's advocate yourself. For a decision already made, ask for understanding, not agreement.  
**Sources.** YouTube: JeffersonFisher ×8; Crucial Conversations ×3 · evidence: assertion 9, first-hand 1, anecdote 1 · situations: design-review, meeting-facilitation, decision-request

> "the only limit to how strongly you can express your opinion is your willingness to be equally vigorous in encouraging others to challenge it" — Crucial Conversations, Encourage Testing

### D3.139 Care about getting it right, not being right · `standard`

**Rule.** Hold strong views loosely: know why you believe them, say what would change your mind, and treat being persuaded as a win.  
**Why it works.** Views tied to identity make you defensive; people who don't mind being wrong keep learning and push others to. Knowing the actual basis of your view lets you explain its strength and limits, which is more credible than conviction. Being openly persuadable lets you stay firm while listening, and gives the other side a target.  
**How.** Before engaging, get clear on why you believe what you believe. Tell them what evidence would change your mind. Insist people tell you when you're wrong, and update visibly.  
**Limits.** Doing it ungraciously, or adopting others' ideas as your own without credit, frustrates people.  
**For a Staff Engineer.** In an RFC, add a 'what would change my mind' section; it signals you're arguing for the outcome and makes reviewers more constructive.  
**Sources.** Radical Candor ×2; Difficult Conversations ×2; YouTube: NewelOfKnowledge ×1 · evidence: anecdote 3, assertion 2 · situations: design-review, written-proposal, receiving-criticism

> "Like anyone, he is wrong sometimes, but he insists, and not gently either, that people tell him when he’s wrong, so he always gets it right in the end." — Radical Candor, TELLING PEOPLE WHAT TO DO DIDN’T WORK FOR STEVE JOBS EITHER

### D3.140 Ask whether you need to agree, and whether now · `standard`

**Rule.** When a disagreement starts or someone insists it must be settled immediately, ask whether you actually need to agree on this and whether it has to be today.  
**Why it works.** Most arguments are over low-stakes points or hypotheticals while people agree on what matters ('violent agreement'). Strong personalities impose their own timeframe, and most 'emergencies' aren't; the question weighs priority and timing, turns a contest into a discussion, and the pressure often drops.  
**How.** When you agree, say so and move on. Otherwise ask 'Is this something we need to agree on? Does it need to be today?', and offer a workaround that buys time.  
**Limits.** If agreement really is needed the question only sorts timing; in a genuine outage, restore service first.  
**For a Staff Engineer.** In design reviews, 'do we need to agree on this to ship v1?' separates blocking from non-blocking disagreement; when a PM demands a hotfix tonight, offer a feature flag and schedule the real fix.  
**Sources.** YouTube: JeffersonFisher ×6; The Next Conversation ×1; Crucial Conversations ×1; YouTube: theseriouscto ×1 · evidence: first-hand 5, anecdote 3, assertion 1 · situations: design-review, conflict-with-peer, deadline-pressure, meeting-facilitation, pushback-from-senior, saying-no, scope-negotiation

> "Before it goes too far, apply a quick *Is it worth it?* filter. Ask, “Is this something we have to agree on?”" — The Next Conversation, Apply the Is it worth it? filter

### D3.141 Answer pushing or domination with a question · `standard`

**Rule.** When someone presses their opinion, attacks or tries to take over a conversation, respond with a calm question rather than a counter-statement or a demand for control.  
**Why it works.** A statement gives them something to resist; a question gives no target, obliges them to stop and think, and works like a mirror so they hear themselves pushing. It lowers arousal, puts the burden of proof back on them and hands control back to you.  
**How.** Ask 'What problem would that solve for us?', 'Are we weighing both options equally?', 'Is this an argument?' or 'What are we trying to solve here?'. Never announce that you want control back.  
**Limits.** Phrased as a statement ('I want control back') it backfires and looks desperate.  
**For a Staff Engineer.** When a principal steamrolls you in a design review insisting on their framework, 'Can we step back; what would that solve for us?' resets the room better than arguing harder.  
**Sources.** YouTube: JeffersonFisher ×12; YouTube: NewelOfKnowledge ×2; Getting to Yes ×1; Never Split the Difference ×1 · evidence: first-hand 9, assertion 7 · situations: pushback-from-senior, design-review, conflict-with-peer

> "When you respond to a question, okay, when you respond to a question, it gives them something to fight against." — YouTube: JeffersonFisher, K3-N5PwGpcI [06:04]

### D3.142 Hard on the problem, soft on the person · `core`

**Rule.** Treat the conflict as a problem to solve together rather than a person to defeat: argue hard about ideas with evidence and the goal, never about people, even when they're at fault.  
**Why it works.** Blame fuses person and problem, so people defend, stop listening and counterattack; a personal attack also signals your argument is weak. Backing the person while pushing on the problem lets them join you in fixing it, and people can take blunt idea-criticism without losing dignity when it isn't about their worth.  
**How.** Set blame aside and ask what caused the problem; sidestep attacks and redirect to the shared problem; own your part early; stick to one issue; propose an experiment when debate stalls.  
**Limits.** If they feel personally threatened by the push on the problem they'll get defensive; without established trust, blunt idea-criticism is heard as personal.  
**For a Staff Engineer.** In a postmortem with a team whose deploy caused the outage, say what your team missed too and steer to 'how do we catch this class of change'.  
**Sources.** YouTube: JeffersonFisher ×5; Getting to Yes ×2; YouTube: NewelOfKnowledge ×2; Difficult Conversations ×1; Getting to Yes: Negotiating Agreement Without Giving In ×1; Never Split the Difference ×1; The Hard Thing About Hard Things ×1; YouTube: alexanderlyon ×1 · evidence: assertion 10, first-hand 2, anecdote 1, research 1 · situations: incident-postmortem, conflict-with-peer, design-review, being-blamed, receiving-criticism

> "One useful rule of thumb is to give positive support to the human beings on the other side equal in strength to the vigor with which you emphasize the problem." — Getting to Yes, Talking about interests

### D3.143 Frame it as a shared problem and ask for their help · `standard`

**Rule.** Raise a sensitive issue as something you're struggling with and need their help on, using 'together' and 'can we' rather than grievances, demands or 'you need to'.  
**Why it works.** In a face-to-face frame every comment feels personal; a side-by-side frame puts you looking at a shared problem. People like being helpful, while an angry demand engages their pride so they can't back down. 'You need to' feels controlling and implies you're blameless. Offering choices gives them a sense of control.  
**How.** Say 'I'm struggling with how handoffs are going and I need your help figuring it out'. If they attack, let them vent, show you understood, restate it as a shared problem and offer options to choose from.  
**For a Staff Engineer.** Instead of 'your team keeps breaking our builds', try 'our CI is slowing both teams; can we figure out together how to fix it?'.  
**Sources.** YouTube: JeffersonFisher ×10; Getting to Yes: Negotiating Agreement Without Giving In ×1; Getting to Yes ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: assertion 10, first-hand 3 · situations: conflict-with-peer, cross-team-alignment, giving-feedback

> "attack the problem not the person you can do that by using the word together" — YouTube: JeffersonFisher, dMUOgQQ33H4 [00:00]

### D3.144 Agree on the destination before the route · `standard`

**Rule.** At the start of a contentious conversation, or when disagreement persists, get agreement on the end goal, then map exactly where and why you disagree.  
**Why it works.** Arguments without a goal wander into old grievances; an agreed goal is a backstop that keeps a tense conversation pointed somewhere and makes the route negotiable. Mapping the disagreement exposes assumptions that can be tested; naming a good quality they have pre-empts their fear of being seen as uncaring.  
**How.** Open with 'I know you care about X. What I'd like us to get to is Y. Can we agree on that?'. Then list the specific points of disagreement and the assumptions behind each, and return to the goal when it gets messy.  
**For a Staff Engineer.** Get both teams to agree 'p99 under 200ms by Q3' before arguing approaches, then write down the two or three assumptions where you differ and test them.  
**Sources.** YouTube: JeffersonFisher ×6; Getting to Yes ×1 · evidence: assertion 7 · situations: design-review, cross-team-alignment, decision-request, meeting-facilitation, conflict-with-peer

> "So, a lot of times um you don't have to agree how to get there. You just have to be aligned on the goal." — YouTube: JeffersonFisher, cFEznRgIrho [1:21:50]

### D3.145 Build or move up to a shared purpose · `standard`

**Rule.** Before raising something hard, or when goals collide, establish an outcome you both care about (stepping up to a broader or longer-term objective if needed) and frame the fix as 'we'.  
**Why it works.** People listen to tough messages when they trust your purposes; leading with differences triggers opposition, while a more encompassing objective transcends short-term trade-offs and restores a reason to keep talking. Competing, giving in or splitting the difference too early yields solutions nobody wants.  
**How.** Start with what you agree on and stress you differ on method; ask 'What do we both want here?'. If you genuinely want different things, invent a goal that serves both before compromising, or start with the goal of understanding each other.  
**Limits.** Works only if the other person really shares the goal; compromise is sometimes necessary, just not where to start.  
**For a Staff Engineer.** When security and product teams deadlock, reframe around shipping something customers trust; when asking another team to take on migration work, open with the shared reliability goal.  
**Sources.** Crucial Conversations ×4; How to Win Friends and Influence People (updated 2022) ×1; YouTube: JeffersonFisher ×1; Never Split the Difference ×1; YouTube: theseriouscto ×1 · evidence: assertion 7, research 1 · situations: cross-team-alignment, conflict-with-peer, scope-negotiation, decision-request

> "Find a shared goal, and you have both a good reason and a healthy climate for talking." — Crucial Conversations, Mutual Purpose—the Entrance Condition

### D3.146 Solve the underlying problem together · `standard`

**Rule.** Make sure you're working on the real problem, then ask the other person what they'd do in your position and brainstorm options that meet both sides' interests, rather than 'just do it my way'.  
**Why it works.** Fixing a side issue can leave the real goal unmet. Putting them in your shoes builds empathy and makes them confront your half of the problem. Solutions meeting most needs often exist but aren't obvious, and no relationship lasts if one side always gives in. Attachment to one favourite solution puts up walls.  
**How.** Check: if this were fixed, would I get what I want? Ask 'What would you do if you were me?' Raise the pattern, not just today's demand. Trade across issues.  
**For a Staff Engineer.** When a platform team keeps rejecting your one-off requests, ask how they'd handle your team's needs and design a self-serve path together.  
**Sources.** Difficult Conversations ×3; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×1; Getting to Yes ×1; YouTube: alexanderlyon ×1 · evidence: anecdote 3, assertion 3 · situations: cross-team-alignment, scope-negotiation, conflict-with-peer

> "My observation is that when I do cancel plans and stay to handle a perceived crisis, it makes it more likely that we’ll keep operating this way. What might we do to ensure that this doesn’t keep happening?" — Difficult Conversations, Gather Information and Test Your Perceptions

### D3.147 Surface both sides' needs before solutions · `standard`

**Rule.** Resolve conflict by naming each side's underlying needs, and making room for both sets of feelings, before proposing solutions.  
**Why it works.** Conflict is usually two sets of unmet needs; people argue about tone and words instead of the clashing needs underneath. Once each side feels understood, they stop fighting and look for an outcome that meets both. Feelings on each side don't cancel; leaving theirs out leaves half the problem.  
**How.** Name each need, accept the other can decline yours, decide honestly whether you'll meet theirs, and step away respectfully if needs keep clashing.  
**Limits.** Family is different from leaving a friendship or partnership.  
**For a Staff Engineer.** When two teams fight over an API, stating 'you need stability, we need to iterate fast' first makes versioning options easy to discuss.  
**Sources.** YouTube: NewelOfKnowledge ×2; Difficult Conversations ×1 · evidence: assertion 3 · situations: cross-team-alignment, conflict-with-peer

> "search for the real needs of this other person if they are angrily criticizing blaming or judging you always search for the unmet needs below what they are saying" — YouTube: NewelOfKnowledge, i6-5CWHeAsM [41:39]

### D3.148 Keep relationship and substance separate · `standard`

**Rule.** Fix relationship problems by changing how you treat people, never by giving up substance, and never threaten the relationship to win a point.  
**Why it works.** Substantive concessions made for goodwill rarely buy it and teach the other side stubbornness pays; threatening the relationship damages it even when it works. Good relationships are worth more than any single issue, and you can hold your position while preserving rapport.  
**How.** With friends who oppose one initiative, protect the relationship while moving forward. Don't default to splitting the difference. Once you've won what you needed, ease off and let the conversation return to equals.  
**Limits.** With an excellent relationship, giving in as an explicit, visible favour can be fine.  
**For a Staff Engineer.** When a long-time ally opposes your platform migration, keep the migration on track but invest in the relationship separately - don't trade scope for their goodwill.  
**Sources.** Getting to Yes ×2; Getting to Yes: Negotiating Agreement Without Giving In ×1; The First 90 Days ×1; YouTube: alexanderlyon ×1; Never Split the Difference ×1 · evidence: assertion 4, anecdote 2 · situations: cross-team-alignment, scope-negotiation

> "Deal with people problems by changing how you treat people; don’t try to solve them with substantive concessions." — Getting to Yes: Negotiating Agreement Without Giving In, Disentangle the relationship from the substance; deal directly with the people problem

### D3.149 Raise disagreement in the room, on ideas · `standard`

**Rule.** Treat disagreement as normal: challenge ideas with evidence in the room, propose a fair test, rather than nodding and complaining later.  
**Why it works.** Avoidance followed by complaining creates drama; conflict handled impersonally improves work quality. A test both sides helped design lets both accept the result.  
**How.** Say 'I see it differently; here's my data. Could we test it?'  
**Limits.** Taking disagreements personally makes things worse; a test persuades only if both think it fair.  
**For a Staff Engineer.** When you doubt a caching strategy, propose a load test in the review rather than griping afterward.  
**Sources.** YouTube: alexanderlyon ×3; Difficult Conversations ×1 · evidence: first-hand 2, assertion 1, anecdote 1 · situations: design-review, meeting-facilitation, conflict-with-peer

> "they expect to disagree at least sometimes." — YouTube: alexanderlyon, tycEIMnRpxs [46:41]

### D3.150 Argue about what happens next, not who caused the past · `standard`

**Rule.** Focus the conversation on the current problem and what should happen next; leave the list of past incidents out.  
**Why it works.** Arguing about the past becomes point-scoring that confirms old views; listing grievances triggers defensiveness and relitigation. A present-tense, future-facing problem gives both sides something to solve.  
**How.** Describe the problem as it stands now and ask what should change from here.  
**For a Staff Engineer.** In a recurring on-call dispute, propose next quarter's rotation instead of rehashing who dropped which page last month.  
**Sources.** Getting to Yes ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 2 · situations: conflict-with-peer, incident-postmortem

> "Instead of asking them to justify what they did yesterday, ask, “Who should do what tomorrow?”" — Getting to Yes, Talking about interests

### D3.151 Always leave a face-saving exit · `standard`

**Rule.** Let the other person save face even when you're right, and once someone starts backing off, give them a dignified way out.  
**Why it works.** Losing face destroys goodwill; escalation peaks when backing down feels humiliating, and people with nothing left to lose fight without restraint. When someone starts hedging they feel cornered; an exit lets them correct course.  
**How.** Offer a framing that lets them change position ('given the new data...'). Watch for absolutes and instant answers as signs they're cornered.  
**For a Staff Engineer.** When a senior peer's design is rejected, credit the parts that survive and frame the change as new information so they can support the new direction.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×1; Power: Why Some People Have It and Others Don't ×1; YouTube: JeffSu ×1; YouTube: JeffersonFisher ×1 · evidence: anecdote 2, assertion 1, first-hand 1 · situations: design-review, conflict-with-peer, pushback-from-senior

> "Even if we are right and the other person is definitely wrong, we only destroy ego by causing someone to lose face." — How to Win Friends and Influence People (updated 2022), 5 Let the Other Person Save Face

### D3.152 Handling someone who must always be right · `standard`

**Rule.** With people who tie their identity to being right, defuse in the moment ('maybe you're right'), let them feel heard, and raise your view later in a calm, separate conversation.  
**Why it works.** They hear disagreement as an attack on who they are and arrive expecting a fight; proving them wrong entrenches them. Some combative people, often senior ones with less influence than before, are after a feeling of importance rather than the point.  
**How.** Pre-emptively give them permission to disagree before making your point. If they're mainly venting to feel they matter, let them vent rather than fight. Come back to the substance later, one-on-one.  
**For a Staff Engineer.** With a long-tenured architect who derails reviews, acknowledge them in the meeting and take the actual disagreement to a 1:1 afterward.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: assertion 2, first-hand 1 · situations: pushback-from-senior, conflict-with-peer, design-review

> "know that the harder we work to prove that they're wrong the more convinced they are that they're right" — YouTube: JeffersonFisher, nddi8DOYIgg [00:00]

### D3.153 In reviews, ask questions and flag the costly problem early · `standard`

**Rule.** Give review feedback as open questions and alternatives, but name the specific expensive problem early, whatever the author's seniority.  
**Why it works.** Opinionated tone triggers defensiveness; a moderate tone keeps people open. Nitpicking feels like reviewing while the expensive bug gets through, and the social cost of blocking rises each day a PR stays open.  
**How.** Ask 'what happens if...?', offer alternatives, assume you may have missed something, and raise the big issue first.  
**For a Staff Engineer.** On a principal's PR, lead with the data-loss risk as a question on day one rather than ten style comments.  
**Sources.** The Software Engineer's Guidebook ×1; YouTube: theseriouscto ×1 · evidence: assertion 1, research 1 · situations: design-review, giving-feedback

> "Good code reviews ask open-ended questions, over making strong or opinionated statements. They offer alternatives and workarounds that might be superior. These reviews assume the reviewer may miss something, and so seek clarification before making a correction." — The Software Engineer's Guidebook, The tone of the review

### D3.154 Stage a debate to see the trade-offs · `niche`

**Rule.** To understand a contested issue, have informed people with opposing views argue it in front of you, and have them switch sides partway.  
**Why it works.** A live confrontation between informed sides exposes details and trade-offs better than a one-sided briefing. Knowing they must argue the other side makes people listen to it and let go of their ego, so nobody wins or loses.  
**How.** Put the two advocates in a room; halfway through, ask each to argue the opposing position.  
**For a Staff Engineer.** When two senior engineers disagree on a build-vs-buy call, run a structured debate with a side-switch before writing the recommendation for leadership.  
**Sources.** Radical Candor ×2; High Output Management ×1 · evidence: assertion 2, first-hand 1 · situations: design-review, meeting-facilitation, decision-request

> "I get a much better understanding of an issue with which I am not familiar by listening to two people with opposing views discuss it than I do by listening to one side only." — High Output Management, Staff Meetings

### D3.155 Reopen false consensus with questions · `niche`

**Rule.** When someone talks as if everyone already agrees, push back with clarifying and what-if questions rather than a head-on objection.  
**Why it works.** 'Assume the sale' framing pressures people into going along and steamrolls alternatives; questions bring hidden assumptions and other views into the open at low personal risk.  
**How.** Ask 'Have we checked what ops thinks?' or 'What if traffic doubles?'  
**For a Staff Engineer.** When a senior leader says 'so we're all aligned on Kafka', ask what happens to the batch consumers under that plan.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: assertion 2 · situations: meeting-facilitation, design-review, decision-request

> "assumptions, as a way to steamroll other perspectives, ask a few clarifying" — YouTube: alexanderlyon, HnfA6LLHJic [20:17]

### D3.156 Make covert pressure visible · `niche`

**Rule.** Surface hidden manoeuvres: point out a stirrer's behaviour and ask who exactly 'we' is when someone claims unnamed consensus.  
**Why it works.** Stirrers and invisible 'we' claims hide inside group reactions; naming them turns them back into individual opinions others can judge.  
**How.** Ask 'who is we?'; describe the troublemaking behaviour to the group factually.  
**For a Staff Engineer.** When someone in review says 'we all prefer option B', ask which teams, and the claim usually shrinks to one person's view.  
**Sources.** YouTube: alexanderlyon ×1; The 48 Laws of Power ×1 · evidence: anecdote 2 · situations: design-review, meeting-facilitation, pushback-from-senior

> "Don't use your invisible army with with me." — YouTube: alexanderlyon, auDXkHFFFNg [09:14]

### D3.157 Don't accept grudging agreement · `niche`

**Rule.** When someone agrees in a tone of giving in, don't take it as agreement; probe for their real view.  
**Why it works.** Grudging compliance is not agreement and resurfaces later as resentment or non-commitment.  
**How.** Ask what concerns remain and whether they'd really back it.  
**For a Staff Engineer.** A sighing 'fine, we'll do it your way' from a partner team lead in a design review means you should ask what they'd change before treating the decision as made.  
**Sources.** Crucial Conversations ×1 · evidence: anecdote 1 · situations: decision-request, design-review

> "It sounds as though your sister isn’t really OK with this arrangement. You can tell her voice is tense and her tone is one of giving in, not of true agreement." — Crucial Conversations, STATE My Path

### D3.158 Default to collaborating, not competing · `niche`

**Rule.** Don't create conflict through win-lose competitiveness; when conflict comes, aim to meet both sides' interests, and know your default style.  
**Why it works.** Avoiding is lose-lose, accommodating breeds resentment, dominating damages relationships; collaborating gives everyone most of what they want and ownership. Competitive people bring conflict wherever they go.  
**How.** Rate your concern for yourself and others to find your habitual style; aim for collaborating or compromising.  
**Limits.** Collaborating takes more time, patience and skill; styles shift by situation.  
**For a Staff Engineer.** In a contested ownership dispute, look for a split that serves both teams' goals instead of winning the territory.  
**Sources.** YouTube: alexanderlyon ×4 · evidence: assertion 2, research 1, first-hand 1 · situations: conflict-with-peer, cross-team-alignment

> "the downside is that it usually takes more time patience and you have to have collaboration skills overall most people feel that the extra time is well worth it" — YouTube: alexanderlyon, 6Pm0aiR--Rs [00:00]

### D3.159 Refuse to pick teams · `niche`

**Rule.** When asked whose side you're on about a person or divisive topic, hold both the good and the bad in view.  
**Why it works.** Fear of hard conversations pushes people into simplistic buckets; acknowledging both sides keeps you credible and open.  
**How.** Name what's valid on each side.  
**For a Staff Engineer.** When two leads feud over an architecture choice and each wants your vote, state the strengths and costs of both publicly.  
**Sources.** YouTube: askvinh ×1 · evidence: first-hand 1 · situations: conflict-with-peer, cross-team-alignment

> "I give myself permission to be able to hold those two ideas in my head, as opposed to just think that person is just bad, and then I don't acknowledge any of the good in them." — YouTube: askvinh, TX_FUxsmT74 [01:01]

### D3.160 Don't agree with or defend a rule you didn't make · `niche`

**Rule.** When someone vents about a rule or decision you have to enforce but didn't make, neither agree that it's stupid nor defend it; acknowledge their feelings and restate what will happen.  
**Why it works.** Agreeing weakens the rule and invites pressure to bend it; defending it starts an argument you can't win. Neutral restatement keeps the conversation on what can actually happen. Arguing with someone who can't change the rule wastes effort; change happens with the owner.  
**How.** Say 'I understand you're frustrated, and you're entitled to feel that way. What happens next is X.' If you yourself object to a decision, take it to the people who made it, not the messenger.  
**For a Staff Engineer.** When you must roll out a leadership mandate (e.g. a freeze or a platform standard), stay neutral with teams who push back, and take your own objections to the decision owner rather than complaining downward.  
**Sources.** YouTube: GPlusAnimation ×3 · evidence: anecdote 3 · situations: cross-team-alignment, pushback-from-senior, saying-no

> "I'm not going to agree with you just because you want me to agree with you. I'm also not going to defend it because it doesn't matter." — YouTube: GPlusAnimation, INkjKEUanQg [00:01]

### D3.161 Don't nitpick others' wording; build on what's right · `niche`

**Rule.** Avoid correcting colleagues' small mistakes and terminology in passing; when someone is right but incomplete, agree and add the missing piece.  
**Why it works.** Correction is easily taken as a slight and rarely changes minds; repeated correction signals you only take seriously those who speak immaculately, so juniors avoid you and the big picture is lost. Building on agreement keeps dialogue healthy.  
**How.** Let minor wording slips go. Use 'Yes, and also...' instead of 'Actually, that's wrong'.  
**Limits.** A repeated small slight aimed at you (e.g. misspelling your name) is different: correct it calmly with a practical reason, or it becomes the norm.  
**For a Staff Engineer.** In design reviews, resist correcting a junior's use of 'idempotent'; engage the idea and add the nuance only if it matters to the decision.  
**Tensions.** YouTube: GPlusAnimation says to correct a repeated personal slight directly, versus The 48 Laws of Power/The Software Engineer's Guidebook advising against correcting people.  
**Sources.** The 48 Laws of Power ×1; The Software Engineer's Guidebook ×1; Crucial Conversations ×1; YouTube: GPlusAnimation ×1 · evidence: assertion 2, first-hand 1, anecdote 1 · situations: design-review, meeting-facilitation

> "Less experienced engineers who are repeatedly corrected for improper usage of terms may avoid input from their painfully precise colleague." — The Software Engineer's Guidebook, 9. SOFTWARE ARCHITECT TRAITS

### D3.162 Affirm, then ask permission to share your view · `niche`

**Rule.** Affirm the other person, then ask permission before sharing a contradicting view, especially with someone senior.  
**Why it works.** Affirmation signals safety; asking first turns your view from a rebuttal into something they agreed to hear and respects their status.  
**How.** Say 'that makes sense; can I offer another angle?'.  
**Limits.** If they refuse to hear it, you're in a lecture, not a conversation; stop.  
**For a Staff Engineer.** With a VP who's set on a vendor: 'can I share a concern from the ops side?'.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: first-hand 1, assertion 1 · situations: pushback-from-senior, design-review

> "I I want you to ask permission before you share it." — YouTube: JeffersonFisher, _J3e4DMuyuM [43:31]

### D3.163 Moderate an image-driven person by invoking the audience · `niche`

**Rule.** To make a self-important person tone down an extreme stance, ask how others will see it.  
**Why it works.** Narcissistic people care about their imagined audience more than about you; mentioning others triggers reputation management and they soften.  
**How.** Ask 'How do you think the team would read that?' or reference the wider group.  
**Limits.** It changes the surface output, not their character.  
**For a Staff Engineer.** With a peer insisting on an extreme position in a design review, 'how will this land with the teams who have to adopt it?' often softens it.  
**Sources.** YouTube: JeffersonFisher ×4 · evidence: first-hand 4 · situations: conflict-with-peer, design-review, toxic-boss

> "I'll say, "And you think the jury's going to like that?" And you Or you think other people are going to agree with you?" — YouTube: JeffersonFisher, Qriu_on8__A [18:06]

### D3.164 Keep visible respect · `niche`

**Rule.** Maintain visible respect throughout, focusing on similarities with someone whose behaviour you deplore.  
**Why it works.** Once disrespect is perceived, the conversation becomes defending dignity; disrespect leaks in small gestures. Seeing shared humanity creates kinship.  
**How.** Remind yourself how you're alike before the talk.  
**For a Staff Engineer.** Before a hard talk with a difficult director, recall shared goals so contempt doesn't leak.  
**Sources.** Crucial Conversations ×2 · evidence: assertion 1, anecdote 1 · situations: conflict-with-peer, toxic-boss

> "The instant people perceive disrespect in a conversation, the interaction is no longer about the original purpose—it is now about defending dignity." — Crucial Conversations, Mutual Respect—the Continuance Condition

## 8. Say it clearly: behaviour, impact, feelings and requests

_Describe what happened and its effect without labels, own your feelings, make specific requests, and be candid with care, including when the news is bad._

### D3.165 Describe behaviour and impact, not character · `core`

**Rule.** When raising a problem, describe the specific behaviour and its effect (on you or the work) and what you'd like instead; avoid labels, motives, 'you always/never' and 'why' openers.  
**Why it works.** Labels and character judgments attack identity and make it about who wins; 'always/never' starts a side argument about frequency; speaking for their state of mind provokes them. Motives are unprovable while conduct is observable, and neutral description maximises behaviour change. Tentative observations ('sounds like...') name what's happening without triggering defence.  
**How.** Bring specific examples. Start with 'I noticed...' or 'I feel ... when ...'. Attack what was said, not who said it. Before sending a written reply, scan for a string of 'you' statements and rewrite it.  
**Limits.** Telling someone off may feel satisfying but lowers the chance of change; 'help me understand' can be exploited as weaponised incompetence.  
**For a Staff Engineer.** In a tense outage thread, rewrite 'you pushed without testing again' to 'the deploy at 14:00 skipped staging and I lost the afternoon to the rollback'.  
**Sources.** YouTube: JeffersonFisher ×11; YouTube: NewelOfKnowledge ×2; YouTube: theseriouscto ×1; Difficult Conversations ×1 · evidence: assertion 14, research 1 · situations: conflict-with-peer, giving-feedback, incident-postmortem, cross-team-alignment

> "whenever you're speaking on behalf of someone's state of mind it's going to lead to problem" — YouTube: JeffersonFisher, 37fMkDSUTx4 [00:00]

### D3.166 Report what they did in facts, not labels · `standard`

**Rule.** Describe someone's behaviour in concrete, observable terms rather than your interpretation of it, and point out gaps between stated goals and actions neutrally.  
**Why it works.** Evaluations mixed into your words make people hear criticism and resist; leaders mistake interpretation for reality. Labels like 'lazy' feel like judgments, while observable facts give them something to act on, and seeing the gap between their values and behaviour motivates change.  
**How.** Say 'you missed the last two reviews' or 'you merged without review twice this week', not 'you don't care about quality' or 'you're careless'.  
**Limits.** It takes more time and effort, and in heated moments you will sometimes slip.  
**For a Staff Engineer.** 'The last two RFCs went out without the security section' gets a fix; 'you don't care about security' gets a fight. In calibration, cite events rather than traits.  
**Sources.** YouTube: NewelOfKnowledge ×3; The Manager's Path ×1 · evidence: assertion 3, first-hand 1 · situations: giving-feedback, conflict-with-peer, calibration

> "When you combine your observations of other people with evaluations, the more they hear criticism and resist what you're saying." — YouTube: NewelOfKnowledge, kj7FnQdUgzI [00:26]

### D3.167 Separate what you observed from what you concluded · `standard`

**Rule.** Before speaking, split verifiable facts from your judgments; strip loaded words and share the facts before offering your interpretation as an interpretation.  
**Why it works.** Fast stories feel like facts, and stating a conclusion as observed ('they were snooping') turns speculation into accusation and derails the discussion. Facts can be settled, judgments can't; loaded words carry attributions that inflame emotion and leading with your story kills safety.  
**How.** Describe what you saw or heard, then offer your conclusion tentatively. Don't diagnose hidden motives; listen.  
**Limits.** Some things can't be unsaid; sometimes the conclusion must be stated for severity to land.  
**For a Staff Engineer.** Say 'the last three deploys skipped staging' before 'I think your team doesn't take reliability seriously'.  
**Sources.** Crucial Conversations ×2; Radical Candor ×1; YouTube: askvinh ×1; Difficult Conversations ×1; YouTube: JeffersonFisher ×1; YouTube: NewelOfKnowledge ×1; YouTube: alexanderlyon ×1 · evidence: assertion 6, anecdote 1, first-hand 1 · situations: giving-feedback, conflict-with-peer, incident-postmortem

> "Words such as “scowl” and “sarcastic” are hot terms. They express judgments and attributions that, in turn, create strong emotions. They are story, not fact." — Crucial Conversations, Get Back to the Facts

### D3.168 Lead with facts, held tentatively · `standard`

**Rule.** Open a disagreement with concrete, observable facts rather than conclusions, present your story as possibly wrong, and admit where you could have done better.  
**Why it works.** Facts are hard to dispute and show how a reasonable person reached your view; opening with a conclusion makes others invent bad motives. Admitting fallibility turns opponents into colleagues establishing facts, defuses defensiveness and invites reciprocal openness; nobody believes claims of perfection.  
**How.** Say 'Here's what I saw: X, Y. I'm starting to think Z, but I may be missing something; what's your view?'  
**For a Staff Engineer.** In a postmortem, list the timestamps and alerts first, then offer your hypothesis as one to be corrected.  
**Tensions.** YouTube: alexanderlyon says that when you were wronged and have verifiable facts you need not compromise or soften.  
**Sources.** Crucial Conversations ×1; Getting to Yes ×1; How to Win Friends and Influence People (updated 2022) ×1; YouTube: askvinh ×1; YouTube: JeffersonFisher ×1; YouTube: alexanderlyon ×1 · evidence: assertion 2, anecdote 2, first-hand 2 · situations: incident-postmortem, conflict-with-peer, giving-feedback, being-blamed

> "Start with areas of least disagreement before moving to those with most." — Crucial Conversations, Share Your Facts

### D3.169 Correct behaviour without attacking self-image · `standard`

**Rule.** When correcting someone, critique the observed behaviour and its effect, not their character or motives, and remember they likely see themselves as justified.  
**Why it works.** Almost everyone rationalizes their actions; a frontal accusation collides with their self-image, so they justify themselves and discredit you. You rarely know their real motive. The less people feel they must defend, the more they can take in and even admit mixed motives.  
**How.** Describe what they did and its impact. Avoid making them feel wrong. Expect some defensiveness and lower it with honest balance.  
**Limits.** Only add a balancing remark if it is true.  
**For a Staff Engineer.** In code review feedback, write 'this change removed the retry and caused the paging spike' rather than 'you don't think about reliability'.  
**Sources.** The Charisma Myth ×2; Difficult Conversations ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: anecdote 3, assertion 1 · situations: giving-feedback, design-review, conflict-with-peer

> "Be very wary of assuming you’ve accurately guessed a person’s motives. Instead, focus on observed behaviors and verified facts." — The Charisma Myth, Delivering Criticism

### D3.170 Speak from 'I', not 'you' · `core`

**Rule.** Raise a concern by describing your own experience, feeling and want ('I...') rather than telling people what they are, feel or must do ('You never...'), and keep the 'you' out to the end of the sentence.  
**Why it works.** 'You' language assigns blame and casts the listener as the villain, and 'you' assumptions ('you're in a bad mood') get reflexively corrected. 'I' statements report your experience, which they can't deny, let them hear the concern without defending, and keep your own feeling in check. Sliding into 'because you...' restores the accusation.  
**How.** Say 'I felt left out when I wasn't on the thread' rather than 'You left me out'; replace 'You're being defensive' with 'I'm finding this hard to get through'. Use 'I see X, I feel Y, I'd like Z'.  
**Limits.** It doesn't guarantee they won't escalate, and an 'I' sentence with a hidden 'you' still carries blame; it can feel too direct if you're used to hinting.  
**For a Staff Engineer.** Telling a peer 'I was surprised to see the API change without a heads-up' opens a conversation; 'you broke our integration' starts a fight.  
**Tensions.** D3.171 warns that I-language on every statement sounds self-centred and should be balanced with questions.  
**Sources.** YouTube: JeffersonFisher ×12; YouTube: alexanderlyon ×6; The Next Conversation ×1; YouTube: NewelOfKnowledge ×1; YouTube: askvinh ×1 · evidence: assertion 13, first-hand 8 · situations: conflict-with-peer, giving-feedback, incident-postmortem, cross-team-alignment, being-blamed

> "When we use you language as in you are frustrating me, that instantly casts the other person in the conversation as the villain, as the problem that sends the conversation into a negative feedback loop." — YouTube: alexanderlyon, ayzfXZ5UaNE [01:00]

### D3.171 Use 'I' language selectively and balance it with questions · `niche`

**Rule.** Save I-language for moments that need assertiveness without conflict, and balance it by asking about the other person's situation, feelings and wants.  
**Why it works.** Framing every statement with 'I, I, I' sounds self-centred. Nobody sees a good listener as self-centred, so asking good questions cancels that impression.  
**How.** Pair each 'I' statement with a genuine question: 'I'm worried about the timeline. How is it looking from your side?'  
**Limits.** Used on every statement it makes you sound like a 'self-centred celebrity'.  
**For a Staff Engineer.** In 1:1s with your manager, pairing your concerns with questions about their priorities keeps you from sounding like you only care about your own situation.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: first-hand 2 · situations: 1on1-manager, conflict-with-peer

> "express your interests, flip the sew script, and make sure you ask questions" — YouTube: alexanderlyon, HnfA6LLHJic [08:07]

### D3.172 Behaviour, impact, request: the complaint formula · `standard`

**Rule.** Raise a behaviour as 'When you [behaviour], I [feel/effect], and the impact is [X]; would you be willing to [specific change]?', ideally after crediting their intent.  
**Why it works.** Tying a feeling to a specific behaviour makes the problem temporary and fixable and keeps it in your experience, so there's little to argue against. Crediting intent heads off defensiveness, people can't guess the replacement behaviour, and offering what you'll change makes it about the system, not fault. A fixed frame keeps it short.  
**How.** Acknowledge their view, credit their intent, state behaviour, feeling and impact, ask for the specific new behaviour, say what you'll change, then explore their pushback with empathy. The short version: problem, impact, remedy in three sentences.  
**Limits.** Skipping the intent step triggers defensiveness; expect several rounds of pushback, since the message is only half the work.  
**For a Staff Engineer.** To a peer who changes interfaces without notice: 'When schema changes land without a heads-up, our on-call gets paged; could you post changes in the channel a day ahead?'  
**Sources.** YouTube: JeffersonFisher ×5; Difficult Conversations ×3; YouTube: NewelOfKnowledge ×2 · evidence: assertion 7, anecdote 2, first-hand 1 · situations: conflict-with-peer, giving-feedback, cross-team-alignment

> "When you I feel statement is an easy framework of conveying your emotion based on what they've done without making them defensive." — YouTube: JeffersonFisher, coeRMPMd9ac [28:23]

### D3.173 State a real feeling, not blame dressed as one · `standard`

**Rule.** Express a grievance as a genuine, accurately sized feeling tied to your own need, not a disguised judgment ('I feel ignored', 'I feel that you...') or a claim about who caused it.  
**Why it works.** Judgments feel like feelings to the speaker but the listener hears blame and defends instead of hearing the feeling; words like 'ignored' or 'betrayed' describe what you think they did. A persistent urge to blame signals unexpressed feeling, and what you often want is acknowledgment, not an admission.  
**How.** Translate judgments back into the feeling behind them and phrase it as 'I feel X because I need Y' rather than 'it bugs me when you...'.  
**For a Staff Engineer.** After a peer team's change broke your service, 'I was frustrated because I need warning before contract changes' lands better than 'you keep going around me'.  
**Tensions.** YouTube: NewelOfKnowledge says even 'when you do Y I feel hurt' makes the other the cause, while Difficult Conversations, see D3.172 and YouTube: JeffersonFisher, recommend 'When you do X, I feel Y'.  
**Sources.** YouTube: NewelOfKnowledge ×5; Difficult Conversations ×4; YouTube: JeffersonFisher ×1 · evidence: assertion 9, anecdote 1 · situations: conflict-with-peer, giving-feedback, incident-postmortem

> "You simply say I feel emotion. Whatever emotion you feel, if you say anything else, you're not actually communicating an emotion." — YouTube: NewelOfKnowledge, iN8lxhAkIuA [39:32]

### D3.174 Drop 'always' and 'never' · `standard`

**Rule.** Avoid absolutes and sweeping generalisations ('you always', 'you never', 'you don't care'), and take one back immediately if it slips out.  
**Why it works.** Absolutes are almost never true, so the argument splits into a side fight about accuracy, examples and memory instead of the real issue. They describe the person as permanently a certain way and take away their right to name their own feelings. Sweeping generalisations about groups remove common ground and make listeners stop engaging.  
**How.** Describe specific instances and qualify your claims. If you say 'always', correct it on the spot ('not always, but three times this month').  
**For a Staff Engineer.** Saying 'your team never reviews our PRs' derails a cross-team sync; 'four of our last six PRs waited over a week' keeps it on the fix.  
**Sources.** YouTube: JeffersonFisher ×3; YouTube: alexanderlyon ×1 · evidence: assertion 3, first-hand 1 · situations: conflict-with-peer, cross-team-alignment, giving-feedback

> "they create a lot of friction in the conversation because the conversation is no longer about the issue. It is now about the accuracy." — YouTube: JeffersonFisher, zdPM5AxMCu8 [02:01]

### D3.175 Ask for what you need explicitly · `standard`

**Rule.** State your needs, expectations and boundaries out loud instead of hinting, sulking, disguising them as questions or hoping people guess.  
**Why it works.** People are poor mind readers; the biggest problem with communication is the illusion it has taken place. Unvoiced expectations breed resentment and complaints behind backs, unspoken limits keep getting violated, and half-raising an issue costs the friction without the benefit. Direct, non-blaming requests are a relief to the other person.  
**How.** Before getting annoyed, check you actually asked. Make small direct requests while still calm; if something unrelated is bothering you, say so ('I'm distracted by an outage, not by you').  
**Limits.** Explanation alone may not fully dispel someone's gut sense that something is wrong.  
**For a Staff Engineer.** Instead of hoping your manager notices you want the platform lead role, say 'I want to lead the platform migration; what would you need to see?'.  
**Sources.** YouTube: JeffersonFisher ×6; YouTube: NewelOfKnowledge ×3; Difficult Conversations ×2; The Charisma Myth ×1; YouTube: alexanderlyon ×1 · evidence: assertion 9, anecdote 3, first-hand 1 · situations: 1on1-manager, promo-case, conflict-with-peer, saying-no, scope-negotiation

> "Another mistake is where you kind of hint at what you want them to do and just expect them to kind of read your mind rather than being direct and asking for what you want." — YouTube: JeffersonFisher, kozZ0Vt26A8 [05:04]

### D3.176 Make requests specific, positive and observable · `standard`

**Rule.** Ask for a concrete behaviour you want done - not a vague 'support me more' or a list of things to stop.  
**Why it works.** Vague or negative asks leave the other person guessing, breed frustration, and often get one unwanted behaviour swapped for another; a vague ask looks bottomless so nothing they offer feels safe. Padding a request for action makes it harder to meet.  
**How.** Spell out what meeting the request looks like. Test: would a five-year-old know exactly what to stop and what to do instead? Make it a request, not a demand.  
**For a Staff Engineer.** 'Please add me as a reviewer on any schema change to the orders table' beats 'loop me in more' with a peer team.  
**Sources.** YouTube: NewelOfKnowledge ×2; Getting to Yes ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 4 · situations: decision-request, giving-feedback, cross-team-alignment

> "be specific and positive when requesting things from others because most of the time in our requesting we are vague and negative" — YouTube: NewelOfKnowledge, i6-5CWHeAsM [47:44]

### D3.177 Make requests, not demands · `niche`

**Rule.** Make genuine requests; the test is how you react when the answer is no.  
**Why it works.** If a no is met with blame or 'why not?', it was a demand; people who expect punishment for declining resent and avoid you.  
**How.** Accept no gracefully; follow up with curiosity, not criticism.  
**For a Staff Engineer.** When a peer team declines your feature request, thank them and ask what would make it feasible later.  
**Sources.** YouTube: NewelOfKnowledge ×1 · evidence: first-hand 1 · situations: cross-team-alignment, saying-no

> "you can tell the difference between a request and a demand by what the speaker does if the request is not complied with" — YouTube: NewelOfKnowledge, i6-5CWHeAsM [49:48]

### D3.178 Directness is kindness · `core`

**Rule.** Be clear about hard truths and what you need: choose kind (honest, with a path forward) over nice (surface harmony), and don't withhold hard news 'to spare them'.  
**Why it works.** 'They can't handle it' usually means 'I can't handle delivering it'; niceness protects appearances, leads people on and mostly comforts the speaker. Indirectness confuses and prolongs, while a clear answer lets people respond to reality. Direct people earn a reputation for honesty because people know where they stand.  
**How.** Notice when you're delaying. Tell people the uncomfortable truth they need, with a path forward, and give clear correction or lose the right to be frustrated. Treat disappointing people as a skill that improves with practice.  
**Limits.** Directness is not the same as honesty: you can tell a lie very directly.  
**For a Staff Engineer.** If a peer's design won't pass review or their promo packet's scope section won't pass calibration, tell them plainly beforehand, with what would fix it.  
**Sources.** YouTube: JeffersonFisher ×11; The Manager's Path ×1; YouTube: theseriouscto ×1 · evidence: assertion 9, first-hand 4 · situations: giving-feedback, promo-case, saying-no, deadline-pressure, 1on1-manager

> "It’s kind to tell someone who isn’t ready for promotion that she isn’t ready, and back that up with the work she needs to do to get there." — The Manager's Path, The Dos and Don’ts of Managing Conflict

### D3.179 Refuse the false choice between candour and the relationship · `standard`

**Rule.** Don't accept that you must either speak up and make an enemy or stay silent: say the whole message clearly while showing care, and support the person while refusing the behaviour.  
**Why it works.** Under stress the brain prefers the easy either/or of attacking or hiding, then justifies the attack as integrity. Bluntness destroys safety so the message is rejected; sugarcoating means it never lands, and kindness that withholds truth enables the problem. People without positional power who raise risky topics well prove the risk lies in how it's raised.  
**How.** Ask 'How can I tell them X and keep the relationship?'; find someone who raises such issues well and study them; state what you will and won't support, directly and warmly.  
**Limits.** Challenge without care becomes obnoxious aggression.  
**For a Staff Engineer.** Tell a well-liked senior engineer, or a VP about their pet project, plainly that the design won't scale, while making clear you value them and will help rework it.  
**Sources.** Crucial Conversations ×5; YouTube: JeffersonFisher ×3; Radical Candor ×1; YouTube: theseriouscto ×1; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×1 · evidence: first-hand 4, assertion 3, anecdote 3, research 1 · situations: giving-feedback, pushback-from-senior, design-review, exec-update, decision-request

> "They are both totally candid and completely respectful." — Crucial Conversations, SHARE RISKY MEANING

### D3.180 Be candid and respectful: plain facts anchored on shared purpose · `standard`

**Rule.** Avoid both bottling things up and blunt total honesty: reduce your concern to one plain sentence, then deliver it around a purpose you share.  
**Why it works.** Unvarnished honesty is received as an attack and provokes retaliation; avoidance lets resentment build until a trivial trigger causes an explosion. Vague, softened messages carry little weight. Deciding what to say separately from how stops you sugarcoating, and anchoring hard facts on a shared purpose lets them land.  
**How.** Write the concern as one blunt sentence. Then decide on delivery: frame it by the goal you both care about and create enough safety for truth and curiosity together.  
**For a Staff Engineer.** Telling a director their timeline is unrealistic lands better as 'We both want this launch to stick; with current staffing, Q2 means skipping load testing.'  
**Sources.** Crucial Conversations ×2; The 48 Laws of Power ×1; YouTube: askvinh ×1 · evidence: first-hand 2, anecdote 1, assertion 1 · situations: exec-update, pushback-from-senior, giving-feedback

> "The more words it takes you to describe the topic, the less prepared you are to talk." — Crucial Conversations, Simplify

### D3.181 Open hard conversations softly, privately, with candor and care · `standard`

**Rule.** Start a confrontational conversation privately, in a warm tone, framed as wanting to help, and keep the content firm - candor with care, not brutal honesty.  
**Why it works.** A harsh, flat opening makes people feel attacked even if the words are fine; people scan for threats and assume the worst without visible evidence of good intent. Friendliness begets receptiveness, and getting into empathy counteracts your own stress. Privacy avoids loss of face.  
**How.** Give visible evidence of good intent at the start, ask permission before sharing feedback, use a varied melody, and end with an open question. Gauge success by whether honest views flow both ways, not by comfort.  
**Limits.** Going in flat and stern puts people off however good the process; 'brutal honesty' used as cover for hurting people isn't this.  
**For a Staff Engineer.** Before telling a peer their service's reliability is blocking your launch, a private 'Can I share something I think would help us both?' sets up a very different conversation.  
**Sources.** YouTube: askvinh ×3; Crucial Conversations ×2; YouTube: alexanderlyon ×1; How to Win Friends and Influence People (updated 2022) ×1; The Charisma Myth ×1 · evidence: assertion 5, first-hand 1, anecdote 1, research 1 · situations: giving-feedback, conflict-with-peer

> "Any conversations that are confrontational, first thing, I always pull the person aside. I never have it like this. Then I enter it with a very soft melody." — YouTube: askvinh, Qo8Wg177Jgc [00:00]

### D3.182 Calibrate bluntness to trust; keep tone gentle · `standard`

**Rule.** Match how blunt you are to the trust you've built, and be firm on substance while keeping a relaxed, pleasant tone; never humiliate or criticise publicly.  
**Why it works.** The same words read as shorthand or abuse depending on whether the listener knows you respect them; without established trust directness feels like an attack. Tone and substance are separate: harshness makes people avoid you and cancels your honesty. Direct-without-care still beats silence or fakery, but belittling, public embarrassment and attacking vulnerabilities destroy trust fastest.  
**How.** Build the relationship before correcting someone. Keep substance firm, delivery calm. Avoid public or vulnerability-targeting criticism.  
**Limits.** Bosses misread whether mutual respect is understood. Sometimes the situation needs a more assertive tone. Being too direct about taste or feelings comes off as rude.  
**For a Staff Engineer.** With an engineer on another team you've never worked with, open with questions in a design review rather than the blunt critique you'd give your own team.  
**Sources.** YouTube: JeffersonFisher ×3; Radical Candor ×2 · evidence: first-hand 3, assertion 2 · situations: giving-feedback, design-review, cross-team-alignment

> "The only reason it was OK for me to talk to Jared that way was because of the *relationship* we’d formed over the years." — Radical Candor, YOUR RELATIONSHIPS ARE CORE TO YOUR JOB

### D3.183 Calibrate style to the person, relationship and culture · `standard`

**Rule.** Ask what this specific person and moment need instead of replaying what worked last time; bluntness, volume, teasing and interrupting mean different things across relationships and cultures.  
**Why it works.** The same delivery lands well in one room and offends in another. Each relationship has its own history, and cultures differ on whether loud interruption signals engagement or rudeness; new relationships carry more uncertainty, so banter can start a conflict.  
**How.** Before each conversation, read the person and adjust. Before reacting to a loud or interrupting style, check whether you hold different base assumptions about it.  
**Limits.** Applying a fixed formula regardless of audience backfires.  
**For a Staff Engineer.** Banter that works with your long-time team can sting a new partner team in another region; dial it down until you know them.  
**Sources.** YouTube: askvinh ×1; YouTube: alexanderlyon ×1; YouTube: JeffersonFisher ×1 · evidence: first-hand 2, anecdote 1 · situations: cross-team-alignment, new-role, meeting-facilitation

> "That's when I realized that communication isn't a science, it's an art form. Science will give you fixed rules. Art gives you principles." — YouTube: askvinh, GNGv9Uh9fvo [15:16]

### D3.184 Adjust feedback to the power dynamic · `niche`

**Rule.** Tune feedback to status: with peers, name that you're not their manager; with bosses, give a private factual observation framed as an offer to help.  
**Why it works.** Without authority, peer instructions feel presumptuous; acknowledging they owe you nothing lowers defensiveness. Bosses respond better to private observation plus 'what can I help with' than to demands.  
**How.** Choose words, framing and audience by the power gap.  
**For a Staff Engineer.** Giving your manager feedback on a messy reorg announcement: do it privately and end with 'how can I help on the follow-up?'.  
**Sources.** The Software Engineer's Guidebook ×1; Think Faster, Talk Smarter ×1 · evidence: first-hand 1, assertion 1 · situations: giving-feedback, 1on1-manager, conflict-with-peer

> "tell them you are not their manager, just a peer, and that your observation doesn’t mean they need to change anything." — The Software Engineer's Guidebook, Chapter 2: Owning Your Career — 4. Ask and give feedback

### D3.185 Deliver bad news first, plainly · `core`

**Rule.** Deliver bad news at the start: thank them, a one-line warning that it's hard, a brief pause, then the key fact in plain words; no small talk, background run-up or compliment sandwich first.  
**Why it works.** The lead-up without information is the worst part: warm-up pleasantries signal bad news, create dread and afterwards make your friendliness seem fake, and praise followed by 'but' destroys trust. A label lets them brace, a pause lets them catch up, and people often find reality less bad than feared. We tend to circle peripheral points so they hear a different, harsher message.  
**How.** Distil the message to one line. Say 'This is going to be a hard conversation', pause a second, state it specifically, then be quiet and open the floor. Save compliments and support for after. Avoid self-focused softeners like 'as much as I hate to tell you this'.  
**Limits.** For a sensitive topic rather than a verdict, a softer opening fits. A genuine feeling label said before the news ('this is a conversation I'm not looking forward to') works; a feeling statement that doesn't say what the conversation is about ('this is tearing me up') leaves the listener guessing. Only add compliments if deserved.  
**For a Staff Engineer.** Telling a partner team their dependency won't make the quarter: 'I have bad news on the API timeline. [pause] It's slipping to Q3.' Then context.  
**Tensions.** YouTube: askvinh, see D3.186 advises delivering bad news slowly and warmly after sitting the person down; most members say to deliver it fast.  
**Sources.** YouTube: JeffersonFisher ×35; Difficult Conversations ×2; The Next Conversation ×1; The Charisma Myth ×1; YouTube: NewelOfKnowledge ×1; YouTube: askvinh ×1 · evidence: first-hand 20, assertion 20, anecdote 1 · situations: deadline-pressure, exec-update, layoffs, firing, giving-feedback, scope-negotiation, saying-no, 1on1-manager, decision-request

> "the key here is the more direct you are the more kind you will be" — YouTube: JeffersonFisher, RX3tiooH0Pw [00:00]

### D3.186 After bad news, let them react before offering hope · `standard`

**Rule.** Once the news is out, let the person react, show you understand what it means for them, and only then offer perspective or hope.  
**Why it works.** Telling someone not to feel what they feel makes them more upset; once acknowledged they become receptive. The worse the news, the more they need to feel understood, and under stress they read your body language over your words. Trying to control their reaction is partly self-protection. Honesty about likely outcomes builds trust.  
**How.** Brace for any reaction and affirm it. Show warmth and that you grasp the consequences. Be honest about what's likely, acknowledge what's hard, then point to genuine accomplishments or opportunities, with permission. Choose a time when they're not depleted and a calm setting.  
**Limits.** Reframes like 'this is really an opportunity' said too early dismiss their feelings.  
**For a Staff Engineer.** After telling your team a project is cancelled, give them space to be frustrated before talking about what's next; then be honest about what it means for promo cases.  
**Sources.** YouTube: JeffersonFisher ×2; The Charisma Myth ×2; Difficult Conversations ×1; The Manager's Path ×1; YouTube: askvinh ×1 · evidence: first-hand 3, assertion 3, anecdote 1 · situations: layoffs, team-crisis, firing, 1on1-manager

> "So rather than trying to push them away from it, you have to get really disciplined about affirming it." — YouTube: JeffersonFisher, ajhkVOazCFg [1:13:54]

### D3.187 Walk in with the decision made · `standard`

**Rule.** For hard decisions, decide before the conversation, script the key message, and deliver it decisively and empathetically.  
**Why it works.** An open-ended conversation invites lobbying and leaves the other unsure whether to fight; a clear decision is kinder. Real strategy disappoints someone; decisiveness while showing reasoning keeps respect.  
**How.** Make the call first, explain your reasoning, use decisive language, and acknowledge the disappointment.  
**Limits.** Walk in with an open decision and you walk out with a mess.  
**For a Staff Engineer.** When rejecting one of two competing architectures, tell the losing team the decision and reasoning clearly rather than reopening the debate in the meeting.  
**Sources.** The Hard Thing About Hard Things ×1; The Staff Engineer's Path ×1 · evidence: first-hand 1, assertion 1 · situations: decision-request, design-review, giving-feedback

> "Do not leave the discussion open-ended. This is not a performance review; it’s a firing. Use words and phrases like “I have decided” rather than “I think.”" — The Hard Thing About Hard Things, PREPARING TO FIRE AN EXECUTIVE / STEP 3: PREPARING FOR THE CONVERSATION

### D3.188 Deliver a no that saves face · `standard`

**Rule.** When turning someone down, name their disappointment and point to an objective criterion or their importance, so the no doesn't read as personal.  
**Why it works.** People take rejection as a personal slight and a status threat; acknowledging the feeling and pointing to an impersonal standard lets them accept the outcome without losing face. Saying 'I know this will disappoint you' up front often draws a contrarian 'it's fine'.  
**How.** Say 'I know this is disappointing', give the objective criterion, and where true frame the decision around their value.  
**For a Staff Engineer.** Declining a team's request to join your architecture council: 'I know this is disappointing; the charter caps it at one rep per org, and yours is already your director's pick.'  
**Sources.** How to Win Friends and Influence People (updated 2022) ×2; YouTube: JeffersonFisher ×1 · evidence: anecdote 2, assertion 1 · situations: saying-no, scope-negotiation

> "telling her I realized a mother’s disappointment under such circumstances, but that really the appointment was not left to my mere personal preference" — How to Win Friends and Influence People (updated 2022), 9 What Everybody Wants

### D3.189 Aim for changed behaviour, and persist · `niche`

**Rule.** The goal is changed behaviour, not that they are happy about it; stay calm and firm through tears or withdrawal, and expect to repeat yourself.  
**Why it works.** Tears and withdrawal can work as pressure to drop the request; attitudes may follow later. Acknowledging the emotion while blocking the act de-escalates without shaming. Most assertions fail because people give up after the first defensive response.  
**How.** Stop the behaviour, acknowledge the feeling, offer an alternative, and redeliver the request several times if needed.  
**For a Staff Engineer.** When a teammate keeps merging without review, restate the rule each time calmly rather than backing off when they sulk.  
**Sources.** YouTube: NewelOfKnowledge ×3 · evidence: assertion 2, first-hand 1 · situations: giving-feedback, conflict-with-peer

> "they just need to change their behavior they don't need to be over the moon about it" — YouTube: NewelOfKnowledge, cFyy_tju8Hg [23:19]

### D3.190 Name the ethical reason when you refuse · `niche`

**Rule.** When turning down an unethical request, name the ethics ('that seems wrong') rather than hiding behind policy, and keep the conversation practical.  
**Why it works.** People keep ethical concerns private and give operational excuses, so ethics never becomes discussable. Philosophical framing shuts people out; 'how can we do this better today?' invites them in.  
**How.** Say it's an integrity issue; shift to practical improvement.  
**Limits.** Fear of retaliation silences people; works best where trust exists.  
**For a Staff Engineer.** If asked to hide a data-retention issue from an audit, say 'that's against my integrity' and propose how to fix it.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: research 1, assertion 1 · situations: saying-no, pushback-from-senior

> "Despite the fact that 100% of these working adults say that request was unethical, only a fraction, only 10% ever deny the request on ethical grounds." — YouTube: alexanderlyon, drWWKqn8PuQ [07:07]

## 9. Cool the heat: de-escalation, pauses and channels

_Don't match escalation, slow down, call explicit timeouts, talk about the pattern when stuck, and move tense exchanges off text._

### D3.191 Don't match escalation · `core`

**Rule.** Don't answer a jab, insult, raised voice or provocation in kind, don't chase the last word, and never respond at a higher level than they did.  
**Why it works.** Each retort justifies their next, bigger one and seems to confirm what they said; the ratchet ends with someone saying the worst thing and owing the first apology. A put-down is a status grab and firing back joins the contest; bad-faith provokers want you to overreact so they can play the victim. Observers judge you on your reaction, not on who started it.  
**How.** Keep your volume and tone level, treat a belittling remark as a bid you decline, insert a deliberate pause and play the exchange forward, skip the zinger, and hold your position without insults.  
**Limits.** Not everyone de-escalates the same way: to some people a calm reply reads as not caring. Appearing untouched is not surrender.  
**For a Staff Engineer.** When a director or peer snaps at you in an incident review or cross-team sync, respond to the substance in your normal tone; the room remembers who stayed professional.  
**Tensions.** YouTube: askvinh says some people need you to match their intensity and treating calm as always right is a mistake.  
**Sources.** YouTube: JeffersonFisher ×18; YouTube: askvinh ×2; The 48 Laws of Power ×2; YouTube: GPlusAnimation ×1 · evidence: assertion 14, first-hand 6, anecdote 3 · situations: being-blamed, conflict-with-peer, pushback-from-senior, incident-postmortem, meeting-facilitation, toxic-boss

> "as soon as you raise your voice you're telling the other side that the words of your argument your position aren't strong enough" — YouTube: JeffersonFisher, WJ9k9TLJvsA [00:00]

### D3.192 Go lower and slower when they get louder · `core`

**Rule.** When someone yells or speeds up, get quieter, slower and steadier, and state your limit as how you operate ('I don't respond to that volume') rather than a command.  
**Why it works.** People unconsciously match volume, so dropping yours isolates theirs and makes you sound like the one in control; yelling back turns it into a dominance contest. People dislike being at the extreme and tend to come down to the calmer person, and someone triggered elsewhere can borrow your regulation. 'Stop yelling!' shows they've got to you.  
**How.** Let a breath be your first word; slow your voice, lower your volume, relax your body. Say 'I don't respond to that volume' or ask 'Is this a conversation? Do you want to find a solution?'. Where possible take it one-on-one.  
**Limits.** They may first get angrier because they can't control you; sarcastic openers can inflame a senior person.  
**For a Staff Engineer.** When a peer lead blows up in a cross-team meeting or a director raises their voice over a missed date, answering slowly and quietly keeps you credible and usually lowers the temperature.  
**Sources.** YouTube: JeffersonFisher ×19; YouTube: askvinh ×1; The Next Conversation ×1; YouTube: GPlusAnimation ×1; YouTube: theseriouscto ×1 · evidence: assertion 11, first-hand 10, anecdote 2 · situations: conflict-with-peer, pushback-from-senior, team-crisis, being-blamed, cross-team-alignment, toxic-boss

> "If you can anytime when somebody is going super high, they're yelling, you go even slower. You will lower your voice because then you're the one who sounds calm and in control" — YouTube: JeffersonFisher, Gng8Xmraspk [02:03]

### D3.193 Slow difficult conversations down · `standard`

**Rule.** In tense conversations, slow the pace, allow pauses and draw things out rather than rushing to respond or to a solution.  
**Why it works.** Rushing narrows attention, makes you stop listening and interrupt, and makes people feel unheard; slowing down widens the gap between stimulus and response, lets words land, gives both sides time to regulate, and shows what actually matters.  
**How.** Distinguish being busy from being hurried; when agitated, wait before reacting; let pauses sit instead of filling them.  
**For a Staff Engineer.** When a partner team lead escalates angrily about your API change, slowing the conversation down and letting their points land does more than rushing to a fix.  
**Sources.** YouTube: JeffersonFisher ×5; Never Split the Difference ×1 · evidence: first-hand 3, assertion 2, research 1 · situations: conflict-with-peer, being-blamed, incident-postmortem

> "So when I can slow down, not only do I listen better, they regulate better." — YouTube: JeffersonFisher, i6bdkDWXrCc [09:04]

### D3.194 Call a timeout, out loud, with a return time · `core`

**Rule.** When an exchange is heating up, circling or you're losing it, pause explicitly: say you're stepping away from the conversation, not the person, and name when you'll come back.  
**Why it works.** Escalation builds one reply at a time and in the heated phase fight-or-flight suppresses clear thinking; a pause breaks the matching, lets nerves settle and keeps you from saying things you don't mean. Silent withdrawal reads as punishment or stonewalling; a stated return time keeps it from feeling like abandonment.  
**How.** Say 'I need a break; I want to finish this, let's pick it up at 3pm. We're fine.' Let a silence sit when it heats; if someone keeps adding demands, call it out and pause before deciding whether to continue. If they push past your pause, leave without over-explaining.  
**Limits.** Escalating, justifying or apologising as you leave ('I'm sorry, I just can't') hands control back.  
**For a Staff Engineer.** When a post-incident call turns into finger-pointing, say 'Let's pause and reconvene tomorrow at 10 with the timeline', instead of trading jabs.  
**Sources.** YouTube: JeffersonFisher ×12; The Next Conversation: Argue Less, Talk More ×2; The Next Conversation ×1; Radical Candor ×1; YouTube: GPlusAnimation ×1; YouTube: askvinh ×1; Getting to Yes ×1 · evidence: assertion 14, anecdote 3, first-hand 1, research 1 · situations: incident-postmortem, conflict-with-peer, meeting-facilitation, scope-negotiation, team-crisis, being-blamed

> "as long as you make it clear that this is not me This is not me giving up. This is not me leaving the conversation. I want to continue it, but I want to continue it in a healthy way." — YouTube: JeffersonFisher, cFEznRgIrho [22:13]

### D3.195 When it loops, name it and re-anchor on the goal · `standard`

**Rule.** When a discussion drifts or goes in circles, name that you're stuck as a shared problem, summarise what's agreed, and re-anchor on the goal and next steps, or stop and resume later.  
**Why it works.** Looping means someone doesn't feel heard or isn't ready to accept the point, and fatigue fuels it; forcing a win sinks you back into the rut. Goal and process questions switch people from venting to problem-solving; time sifts out what matters.  
**How.** Ask 'What are we trying to solve for? Where do we disagree? What are the next steps?'. List agreements, then the specific disagreement, then actions, or suggest a break. Stop when it keeps circling or turns personal.  
**Limits.** Done too often, after someone else already reframed, or in a sarcastic tone, it backfires; the big humorous reframe is a rare last resort.  
**For a Staff Engineer.** When a design debate has looped three times: 'Here's where we agree, here's the open question; are we deciding the storage engine today or just the API?'  
**Sources.** YouTube: JeffersonFisher ×5; Difficult Conversations ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 4, first-hand 2, anecdote 1 · situations: meeting-facilitation, design-review, cross-team-alignment

> "if you haven't heard the end of it, then you haven't heard the heart of it. A failure to reframe means that you're going to continue to spin." — YouTube: JeffersonFisher, AFsSofYYO8g [00:00]

### D3.196 Exit circular arguments that bring nothing new · `standard`

**Rule.** When an argument keeps repeating without new information, or someone keeps reopening settled issues and demanding apologies, say plainly you're done going in circles and step back.  
**Why it works.** Circular arguments never resolve while you stay in them and wear you down; chronic 'victims' can use apology demands as control. Endless argument without new facts just asks you to endorse a decision you think is wrong; a bounded attempt gives fair persuasion and then respects their autonomy. Touchy, wounded pride can trigger retaliation out of proportion, and reasoning with it is futile.  
**How.** Make your case a bounded number of times (up to three passes, firmer each time), then stop debating unless they bring new information. Say 'We've been around this; I'm not going to keep reopening it.'  
**Limits.** You can't always judge that what you did was nothing; if you did something, own it, since some people are more sensitive. Raising firmness one-on-one can feel mean.  
**For a Staff Engineer.** If a stakeholder reopens a decided architecture decision every planning cycle with no new data, point to the decision record and decline to reargue it.  
**Sources.** YouTube: JeffersonFisher ×3; The 48 Laws of Power ×1 · evidence: first-hand 3, assertion 1 · situations: conflict-with-peer, saying-no, pushback-from-senior

> "I had her lead with I'm getting off the merry go around." — YouTube: JeffersonFisher, CQbCdKB3f9U [1:26:17]

### D3.197 Ask for the headline · `niche`

**Rule.** When an argument goes in circles or gets lost in details, ask the other person for the one-line headline of what is bothering them.  
**Why it works.** Hard conversations get lost in details and 'always/never' fights; a one-line takeaway pulls everyone above the details and resets direction. People acting in good faith can give one; those using confusion as a weapon resist.  
**How.** Ask 'If you had to give me the headline, what's the main thing?' and work from that.  
**Limits.** People using confusion as a weapon will call the request stupid and try to keep you in the details.  
**For a Staff Engineer.** When a postmortem turns into a list of grievances about another team, ask 'What's the headline concern?' to find the one fix that matters.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: first-hand 2 · situations: incident-postmortem, conflict-with-peer, meeting-facilitation

> "what I have found most helpful in hard conversations is I will say, "Give me the headline. Can you give me the headline?"" — YouTube: JeffersonFisher, hNM9hMZpEn0 [28:37]

### D3.198 When they won't be constructive, you steer · `standard`

**Rule.** If the other person attacks, goes silent or gets defensive, take the lead yourself: treat their attack as their half of the story, keep restating your purpose, and explore what's behind their reaction.  
**Why it works.** Most counterparts haven't learned these skills and may fear blame or distrust your new behaviour, so if anyone steers, it has to be you. People go silent or aggressive because they feel unsafe; they often react to the attack they expect, not what you said. Many hard conversations fail because of a subtle attack in how they were opened, and that's learnable.  
**How.** Don't join the clam-up or blow-up; show your intent to understand. Acknowledge their opening attack as part of the picture and add your side. Calmly repeat your neutral framing if they respond defensively. Your main moves are reframing, listening and naming what's going on.  
**Limits.** If your skill gap is real, build the skill before forcing the conversation.  
**For a Staff Engineer.** When a peer team lead comes in hot about your proposal, don't counterattack; restate that the goal is a plan both teams can live with and ask what's driving the reaction.  
**Sources.** Difficult Conversations ×3; Crucial Conversations ×1; Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×1 · evidence: assertion 2, anecdote 2, first-hand 1 · situations: conflict-with-peer, being-blamed, cross-team-alignment

> "There are a set of powerful “moves” you can make during the conversation — reframing, listening, and naming the dynamic — that can help keep the conversation on track, whether the other person is being cooperative or not." — Difficult Conversations, Skills for Leading the Conversation

### D3.199 Watch safety as well as content, and restore it when it drops · `standard`

**Rule.** In a high-stakes discussion, track both what is being said and whether people still feel safe; when safety drops, pause the topic, rebuild it, then return without diluting the message.  
**Why it works.** As stakes rise, attention collapses onto the argument and you stop seeing what's happening to people. When safety collapses people move to silence (avoiding, sarcasm, fake agreement) or violence (raising voice, absolutes); these are fear responses, and fighting back or watering down the message both fail.  
**How.** Periodically step back: is anyone going silent or getting heated? If so, stop arguing the point, address what made it unsafe (respect, purpose), then go back to the topic.  
**Limits.** This doesn't mean tolerating abuse.  
**For a Staff Engineer.** When a senior engineer goes quiet and sarcastic in a design review, pause the technical debate and check whether they feel their work is being dismissed.  
**Sources.** Crucial Conversations ×4; YouTube: askvinh ×1 · evidence: assertion 4, first-hand 1 · situations: design-review, conflict-with-peer, meeting-facilitation, pushback-from-senior

> "Not only do you have to be attentive to the content of the conversation (what is being said), but you also have to skillfully observe the process (how it’s being said)." — Crucial Conversations, WATCH FOR CONDITIONS

### D3.200 Spot silence and verbal violence, and name the slide · `niche`

**Rule.** Notice when you or others are withholding views (sarcasm, sugarcoating, avoiding, withdrawing) or forcing them (sniping, overstating), and say so out loud.  
**Why it works.** Silence is a fear response that restricts information; violence forces views on others; both block good outcomes. Just noticing the slide prompts correction, and naming it publicly lets others correct themselves early.  
**How.** Learn the forms of both; when you see one, say 'I think we've stopped really talking about this' and reset.  
**For a Staff Engineer.** In a heated architecture meeting, noting 'a few of us have gone quiet; I want to hear the concerns' surfaces objections before they turn into post-meeting resistance.  
**Sources.** Crucial Conversations ×3 · evidence: assertion 2, first-hand 1 · situations: meeting-facilitation, design-review

> "So remember to ask the following important question: “Are we playing games, or are we in dialogue?” It’s a wonderful start." — Crucial Conversations, TWO KEY PRINCIPLES

### D3.201 Deal with what feels off before pushing on · `niche`

**Rule.** If something is off with a person or a conversation, address it first instead of carrying on as if everything were fine.  
**Why it works.** Unaddressed issues, including problems people bring from home, leak into everything that follows, and pretending usually makes the conversation or work worse.  
**How.** Name it briefly ('Before we start, things felt tense last time; are we good?') and deal with it before the agenda.  
**For a Staff Engineer.** If a 1:1 with a peer starts with obvious tension after a contested decision, acknowledge it before diving into the next design question.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: first-hand 1, assertion 1 · situations: 1on1-manager, conflict-with-peer, meeting-facilitation

> "if something's off in the conversation that's something to take care of first, usually, when you try and just push through and act like everything's fine." — YouTube: JeffersonFisher, ddWwmBaLMO8 [49:29]

### D3.202 Let their words fall to the ground · `standard`

**Rule.** When you feel defensive, pause, imagine the other person's words dropping to the floor, and deliberately choose whether to pick them up.  
**Why it works.** Defensiveness is a biological threat response to challenges to your autonomy, ideas or credibility. Your defensive reply makes them defensive, which confirms your sense of attack, a loop. A pause breaks it. Defensive reactions often relieve your frustration rather than the problem, and the other person's reaction often stems from triggers you can't see.  
**How.** Breathe, notice if you're only hearing the parts you disagree with, name the defensive feeling to yourself, then decide if the remark deserves a response at all. Get curious about what's going on for them.  
**For a Staff Engineer.** When a reviewer tears into your design doc, pausing before replying lets you separate the useful critique from the jab and answer only what matters.  
**Sources.** YouTube: JeffersonFisher ×9; How to Win Friends and Influence People (updated 2022) ×1; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 7, assertion 4 · situations: receiving-criticism, design-review, being-blamed, conflict-with-peer

> "other people's words are not your responsibility to carry. It's not tennis or volleyball. You don't have to throw anything back." — YouTube: JeffersonFisher, aJ24o4IJ_Aw [59:46]

### D3.203 Acknowledge instead of defending when confronted · `standard`

**Rule.** When someone confronts you with a grievance or accusation, acknowledge and validate them rather than defending yourself, then calmly restate your message.  
**Why it works.** Defensiveness builds a wall that stops communication and signals the accuser is on the right track; the harder you push back the more you look like you're losing. Reflecting their words back without judgment discharges emotion so your message can land.  
**How.** Reflect what they said in their words, acknowledge the feeling, then restate your point calmly. Avoid therapist-style reflections that cast you as the calm expert ('That bothered you'), which read as a one-up move.  
**Limits.** A therapist-style reflection reframing their complaint as their emotion positions you above them and invites counterattack.  
**For a Staff Engineer.** If a stakeholder accuses your team of sandbagging, acknowledging their frustration with the delays before walking through the facts avoids a defensive spiral.  
**Tensions.** YouTube: NewelOfKnowledge (NewelOfKnowledge) recommends reflective listening; YouTube: alexanderlyon (alexanderlyon) warns that reflecting someone's complaint as an emotion ('That bothered you') reads as condescending.  
**Sources.** YouTube: askvinh ×1; YouTube: JeffersonFisher ×1; YouTube: NewelOfKnowledge ×1; YouTube: alexanderlyon ×1 · evidence: assertion 3, anecdote 1 · situations: being-blamed, receiving-criticism, conflict-with-peer

> "the moment I get defensive I start building a wall and the moment that wall is there there's no" — YouTube: askvinh, 9e4f1GBjeEg [00:00]

### D3.204 When someone shuts down, name it and give space · `standard`

**Rule.** If someone is flooded or shuts down, name what you see, drop the topic for now, and come back in a later framed conversation.  
**Why it works.** Shutting down is self-protection; pressing corners them and they harden for days. Persistent probing feels like prying; asking what they want shifts them to problem-solving.  
**How.** Say what you notice, offer space, set a later time; if attempts fail, exit gracefully or ask what they'd like to happen.  
**Limits.** Demanding engagement in the moment makes them lock up more.  
**For a Staff Engineer.** When a teammate goes silent in a tense retro, pause it and offer to pick it up 1:1 tomorrow.  
**Sources.** YouTube: JeffersonFisher ×3; Crucial Conversations ×1 · evidence: assertion 4 · situations: conflict-with-peer, 1on1-manager, giving-feedback

> "problems happen, Stephen, when you try and push people into having conversations on your timeline." — YouTube: JeffersonFisher, l-yx1ewCwkU [59:40]

### D3.205 Let jabs pass, validate first, then make your point · `standard`

**Rule.** In an argument, let the exaggerations and statements you object to pass, acknowledge their frustration first, and raise your own point only once they have calmed down.  
**Why it works.** An argument usually starts with your defensive response, not their complaint: they are fighting to be understood. Grabbing an 'always/never' to rebut sends the talk off on a tangent and blocks their need to feel heard. Validating first slows things down, makes them open to hearing you, and they often take back the exaggeration themselves. An immediate counterpoint shows you were rehearsing, not listening.  
**How.** Don't stockpile objections as ammunition. Invite more ('Tell me more', 'Okay, I'm listening'), acknowledge their frustration, then state calmly where your perspective differs instead of just apologising to make it go away.  
**Limits.** For everyday conflict, not verbal abuse or gaslighting. Timing matters: raising your view while they are still offloading intensely backfires.  
**For a Staff Engineer.** When a peer team lead complains 'your team never reviews our PRs', let 'never' go, acknowledge the frustration about the delays, and only then bring your data and constraints.  
**Sources.** YouTube: JeffersonFisher ×8; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 7, assertion 2 · situations: conflict-with-peer, receiving-criticism, pushback-from-senior

> "rather than storing them up as ammunition and sidelining it." — YouTube: JeffersonFisher, Btv0zajM3pc [24:20]

### D3.206 Reset a conversation that went badly · `standard`

**Rule.** If a conversation starts or ends badly, reset it explicitly, on the spot or in a follow-up opened with 'That wasn't my best self' and 'What am I missing?'.  
**Why it works.** A bad opening rarely improves on its own and the other person usually felt lost too, so a restart is welcomed. Admitting you fell short gives them a runway to rejoin without losing face and usually prompts them to admit their part; follow-ups are often more honest because people say what they held back.  
**How.** Say 'Can we start over? I don't think I explained that well.' Stay in rather than bailing. If it still went badly, schedule a second conversation: own your part, ask what you missed, ask for a redo of the moment it broke, and commit to what you'll do differently.  
**For a Staff Engineer.** After snapping at a peer in an architecture debate or a defensive kickoff with a new partner team, open the next sync with 'I came in wrong yesterday; what did I miss in your concern?'.  
**Sources.** YouTube: JeffersonFisher ×9; The Next Conversation: Argue Less, Talk More ×1 · evidence: assertion 7, first-hand 3 · situations: conflict-with-peer, cross-team-alignment, design-review, new-role, interview

> "If you find that the first 7 seconds are not going well, the good communicators will reset it." — YouTube: JeffersonFisher, zdPM5AxMCu8 [20:10]

### D3.207 Make the pattern the topic: talk about how you talk · `standard`

**Rule.** When conversations with someone keep going badly, a topic has blown up before, or their behaviour is the obstacle, stop arguing the point and discuss the dynamic and how, when and where you'll raise things.  
**Why it works.** Mismatched styles, norms or channels keep two people stuck regardless of content; raising the old issue again casts you as an annoyance, while the dynamic itself is neutral ground. Sweeping people problems under the rug lets defensive patterns wreck sound agreements, and people often stop once it's named. Some people are fine in one medium and difficult in another.  
**How.** Name the pattern as a shared problem ('We seem to get stuck every time this comes up'; 'we keep focusing only on your deadline'), ask them to help you understand their view, and agree explicitly how and where to discuss it, e.g. 'how and when would you like me to bring these up?'.  
**Limits.** It moves off substance and can raise tension, so keep it for entrenched cases; they may still tell you to butt out.  
**For a Staff Engineer.** With a peer you clash with in every review, agree to raise concerns in a 1:1 or in writing first; if they're snippy on Slack but fine in person, propose a weekly sync for contentious items.  
**Sources.** YouTube: JeffersonFisher ×3; Crucial Conversations ×2; Difficult Conversations ×2; Getting to Yes ×1 · evidence: assertion 5, first-hand 2, anecdote 1 · situations: conflict-with-peer, cross-team-alignment, design-review, meeting-facilitation, scope-negotiation

> "Occasionally you’ll need to extend your conversation to cover the issue of the process of how we are discussing issues." — Crucial Conversations, Do You Need to Talk About Process?

### D3.208 Debrief how the argument went, not what it was about · `standard`

**Rule.** After a conversation goes badly or a fight keeps recurring, hold a separate, calm conversation about how you argue, and invite what they held back.  
**Why it works.** A recurring fight means the deeper issue hasn't been heard; each side's filter makes them miss the other. Reviewing where it broke down and what each needed then teaches both how to handle it next time, while rearguing content restarts the fight. Conflict-averse people often don't say everything the first time, and unspoken expectations turn into resentment.  
**How.** Later, when calm, 'watch the film' together: where did it go wrong, what did each of us need? Reopen past critical conversations yourself and ask if there's anything they didn't say.  
**Limits.** Doing it in the middle of the argument rather than separately defeats it.  
**For a Staff Engineer.** After a heated architecture debate with a peer, grab a coffee and ask what made the meeting go sideways and whether anything was left unsaid.  
**Sources.** YouTube: JeffersonFisher ×2; YouTube: NewelOfKnowledge ×1 · evidence: assertion 2, first-hand 1 · situations: conflict-with-peer, incident-postmortem, 1on1-manager

> "it is far more productive to talk about the process >> mh >> of our conversations in those moments than the actual content of them." — YouTube: JeffersonFisher, r5JpRpz7KRw [23:14]

### D3.209 Don't follow detours or deflections · `standard`

**Rule.** When someone pulls in old grievances, side issues or a 'what about you?', acknowledge it briefly, park it, and calmly return to your point.  
**Why it works.** A person who's losing or feeling shame tends to shift the spotlight; following the detour dilutes your point and hands them control. Calling it 'beside the point' adds a new conflict layer.  
**How.** Say 'Fair, let's come back to that. What I'm raising is X', repeating slower each time if needed.  
**Limits.** Saying 'That's beside the point!' or 'You're just deflecting' escalates even if true.  
**For a Staff Engineer.** When raising missed on-call handoffs and a peer counters with last year's outage or your team's incidents, acknowledge and return to the handoff issue.  
**Sources.** YouTube: JeffersonFisher ×4; The Next Conversation ×1 · evidence: assertion 4, first-hand 1 · situations: conflict-with-peer, scope-negotiation, giving-feedback, meeting-facilitation

> "to win an argument you need to go from a to b in a direct line" — YouTube: JeffersonFisher, CElR8A9iiCY [00:00]

### D3.210 Call out derails, including your own · `niche`

**Rule.** When a conversation is derailing or turning into a trap, name it with 'we' language and return to the goal; if you derailed it, apologise and return.  
**Why it works.** Naming shows you see the conversation and neutralises tactics. 'You've lost me' puts the burden on them; shared wording avoids defensiveness. Owning your derailment stops escalation.  
**How.** Say 'we've drifted from X' and steer back; if it was you, apologise and restate the goal.  
**For a Staff Engineer.** In a heated architecture meeting, say 'we've gone from the API to the reorg; let's get back to the API decision'.  
**Sources.** YouTube: JeffersonFisher ×2; The Next Conversation ×1 · evidence: assertion 3 · situations: meeting-facilitation, conflict-with-peer

> "You're telling them that their tricks are not going to work. You're not in the conversation. You see the conversation." — YouTube: JeffersonFisher, YFIdBFa87bw [00:00]

### D3.211 Switch topics deliberately · `niche`

**Rule.** When a new issue comes up, decide consciously whether to switch, say which topic you're parking, and pivot after the current topic concludes.  
**Why it works.** Explicit bookmarking prevents drift; acknowledging what was said makes a pivot land.  
**How.** Say 'Let's park X and come back after Y.'  
**Limits.** If the group doesn't engage with your topic, accept it.  
**For a Staff Engineer.** In a design review that veers into staffing, park it explicitly.  
**Sources.** Crucial Conversations ×1; YouTube: askvinh ×1 · evidence: anecdote 1, assertion 1 · situations: meeting-facilitation, design-review

> "Never allow the conversation to shift or the topic to change without acknowledging you’ve done it." — Crucial Conversations, Place a Bookmark

### D3.212 Keep reframing toward a useful track · `niche`

**Rule.** Restate the core of what the other person says in more useful terms, and keep doing it: 'the truth' into different stories, accusations into intent versus impact, blame into contribution.  
**Why it works.** Reframing quietly moves the conversation to a better track without arguing over their framing. One reframe rarely sticks, so it has to be repeated.  
**How.** Listen for the core, then restate it: 'So the impact on you was...' or 'It sounds like we both contributed to...'. Repeat throughout.  
**Limits.** A single reframe, or one in stilted textbook wording, is unlikely to work.  
**For a Staff Engineer.** When a peer says 'your service is the problem', restate it as 'so the latency spikes have hit your SLOs; let's look at what each side is contributing'.  
**Sources.** Difficult Conversations ×1 · evidence: anecdote 1 · situations: conflict-with-peer, incident-postmortem, being-blamed

> "Reframing means taking the essence of what the other person says and “translating it” into concepts that are more helpful — specifically, concepts from the Three Conversations framework." — Difficult Conversations, Reframe, Reframe, Reframe

### D3.213 Stay calm with strong emotion; don't let it decide · `niche`

**Rule.** When someone brings you something fraught, stay calm, ask questions, acknowledge the legitimate part, and don't let the emotion itself reverse your conclusion.  
**Why it works.** A senior person's fuss can blow up a minor issue; calm acknowledgement reduces anxiety. A strongly worded reaction carries no information about whether the conclusion is right.  
**How.** Find out what they want; acknowledge the feeling; then inquire into their reasoning.  
**For a Staff Engineer.** When a director angrily objects to your deprecation plan, acknowledge the concern and ask for the specific risk before changing anything.  
**Sources.** The Staff Engineer's Path ×1; Difficult Conversations ×1 · evidence: assertion 1, anecdote 1 · situations: pushback-from-senior, design-review, decision-request

> "The emotion is part of the discussion, but the parties are acknowledging that the mere presence of strong emotion shouldn’t drive the decision." — Difficult Conversations, Shouldn’t Business Decisions Be Made “Rationally,” on the Merits? How Does Talking About Feelings Help with That?

### D3.214 Stay calm and kind so they have no villain · `standard`

**Rule.** Stay consistently calm, courteous and kind with hostile counterparts so they can't cast you as the enemy, and observers side with you.  
**Why it works.** Hostility needs a target; many people need an opponent to justify their anger. A composed, likable person leaves aggression nowhere to land, makes any ugliness look bad, and reads as security, so the audience who decides (a jury, a room) favours you. It is hard to fight someone polite, fair and attentive.  
**How.** Keep an even tone, treat opponents fairly, give them time and attention, and never hand them a reason to dislike you.  
**Limits.** This is not softness or letting people trample you.  
**For a Staff Engineer.** In a contentious cross-org decision meeting, the engineer who stays calm and fair under attack usually wins the room, even against a louder opponent.  
**Sources.** YouTube: JeffersonFisher ×9; Power: Why Some People Have It and Others Don't ×1 · evidence: first-hand 9, anecdote 1 · situations: conflict-with-peer, cross-team-alignment, toxic-boss, being-blamed

> "difficult because I never gave them an enemy. So I never gave them somebody to not like." — YouTube: JeffersonFisher, 4nfaGnG6J0w [57:32]

### D3.215 Choose the kind response - which may mean clear, direct, or leaving · `standard`

**Rule.** When provoked, deliberately choose the kind response over the cutting one, where kindness can mean being clear, being direct, telling a hard truth now, or leaving the conversation.  
**Why it works.** Words said in anger stay with the speaker as regret long after the other person moves on, while the kind choice is rarely regretted. Kindness isn't niceness: vagueness, tiptoeing and staying in an abusive exchange aren't kind, and truth learned later hurts more than truth now.  
**How.** Before replying, ask which option is kind in the sense of caring and clear. Answer a snide jab with genuine kindness instead of a zinger; say the hard truth plainly; walk away if needed.  
**Limits.** Not people-pleasing or permissiveness that lets others walk over you.  
**For a Staff Engineer.** When a peer takes a swipe at your team in a postmortem, a calm, clear statement of the facts serves you better than the sharp comeback you'll regret in your promo cycle.  
**Sources.** YouTube: JeffersonFisher ×7 · evidence: first-hand 5, assertion 2 · situations: conflict-with-peer, incident-postmortem, giving-feedback

> "Sometimes being very clear is kind. Being very direct is kind. Sometimes leaving the conversation is the kindest thing you can do." — YouTube: JeffersonFisher, hNM9hMZpEn0 [13:19]

### D3.216 Under attack, stay composed: neither combative nor caving · `standard`

**Rule.** Respond to public attacks and hostile scrutiny calmly, without defensive rebuttal or hasty concessions.  
**Why it works.** Belligerence makes you a target and defensive rebuttal lowers your standing, while visible caving signals you can be pushed and invites more pressure.  
**How.** Use dignified restraint rather than rebuttal. Under hostile review, make small visible concessions while preserving the core of your work. Don't concede just to placate.  
**Limits.** When pressure reflects a genuine shift, accommodate it.  
**For a Staff Engineer.** If a senior engineer tears into your design in a big forum, acknowledge the valid points and keep the core design rather than arguing line by line or rewriting it on the spot.  
**Tensions.** The 48 Laws of Power advises small visible concessions to hostile examiners, while The 48 Laws of Power warns that hasty concessions invite more pressure.  
**Sources.** The 48 Laws of Power ×3 · evidence: anecdote 3 · situations: pushback-from-senior, design-review, receiving-criticism, being-blamed

> "To assuage the populace, Louis-Philippe fired his prime minister and appointed a liberal as a replacement. But this created the opposite of the desired effect: The people sensed they could push the king around." — The 48 Laws of Power, LAW 34 / TRANSGRESSION OF THE LAW

### D3.217 Repeat an absolute back as a question · `niche`

**Rule.** When someone uses an extreme like 'you never listen', calmly repeat the absolute as a question, separate feeling from fact, then commit to change.  
**Why it works.** Hearing their own absolute said back makes people walk it back, and separating feeling from fact turns an accusation into something you can discuss.  
**How.** 'Never?' - then 'Is that how it feels, or what's happened every time?' - then address the real grievance.  
**Limits.** Asked in a mocking tone it reads as sarcasm.  
**For a Staff Engineer.** When a stakeholder says 'platform never delivers', asking 'Never?' calmly and then discussing the two late projects keeps it factual.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: assertion 2 · situations: receiving-criticism, being-blamed

> "Is it that you feel that I never listen to you or is it that I actually objectively never listen?" — YouTube: JeffersonFisher, Gng8Xmraspk [00:00]

### D3.218 Ask before reading hostility into a terse message · `core`

**Rule.** When a short message reads as curt or hostile, give grace and ask a one-line clarifying question instead of assuming bad intent or firing back.  
**Why it works.** Text strips tone, and people fill the gap with negative intent, often centring themselves; curtness is usually haste. Acting on the negative guess triggers a defensive loop, sours the next meeting and becomes self-fulfilling, while a neutral check gives the sender a gracious chance to correct you.  
**How.** Reply 'Did you mean X?' or 'Want to make sure I read that right'. Don't write a long defensive paragraph or silently hold it against them; spell out warmth or concern you'd otherwise convey nonverbally.  
**Limits.** Whether asking for more context works depends on your relationship.  
**For a Staff Engineer.** When a VP or principal replies 'no.' to your proposal on Slack, ask what the concern is rather than escalating in the thread or going cold in the next review.  
**Sources.** YouTube: JeffersonFisher ×16; Difficult Conversations ×2; YouTube: alexanderlyon ×2 · evidence: first-hand 12, assertion 8 · situations: conflict-with-peer, cross-team-alignment, pushback-from-senior, exec-update, receiving-criticism

> "I'm giving you the the grace of a second chance rather than just deciding to to take it personal." — YouTube: JeffersonFisher, oaZ39TNeYxg [53:26]

### D3.219 Move tense conversations off text · `core`

**Rule.** Hold tense, emotional or relational conversations face to face (then video, then phone); use text for low-interpretation information and switch channels as soon as a written exchange heats up.  
**Why it works.** Text strips tone and facial cues, so neutral replies read as cold and readers fill gaps with their own state; written exchanges are serial monologues, often with an audience that raises identity stakes, and they invite rapid escalation and leave a record people reread. Written negotiations produce more lying and worse outcomes. Notes and terse tickets are a comfort move for the writer; voice restores nuance and showing up signals priority.  
**How.** When a thread grows heated or long, reply 'Let's hop on a call' rather than sending another message. If you must write a complaint, end with an offer to talk. Low stakes: text; high stakes, including apologies: voice or in person.  
**Limits.** Text can work between mature people who know each other well; in person can make someone feel ganged up on and is the hardest medium (no editing).  
**For a Staff Engineer.** When a PR or design-doc thread with another team's lead hits its fifth terse reply, stop typing and propose a 15-minute call.  
**Sources.** YouTube: JeffersonFisher ×17; YouTube: alexanderlyon ×4; Difficult Conversations ×2; Getting to Yes ×1; The Next Conversation: Argue Less, Talk More ×1; Crucial Conversations ×1; Never Split the Difference ×1; The Software Engineer's Guidebook ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 16, first-hand 12, research 1 · situations: conflict-with-peer, cross-team-alignment, design-review, giving-feedback

> "difficult conversations involving emotions or relationship issues are best pursued face-to-face, if at all possible, and definitely not by email or text." — Getting to Yes, Question 7: “How should we communicate?”

### D3.220 Write for the most negative reader · `standard`

**Rule.** In writing, assume your words will be read in the worst way: state your intent and reasoning explicitly and cut barbed stock phrases like 'per my last email' or a bare 'okay'.  
**Why it works.** Text strips cues to intent, so readers fill gaps with the worst reading. Explaining yourself heads off misreadings, named feelings invite conversation, and curtness reads as judgment.  
**How.** Add a sentence of intent and reasoning to any message that could sting. Remove phrases that now read as passive-aggressive. Name feelings when appropriate.  
**For a Staff Engineer.** In design-doc comments and PR reviews, add a line of why and intent ('Not blocking, just want to understand the tradeoff') so a terse note isn't read as an attack.  
**Sources.** YouTube: JeffersonFisher ×2; Difficult Conversations ×1 · evidence: assertion 3 · situations: written-proposal, design-review, cross-team-alignment

> "Instead of a per my last email, just you could just forward it to them." — YouTube: JeffersonFisher, YNXlkz2VOcw [03:01]

### D3.221 Move strained relationships toward more contact · `standard`

**Rule.** With a strained colleague, spend more time together, move friction out of chat into live conversation, and as the senior person take the lead in naming distance.  
**Why it works.** Postponement never builds understanding; more contact does. Written channels breed misunderstanding while talking builds trust. Seniority gives you standing to open the topic; an open, non-accusatory naming of the gap usually ends well.  
**How.** Switch a heated thread to a call. Set up the conversation, name the distance you've noticed and invite them to correct you.  
**Limits.** Some people truly cannot work together; don't open meekly by asking to be included.  
**For a Staff Engineer.** When a Slack thread with another team's lead turns snippy, propose a 20-minute call and open with 'I sense we've drifted apart on this; tell me if I've got that wrong.'  
**Sources.** An Elegant Puzzle ×1; The Software Engineer's Guidebook ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 2, first-hand 1 · situations: conflict-with-peer, cross-team-alignment

> "If you have a poor relationship with your manager or a member of your team, spend even more time with them." — An Elegant Puzzle, 4.3.4 Do the hard thing now

## 10. Handle jabs, digs and passive aggression

_A jab fishes for a reaction: deny the payoff with a question, a pause or a flat reply, answer the substance, and name the line only when needed._

### D3.222 Answer a jab with a question about intent · `core`

**Rule.** When someone is rude, belittling or makes a veiled dig, pause, then calmly ask about their intent ('Did you mean for that to sound...?') instead of firing back or saying you're offended.  
**Why it works.** A question isn't a response but a mirror: it moves the spotlight from your reaction to their motive and gives them nothing to fight. Most people won't openly own an intent to hurt, so they backtrack, clarify or apologise; someone who misspoke gets a graceful way to correct it. Stating the hurt ('that was rude') or a comeback hands them the reaction they wanted and joins a dominance contest.  
**How.** Pause, then ask 'Did you mean...?'/'Did you intend...?' in a calm, even curious tone; turn the feeling into the question. Silence, or asking them to repeat it, also works. When someone excuses rudeness as 'just my personality', ask a question that spotlights the choice rather than accusing. Don't phrase it as an accusation ('Did you mean to be passive aggressive?').  
**Limits.** If they confirm they meant it, don't escalate; go silent and limit contact. With a large power gap (intern and CEO), it may not be the moment. It won't change a long-standing pattern; it only handles the moment.  
**For a Staff Engineer.** When a peer says in a meeting 'well, if your team could actually ship...', a calm 'did you mean that the way it sounded?' usually gets a walk-back and keeps you looking composed.  
**Sources.** YouTube: JeffersonFisher ×39; The Next Conversation ×1 · evidence: first-hand 23, assertion 16, anecdote 1 · situations: being-blamed, conflict-with-peer, pushback-from-senior

> "When you say, "Did you mean," you give them a chance to clarify. You give them a chance to assess what they just said. It's a question of intent." — YouTube: JeffersonFisher, ZpAX_dGWvzg [03:05]

### D3.223 Ask them to repeat the insult · `standard`

**Rule.** When someone belittles or insults you, calmly ask them to repeat what they said.  
**Why it works.** A belittling remark is fired off emotionally to get a reaction. Asking for a repeat withholds that payoff and puts the spotlight on them; saying it a second time takes deliberate thought, so most people won't, and instead backtrack or soften it. If they do repeat it, you know exactly where you stand.  
**How.** Ask in a calm, slightly puzzled tone: 'Sorry, can you say that again?' You can also echo their words back in mild confusion and let silence do the rest. Don't retaliate.  
**Limits.** Said aggressively ('Say that.') it becomes a challenge rather than a mirror.  
**For a Staff Engineer.** When a peer drops a condescending line in a design review ('obviously you haven't run this at scale'), 'Can you say that again?' usually gets a cleaner, more substantive version.  
**Sources.** YouTube: JeffersonFisher ×11 · evidence: first-hand 7, assertion 4 · situations: being-blamed, conflict-with-peer, receiving-criticism, design-review

> "Can you can you say that again? They can't bear to say that again." — YouTube: JeffersonFisher, QEhpWHkht6I [11:08]

### D3.224 Repeat, ask about intent, then go quiet · `standard`

**Rule.** Respond to a put-down in sequence: breathe, ask them to repeat it, ask what they meant or intended, and if they double down, fall silent rather than escalate.  
**Why it works.** Put-downs seek a visible reaction that gives the speaker control; a zinger hands them that payoff. Asking for a repeat spotlights the behaviour and makes them restate a remark that sounds worse the second time; an intent question names the reaction they were fishing for and gives them a way to back out; silence leaves their behaviour standing alone.  
**How.** Exhale and relax your shoulders. Then 'Can you say that again?', 'What did you mean by that?' or 'What were you hoping I'd do with that?'. If they backpedal, suggest they find another way to say it; if they confirm, stop engaging or walk away.  
**Limits.** If the person confirms the intent, they're not someone to keep engaging; don't retaliate.  
**For a Staff Engineer.** For a recurring dig from a peer in meetings, a slow 'Sorry, can you repeat that?' and an intent question often end the pattern without a formal escalation.  
**Sources.** YouTube: JeffersonFisher ×12; The Next Conversation ×2; The Next Conversation: Argue Less, Talk More ×1 · evidence: assertion 10, first-hand 5 · situations: being-blamed, conflict-with-peer, pushback-from-senior, toxic-boss, meeting-facilitation

> "When you make them say it again, they don't get that hit of dopamine that they're looking for." — YouTube: JeffersonFisher, ZpAX_dGWvzg [15:14]

### D3.225 Let silence answer a jab · `core`

**Rule.** Meet an insult, rude comment or provocation with a few seconds of calm silence (and a mildly puzzled look) instead of a comeback, then carry on; if disrespect continues, keep not reacting.  
**Why it works.** A comeback matches their level, makes you the one who owes an apology and lets them play the victim. Silence denies the reaction they wanted, acts as a mirror so they hear their own words, can't be misquoted, gives you time to breathe, and often prompts a retraction; onlookers read the non-reaction as composure and maturity.  
**How.** Hold four to seven seconds of calm silence, then respond or simply continue with the agenda. If someone talks over your silence, say 'I need a moment with what you just said.' Leave a gap between provocation and reply.  
**Limits.** Used as punishment, silence becomes stonewalling; beyond about ten seconds it becomes a time-out; it's the last step after clarifying or intent questions, not being a wallflower.  
**For a Staff Engineer.** When a senior leader makes a cutting remark in an incident review or a peer is snide in a large meeting, a calm pause and return to the agenda reads as composure to the whole room.  
**Sources.** YouTube: JeffersonFisher ×24; The Next Conversation ×1 · evidence: first-hand 13, assertion 12 · situations: being-blamed, conflict-with-peer, pushback-from-senior, meeting-facilitation, incident-postmortem, being-interrupted, presenting, toxic-boss

> "When someone is rude to you, insults you, or belittles you, a long pause is your greatest weapon." — The Next Conversation, Long pauses are mirrors

### D3.226 Say less: silence beats the comeback · `standard`

**Rule.** Choose which jabs deserve a response, and often say nothing or very little; silence can't be misquoted, and over-explaining hands the other side material.  
**Why it works.** Long explanations give a manipulator material to pull apart, quote out of context and use to play the victim; once you say something ugly the story becomes your behaviour. The 'winning' reply costs credibility and connection with people you still have to work with. Letting a remark hang makes them hear their own words.  
**How.** Don't reply while not calm. Answer concisely and trust people to ask for more. Pick battles; when you speak, say it because it needs saying.  
**Limits.** Silence used as punishment (stonewalling, ghosting to make someone grovel) is weaponized. Picking battles is not an argument for walking on eggshells.  
**For a Staff Engineer.** When a colleague misrepresents your position in a long Slack thread, post one short factual correction instead of a five-paragraph rebuttal.  
**Sources.** YouTube: JeffersonFisher ×10 · evidence: assertion 7, first-hand 3 · situations: conflict-with-peer, being-blamed, toxic-boss

> "Silence, the best thing about it is that it can never be misquoted." — YouTube: JeffersonFisher, FFWiaR9JEyI [24:13]

### D3.227 Discard the snark, answer the real issue · `standard`

**Rule.** When a remark is nasty or sarcastic, mentally throw away the insulting part and respond only to the substantive point underneath, asking them to restate it if needed.  
**Why it works.** The instinct is to grab the snark and send it back, which starts a retort cycle; many hostile remarks carry a fair point badly packaged. People can't repeat a snide line verbatim without looking bad, so when asked they rephrase it more cleanly.  
**How.** Pause, listen for the word or point that reveals the real concern, ask them to say it again if useful, and answer that.  
**For a Staff Engineer.** If someone writes 'Great, another over-engineered design from your team; when will auth actually work?', answer the auth timeline and ignore the rest.  
**Sources.** YouTube: JeffersonFisher ×9 · evidence: first-hand 7, assertion 2 · situations: conflict-with-peer, design-review, receiving-criticism, pushback-from-senior

> "You're trying to find the the actual truth to what they said rather than reacting to the tone. Separating the two makes a big difference." — YouTube: JeffersonFisher, hNM9hMZpEn0 [07:08]

### D3.228 Separate an insult from the legitimate request it's hidden in · `standard`

**Rule.** When a dig is bundled into a reasonable request, name the two parts out loud, engage with the request, and explicitly decline the jab.  
**Why it works.** People hide 'the trash in the good' so the jab is absorbed along with the reasonable point; answering only the useful part silently accepts the insult. Naming both parts lets you reject one and engage the other calmly.  
**How.** Say something like 'There are two things here: the request, which I'm happy to do, and the comment about my team, which I'm not going to engage with.'  
**Limits.** Don't open with 'I have no interest in...'; as a first move it sounds defensive.  
**For a Staff Engineer.** When a review comment says 'Please add tests, since apparently nobody on your team knows how', reply to the test request and note the dig is not helpful.  
**Sources.** YouTube: JeffersonFisher ×4 · evidence: assertion 4 · situations: design-review, conflict-with-peer, receiving-criticism

> "Well, because they're trying to hide the trash in the good. And so I my response is, well, I see two different things." — YouTube: JeffersonFisher, I3MoeA49SyE [31:17]

### D3.229 Say out loud you won't return a dig · `niche`

**Rule.** When someone takes a dig, calmly say you have no interest in responding to that part, and redirect to what you are interested in.  
**Why it works.** Stating calmly that you won't engage is assertive without retaliation; it sets a boundary, keeps you in control of what gets discussed, and moves to useful ground.  
**How.** Acknowledge the substance first, then say 'I'm not interested in responding to that part. What I do want to sort out is...'.  
**Limits.** As an opening line it can sound defensive.  
**For a Staff Engineer.** If a peer adds 'as usual' to a critique of your team's delivery, address the delivery issue and say you won't respond to the 'as usual'.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: assertion 2 · situations: conflict-with-peer, being-blamed

> "it's a much more powerful move, a very dominant, assertive move to say I'm not interested in returning what you just gave." — YouTube: JeffersonFisher, I3MoeA49SyE [30:17]

### D3.230 Defuse jabs with 'maybe so' · `standard`

**Rule.** Answer an insult, provocation or unwanted strong opinion with a calm, noncommittal 'Maybe so' or 'Maybe you're right' instead of fighting it.  
**Why it works.** 'Maybe' neither agrees nor resists, so there is nothing to push against; people mostly hear 'you're right' and calm down. It shows the remark has no hold on you, keeps the moment from being about you, and they often keep talking and make your point for you.  
**How.** Say it lightly and let it sit. Optionally redirect to the other person. Agreeing humorously ('yes, and...') works the same way.  
**Limits.** Only works with your ego set aside; if you feel you're letting them win, it won't come across convincingly.  
**For a Staff Engineer.** When a senior engineer sneers 'microservices are just resume padding' at your proposal, a calm 'Maybe so' keeps the review on the actual trade-offs.  
**Sources.** YouTube: JeffersonFisher ×12; YouTube: askvinh ×1 · evidence: first-hand 13 · situations: pushback-from-senior, conflict-with-peer, small-talk

> "Number two acknowledge that it could be without acknowledging that it is." — YouTube: JeffersonFisher, 0nz-IriIRzE [46:26]

### D3.231 Make yourself uninteresting to argue with · `standard`

**Rule.** When someone throws out provocative bait or tries to drag you into politics, gossip or a hot take, give a short, non-committal reply that neither agrees nor disagrees.  
**Why it works.** Provocation fishes for a reaction or for whose team you're on; any pushback turns it into a debate you've chosen. A flat, low-energy answer gives them nothing to push against, while a little acknowledgement satisfies their need to feel heard.  
**How.** Reply 'Hm, interesting' or 'Could be', redirect to them; if they persist, state a policy ('I don't do politics at work'), and only then refuse flatly or exit.  
**Limits.** For difficult people and real conflict, not every social situation; agreeing with everything rewards them; if the remark actually wounds you, name the hurt or set a boundary instead.  
**For a Staff Engineer.** When a colleague posts an inflammatory take on your architecture or tries to get you trashing another team's reorg, a neutral one-liner beats a long rebuttal.  
**Sources.** YouTube: JeffersonFisher ×14 · evidence: assertion 14 · situations: conflict-with-peer, small-talk, meeting-facilitation

> "Finding ways of just being what I like to call the wet blanket." — YouTube: JeffersonFisher, FFWiaR9JEyI [1:01:38]

### D3.232 Refuse the bait · `standard`

**Rule.** When someone attacks you, provokes you or is petty, don't give them the reaction they want; stay flat, decline to engage, and state what you will and won't accept.  
**Why it works.** A deliberately hurtful remark seeks an emotional payoff; visible hurt rewards it, and reacting hands them the remote control to your emotions. A rise out of you shifts the fight from their lie to you, and they recast themselves as the victim. Harsh replies leave damage that lasts far longer than the moment.  
**How.** Give a flat, uninteresting response; don't argue the attack. State your standards ('I'm not going there'), grant their right to think differently, or appeal to their better self ('I believe you're bigger than that'). Say the kind thing rather than fire back. Tolerate an initial outburst, but draw a clear line if insults continue.  
**Limits.** With someone close who spoke carelessly, saying 'that hurt me' is appropriate.  
**For a Staff Engineer.** When a peer needles you in a planning meeting about 'yet another rewrite', don't flinch or retort; restate the decision criteria and continue.  
**Sources.** YouTube: JeffersonFisher ×5; YouTube: NewelOfKnowledge ×1 · evidence: assertion 5, first-hand 1 · situations: conflict-with-peer, toxic-boss, pushback-from-senior

> "When you hear someone say something rude or insulting, understand that they're wanting something from you. That something is dopamine." — YouTube: JeffersonFisher, QEhpWHkht6I [08:06]

### D3.233 You decide how a remark landed · `standard`

**Rule.** When someone brushes off a hurtful remark or impact ('just joking', 'you're overreacting', 'it's not a big deal'), calmly reclaim the right to judge its effect on you.  
**Why it works.** The person who caused the issue can't also be the umpire of its impact; brush-offs try to erase accountability, like hitting someone and saying 'that didn't hurt'. Getting defensive makes you look like what they accuse you of; a calm reply holds the boundary.  
**How.** Stay calm and short: 'I get to decide that'; turn their word back (joke: 'then be funnier'); or state the actual impact. Then disengage.  
**Limits.** Delivered indignantly it confirms their framing; with a close coworker a softer 'I'm surprised you'd say that' may fit.  
**For a Staff Engineer.** When a peer who shipped a breaking change says it 'shouldn't have affected you', or mocks your proposal and says 'relax, it was a joke', calmly state the impact or 'I'll decide how it landed'.  
**Sources.** YouTube: JeffersonFisher ×12 · evidence: assertion 12 · situations: conflict-with-peer, being-blamed, toxic-boss

> "I get to decide that. I love that one because it is very immediate and clear where the boundaries are." — YouTube: JeffersonFisher, FFWiaR9JEyI [43:27]

### D3.234 Don't protest a label; stay level and return to the point · `standard`

**Rule.** When someone labels you ('too sensitive', 'aggressive', 'defensive'), don't protest heatedly; stay level, play off their words or calmly decline the label, and restate your actual question.  
**Why it works.** Protesting makes you look exactly like the label; tone-policing moves attention from substance to the person. Calm composure reads as strength and separating the two brings the discussion back to the issue.  
**How.** Say 'I'm being thorough; which part do you see differently?' or 'I'm not being difficult; I'm asking whether X.'  
**Limits.** Repeated with rising heat it confirms the label; sharper lines can strain close working relationships.  
**For a Staff Engineer.** If a director calls your questions about a launch's rollback plan 'negative', calmly restate the rollback question.  
**Sources.** YouTube: JeffersonFisher ×9; YouTube: GPlusAnimation ×2 · evidence: assertion 9, anecdote 2 · situations: being-blamed, receiving-criticism, pushback-from-senior, design-review

> "the key to each one of these replies that I'm suggesting for you to try is that you cannot let yourself become defensive." — YouTube: JeffersonFisher, NM6_hl2D9Jc [43:37]

### D3.235 Label out-of-line remarks plainly · `standard`

**Rule.** For blatant disrespect or a clearly out-of-line comment, pause, then name it calmly in one short line and move on.  
**Why it works.** Disrespect seeks a reaction on the same level, often from fear or insecurity; a brief standard-setting statement refuses to play on that level, makes the line unmistakable and usually draws an apology.  
**How.** Pause until it's slightly awkward, then say 'That's not an appropriate question' or 'That's below the standard I'm going to respond to', and stop; don't argue substance. Escalate if no apology follows.  
**Limits.** Not across a big power gap (an intern facing a CEO).  
**For a Staff Engineer.** If someone in a meeting comments on a colleague's personal life, say 'that's not appropriate here' and move on; keep the 'below my standard' line for peers.  
**Sources.** YouTube: JeffersonFisher ×9 · evidence: assertion 8, first-hand 1 · situations: conflict-with-peer, toxic-boss, meeting-facilitation, being-blamed

> "And then you're going to say something to the effect of that's below my standard for a response." — YouTube: JeffersonFisher, oaZ39TNeYxg [23:13]

### D3.236 Name disrespect and status plays out loud · `standard`

**Rule.** Recognise digs and status moves (making you wait, interrupting, abusive tone) and name them, for example by asking whether the tone is necessary for the work.  
**Why it works.** These tactics create a discomfort people often can't pinpoint; recognising them nullifies them, and raising them explicitly prevents repeats. Asking whether the tone is needed points out that disrespect isn't a job requirement without attacking the person.  
**How.** Notice the pattern, then say it plainly and calmly: 'Is that tone necessary for what we're discussing?'  
**Limits.** It is forward; some bosses won't like it, so be ready for that.  
**For a Staff Engineer.** If a director keeps cutting you off in an exec review, quietly naming it ('I'd like to finish the point') stops a habit others see but don't call.  
**Sources.** YouTube: JeffersonFisher ×1; Getting to Yes ×1 · evidence: anecdote 1, research 1 · situations: toxic-boss, being-interrupted, pushback-from-senior

> "In each case recognizing the tactic will help nullify its effect; bringing it up explicitly will probably prevent a recurrence." — Getting to Yes, Psychological warfare

### D3.237 Ask whether a jab was intended, then thank them · `standard`

**Rule.** When a remark seems meant to hurt, ask about the intent directly; if they confirm it, thank them briefly for the information and leave them carrying their words.  
**Why it works.** Naming the intent forces them to own it, and most back away. Those who lean in tell you a firm boundary is needed. People who say ugly things want your reaction; a calm 'thank you' denies the payoff, records what they've shown you, and leaves the burden with the speaker instead of with you for years.  
**How.** Ask 'Did you mean that the way it sounded?' If they double down, say 'Thanks, that's helpful to know' and move on. Don't retaliate.  
**For a Staff Engineer.** If a peer says in a meeting 'well, that's what happens when juniors design things', ask whether they meant it as it sounded; if yes, thank them and note it for your manager.  
**Sources.** YouTube: JeffersonFisher ×5 · evidence: assertion 3, first-hand 1, anecdote 1 · situations: conflict-with-peer, being-blamed, toxic-boss

> "And then I let them live with their words. I'm not going to carry that." — YouTube: JeffersonFisher, e6IjHRZCT6E [36:28]

### D3.238 Don't laugh off recurring belittling jokes · `standard`

**Rule.** When someone repeatedly makes belittling 'jokes' at your expense, don't laugh along; stay calm, don't smile, and call it out with a question.  
**Why it works.** Laughing it off signals the comment cost nothing, so it keeps happening, often for an audience. A calm, unsmiling question exposes the behaviour, and people tend to stop when their bad behaviour is visible.  
**How.** Respond every time, calmly and seriously, with a question about what they meant, even in front of others.  
**For a Staff Engineer.** A colleague who keeps joking that your team 'never ships' in standups is shaping how others see you; a straight-faced 'What do you mean by that?' stops it.  
**Sources.** YouTube: JeffersonFisher ×5 · evidence: assertion 5 · situations: conflict-with-peer, meeting-facilitation

> "Don't wave this off. Don't laugh it off. Absolutely not. Because when you laugh it off or you act like it's not a big deal, it it does nothing to stop them from doing it again." — YouTube: JeffersonFisher, xzLNnK0k4F4 [25:18]

### D3.239 Respond to a repeated hurtful joke with surprise · `niche`

**Rule.** Answer a repeated hurtful joke with 'I'm surprised you went with that' to make the person reconsider without a fight.  
**Why it works.** Expressing surprise invites them to explain; they usually fumble, retract and adjust while you stay calm.  
**How.** Say it calmly and wait.  
**For a Staff Engineer.** Use it when a peer keeps making digs about your team in meetings.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: assertion 1 · situations: conflict-with-peer, being-blamed

> "I'm surprised you went with that that's the one" — YouTube: JeffersonFisher, eXE5pCA5viU [13:11]

### D3.240 Answer backhanded compliments with a question · `niche`

**Rule.** Assume good intent first; if a backhanded comment still bothers you, pause and repeat it back, ask 'Tell me more', or ask lightly 'Did you mean...?'  
**Why it works.** Echoing it puts the spotlight on the speaker, forcing them to clarify; most fumble and stop. A playful check gives an innocent speaker a chance to restate.  
**How.** Escalate: repeat it as a question, then 'Tell me more', then 'Was that meant to be backhanded?'  
**Limits.** Delivered huffily it backfires; practise the most direct option before using it.  
**For a Staff Engineer.** When a peer says 'Nice, surprisingly solid design for your team', a light 'Surprisingly?' does the work.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: assertion 3 · situations: conflict-with-peer, small-talk

> "Take what they said and regurgitate it back and add a question mark at the end. That's it." — YouTube: JeffersonFisher, kvV0evOTgJI [06:03]

### D3.241 Handle a public dig by sharing the listening · `niche`

**Rule.** When someone takes a public dig at you, hold about five seconds of silence, then turn to a third person and ask whether they heard the same thing.  
**Why it works.** Silence lets the comment fall flat; asking someone else to 'share the listening' moves the group's attention from you back onto the person who said it.  
**How.** Pause, then calmly ask a colleague, 'Did you hear that the same way I did?'  
**For a Staff Engineer.** In a cross-team meeting, this turns a jab into a group observation rather than a personal fight you have to win.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: assertion 1 · situations: meeting-facilitation, conflict-with-peer, being-blamed

> "give it 5 Seconds of Silence absolutely nothing you're not going to take the bait you're not going to throw anything back you're just going to let their comment fall all the way to the ground" — YouTube: JeffersonFisher, JgZzjQp5qWk [00:00]

### D3.242 Surface passive aggression lightly, and don't corner them · `core`

**Rule.** Bring a passive-aggressive remark, hint or sarcastic message into the open with a neutral, curious observation and an offer to talk, without pressing if they back off.  
**Why it works.** Passive aggression depends on staying indirect and usually comes from defensiveness or fear of conflict; they expect you to ignore it or blow up. A mild 'sounds like there's more to that' removes the cover so they own it or say it plainly, before it hardens into resentment. Pressing in the moment corners them.  
**How.** Don't take it personally; reflect the subtext ('It sounds like...', 'I'm noticing...'), and offer to move it to a call. If they retreat or say 'just joking', let it go, note it, and later say 'I noticed something earlier; open to talking whenever.'  
**Limits.** Pressing ('But what did you really mean?', 'if you've got something to say, say it') or sarcastic delivery defeats it; you may be misreading it.  
**For a Staff Engineer.** A snippy Slack reply on your RFC: 'Sounds like you have concerns about the rollout; want to grab 15 minutes?'  
**Sources.** YouTube: JeffersonFisher ×17; YouTube: NewelOfKnowledge ×1 · evidence: assertion 15, first-hand 3 · situations: conflict-with-peer, cross-team-alignment, design-review, meeting-facilitation

> "Respond with it seems like. It sounds like. For example, it sounds like you don't agree with the decision to take time off." — YouTube: JeffersonFisher, nwKOu_k367U [10:11]

### D3.243 No drive-by comments · `niche`

**Rule.** Either schedule a real conversation about an issue or say nothing; don't drop passing jabs.  
**Why it works.** A drive-by comment makes you feel you've said something but makes the other person defensive without room for real exchange, so nothing changes.  
**How.** If it matters, book the conversation; otherwise let it go.  
**For a Staff Engineer.** Sniping at another team's flaky service in standup achieves nothing; raise it properly with their lead or drop it.  
**Sources.** Difficult Conversations ×1 · evidence: assertion 1 · situations: conflict-with-peer, giving-feedback

> "If hit-and-run is all you can muster, it’s better not to raise the issue at all." — Difficult Conversations, Do You Have Purposes That Make Sense?

### D3.244 Meet aggression and condescension with calm questions · `standard`

**Rule.** Respond to aggression, bullying or condescension by pausing, keeping a neutral tone and asking questions instead of reacting.  
**Why it works.** Condescension and bullying fish for a reaction; pausing denies it. Calm questions make them doubt their statement, and deference absorbs the attack while you refuse without confrontation. With reputation-conscious people, reminding them others are watching makes escalation look bad.  
**How.** Pause; ask 'what do you mean?' or 'how would that work?'; deal with it privately later.  
**Limits.** Reacting defensively or over-apologising gives them what they want.  
**For a Staff Engineer.** When a senior architect says 'surely even you know this' in a review, ask calmly which part they think is wrong.  
**Sources.** YouTube: JeffersonFisher ×2; YouTube: askvinh ×1; Never Split the Difference ×1 · evidence: first-hand 3, assertion 1 · situations: pushback-from-senior, toxic-boss, conflict-with-peer

> "you pause you delay your response and in the delaying of the response you're not giving them what they want" — YouTube: askvinh, blXT3I2rMVo [00:00]

### D3.245 Your response to the first jab sets the pattern · `standard`

**Rule.** Don't be a doormat: absorb fair criticism but respond to ongoing disrespect assertively, because how you answer the first offence teaches what you accept.  
**Why it works.** Your response teaches the other person what you'll tolerate. Appeasing sacrifices authenticity and retaliating escalates; an assertive, respectful boundary leaves no room for misreading. Remembering you have options lets you speak up.  
**How.** When kindness stops working, state a clear boundary calmly, early.  
**Limits.** When you have actually erred, frustration may be warranted and accountability means absorbing it.  
**For a Staff Engineer.** If a peer belittles you in a design review, address it that day rather than letting it become normal.  
**Sources.** YouTube: JeffersonFisher ×2; The Next Conversation ×1 · evidence: assertion 2, anecdote 1 · situations: toxic-boss, conflict-with-peer, receiving-criticism

> "you can't stop them from saying it the first time, but you can stop them from saying it the second time. There's your power." — YouTube: JeffersonFisher, kvV0evOTgJI [09:05]

### D3.246 With people who dislike you, drop the snark and go neutral · `standard`

**Rule.** Cut sarcasm and passive-aggressive jabs with people you don't get along with; stick to the facts, and if you can't be warm, give short, flat, neutral replies.  
**Why it works.** A jab only makes you feel better for a moment and deepens their dislike, confirming their story about you. Neutral facts and clipped acknowledgements neither inflame nor invite, so they give the other person nothing to react to or use as proof.  
**How.** Stick to the facts of why you are there. If pleasantness is beyond you, reply briefly and neutrally ('Noted.', 'Okay, I'll update the doc').  
**Limits.** Neutral is the fallback; being genuinely pleasant is better when you can manage it.  
**For a Staff Engineer.** With a peer lead who resents your RFC, keep review comments factual and terse rather than witty; every barb becomes evidence in their story.  
**Sources.** YouTube: JeffersonFisher ×7 · evidence: assertion 7 · situations: conflict-with-peer, cross-team-alignment

> "These passive-aggressive comments, stop that. So, just empty out the passive-aggressive comments. They don't do anything." — YouTube: JeffersonFisher, h5OXKVZgknk [06:01]

### D3.247 Respond to the need behind provocation · `niche`

**Rule.** When someone judges, provokes or plays the victim, respond to what drives it, care, need for engagement, or the story, and pivot forward.  
**Why it works.** Judgment is often a poor substitute for care; provocateurs want engagement or relevance; agreeing or disagreeing with a victim narrative fuels it, while 'given that, what's your next step?' reveals whether they want progress.  
**How.** Name the value behind it; give attention another way; acknowledge neutrally and ask for next steps.  
**Limits.** If the remark is a real wound, or demands sour the relationship, go to a boundary instead.  
**For a Staff Engineer.** With a colleague who keeps complaining their team is always overlooked, acknowledge and ask what they want to propose.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: assertion 2, first-hand 1 · situations: conflict-with-peer, toxic-boss

> "rather than getting caught up trying to convince a victim that they're not a victim you're going to say well given that what are you going to do" — YouTube: JeffersonFisher, i_RmhDSzmqo [00:00]

### D3.248 Name the pull as a last resort · `niche`

**Rule.** When someone keeps trying to drag you off course, say so with words of direction ('I'm not getting pulled into that'), but only after slowing down and short neutral replies have failed.  
**Why it works.** Movement words (pull, push, step, go) show you can see the attempt to move you off the facts, which disarms it; a strong angry reaction signals their tactic was deliberate.  
**How.** First slow down and give short neutral replies; if the pulling continues, name it in directional language and return to the facts.  
**Limits.** It provokes a strong reaction, so keep it as a last resort.  
**For a Staff Engineer.** When an incident review keeps getting steered toward blaming your team, 'I'm not going to get pulled into who's at fault; let's stay on the timeline' resets the conversation.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: being-blamed, incident-postmortem, conflict-with-peer

> "use words of control. Use words of direction. You're walking, pushing, pulling, stepping, moving." — YouTube: JeffersonFisher, 5YM7jgC4Yjo [12:12]

### D3.249 When told to calm down, ask whose comfort it serves · `niche`

**Rule.** If someone tells you to calm down, keep your right to choose your response and ask whether they mean calm or quiet, and for you or for them.  
**Why it works.** 'Calm down' often means 'be quiet' or 'make me comfortable'; the question exposes that and shows they don't govern how you process things.  
**How.** Ask evenly: 'Do you mean calm, or quiet? Is that for me or for you?'  
**For a Staff Engineer.** If a manager tells you to calm down when you raise a legitimate risk, ask what they need from you, so the concern isn't dismissed as emotion.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: assertion 2 · situations: toxic-boss, pushback-from-senior

> "did you mean calm or did you mean quiet and other words did you want me to calm down or quiet down" — YouTube: JeffersonFisher, JiZUETde27Q [00:00]

## 11. Boundaries, manipulation and bad faith

_State limits once and as facts about yourself, back them with consequences, and with manipulators or chronically difficult people go short, slow and specific._

### D3.250 State it once; don't debate your boundary or your truth · `core`

**Rule.** When you have stated a boundary, a need or the truth, don't reopen it for negotiation, argue to convince, or rush to soften it; say it once and let silence follow.  
**Why it works.** A skilled arguer who gets you debating a boundary makes you doubt yourself and settle for a compromise you didn't want. Truthful people convey rather than persuade; the harder you push, the weaker your stance looks. Rushing to rescue the other person from your honesty undoes the statement.  
**How.** State it clearly once. If they rationalize or accuse, restate briefly without new justifications. After stating what you need, stay silent and let them respond.  
**For a Staff Engineer.** When you've said 'I can't take on this project this quarter' to a senior stakeholder, don't pile on justifications or walk it back under pressure; restate and wait.  
**Sources.** YouTube: NewelOfKnowledge ×2; YouTube: JeffersonFisher ×1 · evidence: assertion 3 · situations: saying-no, being-blamed, scope-negotiation, pushback-from-senior

> "people who tell the truth convey the truth they do not try to convince people of the truth that means the more you try to push the more you try to persuade the weaker your stance becomes" — YouTube: JeffersonFisher, Nf4eW0IZUEg [00:00]

### D3.251 Let a 'no' sit in silence · `standard`

**Rule.** After you say no, or hear a statement that makes no sense, go quiet and let the other person break the silence.  
**Why it works.** Filling the silence is an attempt to manage their feelings; silence lets them own the feeling, often prompts them to invite your view, and gives you time to think.  
**How.** State it, then stop talking.  
**For a Staff Engineer.** After declining a PM's last-minute scope addition, don't backpedal with 'but maybe…'; wait.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: theseriouscto ×1 · evidence: assertion 1, first-hand 1 · situations: saying-no, scope-negotiation

> "It is the ability to sit in the quiet and not fill it with trying to adjust, measure, suss out, did you meet or not meet their expectation and what can you do to make it feel better for them." — YouTube: JeffersonFisher, V3hvD_7FAK8 [06:05]

### D3.252 State a boundary as a short fact about yourself, then stop · `standard`

**Rule.** Phrase a boundary as what you do ('I don't respond to that volume', 'I'm going to stop this conversation here'), say it once calmly, and don't justify it.  
**Why it works.** You can't control what they say, only yourself; 'you can't' commands invite a contest over control, while 'I' statements describe your own threshold, which can't be argued with, and put the decision to respect it on them. Explanations invite debate and extra venting gives them the reaction they want.  
**How.** Use lines like 'I can't hear you when you interrupt me', 'I've said what I needed to say', 'let's take a break', and be done.  
**Limits.** No phrasing is free of consequence (the meeting may end); delivered aggressively it escalates.  
**For a Staff Engineer.** On a heated escalation call: 'I'll pick this up when we can talk at a normal volume; let's reconvene at 3', and nothing more.  
**Sources.** YouTube: JeffersonFisher ×5; Never Split the Difference ×1; The Next Conversation ×1 · evidence: assertion 6, first-hand 1 · situations: saying-no, being-interrupted, toxic-boss, conflict-with-peer, incident-postmortem

> "No, it's I don't care what you do. I'm letting you know what I do." — YouTube: JeffersonFisher, Nb38OZfDl_k [1:12:58]

### D3.253 Back a boundary with a stated consequence, and hold it · `standard`

**Rule.** When polite requests fail, state what you see, its impact, your request and what you'll do if it continues, then follow through when tested.  
**Why it works.** An if-then consequence turns a vague objection into a bright line and people usually correct themselves rather than cross it; describing your choices gives information instead of demanding reform. Limit-testing checks your flexibility, any wobble invites more, and not acting teaches them they can walk over you.  
**How.** Show grace first; restate what was agreed; then say the consequence calmly in situation terms ('if requests keep coming via DM, I'll route them to the queue') and act on it. When tested, name it and restate without explaining.  
**Limits.** Only when the boundary itself is reasonable; watch your tone on the sharper lines.  
**For a Staff Engineer.** If a peer keeps talking over you after you've asked to finish, 'Let's pick this up async if we can't take turns' is a consequence you can actually carry out.  
**Sources.** YouTube: JeffersonFisher ×6; YouTube: NewelOfKnowledge ×2; YouTube: askvinh ×1; Difficult Conversations ×1 · evidence: first-hand 5, assertion 4, anecdote 1 · situations: saying-no, scope-negotiation, being-interrupted, toxic-boss, meeting-facilitation, conflict-with-peer

> "An easy boundary to apply is when you tell somebody the consequence." — YouTube: JeffersonFisher, bo8zFMO6jsI [10:05]

### D3.254 Make respect the condition for continuing · `standard`

**Rule.** When someone yells or turns abusive, calmly name the behaviour, make continuing conditional on respect, offer a short pause or reset, and let them choose how to proceed.  
**Why it works.** Continuing while being abused rewards it. A clear condition with a defined choice shifts control back to you and puts responsibility for what happens next on them; a time-boxed pause gives a face-saving way to reset, and many people take it or apologize.  
**How.** Name the behaviour ('You're raising your voice'), point out that you are staying calm, state the condition ('I want to help, and I need us to talk respectfully'), offer a break or later time, and state one believable consequence if it continues.  
**Limits.** Stated with sarcasm, insults or piled-on threats it becomes intimidation and escalates; it works at work only when stated calmly.  
**For a Staff Engineer.** If a stakeholder starts shouting during an incident bridge, say you'll continue once the tone resets and propose a five-minute break, rather than absorbing it or shouting back.  
**Tensions.** YouTube: GPlusAnimation and YouTube: GPlusAnimation recommend stating a consequence; YouTube: GPlusAnimation and YouTube: GPlusAnimation warn that adding threats escalates rather than de-escalates.  
**Sources.** YouTube: GPlusAnimation ×10 · evidence: anecdote 10 · situations: team-crisis, incident-postmortem, pushback-from-senior, conflict-with-peer

> "Nah, you're not going to talk to me like that. Not if you want me to help you." — YouTube: GPlusAnimation, HMrBgYPcY0Q [02:01]

### D3.255 Escalate boundary responses gradually · `standard`

**Rule.** Start with gentle signals that let someone back down on their own, then a habit-based line ('I typically avoid this topic'), and move to a blunt no only if they keep pushing.  
**Why it works.** Most boundary crossings are unintentional, so gentle signals let people save face; phrasing it as your standing habit makes it about you, not them being wrong. Pushy people talk directly themselves, are rarely hurt by a blunt no, and repeat crossers keep trying unless shut down.  
**How.** Minor crossings: a blank look, a few seconds of silence or a shrug. Then 'I typically don't get into that'. Then 'No thank you, not interested' or 'I'm not going there'. For unethical requests, refuse bluntly without humour.  
**Limits.** Nonverbal signals only work for very minor issues; with pushy people or ethical lines go direct.  
**For a Staff Engineer.** When another team keeps casually dropping work on you, or a colleague probes about your comp, start light and move to 'No, that's not something we can take on'.  
**Sources.** YouTube: alexanderlyon ×5; YouTube: JeffersonFisher ×4; YouTube: GPlusAnimation ×1 · evidence: anecdote 5, assertion 5 · situations: saying-no, scope-negotiation, small-talk, networking

> "The first five tips are all assertive, but lean toward a little more gentle approach. They give the other person the opportunity to voluntarily back down without a direct rejection." — YouTube: alexanderlyon, EY8FeyXE2kk [01:00]

### D3.256 Set a limit, and announce resets as decisions · `standard`

**Rule.** When good-faith efforts keep meeting contempt, decide your limit and what you'll do when it's crossed; to reset a long-tolerated dynamic, announce it as a decision starting now.  
**Why it works.** Without a defined breaking point you tolerate disrespect indefinitely, and technique can't fix someone who refuses to engage. Action framing ('I've made a decision') signals a firm line, while apologetic references to the past sound weak and invite pushback.  
**How.** Define the line and the consequence in advance; pull back energy when it's crossed. Say 'I've decided that from now on...' rather than complaining about history.  
**For a Staff Engineer.** With a peer who repeatedly dismisses your team in reviews, decide that next time you'll take it to their manager, and say 'from now on I'll need X' rather than rehashing every past slight.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: anecdote 1, assertion 1 · situations: conflict-with-peer, toxic-boss, saying-no

> "I would begin with something like I've made a choice and that choice starts today or I've made a decision and that decision starts today." — YouTube: JeffersonFisher, OsZj5f-QMNE [01:00]

### D3.257 Don't reward bad behaviour; let consequences land · `standard`

**Rule.** Don't give in to bullying, threats or loud escalation to avoid hassle, don't respond in kind, and where appropriate let the natural consequence of their behaviour play out.  
**Why it works.** Rewarded behaviour gets repeated and breeds resentment; responding in kind confirms their belief that this is how everyone behaves. Requests to change provoke resistance, while natural consequences make the other person own it.  
**How.** Hold your position calmly, model the conduct you want, optionally state 'If you X, then Y', and stop covering for them.  
**Limits.** Giving in is fine when you're actually persuaded or care little; consequences can become an ultimatum.  
**For a Staff Engineer.** If a VP gets their way by escalating loudly, don't quietly reprioritise to avoid the noise; if a team keeps missing API deadlines, let the slip be visible rather than cover it.  
**Sources.** YouTube: NewelOfKnowledge ×2; Difficult Conversations ×1; Getting to Yes ×1 · evidence: assertion 3, anecdote 1 · situations: pushback-from-senior, toxic-boss, conflict-with-peer

> "If you give up and hand people what they want simply “to avoid the hassle,” you end up teaching them that behaving badly pays off, and you will soon see more of the same." — Difficult Conversations, 2. What if the other person really does have bad intentions

### D3.258 You are not responsible for their feelings · `standard`

**Rule.** Don't take on the job of managing other people's emotions; recognise 'you make me feel...' and emotional pressure as guilt levers, and let the person who created the discomfort own it.  
**Why it works.** Your action can trigger a feeling but their unmet need is the cause. Guilt trips and manipulation work by making their reaction feel like your fault and your job to fix; once you stop managing it there is nothing left to pull. Releasing control of their response keeps you respectful.  
**How.** Say what needs saying and let go of controlling the reaction. When someone blames you for their feelings, ask which specific action and which need sits behind it, and let them fill it in. When pressure is used to cross a line, name it directly and ask them to state the request explicitly; most retreat.  
**Limits.** Many people do this unconsciously and lack the awareness to reframe on request; don't assume their answers for them.  
**For a Staff Engineer.** When a stakeholder says 'you're making this really hard for me' to get you to drop a reliability requirement, acknowledge it, then restate the requirement and ask what specifically they need.  
**Sources.** YouTube: NewelOfKnowledge ×3; YouTube: alexanderlyon ×3; YouTube: JeffersonFisher ×1 · evidence: first-hand 3, assertion 3, anecdote 1 · situations: pushback-from-senior, saying-no, scope-negotiation, toxic-boss

> "I can do the same thing to two different people, but I will get two completely different reactions. Why? Because their needs are completely different." — YouTube: NewelOfKnowledge, iN8lxhAkIuA [46:36]

### D3.259 Slow manipulators down and demand specifics · `standard`

**Rule.** When you feel pushed by guilt, urgency, personal attacks or past favours, slow everything down, ask for specifics, stay calm, and name repeated emotional pressure.  
**Why it works.** Manipulators need fast pace and vagueness because speed stops you thinking. Urgent pushback when you ask for time is itself a red flag. They are prepared for anger, not composure, and want to look reasonable, so calm control exposes them. Engaging on their terms costs energy and rarely wins.  
**How.** Say 'I'll need a day to look at this', ask 'What exactly do you need, by when?', and name recycled crises or 'you're the only one who can help' when they override your limits. At work, minimize contact rather than trying to out-manage them.  
**For a Staff Engineer.** When someone demands you approve a risky production change 'right now or the launch fails', slow down and ask for the specific risk and rollback plan before agreeing.  
**Sources.** YouTube: JeffersonFisher ×5; YouTube: alexanderlyon ×1; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 4, assertion 3 · situations: deadline-pressure, saying-no, toxic-boss, pushback-from-senior

> "they want you to move fast. Fast. Because the faster you go, the less you're thinking about it." — YouTube: JeffersonFisher, wsUKa_aukQk [09:07]

### D3.260 With bad-faith people, go short, flat and neutral · `core`

**Rule.** With hostile, manipulative or self-centred people, stop trying to make them see your side: keep replies short, neutral and boring, don't over-explain or litigate history, and steer to next steps.  
**Why it works.** They pick one word, twist it and ignore the rest; they get the same control from your frustration as from your praise, so explaining better never produces insight and every emotional engagement feeds them. The past is where they reshape reality, while next steps are reachable. Firm, closed statements leave nothing to grab.  
**How.** Use brief acknowledgements ('Noted.', 'Okay.'), slower replies and more distance; trust your memory; ask 'What do we do from here?'. When you need movement, bring in a third party with formal authority.  
**Limits.** Rude or sarcastic delivery turns it into provocation; don't throw the 'narcissist' label at anyone who disagrees; avoidance is often impractical with a boss.  
**For a Staff Engineer.** With a peer lead who turns every review into a stage or twists every email, keep replies short and factual in writing and route decisions through the shared manager or architecture forum.  
**Sources.** YouTube: JeffersonFisher ×23 · evidence: first-hand 13, assertion 10 · situations: toxic-boss, conflict-with-peer, being-blamed

> "These are statements like noted. That's good to know. Thank you. Oh, interesting. I don't know. You hear a just flat as can be. You can't do anything with those." — YouTube: JeffersonFisher, FFWiaR9JEyI [06:01]

### D3.261 Limit exposure to chronically difficult people · `standard`

**Rule.** Treat consistent behaviour as the truth about someone, stop hoping they'll change, invest in repair only if they show ownership, and keep interactions limited in time and scope.  
**Why it works.** Chronic patterns predate you and you can't talk someone into emotional maturity; nobody changes a problem they don't believe they have. Drama-seekers want an immediate reaction and control, and arguments with people lacking empathy become endurance tests you lose.  
**How.** Delay reactions, stay noncommittal, keep interactions short, scoped and written, end unproductive arguments early, and decide whether you actually must keep working with them.  
**Limits.** Everyone has bad moments; only a repeated pattern counts.  
**For a Staff Engineer.** With a perpetually combative or manipulative staff engineer on another team, keep interactions structured and written instead of hoping each meeting will be different.  
**Sources.** YouTube: JeffersonFisher ×13; The Next Conversation: Argue Less, Talk More ×1 · evidence: assertion 9, first-hand 5 · situations: toxic-boss, conflict-with-peer

> "I want you to think shorter the better. This is not a marathon." — YouTube: JeffersonFisher, Gng8Xmraspk [1:24:51]

### D3.262 Say less when someone rewrites the facts · `core`

**Rule.** When someone denies or rewrites what happened, state your view in one short, calm line ('I remember it differently', 'That's what I heard') and repeat it instead of rebutting each claim.  
**Why it works.** People who rewrite events drop small falsehoods and get you to chase them; every explanation or rebuttal gives them new material to twist and shifts the topic from their behaviour to your reaction. A short, closed statement of your perception cannot be flipped, leaves them nothing to work with and keeps you anchored. Long disputes also make the false version seem more real.  
**How.** Pick one short phrase ('I remember things differently', 'That's what I heard', 'I see it differently') and say it slowly and calmly. Stop there: no 'because you said X and I said Y'. Don't call them a liar and don't ask 'then what did I say?'. Repeat the same line as new claims come; don't rehash the past.  
**Limits.** Save this for genuine denial of facts; the 'gaslighting' label is overused for ordinary disagreement and hurt feelings. Adding justification turns it into over-explaining and reopens the argument.  
**For a Staff Engineer.** When a peer later insists a decision in a design review went their way, don't relitigate the meeting point by point; say once 'I remember it differently', then move to the written record or the next step.  
**Sources.** YouTube: JeffersonFisher ×19 · evidence: assertion 12, first-hand 7 · situations: conflict-with-peer, being-blamed, toxic-boss

> "It's not ellipsies. It's not dot dot dot dot. It is I remember things differently and sticking with it. Not trying to move off, not trying to overexlain to justify." — YouTube: JeffersonFisher, 2C8MWCY31ZQ [13:08]

### D3.263 Recognise the signs of being gaslit · `standard`

**Rule.** Treat certain feelings as warning signs of gaslighting - regularly leaving talks confused, feeling guilty for raising problems, needing to write things down as proof - but don't call ordinary disagreement 'gaslighting'.  
**Why it works.** Gaslighting is a pattern of making you doubt your own memory and judgment; in a healthy conversation raising a problem doesn't make you the problem. Overusing the label turns a disagreement into an accusation and escalates conflict.  
**How.** Notice the pattern across conversations with one person, not a single disagreement. Reserve the term for deliberate, control-seeking attempts to make someone doubt their reality.  
**For a Staff Engineer.** If every 1:1 with a manager leaves you unsure what was agreed and apologising for raising a concern, that pattern is worth documenting and taking seriously.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: assertion 3 · situations: toxic-boss, 1on1-manager

> "If you continue to start to feel the need to write things down right after they happen because all of a sudden you don't trust yourself." — YouTube: JeffersonFisher, 2C8MWCY31ZQ [06:05]

### D3.264 Recognise blame-shifting and delegitimising moves · `standard`

**Rule.** Learn to spot conversational moves that make you the problem: shifting impact to intent, words to tone, accountability to your sensitivity; triangulating; labelling you 'crazy' or 'all in your head'; controlling, labelling or attacking.  
**Why it works.** Each move turns the problem you raised into a problem with you, so you defend yourself and the issue disappears. Bringing in a third party makes you doubt yourself. Labels delegitimise rather than debate. Forcing tactics destroy safety and shift the goal to winning.  
**How.** Name the shift when it happens and steer back to the original issue. Answer a label with a question about your legitimate aim ('Is it crazy to want to be heard?'). When told it's in your head, say that's yours to judge.  
**For a Staff Engineer.** If raising a missed handoff turns into a discussion of your tone in the retro, name it: 'we've moved from the handoff to my tone; can we finish the handoff first?'.  
**Sources.** YouTube: JeffersonFisher ×5; Crucial Conversations ×1 · evidence: assertion 6 · situations: being-blamed, toxic-boss, conflict-with-peer

> "So instead of it being about the impact of how it felt to you, it's now become about their intention of what they intended to do." — YouTube: JeffersonFisher, L6IgvgMeXQg [06:06]

### D3.265 Check whether you're the one rewriting reality · `standard`

**Rule.** Notice when you bend the truth to protect yourself, or when you always leave disagreements the winner while the other person ends up confused and apologising, and go back and own it.  
**Why it works.** Everyone gaslights a little to avoid exposure; it becomes damaging as a pattern, moves you further from the truth and undermines the other person's self-trust. When the outcome always favours you and their view is dismissed as irrational, you are shutting them down.  
**How.** Watch for always having to be right, never apologising, others doubting themselves after talking with you; when you see it, revisit and admit it plainly.  
**For a Staff Engineer.** In a postmortem, resist reframing 'I missed the alert' as 'the alert was ambiguous'; if juniors always fold after debating you, reopen a couple of those decisions.  
**Sources.** YouTube: JeffersonFisher ×4 · evidence: assertion 3, first-hand 1 · situations: incident-postmortem, design-review, being-blamed, giving-feedback

> "Everybody has been the gaslighter, whether they intentionally know it or not, because it's all that feeling of preservation, of defensiveness" — YouTube: JeffersonFisher, Qriu_on8__A [01:00]

### D3.266 Spot confusion used as an escape tactic · `niche`

**Rule.** Tell genuine confusion from tactical confusion by whether the person wants to learn; watch for circular talk, vague phrases and timelines, and reaching for the exit.  
**Why it works.** Genuinely confused people ask follow-ups to close the gap; weaponised confusion is a smoke screen to dodge accountability or exhaust you into giving up. Each sign avoids being pinned to a specific claim. Offering to slow right down and go at their pace removes the overwhelm excuse: someone really struggling accepts, someone using it tactically refuses anyway.  
**How.** When you hear 'I can't do this' or 'we've been over this', offer to go step by step at their speed and ask for specifics; notice whether they engage.  
**Limits.** Don't assume bad intent whenever someone is confused; real confusion is common, especially in hard conversations.  
**For a Staff Engineer.** When an owner keeps saying the incident action items are 'unclear' but never asks a clarifying question, offering to walk through them line by line separates real confusion from avoidance.  
**Sources.** YouTube: JeffersonFisher ×6 · evidence: first-hand 4, assertion 2 · situations: incident-postmortem, conflict-with-peer, giving-feedback

> "Number two, they like to use vague phrases, vague words, vague timelines." — YouTube: JeffersonFisher, mtlUjuFhvhI [05:03]

### D3.267 Use silence and repetition to let someone walk back a lie · `standard`

**Rule.** Instead of calling someone a liar, slow down, let a long silence follow the doubtful claim, repeat it back, and give them a way to correct themselves.  
**Why it works.** Direct accusations make people double down and damage your credibility. Honest people tolerate silence; people shading the truth feel they must fill it, over-explain, patch the story or walk it back. A denial tries to hand the spotlight back to you; not responding keeps it on them. Signs to notice include absolutes like 'never', wordiness, complex sentences and distancing third-person language.  
**How.** After the claim, stay quiet 10-15 seconds, then repeat it back neutrally. If you have the facts, offer the true fact after the pause so they can retreat to it safely. After a strong statement, hold the silence rather than answering their denial.  
**For a Staff Engineer.** When someone claims 'we never got that requirement', a quiet pause and 'you never got it?' often produces 'well, it was in the doc but not flagged', without a public accusation.  
**Sources.** YouTube: JeffersonFisher ×7; YouTube: askvinh ×2; The Next Conversation ×1; Never Split the Difference ×1 · evidence: first-hand 8, assertion 2, research 1 · situations: incident-postmortem, being-blamed, conflict-with-peer

> "I can still be respectful and give him just a chance to walk off the plank." — YouTube: JeffersonFisher, bPORyWPqtTA [10:07]

### D3.268 Delay when you suspect a lie · `standard`

**Rule.** When you suspect someone is telling you something false, don't react on the spot; say you need to come back to the conversation.  
**Why it works.** Lies depend on quick acceptance. Truthful people are fine with you taking time; someone lying wants an immediate reaction and hates delay because it signals you're not buying it and may check the facts, so they often overreact or rebuild the story. Arguing keeps you engaged so they can steer.  
**How.** Pause, repeat their answer back slowly, and say 'I need to come back to this.' Then check the facts.  
**For a Staff Engineer.** When a vendor or another team gives a too-neat explanation for a missed SLA, deferring ('let me look at the data and come back') beats arguing in the meeting.  
**Sources.** YouTube: JeffersonFisher ×4 · evidence: first-hand 4 · situations: incident-postmortem, cross-team-alignment, being-blamed

> "When you say I need to come back to this conversation or I need to think about this, it's delaying it." — YouTube: JeffersonFisher, bPORyWPqtTA [04:03]

### D3.269 Probe a doubtful story without accusing · `standard`

**Rule.** When something seems untrue or contradictory, describe what you see and ask an open question ('Something feels off; what am I missing?') rather than calling it a lie.  
**Why it works.** Direct accusations make people double down and put your interpretation up for contradiction; an open question gives them rope to clarify or expose the inconsistency themselves. A truthful person engages and works through it with you; someone lying tends to spiral, attack or deflect, which is itself a signal.  
**How.** Say neutrally 'Something feels off here, help me understand how these fit together' and observe whether they engage or escalate.  
**For a Staff Engineer.** In a postmortem where the timeline doesn't add up, 'something feels off about the 14:05 to 14:40 gap; what am I missing?' invites correction without accusing anyone.  
**Sources.** YouTube: JeffersonFisher ×6 · evidence: assertion 3, first-hand 3 · situations: incident-postmortem, being-blamed, cross-team-alignment, conflict-with-peer, 1on1-manager

> "People who are telling the truth have no problem talking with you through it." — YouTube: JeffersonFisher, bPORyWPqtTA [05:04]

### D3.270 A sudden defensive spike, not over-explaining, is the warning sign · `niche`

**Rule.** Treat an outsized jump to defensiveness after a mild challenge as the warning sign of deception, not long explanations.  
**Why it works.** Over-explaining is often a personality or neurodivergent trait; jumping from calm to attacking when a fact is gently questioned doesn't match the conversation level and suggests something is being hidden.  
**How.** Gently question a fact and watch for disproportion rather than verbosity.  
**Limits.** Not one-size-fits-all; elaboration alone indicates nothing.  
**For a Staff Engineer.** In an incident review, someone who over-explains is usually just thorough; a sudden hostile reaction to a gentle question is worth probing further.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: assertion 2, first-hand 1 · situations: incident-postmortem, interview, hiring

> "The key, the indicator that I like to see or that I look for is a big overreaction where we might be talking at a level three." — YouTube: JeffersonFisher, bPORyWPqtTA [01:01]

### D3.271 You can't read lies from body language · `standard`

**Rule.** Don't judge deception from nonverbal cues or eye direction; if you must assess credibility, look at contradictions and difficulty answering.  
**Why it works.** Meta-analyses show deception judgments are about 54% accurate and most popular 'tells' have no relationship to lying; eye-direction claims are debunked. Self-contradiction and verbal uncertainty are the strongest, still weak, cues.  
**How.** Focus on content and consistency, and treat any cue as a reason to ask more.  
**Limits.** Even content cues are weak; anxiety and confusion produce them too.  
**For a Staff Engineer.** In an incident review, don't read a nervous engineer's fidgeting as evasion; check the timeline.  
**Sources.** YouTube: alexanderlyon ×3 · evidence: research 3 · situations: incident-postmortem, interview

> "The nonverbal cues to deceit, that is body language, discovered to date are faint and unreliable, and people are unreliable lie catchers when they pay attention to human behavior." — YouTube: alexanderlyon, AAS_PpgypE0 [03:04]

### D3.272 Pin down facts with short statements · `niche`

**Rule.** To nail down facts with an evasive person, use short declarative statements they can confirm and calmly restate when they ramble.  
**Why it works.** Long 'isn't it true' questions invite evasion; short statements lock in one fact at a time.  
**How.** State one fact; wait for confirmation; repeat it if they wander.  
**Limits.** With people close to you, it reads as cross-examination and gets resented.  
**For a Staff Engineer.** In a postmortem with a defensive owner: 'The alert fired at 2:10.' 'The page was acked at 2:40.' — one fact at a time.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: first-hand 3 · situations: incident-postmortem, being-blamed, conflict-with-peer

> "the best cross- examination aren't questions they're very short statements" — YouTube: JeffersonFisher, hwV1n0DqBio [12:07]

### D3.273 Answer stonewalling once, then stop chasing · `standard`

**Rule.** When someone stonewalls you, say once - briefly - that you see the silence and what you'll do or when you expect to hear back, then get on with your day.  
**Why it works.** Chasing rewards silence as a tactic and pushes them further away; the silent person wants you anxious. A label without a demand for a reply shows composure and takes back control.  
**How.** Name the behaviour and state your own next step or a time expectation; avoid 'you' framing. Don't flood follow-ups.  
**Limits.** Don't phrase it as 'your silence is making me leave', which hands them control.  
**For a Staff Engineer.** If a dependency team ignores your requests, one clear message with a date ('I'll escalate Friday if I don't hear back') beats ten nudges.  
**Sources.** YouTube: JeffersonFisher ×5 · evidence: assertion 5 · situations: cross-team-alignment, conflict-with-peer

> "One would be calling labeling what's happening. Two, you're going to be describing what you are going to be doing." — YouTube: JeffersonFisher, jWSn4mkON-Q [06:03]

### D3.274 Meet intrusive questions with a pause or a question back · `standard`

**Rule.** Don't justify yourself to an intrusive or judgmental question: hold a pause, ask what prompted it, then close the topic lightly without over-explaining.  
**Why it works.** Intrusive questions usually come from the asker's fear or need for control; a question back works like a mirror, so they realise they have no real reason or reveal an innocent one. Justification invites debate; marking the line early and lightly beats late, intense pushback that can be spun against you.  
**How.** Hold a few seconds of silence or ask 'What makes you ask?' / 'Is that relevant?', then 'I appreciate you looking out for me; I've got it handled.'  
**Limits.** Some people ask innocently; a hard dismissal is wrong with close relationships; escalating nonverbals read as intense.  
**For a Staff Engineer.** When an executive asks 'Are you sure your team can handle this?', 'What's prompting the question?' surfaces the real worry so you can address it.  
**Sources.** YouTube: JeffersonFisher ×10; YouTube: alexanderlyon ×2 · evidence: assertion 7, first-hand 3, anecdote 2 · situations: pushback-from-senior, small-talk, interview, skip-level, 1on1-manager, networking

> "So, one, recognize where it's coming from rather than taking it super personally." — YouTube: JeffersonFisher, jIadeJAu5Rg [22:19]

### D3.275 Shut down intrusive questions flatly · `niche`

**Rule.** Turn down intrusive or pushy questions with short, firm statements, and make people own questions they attribute to 'people'.  
**Why it works.** Hedging sounds open to persuasion and invites more probing; a flat statement closes the topic. Attributing a question to unnamed others is a deflection; naming it as theirs removes the cover.  
**How.** 'I don't share that.' / 'Is that your question?'  
**For a Staff Engineer.** When someone asks about your comp or promo status 'because people are wondering', 'Is that something you want to know?' ends it.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: alexanderlyon ×1 · evidence: assertion 1, anecdote 1 · situations: saying-no, small-talk

> "I want you to take very assertive statements of I don't talk about that. That's not something I share." — YouTube: JeffersonFisher, yOsRzm4CVbQ [11:11]

### D3.276 Deflect lightly to keep the relationship · `niche`

**Rule.** Answer unsolicited advice or mildly intrusive questions with a light, short acknowledgement that keeps the decision yours.  
**Why it works.** A quick thanks or friendly deflection ends the exchange without a fight; an I-statement marks where their input ends.  
**How.** Say 'thanks, I'll think about it' or deflect with humour; save hard shutdowns for those who've earned it.  
**Limits.** A harsh brush-off damages relationships with people whose interest is genuine; truly offensive questions need a firmer label.  
**For a Staff Engineer.** When a peer offers unsolicited advice on your promo case, thank them and move on rather than debating.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: first-hand 2, assertion 1 · situations: saying-no, conflict-with-peer, small-talk

> "As long as you have it as an I statement, you're saying, yep, this is this is where you stop and I begin." — YouTube: JeffersonFisher, SoWpjhnrVLM [03:01]

### D3.277 Redirect an unwanted topic instead of confronting it · `niche`

**Rule.** Steer away from a repetitive, draining or baiting topic by genuinely turning the conversation to the other person or to a related, safer angle.  
**Why it works.** Everyone likes to talk about themselves, so a sincere turn toward them shifts the topic without anyone feeling shut down; a subtle shift (future instead of past) avoids confrontation. In meetings, redirecting through someone else's voice avoids the leader shutting a person down.  
**How.** Say 'I'd rather hear about you' or move to the forward-looking version of the question. To refocus a drifting meeting, call on a participant who is usually on point with a question framed around the priority topic.  
**Limits.** It must be genuine - a transparent dodge won't land; overused in meetings it becomes obvious; if the person keeps pushing, state the boundary explicitly.  
**For a Staff Engineer.** When a meeting keeps relitigating last quarter's outage, asking the on-call lead 'What would prevent this next quarter?' moves it forward without shutting anyone down.  
**Sources.** YouTube: JeffersonFisher ×4; YouTube: alexanderlyon ×2 · evidence: first-hand 5, anecdote 1 · situations: meeting-facilitation, small-talk

> "Nobody gets mad. Say me. Nobody gets upset if you want to move the conversation about them." — YouTube: JeffersonFisher, Y-WLP_NnD3I [25:14]

## 12. When you're blamed, questioned or criticised

_Answer hostile questions briefly and on your terms, correct false claims with facts, and treat criticism as information to make specific._

### D3.278 Under hostile questioning, answer only the question, briefly · `core`

**Rule.** In a hostile or high-stakes exchange, give the shortest answer that fully answers the exact question asked, and nothing more.  
**Why it works.** Every extra sentence is a menu of new topics the other side can pick apart, twist or turn into follow-up questions; people seize one fragment and ignore the rest, and padding makes listeners fill gaps with their own assumptions. Matching the questioner's speed makes you think less and step into their framing. Over-sized replies also expose bigger grievances and escalate a routine exchange.  
**How.** Breathe or pause before each answer; answer only what was asked; let the questioner draw information out of you instead of anticipating the next question; don't argue or get on a soapbox; say 'I don't recall' rather than guess. Keep the response in proportion to the question.  
**Limits.** Overkill in ordinary low-stakes conversation; concise is not the same as curt, and one-word replies land badly in close relationships.  
**For a Staff Engineer.** When a senior leader grills you in a postmortem or design review, answer the precise question in a sentence and stop, instead of volunteering a defensive timeline.  
**Sources.** YouTube: JeffersonFisher ×17 · evidence: first-hand 16, assertion 1 · situations: pushback-from-senior, incident-postmortem, being-blamed, design-review

> "The shorter the answer, the stronger, more clear it is." — YouTube: JeffersonFisher, XgEkwwRZHqE [1:19:06]

### D3.279 Don't step into a loaded question's frame · `standard`

**Rule.** When a question feels like a trap, look at where it's trying to take you; delay it, turn it back, or refuse its framing instead of answering immediately or answering the question you expect next.  
**Why it works.** Hostile questioners want rapid-fire answers so you step into their framing; turning the question back shows whether they had an agenda, and refusing the frame, as lawyers train witnesses to do, avoids being boxed in.  
**How.** Slow down, ask yourself what the question is building toward, then say 'Let me think about that' or answer the question you'd accept rather than the loaded version.  
**Limits.** Treating ordinary friendly questions as traps is projection.  
**For a Staff Engineer.** Asked 'So you didn't test this at all?' or 'So the platform team failed?', answer 'We lacked a load test; here's the fix' without accepting the blame frame.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: first-hand 3 · situations: pushback-from-senior, being-blamed, incident-postmortem, exec-update

> "Don't look at the surface of the question. Look at the intent behind it. Where are they trying to take you?" — YouTube: JeffersonFisher, l-yx1ewCwkU [17:19]

### D3.280 Name the false binary · `niche`

**Rule.** When someone corners you with a yes/no question that isn't black and white, say it can't be answered that way and offer to explain.  
**Why it works.** Cornering with binary questions is a control tactic; naming the false binary avoids being trapped into an inaccurate answer without appearing evasive.  
**How.** Say 'That's not a yes-or-no question; let me explain' and then give the short explanation.  
**For a Staff Engineer.** When an exec asks in a postmortem 'So was this your team's fault, yes or no?', say it isn't a yes/no question and give the two-sentence causal picture.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: first-hand 3 · situations: pushback-from-senior, being-blamed, incident-postmortem

> "I can't answer that question in a yes or a no." — YouTube: JeffersonFisher, bPORyWPqtTA [13:08]

### D3.281 Handle hostile questions on your terms · `standard`

**Rule.** Facing a hostile or loaded question or public pushback, acknowledge briefly, agree with the true part, avoid repeating their loaded words, and fold their point into your case; answer sincere questions straight.  
**Why it works.** A question's built-in framing sets the terms and repeating loaded words puts their frame in your mouth. Agreeing with the true part removes the sting; refusing outright looks like hiding; acknowledging lowers the temperature while anger gives hostile questioners a target. A stock 'good question' sounds insincere.  
**How.** Say 'Cost is a fair concern; here's what it buys' or 'Yes, the launch slipped, and that's on us; what it bought us was...', or ask 'What's prompting the question?'. Prepare answers to likely attacks and vary acknowledgements.  
**Limits.** An irrelevant counter-question fails; don't use acknowledgement to brush off legitimate costs.  
**For a Staff Engineer.** When an exec asks 'Why is your team always late?', agree one milestone slipped, limit it, and state the delivery record without repeating 'always'.  
**Sources.** YouTube: alexanderlyon ×4; An Elegant Puzzle ×1; YouTube: NewelOfKnowledge ×1; YouTube: JeffSu ×1; The 48 Laws of Power ×1; YouTube: askvinh ×1 · evidence: assertion 4, first-hand 2, anecdote 2, research 1 · situations: exec-update, pushback-from-senior, presenting, being-interrupted, interview

> "If someone asks a very difficult or challenging question, reframe it into one that you’re comfortable answering. Don’t accept a question’s implicit framing, but instead take the opportunity to frame it yourself." — An Elegant Puzzle, 3.10 The briefest of media trainings

### D3.282 Hear a pointed question as a question · `standard`

**Rule.** Don't hear a probing or pointed question - or a challenge - as an attack on your worth; answer it plainly and engage with it.  
**Why it works.** Insecure listeners hear questions as accusations of deficiency, over-justify or snap back, and lose sight of why they're there. Dodging a challenge signals defensiveness, while engaging can turn it into material and connection.  
**How.** Answer the question asked, without defending your identity. Get curious about interruptions and challenges rather than rushing past them.  
**For a Staff Engineer.** When an exec asks 'Why is this taking so long?' in a review, a plain answer about the critical path beats a defensive list of how hard your team works.  
**Sources.** YouTube: JeffersonFisher ×3; Think Faster, Talk Smarter ×1 · evidence: first-hand 3, anecdote 1 · situations: exec-update, pushback-from-senior, presenting

> "Soon as you get there, that that means you've now taken my questions as a sense of a threat to your identity. And right there, you're going to crumble under pressure." — YouTube: JeffersonFisher, O0OvBLPrTjs [09:08]

### D3.283 Correct false claims immediately; silence reads as agreement · `standard`

**Rule.** When someone mischaracterises you, your work or a colleague, correct the premise right away and briefly, including every inaccurate point, instead of answering inside their framing.  
**Why it works.** An inaccurate framing left standing becomes the basis of the discussion; refuting one of three claims implies you concede the other two, and a leader silently listening to criticism of a colleague spreads the 'boss agrees' message.  
**How.** Say 'That's not quite right: the change was X', then answer. If criticism of someone's competence is news to you, say you don't agree and reassess yourself.  
**Limits.** Intense delivery only works for high-status people in one-off exchanges; at work keep it composed.  
**For a Staff Engineer.** If someone in a staff meeting claims your service caused three incidents and only one is true, correct all three, briefly, before discussing remediation.  
**Sources.** YouTube: alexanderlyon ×2; The Hard Thing About Hard Things ×1 · evidence: assertion 1, first-hand 1, anecdote 1 · situations: being-blamed, pushback-from-senior, exec-update, incident-postmortem

> "if you're debating somebody and they make three points and you only disagree and refute their first point, the assumption is that you must agree with points two and three by default." — YouTube: alexanderlyon, Nm_VZEx3xqs [04:00]

### D3.284 When blamed for an upstream problem, redirect with data · `standard`

**Rule.** When blamed for a delay or bad metric caused elsewhere, calmly name the actual source, show numbers for the systemic cause, and send the person there.  
**Why it works.** Accepting misdirected blame trains people to treat you as the default scapegoat; individual behaviour often adapts rationally to broken incentives upstream, so naming the systemic cause moves the conversation to the real lever.  
**How.** Bring concrete counts of what happens downstream and ask that the upstream part be fixed first.  
**Limits.** Stated as a flat refusal to change ('I'm not changing until they do') it reads as defiance or insubordination.  
**For a Staff Engineer.** If your team is blamed for slow deploys, show that 70% of wait time is in another team's approval queue and propose fixing that.  
**Sources.** YouTube: GPlusAnimation ×5 · evidence: anecdote 4, assertion 1 · situations: being-blamed, incident-postmortem

> "out of the last 20 calls that I've transferred to Escalations in the past month, 15 have gotten their fees waved after I followed policy and said no." — YouTube: GPlusAnimation, JQrOkNAjcXs [00:02]

### D3.285 Keep receipts and answer unfair blame with facts only · `standard`

**Rule.** Keep timestamped proof of handoffs so that when you're blamed you can show the record, and answer with the facts that settle it - no sarcasm.  
**Why it works.** Blame flows downhill to whoever has no proof; a timestamp turns word-against-word into a fact the room can see. Adding condescension gives the other side a pretext ('your attitude') and moves attention from facts to tone.  
**How.** Save sent emails and read receipts; correct a false claim promptly with the record, then stop.  
**Limits.** Correcting a senior person in public, even with proof, can make them defensive, dig in or escalate.  
**For a Staff Engineer.** When a director says your team never sent the migration plan, linking the dated doc and the ack in the channel ends it - but consider doing it in a DM first.  
**Sources.** YouTube: GPlusAnimation ×5; YouTube: JeffersonFisher ×1 · evidence: anecdote 4, assertion 2 · situations: being-blamed, toxic-boss

> "Yes. Um, so what I was going to share my screen and show is that I sent that email 2 days ago and you opened it and you read it because I have the read receipt." — YouTube: GPlusAnimation, tpQf7BhgmuY [02:00]

### D3.286 Answer impatience and blame with transparency · `standard`

**Rule.** When a stressed leader or stakeholder blames you for slowness, restate the facts calmly, show empathy, and keep them informed about what's happening and why.  
**Why it works.** Such blame usually comes from pressure, not reason; slowness reads as resistance when people can't see progress, and nagging comes from not knowing status. Empathy and visible steps redirect energy from blame to action.  
**How.** Give honest regular updates; add them to your update list; offer other help.  
**Limits.** Blame under stress can't always be avoided.  
**For a Staff Engineer.** When a VP complains the platform migration is slow, send a short weekly status with what's done, what's next and why.  
**Sources.** The Manager's Path ×2; The Software Engineer's Guidebook ×1 · evidence: assertion 3 · situations: being-blamed, exec-update, deadline-pressure

> "Showing some empathy for the person providing pressure and being willing to help out in other ways can go a long way to shifting focus from blame to action." — The Manager's Path, Setting Expectations and Delivering on Schedule

### D3.287 When blamed, ask for their solution · `niche`

**Rule.** When leadership says you or your group are the problem, or announces something that contradicts past messaging, ask clarifying questions and ask for their concrete solution.  
**Why it works.** Blame with no plan attached falls apart once someone asks for the plan; questions are harder to dismiss than objections and move the burden back to the person making the claim.  
**How.** Ask calmly what specifically should change and what they propose. Point out the contradiction through questions rather than statements.  
**Limits.** Leaders may switch to broader accusations or label you as refusing accountability and shut down questions.  
**For a Staff Engineer.** When an exec blames 'platform' for slow delivery in a review, ask which change they'd like to see first; it turns a vague charge into a concrete discussion.  
**Sources.** YouTube: GPlusAnimation ×2 · evidence: anecdote 2 · situations: being-blamed, pushback-from-senior

> "So, I'm just I'm not hearing a solution from you. We're just hearing that we're the problem again" — YouTube: GPlusAnimation, sw7ulktJMcg [02:02]

### D3.288 Own a challenged decision with the context of the time · `standard`

**Rule.** When asked 'Why did you do it like that?', state that it was your call and anchor it in the information and constraints that existed then, without apology or a long defence.  
**Why it works.** The question is often an accusation dressed as a question; apologising or over-explaining concedes it. The context of a past decision can't be recreated, so naming it exposes criticism that relies on hindsight nobody had.  
**How.** Answer 'That was my call, given what we knew at the time: X and Y', restating the requirements, constraints and options.  
**Limits.** A blunt 'Because that's what I wanted' lands very differently depending on who says it.  
**For a Staff Engineer.** In a postmortem when someone asks why you chose that database or eventual consistency, walk through the load data and constraints of the time.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: assertion 3 · situations: incident-postmortem, being-blamed, pushback-from-senior, design-review

> "So in other words, it can't be replicated. That environment of what it was isn't now." — YouTube: JeffersonFisher, _J3e4DMuyuM [22:19]

### D3.289 Judge decisions separately from outcomes · `standard`

**Rule.** Evaluate calls by what was known at the time, not by how they turned out, including when a call you opposed goes wrong.  
**Why it works.** Work is poker, not chess: good decisions can have bad outcomes. Rubbing it in damages the relationship; a blameless look preserves it.  
**How.** Close the loop by asking whether it was the right call given what was known and what to learn. Frame your own mistakes the same way.  
**For a Staff Engineer.** When the database choice you argued against causes an outage, run the retro on the decision process rather than saying 'I told you so'.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: assertion 2 · situations: incident-postmortem, design-review

> "We're not playing chess where everything is out on the board it's more like we're playing poker and there's some things that we see and some things that we don't see." — YouTube: ALifeEngineered, QbFgSk70Or0 [24:20]

### D3.290 Run blameless reviews: take punishment off the table · `standard`

**Rule.** Run postmortems as learning reviews that ask why the system let the failure through, and to learn what really happened, remove the threat of punishment for honest mistakes and take some blame yourself first.  
**Why it works.** Once punishment is possible people hide errors and information stops flowing; incidents usually come from several aligned gaps. When someone, especially the leader, absorbs the hit first, discussing causes no longer feels dangerous, and examining conditions reveals fixable patterns.  
**How.** Look for all contributing gaps and have each team fix its part; protect reporters unless careless or reckless; open by owning your part; write the review even when busy.  
**Limits.** The process can decay into punishment or box-ticking.  
**For a Staff Engineer.** Opening a postmortem with 'the review process I designed missed this' makes it safe for the on-call engineer to describe what happened, and the review can justify the re-architecture.  
**Sources.** YouTube: ALifeEngineered ×2; The Manager's Path ×1; The Software Engineer's Guidebook ×1; Difficult Conversations ×1; Radical Candor ×1; YouTube: askvinh ×1 · evidence: assertion 3, anecdote 3, first-hand 1 · situations: incident-postmortem, team-crisis

> "But rather than directly or indirectly pinning blame on one person, go deeper and look into why systems allowed those changes to happen without feedback." — The Software Engineer's Guidebook, 6. INCIDENT MANAGEMENT

### D3.291 Public accusation, public correction · `niche`

**Rule.** If someone criticises or blames you in front of a group, insist the rest of that accountability conversation, including others' part and any correction, happens in the same venue.  
**Why it works.** A public accusation leaves a public impression that a private 'never mind' doesn't undo. Moving only the inconvenient part 'offline' once the fault shifts to a favoured person is a status double standard that leaves the audience with the blame and none of the facts.  
**How.** On the spot, name the double standard and propose a rule: start such topics privately, or finish them publicly. Ask for the correction to reach the same group.  
**Limits.** Pushing hard in front of the group can embarrass an already defensive manager and strain the relationship.  
**For a Staff Engineer.** If a director questions your team's slip in the all-hands but takes the partner team's root cause 'offline', ask that the root-cause summary go to the same audience.  
**Sources.** YouTube: GPlusAnimation ×6 · evidence: anecdote 5, assertion 1 · situations: being-blamed, credit-stolen, incident-postmortem, toxic-boss

> "For future references, if you ever want to ask me about something that you think I haven't done, either start with it offline or we're having the whole conversation online with everyone else that you decided to bring it up in front of." — YouTube: GPlusAnimation, blsgGUc8Xms [01:00]

### D3.292 Point out double standards with their own rule · `niche`

**Rule.** Expose a double standard by asking for the same treatment the other side applied to you, quoting their own earlier stance.  
**Why it works.** An argument from consistency is hard to rebut without admitting the rules are lopsided; they already accepted the precedent.  
**How.** Calmly state: 'When it went the other way, the rule was X; I'm asking for the same.'  
**Limits.** Going too far (self-help, stunts) undermines the point.  
**For a Staff Engineer.** If your team was told to wait a quarter for headcount after their slip, you can cite that when another team asks you to drop everything for their late deliverable.  
**Sources.** YouTube: GPlusAnimation ×3 · evidence: anecdote 2, assertion 1 · situations: scope-negotiation, saying-no, cross-team-alignment

> "You wanted me to wait till my next paycheck when you underpaid me. So, why doesn't the same apply?" — YouTube: GPlusAnimation, qHcdUXzw5kE [00:02]

### D3.293 Correct credit theft privately · `standard`

**Rule.** If someone takes credit for your idea in front of the boss, don't fight it on the spot; raise it privately with a 'did you mean to...?' question and ask them to fix it.  
**Why it works.** Claiming it in the moment makes you look needy; a private, face-saving question lets them say they forgot and makes giving credit back easy.  
**How.** Wait; ask privately and non-accusingly; request they correct the record.  
**For a Staff Engineer.** If a peer presents your design to the director as theirs, ask them afterwards to credit you in the follow-up note.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: assertion 2 · situations: credit-stolen, conflict-with-peer

> "I wouldn't do it right then and there and go uhuh that's my idea in front of the boss. Then that makes you look needy." — YouTube: JeffersonFisher, Ov_coMj1DuQ [1:03:43]

### D3.294 Turn vague criticism into specifics · `standard`

**Rule.** When feedback or a claim about you is vague or harshly worded, get curious and ask for a concrete example, the impact and what better would look like, instead of arguing with the wording or inventing a worst case.  
**Why it works.** Most bad feedback is bad because it is vague: it gives enough to feel bad but not enough to improve, so people turn 'it's not good' into 'I'm not good'. Probing makes it actionable; asking 'specifically or generally?' then for specifics surfaces concrete details and exposes claims that can't be backed.  
**How.** Preface with 'I want to understand', ask for a specific example, impact and suggestion; translate harsh words into what they mean; then apply what's valid, explain context if you disagree, and move on if it's wrong.  
**Limits.** Framed like a lawyer's cross-examination it reads as an attack.  
**For a Staff Engineer.** When a director says your RFC 'lacks strategic thinking' or someone says 'your team is always late', ask which section or which deliveries specifically.  
**Sources.** The Software Engineer's Guidebook ×2; YouTube: theseriouscto ×2; YouTube: JeffersonFisher ×2; Crucial Conversations ×1; YouTube: NewelOfKnowledge ×1; YouTube: askvinh ×1 · evidence: assertion 5, first-hand 4 · situations: receiving-criticism, 1on1-manager, calibration, being-blamed, design-review

> "Most low-quality feedback is such because it’s vague." — The Software Engineer's Guidebook, Chapter 2: Owning Your Career — 4. Ask and give feedback

### D3.295 Don't accept anonymous, unspecific criticism · `standard`

**Rule.** When told 'people say you're X' with no situation or source, ask for the specific incident; without one, decline to act on it and offer a proper forum.  
**Why it works.** You can't fix behaviour you can't identify, and feedback with no who and no what can't be checked or answered; it may come from a grudge. Asking for specifics either makes it usable or shows it is gossip.  
**How.** Ask calmly for the concrete situation. If none can be given, say you can't act on it, and suggest resolving it with everyone present or through HR if it is serious.  
**Limits.** Pushing for the accuser's identity or 'my right to face my accuser' can look defensive and confirm a 'combative' label; often the incident is enough without the name.  
**For a Staff Engineer.** If your manager relays 'some folks find you abrasive in reviews', ask for one review and moment so you can look at it, rather than accepting a label you can't act on in your promo packet.  
**Sources.** YouTube: GPlusAnimation ×5 · evidence: anecdote 5 · situations: receiving-criticism, 1on1-manager, calibration, toxic-boss

> "Well, I can't fix a problem that I don't know is happening." — YouTube: GPlusAnimation, 0a-kxxp1dig [07:08]

### D3.296 Receive tough feedback in stages · `standard`

**Rule.** When criticised, collect yourself first, separate taking feedback in from evaluating it, and do not let one criticism stand for everything you know about yourself.  
**Why it works.** Securing your own safety turns feedback from an audit of your worth into information. Taking time to respond restores control and safety. Exaggeration treats the latest feedback as the only data and forgets the other side of the ledger.  
**How.** Collect yourself, understand, recover, then engage. Take it in, ask for time, sort it later. Set the criticism against the rest of the evidence.  
**For a Staff Engineer.** When a calibration outcome stings, say 'Let me digest this and come back with questions' instead of arguing in the 1:1.  
**Sources.** Crucial Conversations ×2; Difficult Conversations ×1 · evidence: anecdote 2, assertion 1 · situations: receiving-criticism, calibration, 1on1-manager

> "Feelings of control bring feelings of safety." — Crucial Conversations, THE FEEDBACK CURE

### D3.297 Treat criticism as information · `standard`

**Rule.** When you get criticism or a complaint, thank the person, resist defensiveness and look for something useful even if it's badly delivered.  
**Why it works.** Thanks disarms the complainer and conceding small points invites fairness; openness to feedback is noticed and valued.  
**How.** Thank them; extract what's useful; concede small points generously.  
**For a Staff Engineer.** When a peer team complains about your API docs, thank them and ask what tripped them up.  
**Sources.** YouTube: alexanderlyon ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: assertion 1, anecdote 1 · situations: receiving-criticism, cross-team-alignment

> "if you can learn to be open to feedback and find something helpful in it, others will count it as a valuable communication skill." — YouTube: alexanderlyon, xQfYiHbAjJo [04:00]

### D3.298 Don't apologise for what you didn't do · `standard`

**Rule.** Apologise only when you did something wrong, not just because someone is upset; acknowledge you heard them without accepting blame.  
**Why it works.** False-guilt apologies cheapen real ones, concede fault you don't have, and teach a blaming person that accusations work, so the pattern escalates.  
**How.** Say 'I hear that this was frustrating' rather than 'I'm sorry' when it wasn't your doing.  
**For a Staff Engineer.** When a stakeholder blames you for another team's slip, acknowledge the impact without taking ownership of it.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: alexanderlyon ×1 · evidence: assertion 2 · situations: being-blamed, saying-no

> "number one, I need you to stop apologizing for things that you didn't cause. Stop apologizing for things that aren't your fault." — YouTube: JeffersonFisher, _J3e4DMuyuM [03:04]

## 13. Apologise, repair and close the loop

_Own your part quickly and specifically, follow through, handle non-apologies, repair broken relationships and end hard conversations with commitments._

### D3.299 Apologise in three parts: own it, acknowledge impact, commit to a fix · `core`

**Rule.** When you are at fault, say 'I'm sorry that I...', name exactly what you did and its impact, add no 'but' or excuse, and commit to a specific, time-bound change.  
**Why it works.** People you've hurt want ownership, recognition of the impact and a plan; missing any part weakens it. 'Sorry if', 'sorry you feel that way' or a 'but' put the problem in their reaction and read as phony; minimising reads as defensive. Specific commitments show seriousness and invite accountability, while vague promises breed cynicism; people forgive mistakes more readily than cover-ups.  
**How.** Say 'I'm sorry I did X; I see it caused Y; here's what I'm doing by Friday so it doesn't happen again.' Acknowledge everyone affected, keep it brief, give it once, then follow through. Use the same test to judge others' apologies.  
**Limits.** No formula fits every case; long apologies turn into excuses; it fails if it sounds like apologising just to calm them down.  
**For a Staff Engineer.** After your change caused an outage: 'I shipped this without a canary; it cost the payments team a night; I've added a rollout gate.'  
**Sources.** YouTube: JeffersonFisher ×11; Think Faster, Talk Smarter ×5; YouTube: alexanderlyon ×5; YouTube: askvinh ×2; The Manager's Path ×1; The Charisma Myth ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 20, first-hand 3, anecdote 2, research 1 · situations: incident-postmortem, conflict-with-peer, being-blamed

> "Acknowledge: First, Identify the offending behavior and take responsibility for it." — Think Faster, Talk Smarter, Application #6 — Craft Your Content

### D3.300 Apologise fast; repair is strength · `core`

**Rule.** When you've hurt or upset someone, step out of the argument and own it quickly, out loud and first, including to people below you, and get good at repair.  
**Why it works.** A good apology reduces anger and the urge to retaliate, shows the lapse was situational and builds trust; quick ones stop resentment festering, and being first breaks the cycle. Admitting error shows security, while deflecting ('yeah, but...') keeps conflict stuck. Because most people apologise badly, a well-handled mistake can strengthen a relationship.  
**How.** Own it in one sentence before anything else ('I said that'; 'that was out of line'); catching yourself in the act is especially credible. Apologise for small lapses like raising your voice; don't minimise or pivot to your good work.  
**Limits.** An apology without a real change of heart isn't one; in some settings (a meeting with the CEO) wait until just after.  
**For a Staff Engineer.** If you snapped at a junior engineer during an incident or embarrassed them in review, tell them that day; it shows the team mistakes are survivable.  
**Sources.** YouTube: JeffersonFisher ×6; Think Faster, Talk Smarter ×3; YouTube: alexanderlyon ×2; The Charisma Myth ×1; Crucial Conversations ×1; Never Split the Difference ×1 · evidence: assertion 8, first-hand 3, anecdote 2, research 1 · situations: incident-postmortem, conflict-with-peer, team-crisis, being-blamed

> "That's a sign strength to say I'm I'm secure enough about myself to admit that I was wrong." — YouTube: JeffersonFisher, p6lUiRTKfKo [1:29:10]

### D3.301 Own your part first, without demanding theirs or flip-flopping · `standard`

**Rule.** Apologise early for your own share of the conduct, even if you think you're mostly right, without pointing at their share and without insincerely reversing your substantive position.  
**Why it works.** Seeing someone take responsibility moves people out of combat and makes them likelier to own their side; pointing at theirs makes the apology look self-serving. No one objects to responsibility taken too early, but a sudden, unexplained flip of position reads as political and fake.  
**How.** Own the behaviour ('I was too sharp in that meeting'), resist 'but you also...', keep your technical view, and leave space for them to respond later.  
**For a Staff Engineer.** If you snapped at a peer in a design review, apologise for the tone the same day while keeping your objection on the table; in a two-team postmortem, owning your missed alert first makes the other team forthcoming.  
**Sources.** YouTube: NewelOfKnowledge ×1; YouTube: alexanderlyon ×1; YouTube: askvinh ×1; YouTube: JeffersonFisher ×1; Radical Candor ×1 · evidence: assertion 3, anecdote 1, first-hand 1 · situations: conflict-with-peer, incident-postmortem, design-review

> "don't for the Trap of when you apologize demanding the other person to apologize for their part" — YouTube: NewelOfKnowledge, VJFa_mmW-gw [06:06]

### D3.302 Own mistakes fast and go straight to the fix · `core`

**Rule.** When something you own goes wrong or you're challenged publicly on a real mistake, admit it immediately and plainly without excuses, clear anyone else who might be blamed, and step forward with the fix.  
**Why it works.** Owning and fixing keeps and can increase goodwill, while excuses come across badly even when true; defending yourself keeps the story alive, and a false narrative only takes root where there's a real grievance. Your first reaction to a public challenge sets whether candour is real; a secure person's contrition reads as strength, and looking guilty and shrinking makes leaders doubt you.  
**How.** Say what happened, what you're doing now, and apologise for hurt caused; thank the critic; own the facts in your own words while declining their most loaded framing; don't avoid your boss.  
**Limits.** Don't overshare personal problems; overdone contrition turns into resentment; minimising or shifting blame first gets punished.  
**For a Staff Engineer.** After your migration causes an outage, open the postmortem with 'This was my call and I missed the dependency; here's the remediation plan' rather than a timeline of mitigating factors.  
**Tensions.** The 48 Laws of Power (The 48 Laws of Power, dropped as dubious) argues apologies deepen doubts; D3.303 notes that in blame-focused orgs a bare admission invites pile-on, so bring data and a plan.  
**Sources.** YouTube: JeffersonFisher ×2; YouTube: alexanderlyon ×2; The 48 Laws of Power ×2; The Staff Engineer's Path ×1; YouTube: ALifeEngineered ×1; YouTube: theseriouscto ×1; How to Win Friends and Influence People (updated 2022) ×1; Crucial Conversations ×1 · evidence: first-hand 4, assertion 3, anecdote 3, research 1 · situations: incident-postmortem, being-blamed, pushback-from-senior, exec-update, 1on1-manager

> "Admit what happened, then set out to fix it. Communicate quickly and clearly and make sure everyone has the information they need." — The Staff Engineer's Path, Own your mistakes

### D3.303 Own a problem with context, not just apology · `niche`

**Rule.** When taking ownership of a failure, bring the data, history, a proposed plan and an invitation for input.  
**Why it works.** A bare admission invites pile-on; a documented picture lets others see their part and moves the group into planning.  
**How.** Present what went wrong over time with data, your proposed plan, and ask for input.  
**Limits.** In blame-focused orgs, a context-free 'it's my fault' got the response 'yes, it is'.  
**For a Staff Engineer.** In an incident review for your system, open with the timeline, contributing factors and remediation plan rather than just apologising.  
**Sources.** YouTube: askvinh ×1 · evidence: first-hand 1 · situations: being-blamed, incident-postmortem

> "it was essentially me just coming out being like hey this is crap I think it's my fault without actually providing enough of that context" — YouTube: askvinh, LSxHhhf_jwY [26:20]

### D3.304 Report your own bugs before others find them · `standard`

**Rule.** When you find a bug you caused, tell your team right away, even while you're fixing it.  
**Why it works.** If others learn from customers instead of you, they waste time chasing a solved issue and lose trust in you.  
**How.** Post a short note on the issue, impact and fix in progress.  
**For a Staff Engineer.** Flag your own bad deploy in the incident channel before support escalates it.  
**Sources.** YouTube: theseriouscto ×1 · evidence: anecdote 1 · situations: incident-postmortem, being-blamed

> "the next time you spot a bug in your code tell your team right away even if you're already fixing it a quick message like hey I found a bug in production working on it now it's enough" — YouTube: theseriouscto, tHsCisJi7zI [02:01]

### D3.305 Fix public wrongs in public · `standard`

**Rule.** When you wrong or wrongly blame someone in public, or make a mistake everyone noticed, acknowledge and apologize in the same forum, promptly.  
**Why it works.** A private apology for a public slight leaves the reputational damage standing. 'Don't make a big deal of it' only works if nobody noticed. A leader who openly admits a dropped ball keeps credibility.  
**How.** Address it immediately with a humble acknowledgment in the forum where it happened, and own the mistake.  
**For a Staff Engineer.** If you called out the wrong team in an incident channel, post the correction and apology in that same channel, not in a DM.  
**Sources.** Think Faster, Talk Smarter ×1; YouTube: GPlusAnimation ×1; YouTube: askvinh ×1 · evidence: assertion 1, anecdote 1, first-hand 1 · situations: incident-postmortem, being-blamed, meeting-facilitation

> "admit that you were wrong and that you kind of dropped the ball and make up for what you tried to do to me and Jamie on that Zoom call." — YouTube: GPlusAnimation, EnJUBiL7ZuA [03:02]

### D3.306 Own being understood and apologise fast · `standard`

**Rule.** Keep conflicts short by owning the miscommunication quickly and explaining what you meant, instead of judging how they reacted.  
**Why it works.** Responsibility for communication lies with the sender; 'why would you react like that?' keeps an argument circling, while 'I could have said that better' removes the fuel before friction combusts. Long arguments do the damage; naming your own offence first disarms the accusation, and delayed apologies make things worse.  
**How.** When friction starts, say what you intended and own the gap. If you said something hurtful, name it yourself immediately ('That was harsh of me').  
**Limits.** Not apologising just to apologise, especially in toxic relationships or with narcissistic people where it feeds a cycle.  
**For a Staff Engineer.** If your terse review comment upset a junior engineer, say 'I wrote that badly; what I meant was...' rather than explaining why they shouldn't have taken it that way.  
**Sources.** YouTube: JeffersonFisher ×7 · evidence: first-hand 5, assertion 2 · situations: conflict-with-peer, giving-feedback

> "when you take the responsibility for being understood, radical things can change." — YouTube: JeffersonFisher, cFEznRgIrho [30:18]

### D3.307 When your words land wrong, ask what they heard · `standard`

**Rule.** If someone says you said something hurtful or wrong, ask 'What did you hear?' instead of insisting 'That's not what I said', then clarify your meaning in one sentence.  
**Why it works.** What is said is often not what is received, especially through emotion and stress. Arguing about your intended words dismisses their experience and sounds defensive; asking what landed surfaces the gap, lowers their aggression and lets you clarify intent. Contrasting the impression you didn't want to create with what you meant acknowledges how they felt.  
**How.** Ask 'What did you hear?' and listen. Validate what you can ('I can see how that sounded'). Then name the impression you didn't intend ('I didn't want you to think I was dismissing your work') and state what you meant in one sentence, and stop. If they reframe your word, calmly reclaim it and turn it toward what you mean rather than denying. If accused of gaslighting, don't argue the label; ask what they remember.  
**For a Staff Engineer.** When a teammate reads your code-review comment as a personal dig, ask what they took from it before defending your wording, then restate the point in one plain sentence.  
**Sources.** YouTube: JeffersonFisher ×8 · evidence: assertion 8 · situations: conflict-with-peer, giving-feedback, being-blamed

> "So instead of this that's not what I said. Um you are going to ask the question what did you hear?" — YouTube: JeffersonFisher, urn9Jv8bfw0 [1:18:57]

### D3.308 Follow-through is the real apology · `standard`

**Rule.** Rebuild trust through consistent action: don't repeat the mistake, share updates early, help with fallout, and ask how to communicate better.  
**Why it works.** People believe actions over words; an apology sinks in only when later behaviour matches. Trust is rebuilt only through repeated evidence; asking for advice signals you took feedback seriously.  
**How.** Follow up with visible, repeated behaviour change.  
**For a Staff Engineer.** After a missed launch, send proactive status updates for the next several milestones and ask your manager what they'd like to see.  
**Sources.** YouTube: alexanderlyon ×1; YouTube: theseriouscto ×1 · evidence: first-hand 1, anecdote 1 · situations: 1on1-manager, incident-postmortem

> "Taking action is the only real proof. You can say all the right words, but if you don't back it up, if you do it again, it's gonna kill your credibility." — YouTube: alexanderlyon, tFjRf83FSpQ [05:03]

### D3.309 Redirect a non-apology to the action · `standard`

**Rule.** When someone apologises for your feelings or their circumstances, or answers with self-pity, calmly name what a real apology would be about.  
**Why it works.** 'Sorry you feel that way', 'sorry, I've been stressed' or 'I'm such a terrible person' shift responsibility onto your feelings or a third factor, or fish for reassurance so you end up comforting them. Pointing back at the action keeps accountability where it belongs.  
**How.** Separate your feelings (yours) from their act (theirs) and ask for acknowledgement of what was said or done. Don't take self-pity bait; state what you'll accept. Don't argue about their claimed stress.  
**Limits.** Not for people who play victim to manipulate you into apologising; those need other strategies. Comparing who is busier makes it spiral.  
**For a Staff Engineer.** If a peer says 'sorry you took my review comments badly', calmly say you'd like to talk about how the comments were phrased.  
**Sources.** YouTube: JeffersonFisher ×8; The Next Conversation ×1 · evidence: assertion 5, first-hand 2, anecdote 2 · situations: conflict-with-peer, credit-stolen

> "When somebody says, "I'm sorry that you feel that way." You're going to respond, "Don't apologize for my feelings."" — YouTube: JeffersonFisher, NM6_hl2D9Jc [01:01]

### D3.310 Stop chasing an apology that won't come · `standard`

**Rule.** Don't keep pressing for an apology or understanding someone won't give; offer to revisit it, and treat the refusal as information about the relationship.  
**Why it works.** No phrase can force an apology, a demanded one is transactional, and pushing makes you look like you're pleading. What you really want is acknowledgement. Chasing it from someone incapable of it keeps you hooked; you don't need their apology to validate your feelings.  
**How.** Open a conversation about what happened and leave room for an apology rather than demanding one. If it doesn't come, decide how much to invest in that relationship and put your energy elsewhere.  
**Limits.** Some people will never apologise, whatever you say.  
**For a Staff Engineer.** If a peer who took credit for your work refuses to acknowledge it, stop relitigating with them and adjust how much you share with them going forward.  
**Sources.** YouTube: JeffersonFisher ×7 · evidence: assertion 7 · situations: credit-stolen, toxic-boss, conflict-with-peer

> "what you really just need is is an acknowledgement that they know what they did." — YouTube: JeffersonFisher, ZJ7TxpL0xbg [1:12:00]

### D3.311 Remorse without shame · `standard`

**Rule.** After a serious mistake, be remorseful without letting shame define you, and don't make moving on depend on being forgiven.  
**Why it works.** Lasting shame beats people down and sidelines them; separating 'I made a mistake' from 'I am bad' lets you repair and continue. Your apology is your action; forgiveness is theirs, and tying your peace to it hands them control.  
**How.** Apologise, make amends, then let yourself move forward.  
**Limits.** Forgiveness can take a long time; don't expect it instantly.  
**For a Staff Engineer.** After causing a major incident, own it fully in the postmortem, then get back to leading rather than retreating from visible work.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: alexanderlyon ×1 · evidence: assertion 1, anecdote 1 · situations: incident-postmortem, receiving-criticism

> "And the work I'm trying to do is I am deeply remorseful and I'm trying to be remorseful without being ashamed of myself, all right?" — YouTube: alexanderlyon, L_P8oQA9bAY [08:09]

### D3.312 Accept apologies explicitly · `niche`

**Rule.** Respond to an apology with 'I accept your apology' rather than 'it's okay'; if you aren't ready, say you need time.  
**Why it works.** 'It's okay' minimizes the harm and implies the apology wasn't warranted; accepting or acknowledging completes the exchange while staying honest about your feelings.  
**How.** Say 'I accept your apology', or 'I appreciate that; I need a bit of time'.  
**For a Staff Engineer.** When a peer apologizes for blindsiding you in a review, accept it explicitly so the incident is closed rather than brushed aside and left to fester.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: assertion 1 · situations: conflict-with-peer

> "saying it's okay it's like saying I'm not deserving of this apology" — YouTube: JeffersonFisher, ELa4bOJs5VE [00:00]

### D3.313 Reopen a broken relationship with 'I know', 'I'm not', 'I'm willing to listen' · `standard`

**Rule.** To repair a relationship that broke down, send a short message that acknowledges shared facts, rules out what you're not asking for, and offers to listen.  
**Why it works.** 'I know' statements about undisputed facts get an unspoken nod and break the ice; 'I'm not' statements pre-empt the accusations and fears they expect, such as being asked to agree or reopening old wounds; offering to listen rather than talk lowers the cost of re-engaging. You can say what you need for your own sake without requiring a response.  
**How.** Keep it short and general: 'I know things have been distant. I'm not asking you to agree with me or rehash it. I'm willing to listen if you ever want to talk.'  
**Limits.** Jab-laden 'I know' lines ('I know you'll never apologise') slam the door harder; the message must be true and non-accusatory.  
**For a Staff Engineer.** To restart a cold relationship with a former tech-lead peer before a cross-org project, a short no-ask message like this reopens the channel.  
**Sources.** YouTube: JeffersonFisher ×4 · evidence: assertion 4 · situations: conflict-with-peer, cross-team-alignment, networking

> "Rule number one, when you give this statement, when you're doing the voice text, rule number one is begin the statement with I know." — YouTube: JeffersonFisher, 9SGtunX6u0Q [09:07]

### D3.314 If they withdraw, keep the door open and show the change · `standard`

**Rule.** When someone pulls away or won't have the conversation, stop pressing; say briefly what you see, leave the door open, and let them see the change in your actions.  
**Why it works.** Pushing makes a withdrawn person defend their distance and hands them control; nothing you say forces them back. Short no-ask messages keep the relationship possible, and changed behaviour, noticed and talked about, can overturn the story they hold about you.  
**How.** Say 'You seem off; I'm here if you want to talk', check in occasionally with no request attached, and act consistently with the change you'd have discussed.  
**Limits.** No message fixes it on its own; sometimes you accept the distance; saying what you see works mainly with people you're close to.  
**For a Staff Engineer.** If a peer stays cold after losing a design decision to you, occasional friendly check-ins and consistently crediting their team do more than a clear-the-air meeting.  
**Sources.** YouTube: JeffersonFisher ×5 · evidence: assertion 3, first-hand 2 · situations: conflict-with-peer

> "I'm not going to go looking for you if you don't want to be found but I will crack open the door should you ever want to return." — YouTube: JeffersonFisher, coeRMPMd9ac [32:27]

### D3.315 Describe the distance, not what's wrong with them · `niche`

**Rule.** When something feels off, describe it as distance between you rather than asking 'What's wrong?'  
**Why it works.** 'What's wrong?' implies they did something wrong; loose metaphors of distance leave room to open up without defending.  
**How.** Say 'It feels like there's some distance between us lately.'  
**Limits.** Your read may be your own anxiety; if they won't own it, you can't force them.  
**For a Staff Engineer.** With a peer who's gone cold since a reorg, 'Feels like we've drifted since the reorg' invites a real conversation.  
**Sources.** YouTube: JeffersonFisher ×3 · evidence: assertion 2, first-hand 1 · situations: conflict-with-peer, 1on1-manager

> "Like distance is a easy way of saying I feel like something is off without saying something is wrong with you." — YouTube: JeffersonFisher, L6IgvgMeXQg [1:27:52]

### D3.316 Close with a feelings check · `standard`

**Rule.** End a hard (non-bad-news) conversation by saying how you feel now and asking how they feel; a simple template is: thank them, ask for help with X, close with feelings.  
**Why it works.** Ending as soon as you feel better leaves them unresolved and feeling used; small talk then the hammer feels like a setup, and 'I need your help' turns opponents into teammates. A closing check confirms you really arrived somewhere and shows whether more talking is needed.  
**How.** Open 'Thanks for making time'; middle 'I need your help with...'; close 'I feel better having talked about this. How about you?' and listen.  
**Limits.** For plain bad news (e.g. firing), lead with the news instead; they may say they're fine when they're not.  
**For a Staff Engineer.** After resolving a dispute over on-call ownership with another lead, ask how they feel about where it landed before dropping the call.  
**Sources.** YouTube: JeffersonFisher ×9 · evidence: assertion 8, first-hand 1 · situations: conflict-with-peer, giving-feedback, 1on1-manager

> "When you say, "I need your help," it takes it from opponents to teammates." — YouTube: JeffersonFisher, YmezpHIFmeE [1:01:41]

### D3.317 End with a commitment and a follow-up · `standard`

**Rule.** Don't end a hard conversation on relief and thanks; summarise, agree who does what by when (or at least a commitment to reflect), and set a follow-up.  
**Why it works.** After a tense talk people are so relieved they skip conclusions, ideas dissipate and you have the same conversation again; a specific behavioural request stops a grievance returning vaguely, and trial solutions need adjusting as new issues emerge.  
**How.** Before leaving, recap, name owners and dates, agree a check-in, and explain why so it feels warm, not bureaucratic.  
**For a Staff Engineer.** After a tough alignment meeting or on-call dispute with another team, write down the agreed changes with owners and book a check-in in a month.  
**Sources.** Crucial Conversations ×3; YouTube: NewelOfKnowledge ×1; Difficult Conversations ×1 · evidence: assertion 5 · situations: meeting-facilitation, cross-team-alignment, conflict-with-peer, decision-request, giving-feedback, 1on1-manager

> "While a conversation doesn’t necessarily need to end with a decision, it should always end with a commitment." — Crucial Conversations, MAKE ASSIGNMENTS—PUT DECISIONS INTO ACTION

### D3.318 Hold regular check-ins so tension doesn't leak · `niche`

**Rule.** Hold regular check-ins so suppressed frustrations get aired before they come out in unrelated blowups.  
**Why it works.** Suppressed concerns leak out as outsized reactions to small things, confusing everyone about the real issue.  
**How.** Schedule recurring connection points.  
**For a Staff Engineer.** Keep a regular 1:1 with your closest partner tech lead even when things are fine.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: anecdote 2 · situations: 1on1-manager, conflict-with-peer

> "if you will be diligent about checking in once a week if you do those things to have exit st" — YouTube: JeffersonFisher, ynZdw_p2KlY [08:02]

## 14. Group settings: meetings, interruptions and others' disputes

_In groups, handle public disrespect and interruptions deliberately, manage dominators fairly, and refuse to become the go-between or referee._

### D3.319 Speak up publicly against public disrespect · `standard`

**Rule.** When someone says something disrespectful in a group, speak up in the moment even though it's uncomfortable, then loop in their manager if it's a pattern.  
**Why it works.** Unaddressed public remarks signal they're acceptable; public attacks need public support, and speaking up gives the tension a place to go.  
**How.** Say something short in the room ('That's not okay, let's keep it on the work'), then follow up privately and escalate to their manager if it repeats.  
**For a Staff Engineer.** If a senior engineer belittles a junior's question in an architecture review, say so in the meeting; your seniority makes the signal count.  
**Sources.** The Staff Engineer's Path ×1 · evidence: anecdote 1 · situations: meeting-facilitation, design-review, conflict-with-peer

> "If someone is attacked in front of a group, you need to support them in front of the same group." — The Staff Engineer's Path, If you see something, say something

### D3.320 Address a raised voice afterwards, privately · `standard`

**Rule.** When someone, including your manager, raises their voice at you, address it afterwards, privately and explicitly, state it must not happen again, and offer a calm conversation instead.  
**Why it works.** Unchallenged yelling becomes a tolerated norm. Naming it calmly after the heat has passed makes it hard to excuse, lets them apologize without losing face, and shows you won't be intimidated. Most subtle offensive behaviour stops once named calmly and privately.  
**How.** Wait until things cool, then say 'Yesterday you raised your voice at me in the meeting. That can't happen again; I'm happy to have the disagreement calmly.' Escalate to HR if it is aggressive or continues. An alternative is to put a price on the time the behaviour wastes rather than calling them wrong.  
**Limits.** If the behaviour is over the line or intentionally aggressive, go to HR rather than a private conversation. A cost framing stated as an accusation in the moment escalates.  
**For a Staff Engineer.** If a director shouts at you in an incident review, book 15 minutes the next day to name it and set the expectation, rather than letting it become how reviews work.  
**Tensions.** The Staff Engineer's Path, see D3.319 (The Staff Engineer's Path) argues public disrespect needs a public response; these advise addressing it privately afterwards.  
**Sources.** YouTube: GPlusAnimation ×6; Crucial Conversations ×1; YouTube: theseriouscto ×1 · evidence: anecdote 4, assertion 3, first-hand 1 · situations: toxic-boss, pushback-from-senior, incident-postmortem, 1on1-manager

> "If there's something that you need to say, if you need to address me about something, that's okay. Let's have a conversation like adults, but don't ever raise your voice at me again." — YouTube: GPlusAnimation, c0gnuOOJ3tI [02:03]

### D3.321 Call out being talked over or down right away · `standard`

**Rule.** Address being talked over or talked down to immediately, using words that set the terms for how you'll be treated.  
**Why it works.** Each time you let it slide you teach the person how they can treat you and that your opinion counts for less. Authority words (accept, allow, give, willing) signal you control how you're treated without escalating.  
**How.** Speak up in the moment even if it seems unintentional. 'I'm willing to continue when...', 'I don't accept being spoken to that way.'  
**For a Staff Engineer.** If a senior architect cuts across you every time you present, a calm 'I'd like to finish this point' the first time sets the pattern.  
**Tensions.** YouTube: alexanderlyon, see D3.322 says some normal interruption should be tolerated and serial interrupters handled with private feedback.  
**Sources.** YouTube: JeffersonFisher ×5 · evidence: assertion 5 · situations: being-interrupted, pushback-from-senior

> "Because you're otherwise establishing a pattern of how they can treat you, how they can talk to you, that it's just a given that your opinion does not matter as much as theirs." — YouTube: JeffersonFisher, 0nz-IriIRzE [06:02]

### D3.322 Handle a serial interrupter privately, assuming good intent · `standard`

**Rule.** If someone keeps interrupting you across meetings, give them brief private feedback that assumes no ill intent and names the impact, then stop.  
**Why it works.** Most interrupters don't realise they do it or fear losing a valuable thought; good faith keeps you firm rather than defensive. A private, non-accusing note avoids embarrassment so they can hear it and usually gets an apology; venting to colleagues poisons the workplace.  
**How.** One-on-one: assume they don't mean it, say how it affected your credibility and how it felt, then don't debate their reaction.  
**Limits.** Don't treat it as a competition; some normal interruption should be tolerated.  
**For a Staff Engineer.** A quiet word with the peer who keeps finishing your sentences in exec reviews protects your credibility without a public clash.  
**Sources.** YouTube: askvinh ×2; YouTube: alexanderlyon ×1 · evidence: first-hand 2, assertion 1 · situations: being-interrupted, conflict-with-peer

> "Go speak to that person outside of the meeting. Catch them one-on-one, where it's just me one-on-one, where I'm not going to embarrass them" — YouTube: askvinh, 1rldib3f5yA [05:01]

### D3.323 Handle over-talkers with grace: acknowledge, summarise, pass the floor · `standard`

**Rule.** Assume over-talkers usually mean well; acknowledge them, summarise their point in one sentence, set a clear line, then hand the floor to someone else.  
**Why it works.** Over-talking often comes from insecurity, filling silence or not feeling heard; cutting someone off without acknowledgement makes them feel dismissed, while a quick summary shows they were heard and the hand-off restores turn-taking. 'Thank you for sharing that' marks an end politely.  
**How.** Interrupt, say 'So your concern is migration cost; got it', then 'Priya, what's your view?' or 'let's hear from the others before we decide'.  
**Limits.** Skipping the summary makes the person feel shut down.  
**For a Staff Engineer.** In a design review where one engineer dominates, summarise their point and invite a named quieter colleague.  
**Sources.** YouTube: JeffersonFisher ×5; YouTube: alexanderlyon ×1; YouTube: askvinh ×1 · evidence: assertion 5, first-hand 2 · situations: meeting-facilitation, being-interrupted

> "step one acknowledge their feelings step two set clear boundaries and step three reward the positive behavior where it's present" — YouTube: askvinh, zatYSmr_Z6U [02:02]

### D3.324 Escalate cues to get a word in with a nonstop talker · `standard`

**Rule.** With someone who won't stop talking, escalate from a visual signal to visual plus sound to a fully committed verbal interruption, or interrupt playfully and agree a signal in advance.  
**Why it works.** Chronic or passionate talkers often don't notice subtle cues and never 'land the plane', so a pause won't come; it's usually not malice. Stepping up through channels gives them chances to notice, and only full commitment works with the relentless ones. A light, pre-agreed cue lets you hold your ground without offending.  
**How.** Raise a hand, then add a small sound, then cut in fully and don't trail off. Ask for the headline. With repeat offenders agree on a friendly signal ahead of time.  
**Limits.** Half-committed interruptions fail; they just keep talking.  
**For a Staff Engineer.** When an enthusiastic principal monopolises a design review, a raised hand, then 'Can I jump in on that?' delivered fully, gets the floor back without a scene.  
**Sources.** YouTube: askvinh ×3; YouTube: JeffersonFisher ×1 · evidence: assertion 2, first-hand 2 · situations: being-interrupted, meeting-facilitation, design-review

> "just full commit to creating your own space and they will stop they will just confidently commit" — YouTube: askvinh, _NY-Mw97UsU [09:07]

### D3.325 Pre-negotiate the floor with interrupters · `standard`

**Rule.** Before making a longer point to someone who habitually interrupts, ask for a set block of uninterrupted time and promise to ask for their input afterwards, then hold to it.  
**Why it works.** Habitual interrupters usually want to add value, not to be rude; a guaranteed turn removes their reason to cut in. Once they explicitly agree, interrupting would break their own commitment, and you gain a legitimate basis to defer or reclaim the floor without seeming rude.  
**How.** Say something like 'Give me three minutes to walk through this, then I want your take.' A visible timer makes the deal concrete.  
**For a Staff Engineer.** With a senior architect who jumps in on every slide, open the design review with 'Let me walk through the whole proposal in five minutes, then I'd really like your critique'; you can then point back to that agreement.  
**Sources.** YouTube: askvinh ×9 · evidence: assertion 8, first-hand 1 · situations: being-interrupted, design-review, pushback-from-senior, meeting-facilitation

> "if you're around a Serial interruptor frame the conversation before you have it with them" — YouTube: askvinh, qKzZDW5-UDs [05:05]

### D3.326 Set participation norms early and watch for a dominator · `niche`

**Rule.** State participation expectations at the first meeting, and watch for quiet signs like one powerful person responding to every comment.  
**Why it works.** A dominant participant quietly erodes others' sense that they can contribute, which can provoke a blow-up later. A general norm stated up front embarrasses no one and gives you something to refer back to when redirecting.  
**How.** In the kickoff, say how you want discussion to run (everyone weighs in, keep turns short). When one person starts answering everything, point back to the norm.  
**For a Staff Engineer.** When you run a cross-team working group, setting turn-taking norms on day one makes it easy to later rein in the VP's favourite architect.  
**Sources.** Crucial Conversations ×1; YouTube: alexanderlyon ×1 · evidence: anecdote 1, first-hand 1 · situations: meeting-facilitation, cross-team-alignment

> "And it sounds really direct but if you say this in the first night at first meeting then no one feels targeted." — YouTube: alexanderlyon, rcfnqiD0y8o [02:01]

### D3.327 Set turn-taking rules in heated discussions · `niche`

**Rule.** In heated discussions, agree equal uninterrupted turns, or a norm that only one person may be angry at a time.  
**Why it works.** Guaranteed time lets each person get everything out; the norm legitimises not responding in kind and makes breaking it costly.  
**How.** Propose timed turns; agree the norm at the start.  
**For a Staff Engineer.** Facilitate a tense team dispute by giving each side five uninterrupted minutes.  
**Sources.** YouTube: JeffersonFisher ×1; Getting to Yes: Negotiating Agreement Without Giving In ×1 · evidence: assertion 1, anecdote 1 · situations: meeting-facilitation, conflict-with-peer

> "You get five minutes to say whatever you want to say, and I'm not going to say a word." — YouTube: JeffersonFisher, bPORyWPqtTA [48:31]

### D3.328 Don't join someone's rudeness to others · `standard`

**Rule.** When someone you're with is rude to a third party, don't join in: be visibly kind to the target, then set a direct boundary with the offender privately.  
**Why it works.** Silence reads as endorsement; visible kindness shows the target the rudeness isn't shared, and a firm private boundary from someone who cares acts as a mirror the person may actually change from.  
**How.** Counterbalance in the moment with courtesy; talk to the offender later, one-on-one.  
**Limits.** How direct you can be depends on your relationship with the person.  
**For a Staff Engineer.** If a fellow staff engineer is dismissive to a junior in a review, thank the junior visibly, then raise it with your peer privately afterwards.  
**Sources.** YouTube: JeffersonFisher ×5 · evidence: first-hand 5 · situations: meeting-facilitation, giving-feedback

> "I would advise that whoever they're disrespecting. You don't join in it and you make it clear that that is not your behavior." — YouTube: JeffersonFisher, XgEkwwRZHqE [32:30]

### D3.329 Don't publicly call out an underperformer · `niche`

**Rule.** Don't call out an underperforming colleague in front of the team, even if you're right.  
**Why it works.** In most big US company cultures public confrontation humiliates the target and makes your manager see you as a promotion risk.  
**How.** Raise it privately with the person or your manager.  
**Limits.** The speaker himself rejected toning down and left Uber over it; the norm has a cost.  
**For a Staff Engineer.** Raise a peer's sloppy on-call handling in a 1:1 or with their manager, not in the incident channel.  
**Sources.** YouTube: ALifeEngineered ×1 · evidence: first-hand 1 · situations: giving-feedback, incident-postmortem, conflict-with-peer

> "I I berated one of the managers on the team that I was working on in front of the team which is not what you do." — YouTube: ALifeEngineered, g8iO2Z-oJDY [17:11]

### D3.330 Send complaints back to the source; don't be the grapevine · `core`

**Rule.** Take your concerns directly to the person responsible, and when someone complains to you about an absent colleague, neither judge nor carry the message: send them to talk directly, and mediate together only if that fails.  
**Why it works.** Venting and listening to one side feel empathetic but make you a go-between, change nothing because the person who could act never hears it, and breed politics and mistrust; the conflict can only be settled in a direct conversation. Defending the absent person makes people clam up, joining in undermines them.  
**How.** Ask 'Have you told them? Let's go together if needed', coach them to have the conversation, and bring both together if it fails. For your own concerns, speak one-on-one and only for yourself.  
**Limits.** Imposing a bad solution just to discourage people from coming to you backfires.  
**For a Staff Engineer.** When an engineer vents about another team's lead, or you're frustrated with a lead who keeps missing commitments, plan the direct conversation before anything reaches the staff channel or their manager.  
**Sources.** Radical Candor ×3; YouTube: NewelOfKnowledge ×2; Crucial Conversations ×1; YouTube: alexanderlyon ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 5, anecdote 2, first-hand 1 · situations: conflict-with-peer, cross-team-alignment, skip-level, meeting-facilitation

> "Explain that you’re not going to allow one person to come and talk to you about another; you can give your team “Prevent Backstabbing” in chapter six to read, but the important thing is not their reading but your enforcement." — Radical Candor, PROVE YOU CAN TAKE IT BEFORE YOU START DISHING IT OUT

### D3.331 Don't become the referee of other people's disputes · `standard`

**Rule.** Stay out of other people's conflicts as the permanent judge: set ground rules and let them work it out, while staying interested and supportive.  
**Why it works.** Settling every argument locks you into a role, deprives the parties of practice, signals you think they can't solve their own problems, and makes you a tool in their squabbles at the cost of your time and independence.  
**How.** Show interest in their problem, set clear rules about what is never acceptable, and hand the resolution back to them.  
**Limits.** Standing completely aside causes offense (The 48 Laws of Power); and the space to argue needs clear limits.  
**For a Staff Engineer.** When two teams keep escalating API disagreements to you, define the decision criteria and owners once instead of arbitrating each dispute.  
**Sources.** YouTube: JeffersonFisher ×1; The 48 Laws of Power ×1 · evidence: first-hand 1, anecdote 1 · situations: conflict-with-peer, cross-team-alignment, meeting-facilitation

> "I don't think the two of you are capable of solving your own problems, which is why I continue to do it for you." — YouTube: JeffersonFisher, qLYtTEgOOzY [17:14]

### D3.332 Use a neutral third party for the hard message · `niche`

**Rule.** Bring in a neutral outsider to say hard things that would blow up coming from you.  
**Why it works.** People resist advice from someone they see as a side in the dispute, but accept the same advice from an observer who looks at the whole picture.  
**How.** Identify someone both sides see as neutral and brief them on the issue.  
**For a Staff Engineer.** In a deadlocked two-team dispute, a respected Staff engineer from a third org can deliver the 'both designs have this flaw' message.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: conflict-with-peer, cross-team-alignment

> "A therapist, a counselor, a third-party observer, it's put in the position to say the hard things that if you were to say them, it it would be an absolute disaster." — YouTube: JeffersonFisher, coeRMPMd9ac [21:17]

### D3.333 Handle a colleague who keeps not delivering · `standard`

**Rule.** Dig into what's really blocking a non-delivering colleague, give honest feedback (documented), and if it continues escalate to their manager in person as a request for help.  
**Why it works.** Overload, intimidation, conflicting priorities or embarrassment look identical from outside. Repeated documented feedback gives a fair chance and their manager concrete facts. If their manager has them on other priorities, only the manager can change it.  
**How.** Ask what's in the way; give feedback twice and note it; then go to their manager framed as 'I need help'.  
**Limits.** You're not their boss or therapist.  
**For a Staff Engineer.** When a partner engineer repeatedly misses dependency dates, ask what's blocking them before going to their EM with specifics.  
**Sources.** The Staff Engineer's Path ×2; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 2, first-hand 1 · situations: conflict-with-peer, cross-team-alignment

> "Just like I’ve said for other situations, escalating doesn’t mean complaining: it means asking for help." — The Staff Engineer's Path, Get organizational support

### D3.334 Address repeated broken commitments with a 'should I give up?' question · `niche`

**Rule.** For a repeatedly missed commitment, ask a question whose natural answer is 'no, I can do this', such as 'Do I need to give up on the idea of you doing X?'  
**Why it works.** Asked this way, people answer in the negative and recommit in their own words instead of defending themselves.  
**How.** Ask the question calmly and wait; then agree concrete next steps on their recommitment.  
**Limits.** You must be willing to hear an honest answer you may not like. If the behaviour is clearly deliberate disrespect, set a firmer boundary instead.  
**For a Staff Engineer.** When a partner team has slipped its API delivery three times, 'Should I plan around not getting this?' usually gets a real commitment, or the honest no you need for planning.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: assertion 2 · situations: cross-team-alignment, deadline-pressure

> "do I need to give up on the idea of you coming home on time." — YouTube: JeffersonFisher, 3eeKboL2Fn4 [1:06:44]
