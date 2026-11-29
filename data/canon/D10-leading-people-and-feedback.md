# D10 — Leading people and feedback

This domain is about leading the people around you, with or without a reporting line: getting honest feedback and giving it, praising and crediting people, listening and supporting them when things are hard, running 1:1s, setting expectations and dealing with performance problems, delegating and mentoring, shaping team culture, leading through crises and bad news, and taking part in reviews, calibration and hiring. For a Staff Engineer most of it applies through influence rather than formal authority: mentees, project teams, design reviews, calibration rooms and hiring panels. Seniority also makes your words weigh more than you think.

A few big ideas organise it. First, care and challenge go together: people accept hard feedback from someone they believe is on their side, so build the relationship, then say the hard thing early, privately, live and specifically, about the work rather than the person. Second, information doesn't flow up by itself. Ask for criticism of yourself first, thank whoever brings bad news, and build deliberate channels, because a quiet team is usually a warning sign, not consensus. Third, leaders scale by growing others: hand people stretching problems with clear goals and escalation signals, coach with questions instead of giving the fix, and judge yourself by how your people grow. Fourth, culture is copied from what you do, tolerate and reward, not from what you say.

The sources pull against each other in a few places. Get-to-the-point directness and 'skip the sandwich' (Radical Candor, Hard Thing, Jefferson Fisher) clash with framing criticism with care and genuine praise first (How to Win Friends, Charisma Myth, askvinh). Use a one-line caring frame, then state the point; save the praise for another moment. Hiding your stress from reports clashes with sharing doubts and hard problems openly: be open about problems with the work, and process your personal stress with peers. Close monitoring (High Output Management) clashes with letting go of control: match how closely you check to the person's record on that task. 'Don't give unsolicited advice' fits a Staff engineer outside the reporting line, but direct managers are expected to advise.

## 1. Inviting criticism and bad news

_Receive criticism without defending, go looking for honest feedback, and make it safe and worthwhile for people to bring you problems early._

### D10.001 Take criticism without defending · `core`

**Rule.** When you receive criticism, even clumsy or harsh, don't defend, justify or counterattack; listen, ask questions to draw out detail, restate it, and thank the person.  
**Why it works.** Giving unflattering feedback is costly and silence is easier, so whoever does it is investing in you. Each defensive reaction teaches people to stop telling you, leaving your blind spots hidden; curiosity keeps information flowing and signals security and willingness to grow.  
**How.** Breathe; ask clarifying questions (they buy time and often reveal good intent behind hostile-sounding comments); restate to check understanding; say 'I appreciate your honesty'; frame it as you and them looking at the problem side by side. Expect criticism to get blunter the more senior the forum.  
**Limits.** Feedback is opinion, not a directive; you don't have to act on all of it, and not all criticism comes from a good place.  
**For a Staff Engineer.** When a design review or postmortem calls out your call, ask 'say more about what worried you' instead of re-litigating. Senior and exec forums are blunter, and how you react the first time decides whether people keep bringing you real signal.  
**Sources.** YouTube: JeffersonFisher ×3; Radical Candor ×2; YouTube: alexanderlyon ×2; The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1; The Software Engineer's Guidebook ×1; YouTube: askvinh ×1; Think Faster, Talk Smarter ×1; YouTube: theseriouscto ×1 · evidence: assertion 6, first-hand 6 · situations: receiving-criticism, design-review, incident-postmortem, pushback-from-senior

> "Because if you keep slamming the door, you train the people around you to stop sharing anything useful." — YouTube: askvinh, DjS0zCfJSZ0 [03:03]

### D10.002 Ask for criticism of yourself before giving it · `core`

**Rule.** Build candor by first visibly inviting criticism of yourself and reacting well, and only then stepping up the criticism you give; then get people giving each other feedback.  
**Why it works.** When the leader invites and accepts criticism, speaking up becomes safe and earns trust for your own criticism. Asking first shows you know you're often wrong, teaches you how criticism feels and surfaces blind spots. Public asks scale and set the norm; future-facing questions make candor feel constructive, so people answer honestly instead of with polite praise. Peer feedback scales beyond what one person can give.  
**How.** Ask for criticism first, then praise, then criticise. Persist past the initial silence and react well in public. Ask collaborators 'what would you want me to do differently if we worked together again?'; before reviewing someone, ask them to review you. Regularly check how your feedback is landing. Make upward feedback advisory, not a symmetric review, and encourage peer-to-peer candor.  
**Limits.** Expect a false start; silence doesn't mean approval. Public tracking devices can cause pile-on, and moving away from being too soft may require overcorrecting for a while.  
**For a Staff Engineer.** Open your team's retro by asking what you did that slowed them down and act visibly on one item; before giving a peer feedback on their review style, ask what you should do differently in reviews.  
**Sources.** Radical Candor ×8; High Output Management ×1; YouTube: JeffSu ×1 · evidence: first-hand 7, assertion 3 · situations: receiving-criticism, giving-feedback, meeting-facilitation, 1on1-manager

> "Rather than focus on “giving feedback” to my team, I encouraged them to tell me when *I* was wrong." — Radical Candor, GOOGLE: FREE AT WORK

### D10.003 Thank the messenger so bad news keeps coming · `core`

**Rule.** When someone brings you bad news, a mistake, a risk or a struggle, respond first with thanks or calm, never with a hit, so people keep surfacing problems early.  
**Why it works.** Each reaction, even a flash of frustration in the first seconds, teaches the messenger and everyone they tell whether bringing things to you is safe; being shot down once makes people hide problems until they are expensive. Failed companies usually had employees who knew of fatal problems early but the culture punished messengers. A remorseful person has already absorbed the lesson, so scolding only adds humiliation. Explicit backing before a risky attempt gives people the safety to try.  
**How.** Control your first reaction; say 'thanks for telling me', acknowledging they could have told someone else, then deal with the content. If they already feel terrible, show confidence in them instead of lecturing. Thank and credit whoever raises a risk early, and say 'I have your back' before a risky attempt. Periodically check whether your manner reads as short-tempered, judgmental or uninterested.  
**Limits.** Being a safe space does not mean faking positivity, which is dishonest. With people you don't know well, asking 'are you upset?' can backfire.  
**For a Staff Engineer.** When an engineer flags that your design will miss the SLO, or tells you mid-incident that they caused it, your first sentence decides whether the next person speaks up in five minutes or five hours.  
**Sources.** YouTube: JeffersonFisher ×4; YouTube: alexanderlyon ×2; The Hard Thing About Hard Things ×1; The Next Conversation ×1; The Manager's Path ×1; YouTube: ALifeEngineered ×1; Difficult Conversations ×1; How to Win Friends and Influence People (updated 2022) ×1; YouTube: askvinh ×1; YouTube: theseriouscto ×1 · evidence: assertion 6, first-hand 3, anecdote 3, research 2 · situations: incident-postmortem, team-crisis, 1on1-manager, receiving-criticism, giving-feedback

> "So an easy way to say that is I'm glad that you came to me with this. I'm glad you're talking to me about this." — YouTube: JeffersonFisher, Y-WLP_NnD3I [1:07:48]

### D10.004 Build deliberate channels to pull bad news upward · `core`

**Rule.** Assume people won't bring you bad news; go looking for it through structured channels and visibly act on what you hear, instead of relying on an open door.  
**Why it works.** Information flows down but not up: people hint and soften, fear being labelled troublemakers, assume invitations from authority are traps, and only escalate what they think is important, so the boss is often last to know. Without deliberate channels you get gossip, squeaky wheels and factions forming unseen. Requiring a solution with every problem makes people bury problems they lack the scope to fix.  
**How.** Devote every third or fourth 1:1 to what should change and how you could lead better. Walk around and talk to people you don't usually hear from; hold one-off private 1:1s once you've earned trust; use short surveys, focus groups and listening-heavy 1:1s. Keep inviting dissent until your motive is obvious, accept problems without solutions, and fix small issues yourself where you can.  
**Limits.** Collecting feedback and shelving it destroys the channel; office hours alone attract the same few complainers.  
**For a Staff Engineer.** Across teams you don't manage, regular coffees with engineers on dependent teams, and directly asking what is wrong with the plan, are how you learn the real blockers before they surface in a design review.  
**Sources.** YouTube: alexanderlyon ×3; Radical Candor ×3; Difficult Conversations ×1; Crucial Conversations ×1; The Hard Thing About Hard Things ×1; The 48 Laws of Power ×1; The Software Engineer's Guidebook ×1; The Manager's Path ×1 · evidence: assertion 7, research 2, anecdote 2, first-hand 1 · situations: 1on1-manager, skip-level, cross-team-alignment, meeting-facilitation, giving-feedback

> "develop dedicated channels to pass good information up the chain of command" — YouTube: alexanderlyon, 2tyTeBqplhc [04:03]

### D10.005 Go get the honest feedback · `core`

**Rule.** Actively ask for critical feedback, even when you're succeeding; don't trust polite praise or the absence of criticism.  
**Why it works.** People avoid hurting feelings, so you hear safe notes ('you speak a bit fast') or praise; friends hide your flaws while critics don't. All praise means people are holding back. Coachability keeps top performers improving.  
**How.** Ask directly and without flinching; ask people you work with often or an expert/structured setting; create safety first and react with 'you're right, tell me more'; listen to critics and opponents too; track your praise-to-criticism ratio.  
**Limits.** Random non-experts won't tell the truth and aren't qualified; if you react negatively, people walk the truth back.  
**For a Staff Engineer.** After an exec presentation, don't take 'great job' at face value; ask a trusted director what one thing would have made it land better.  
**Sources.** YouTube: askvinh ×5; The 48 Laws of Power ×1; YouTube: NewelOfKnowledge ×1; Radical Candor ×1 · evidence: assertion 4, anecdote 2, first-hand 2 · situations: receiving-criticism, presenting, 1on1-manager

> "you have to get really good at saying yeah yeah I think you're right tell me more that's really important sentence there" — YouTube: askvinh, RlDnw7NjhvE [11:09]

### D10.006 Build safety for hard truths · `standard`

**Rule.** Make it safe to raise doubts and problems, treat hiding as a symptom of fear, and don't let 'safety' language shut down serious concerns.  
**Why it works.** When people feel safe they take risks and the best ideas surface; when they fear looking dumb, problems stay hidden. Psychological safety means the truth can be heard, not comfort; safe teams have more conflict about ideas. Information hiding often stems from fear or exclusion. Unspoken feelings drive resistance and attrition management can't diagnose.  
**How.** Invite doubts openly. Treat hiding as a performance issue and look for its cause. Make feelings discussable so you can decide whether they should count.  
**For a Staff Engineer.** In design reviews, protect the person who says 'I think this won't work', and push back if someone calls their critique 'not psychologically safe'.  
**Sources.** YouTube: theseriouscto ×2; The Manager's Path ×1; Difficult Conversations ×1 · evidence: assertion 3, research 1 · situations: meeting-facilitation, design-review

> "Edmondson said it straight, psychological safety isn't about being nice. It's about creating conditions where the truth can actually be heard." — YouTube: theseriouscto, Ws5DqO8tydc [05:03]

### D10.007 Agree with the part that's true · `standard`

**Rule.** Find and say whatever part of a criticism you can agree with, admit real mistakes fast, and only then add context or disagree.  
**Why it works.** People mainly want to feel understood; agreeing with even a fraction, or with how it looks to them, removes the fight. Admitting a mistake before the critic can leaves them nothing to attack and they tend to minimize it.  
**How.** 'I can see why it looks that way' / 'That could be true' (without conceding the charge), then explain. If you disagree, confirm understanding, take time, and come back with a clear explanation of why.  
**Limits.** If you promise to come back and don't, it reads as passive-aggressive.  
**For a Staff Engineer.** When a peer says your migration plan ignored their team, open with 'You're right that we didn't consult you early' before explaining the constraints.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×2; YouTube: JeffersonFisher ×1; YouTube: NewelOfKnowledge ×1; Radical Candor ×1 · evidence: first-hand 2, assertion 2, anecdote 1 · situations: receiving-criticism, conflict-with-peer, being-blamed

> "if you only agree with 7% of what they're saying let them know" — YouTube: NewelOfKnowledge, VJFa_mmW-gw [05:05]

### D10.008 Sort criticism by validity and source · `standard`

**Rule.** Treat criticism as information: check whether it's right and whether the giver means it for your good; change if it is, let it go if not.  
**Why it works.** Sorting by validity and intent turns criticism into data instead of a verdict on who you are, and stops you absorbing criticism that isn't credible.  
**How.** Assume there's something useful in it; ask whether the source is credible and well-meaning; decide to act or drop it.  
**For a Staff Engineer.** After a contentious RFC thread, separate the comments that expose real gaps from the ones that are turf defence, and only revise for the former.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 2 · situations: receiving-criticism, written-proposal

> "if someone speaks ill of you or if someone speaks evil of you and they are right correct your behavior if they're wrong laugh at them" — YouTube: NewelOfKnowledge, xwCyIt3PkwA [37:34]

### D10.009 Hold the silence when you ask · `standard`

**Rule.** When you ask for criticism and get 'everything's fine', stay quiet and keep asking until you get a real answer.  
**Why it works.** People deflect at first and bosses soften feedback to avoid upsetting you; reassuring them loses the moment, while silence makes saying nothing harder than saying something.  
**How.** Have a ready, natural go-to question; make it safe (humor, frame weaknesses as normal); ask for the single most important improvement; wait through the pause. With your manager, say explicitly you want the criticism.  
**Limits.** Insisting must not become intimidation.  
**For a Staff Engineer.** In a 1:1 ask 'What's one thing I could do to make your job easier?' and let the silence sit instead of filling it.  
**Sources.** Radical Candor ×3; YouTube: askvinh ×1 · evidence: first-hand 2, anecdote 1, assertion 1 · situations: 1on1-manager, receiving-criticism, skip-level

> "One technique is to count to six before saying anything else, forcing them to endure the silence. The goal is not to be a bully but to insist on a candid discussion" — Radical Candor, Embrace the discomfort

### D10.010 Ask for feedback on a specific thing · `standard`

**Rule.** Ask for feedback on a specific piece of work or meeting, right after it, rather than general personal feedback.  
**Why it works.** Broad requests get vague answers; a fresh, specific situation makes it easy and safe to answer honestly, and asking after a bad meeting can even repair it.  
**How.** Privately, right after: 'How did I come across in that discussion?'  
**For a Staff Engineer.** After a tense cross-team meeting, ask one attendee privately whether you came across as dismissive.  
**Sources.** The Software Engineer's Guidebook ×2; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 2, assertion 1 · situations: receiving-criticism, meeting-facilitation

> "A technique that helped me in that was asking for feedback in a private chat immediately after the meeting, in particular after meetings that didn’t not go perfectly." — Staff Engineer: Leadership Beyond the Management Track, Dmitry Petrashko - What two or three factors were most important in you reaching Staff?

### D10.011 Commit to a visible change after criticism · `standard`

**Rule.** After receiving criticism, publicly commit to one or two small, concrete, visible changes and check back, rather than a vague resolution.  
**Why it works.** Vague goals can't be checked and change nothing; a specific, announced change is observable, and checking back shows the feedback mattered.  
**How.** Name the one or two changes, tell the people who gave the feedback, and later ask whether they've noticed a difference.  
**For a Staff Engineer.** After a skip-level says your design reviews run long, announce you'll circulate a one-page summary 24h ahead and timebox reviews to 45 minutes, then ask in a month if it helped.  
**Sources.** Radical Candor ×1 · evidence: first-hand 1 · situations: receiving-criticism, skip-level, meeting-facilitation

> "It mustn’t be something big and vague like, “Improve my relationships.” Much better if it’s something smaller but more tangible like, “I will disagree in person, not over email.”" — Radical Candor, SPEAKING TRUTH TO “POWER”

### D10.012 Reward people who disagree with you · `standard`

**Rule.** When someone challenges your position, especially a junior person, respond with visible openness, and on matters of opinion settle by data or defer to them.  
**Why it works.** People learn what's safe from how the senior person reacts, not from stated policy; one warm response to a hesitant disagreement makes speaking up feel safe, while juniors otherwise back down to rank.  
**How.** Relish heated challenges in public; give juniors something to disagree with and reward it; if it's opinion and you have no data, go with the less powerful person.  
**Limits.** Mostly needed for junior people; senior people don't need the coaching.  
**For a Staff Engineer.** When a mid-level engineer pushes back on your architecture in a review, thank them in the room and adopt their approach where it's only taste.  
**Sources.** Radical Candor ×2; YouTube: ALifeEngineered ×1 · evidence: first-hand 2, anecdote 1 · situations: design-review, meeting-facilitation, pushback-from-senior

> "I absolutely think one of my jobs is to train them to say no." — YouTube: ALifeEngineered, AJq-bo9tSCs [34:27]

### D10.013 Go first with openness and small admissions · `standard`

**Rule.** To make it safe for others to open up or admit mistakes, share a small mistake or something you're still learning first, and never demand openness you haven't shown.  
**Why it works.** People reciprocate disclosure: your admission gives permission, while staying closed asks them to take a risk you won't. Scared people hide risks that become outages. Juniors need to see that senior knowledge was learned, which makes learning openly safe. Small, tested disclosures let trust build at a comfortable pace.  
**How.** Admit a past mistake or something you're still figuring out; share how you reached conclusions; watch the response before sharing more, and keep modelling patiently with guarded people.  
**Limits.** Getting too personal too fast; expecting immediate reciprocity or pushing.  
**For a Staff Engineer.** Opening a postmortem with a production mistake you once made, or saying 'I didn't know this, here's how I figured it out' in a design review, gives everyone else permission.  
**Sources.** YouTube: alexanderlyon ×2; YouTube: JeffersonFisher ×1; YouTube: theseriouscto ×1; YouTube: JeffSu ×1; Radical Candor ×1; YouTube: NewelOfKnowledge ×1; The Staff Engineer's Path ×1 · evidence: first-hand 5, assertion 3 · situations: incident-postmortem, design-review, 1on1-manager, new-role

> "Share your own screw-ups first. If it's safe to fail, they'll stop hiding the errors that'll eventually kill your project." — YouTube: theseriouscto, u59WHLtfrAc [02:01]

### D10.014 Reward the first candor lavishly and visibly · `standard`

**Rule.** When you ask a group for criticism, endure the silence and respond to the first small piece of candor with generous, visible thanks and fast change.  
**Why it works.** People test whether candor is safe with trivial items; a visible, generous response and a quick change signal the criticism was welcome and unlock more substantive issues.  
**How.** Ask, then wait through the silence. Reward the first comment publicly, however small, and make a fast visible change in response.  
**For a Staff Engineer.** After asking a team for feedback on your RFC process, act visibly on the first small complaint so the real objections come next time.  
**Sources.** Radical Candor ×2 · evidence: first-hand 2 · situations: meeting-facilitation, receiving-criticism

> "The difficulty in soliciting criticism from the team I worked with in Japan, however, was enduring the silence." — Radical Candor, Start by asking for criticism, not by giving it

### D10.015 Visibly act on a share of the issues raised · `standard`

**Rule.** Give questions, ideas and complaints one organised channel; fix some quickly, explain publicly why not for others, and be honest about what sits with people above you.  
**Why it works.** Saying people 'should feel free' does nothing; a concrete system with visible, non-defensive answers proves you fix problems instead of shooting the messenger. Nobody expects you to fix everything, but fixing nothing destroys credibility, and an explicit rejection with reasons is a clearer signal than silence.  
**How.** Collect items in one place, answer respectfully in public, and sort them into fix / explain / escalate (roughly a third each), reporting back on every bucket including the declined items.  
**Limits.** Voting alone is not the best way to pick ideas; combine votes with judgment and talking to the people who raised them.  
**For a Staff Engineer.** After a dev-experience survey or tech-debt intake, ship fixes for the top pain points, explain why others won't change, and say which need leadership decisions.  
**Sources.** Radical Candor ×2; YouTube: alexanderlyon ×1 · evidence: first-hand 2, anecdote 1 · situations: meeting-facilitation, cross-team-alignment, team-crisis, skip-level, giving-feedback

> "You have to organize a system. But it needn’t be elaborate." — Radical Candor, ORANGE BOX

### D10.016 Hold regular skip-levels for unfiltered signal · `standard`

**Rule.** If you lead through other leads, hold regular skip-level conversations for every team, with the manager's consent, to hear information not filtered by the layers between.  
**Why it works.** Removing intermediate levels removes the filter. People are reluctant to criticise their own boss and new managers suppress criticism, so skip-levels surface it early and give people a low-cost channel for questions. Good systems keep redundant channels for bad news. Held only on troubled teams, skip-levels become a punishment signal.  
**How.** Make them universal, with consent and non-attributed notes; run short quarterly 1:1s with prepared prompts or group lunches. Treat them as a backup channel, not the primary one.  
**Limits.** They can become gripe sessions, imply the manager is presumed guilty, or teach people to bypass their manager. Individual ones stop scaling as headcount grows; in groups people won't complain about their manager; expect pushback from middle managers who feel left out.  
**For a Staff Engineer.** Occasional chats with engineers two levels down, in your tech leads' teams or in teams that depend on your platform, show how a change is really landing before it surfaces in reviews.  
**Sources.** Radical Candor ×2; An Elegant Puzzle ×1; The Manager's Path ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 4, assertion 1 · situations: skip-level

> "If you have skip level meetings only when there are problems on a team, then they will become a punishment rather than a welcome tool to help people develop their management skills." — Radical Candor, SPEAKING TRUTH TO “POWER”

### D10.017 Watch for early warning signs instead of trusting silence · `standard`

**Rule.** Treat a quiet team, changed 1:1s and rising turnover as signals, because people rarely report problems directly.  
**Why it works.** Disengagement in meetings and shifts in 1:1s are the earliest signs of unhappy people and hidden slippage. A quiet team may be compliant rather than committed: if raising risks gets you labelled negative, people stop. Small deniable retaliation from managers stays below formal-complaint level, so senior leaders hear nothing until people quietly leave.  
**How.** Keep regular 1:1s and attend some team meetings even when busy. Watch for: an engaged person going quiet, a lead who says all is well but skips 1:1s and gives vague updates, silent meetings, shifting priorities, 1:1s that are status-only, only good news, no criticism of you, no agenda, frequent cancellations. Track turnover under each manager rather than relying on an open door.  
**For a Staff Engineer.** A Staff engineer who stops hearing objections in design reviews should read it as a warning, not consensus; 'we thought you knew' is how quiet risks become sev-ones.  
**Sources.** The Manager's Path ×2; YouTube: GPlusAnimation ×2; YouTube: theseriouscto ×1; Radical Candor ×1 · evidence: assertion 3, first-hand 2, anecdote 1 · situations: 1on1-manager, skip-level, team-crisis, incident-postmortem

> "If the answer's no, your team isn't motivated. It's compliant. And compliance is a crap substitute for commitment." — YouTube: theseriouscto, sC0TWYj8LyU [05:02]

### D10.018 Listen for what isn't being said · `standard`

**Rule.** Notice taboo topics, silent nods and who volunteers, owns or deflects, not just what people say.  
**Why it works.** Cultures make some topics (ethical, personal, safety) unspeakable, so problems persist behind agreement that masks an intention never to act. Hot buttons and mismatched body language reveal motivations and hidden views.  
**How.** Track whether people volunteer information, own problems or point fingers, and which topics trigger emotion. When a room nods quickly on a hard topic, probe what will actually happen next.  
**For a Staff Engineer.** In cross-team alignment meetings, an easy 'yes' from a team that never staffs the work is the signal to follow up privately.  
**Sources.** YouTube: alexanderlyon ×2; The First 90 Days ×1 · evidence: anecdote 2, assertion 1 · situations: meeting-facilitation, cross-team-alignment, decision-request

> "CEO's job to listen between the lines for conversations that people want to" — YouTube: alexanderlyon, cgKSGjyNcXw [17:16]

### D10.019 Draw out the questions juniors won't ask · `standard`

**Rule.** Use your seniority to pull questions out of nervous people and to ask the 'obvious' questions yourself.  
**Why it works.** Juniors fear looking stupid and stay silent when confused; answering questions costs far less than confusion. When an expert asks an obvious question, the team takes it seriously and makes implicit risks explicit.  
**How.** Explicitly prompt people to ask. In reviews, voice the basic question others are avoiding.  
**For a Staff Engineer.** In a design review, ask 'what happens if this queue backs up?' even if it seems naive; it gives juniors permission to probe.  
**Sources.** The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1; The Staff Engineer's Path ×1 · evidence: assertion 2 · situations: design-review, meeting-facilitation

> "As a leader, you have a responsibility to make the implicit explicit." — The Staff Engineer's Path, Ask “obvious” questions

### D10.020 Don't feign surprise at what people don't know · `standard`

**Rule.** Never act surprised at someone's gaps, and reassure people who apologize for basic questions.  
**Why it works.** Feigned surprise makes people hide ignorance and learn slowly; reassurance builds a learning culture.  
**How.** Answer basic questions plainly; name the behavior if others do it.  
**For a Staff Engineer.** 'You don't know how DNS works?' from a Staff engineer stops a whole team from asking.  
**Sources.** The Staff Engineer's Path ×1 · evidence: anecdote 1 · situations: design-review

> "Don’t feign surprise, but go even further." — The Staff Engineer's Path, Feigned Surprise

### D10.021 Meet mistakes with kindness and make failure discussable · `standard`

**Rule.** Respond to mistakes with blameless curiosity, and create rituals where people share failures with automatic forgiveness.  
**Why it works.** Fear of blame hides information needed to learn; kindness in the moment is remembered for years. Public, positive rituals lower fear, encourage risk-taking and spread lessons.  
**How.** Ask what happened with curiosity; regularly share and celebrate novel failures and confessed mistakes.  
**Limits.** Repeat failures don't count; in get-it-right-first-time cultures such rituals can read as frivolous.  
**For a Staff Engineer.** In postmortems, Staff engineers who share their own past mistakes set the blameless tone.  
**Sources.** The Staff Engineer's Path ×1; Think Faster, Talk Smarter ×1; Radical Candor ×1 · evidence: first-hand 3 · situations: incident-postmortem, team-crisis

> "If someone made a mistake or discovered an edge case by breaking something, create an environment where everyone will feel safe talking through the event." — The Staff Engineer's Path, Avoid blame

### D10.022 Truth needs safety and time · `niche`

**Rule.** If you want the truth, make people feel safe and give them time; cornered people protect themselves.  
**Why it works.** Under uncertainty or duress, people, especially managers, default to sharing nothing or a protective untruth.  
**How.** Ask in advance, not on the spot; lower the stakes.  
**For a Staff Engineer.** Send your manager the hard question about reorg plans before the 1:1 rather than springing it in a group.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: first-hand 1, assertion 1 · situations: 1on1-manager, skip-level

> "I and I think all other managers lie more when caught without time to think through what do I want to say?" — YouTube: ALifeEngineered, Gf0pR4_bv-o [1:05:51]

### D10.023 Use tiny surveys to get unfiltered bad news · `niche`

**Rule.** Run short surveys of one to four questions on a specific issue, with results coming straight to you.  
**Why it works.** As information moves up the chain each layer drops negatives and stresses what flatters it; a short direct survey goes around the filter.  
**How.** Ask a few targeted questions on one issue and read the raw answers yourself.  
**Limits.** Long surveys give overwhelming results that need heavy interpretation.  
**For a Staff Engineer.** Before a platform roadmap review, send a three-question survey to consuming teams to hear the real pain rather than the managers' summary.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: assertion 1 · situations: cross-team-alignment

> "tends to leave off negative information and emphasize anything that makes" — YouTube: alexanderlyon, jel-URFc6Z0 [01:00]

### D10.024 Tell stories of people who spoke up · `niche`

**Rule.** Share short stories about team members who spoke up and helped the group do the right thing.  
**Why it works.** Holding them up as role models signals you want candour, not yes-men, and makes the path clearer for the next person.  
**How.** In team meetings, retell specific moments when someone raised a concern that changed the outcome.  
**For a Staff Engineer.** In a postmortem readout, name the engineer who flagged the risk early; it makes dissent safer in the next design review.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: anecdote 1 · situations: incident-postmortem, meeting-facilitation

> "And it begins to put people on notice that that's what we're looking for, that's really what we want. We don't want yes men and yes women." — YouTube: alexanderlyon, drWWKqn8PuQ [14:10]

### D10.025 Believe colleagues who report being doubted · `niche`

**Rule.** Don't dismiss colleagues' reports that their competence is doubted, even if you haven't lived it.  
**Why it works.** Denying someone's reported reality reproduces the problem they describe.  
**How.** Listen and take it seriously.  
**For a Staff Engineer.** When a colleague says their design input gets ignored, look at the evidence instead of saying 'I've never seen that'.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: anecdote 1 · situations: receiving-criticism, 1on1-manager

> "In many ways, when you start denying that reality, then you have the same problem." — YouTube: JeffersonFisher, Qriu_on8__A [12:05]

### D10.026 Take notes yourself in sensitive meetings · `niche`

**Rule.** In a sensitive feedback-gathering meeting, take notes on a shared screen and share them before it ends.  
**Why it works.** Taking notes shows you're listening and exposes misunderstandings; live correction builds trust.  
**How.** Type on a shared screen; let people correct; finalize before leaving.  
**For a Staff Engineer.** In a contentious retro, take the notes yourself on screen.  
**Sources.** Radical Candor ×1 · evidence: first-hand 1 · situations: meeting-facilitation, incident-postmortem

> "First, it shows you are listening and engaged. Second, it’s a great way to learn when you misunderstand something." — Radical Candor, SPEAKING TRUTH TO “POWER”

### D10.027 Boring meetings signal missing conflict · `niche`

**Rule.** Treat boring, overscripted meetings as a sign that healthy disagreement is missing and the team has no say.  
**Why it works.** Good meetings draw opinions out; when one leader talks the whole time or disagreement is shut down, people stop contributing to direction.  
**How.** Invite opinions and disagreement; stop doing all the talking.  
**For a Staff Engineer.** If your architecture review is a monologue with no pushback, start asking specific people for objections.  
**Sources.** The Manager's Path ×1 · evidence: assertion 1 · situations: meeting-facilitation

> "Good meetings have a heavy discussion element, where opinions and ideas are drawn out of the team." — The Manager's Path, Observe the Team

### D10.028 Surface early group conflict instead of suppressing it · `niche`

**Rule.** Treat conflict early in a group's work as a normal, productive stage and bring disagreements into the open.  
**Why it works.** Groups go through orientation, conflict, emergence and reinforcement. Suppressed disagreements return at the wrong moment.  
**How.** Give the group an orientation phase, then invite disagreement openly rather than smoothing it over.  
**Limits.** Skipping orientation and going straight to the task causes problems; stuffed conflict comes out late.  
**For a Staff Engineer.** At a new working group's kickoff, explicitly ask for objections to the proposed architecture before work starts.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: research 1 · situations: cross-team-alignment, meeting-facilitation

> "So they stuff it. They push it down. What ends up happening is it comes out at the wrong time later because those disagreements still exist." — YouTube: alexanderlyon, H8gryfMB2P4 [04:05]

## 2. Giving critical feedback

_Care and challenge at once: say the hard thing early, privately, live and specifically, about the work rather than the person, and make the fix a joint job._

### D10.029 Care personally and challenge directly · `core`

**Rule.** Combine visibly caring about the person with directly challenging their work, including hard truths about where they stand.  
**Why it works.** When people trust you care, they accept and act on praise and criticism and tell you what they really think. Candor delivered with care gives people time to adapt instead of being blindsided. When unsure how to apply a technique, returning to the two questions (am I caring? am I challenging?) guides behavior no rule covers.  
**How.** Check each piece of guidance against both questions. Tell people the honest truth about their position (e.g. market value) and pair it with what they can do about it.  
**Limits.** Works only if the other person understands both the care and the challenge are in good faith.  
**For a Staff Engineer.** Telling a senior engineer their promo case isn't there yet, with the specific gaps and a plan, is kinder than letting calibration surprise them.  
**Sources.** Radical Candor ×2; YouTube: ALifeEngineered ×1 · evidence: first-hand 2, assertion 1 · situations: giving-feedback, promo-case, 1on1-manager

> "“Radical Candor” is what happens when you put “Care Personally” and “Challenge Directly” together." — Radical Candor, RADICAL CANDOR

### D10.030 Say it straight and early; don't dilute it or fix it quietly · `core`

**Rule.** Don't avoid, delay, water down or silently fix work that isn't good enough; state the concern clearly and soon, as facts and impact plus an invitation, directly but not meanly.  
**Why it works.** Softened feedback or false praise gives a false signal; people usually sense their work is weak, and vague reassurance lets them deceive themselves and denies them the chance to fix it. Delay leaves them unaware until they stall or get fired. Being 'too nice' protects your own comfort and builds resentment until you explode. Leading with hint-questions becomes a guessing game and implies the issue is unspeakable.  
**How.** Name the concern, then inquire. Keep it to a few specific points: what happened, its impact, and an invitation to discuss. When dreading it, picture telling someone their fly is down, and focus on saying it rather than polishing it.  
**Limits.** Directness that becomes beating people up or showing superiority makes them defensive; honesty is not permission to be cruel.  
**For a Staff Engineer.** If a peer's design has a fatal scaling flaw, say so in the first minute of the review, not via Socratic hints, and don't quietly rewrite their flawed RFC section yourself.  
**Tensions.** The Software Engineer's Guidebook (Software Engineer's Guidebook) suggests first asking a question that lets the person explain or self-correct; Difficult Conversations says not to lead with questions.  
**Sources.** Radical Candor ×4; Difficult Conversations ×1; The Hard Thing About Hard Things ×1; The Software Engineer's Guidebook ×1; YouTube: askvinh ×1; The Charisma Myth ×1 · evidence: assertion 5, first-hand 4 · situations: giving-feedback, design-review

> "Watered-down feedback can be worse than no feedback at all because it’s deceptive and confusing to the recipient." — The Hard Thing About Hard Things, THE KEYS

### D10.031 Give feedback soon, often and to everyone equally · `core`

**Rule.** Give praise and criticism soon after the event in short informal moments, make it a frequent routine rather than a rare verdict, and give the same directness to everyone.  
**Why it works.** Feedback has a short half-life: delay makes it vague, contested and daunting, and bottled-up criticism eventually explodes. When feedback is routine, people stop reading hidden judgments into it, and practising small conversations removes the awkwardness from hard ones. Escalating directness breaks through brush-offs. Sparing some groups (e.g. women) criticism looks down on them and starves their growth; veiled jokes are disrespectful.  
**How.** Use two minutes between meetings; if you're too emotional, flag that you want to talk soon. Start gently but directly and get more direct if it doesn't land. Comment often, starting with positive recognition. Deliver very personal feedback directly and kindly, never via jokes or nicknames, and audit whether you give the same directness across people.  
**Limits.** Don't use 'a better moment' as an excuse, and don't nitpick trivia. Focusing mostly on weaknesses turns routine feedback into continuous criticism; some people dislike public praise.  
**For a Staff Engineer.** Right after a design review, DM the presenter one thing that worked and one to change; comment on drafts as a habit so your input on a big RFC doesn't feel like a rare verdict.  
**Sources.** Radical Candor ×5; The Manager's Path ×2; Think Faster, Talk Smarter ×1; YouTube: JeffSu ×1; Crucial Conversations ×1; The Hard Thing About Hard Things ×1; The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1 · evidence: assertion 9, first-hand 3 · situations: giving-feedback, design-review

> "impromptu guidance really, truly is something you can squeeze in between meetings in three minutes or less." — Radical Candor, Give feedback immediately

### D10.032 Criticise in private, praise in public · `core`

**Rule.** Give person-level criticism privately and only for the person's benefit; keep public settings for praise, given after checking who actually did what, and for open debate of ideas.  
**Why it works.** Public criticism hits the ego and humiliates people and bystanders, so the person stops hearing the content and trust is damaged; unsolicited public correction is often driven by a wish to feel superior. Public praise carries weight and spreads good practice, but careless praise misassigns credit, making the praised person look like a credit-taker and alienating other contributors.  
**How.** Pull the person aside or DM them and let them correct the record themselves; no Reply-All criticism. Verify who did what before praising publicly. Argue ideas openly. If you must interrupt someone in front of a group, do it as politely as possible.  
**Limits.** Some people find any public mention cruel, so it's a rule of thumb; wartime leaders sometimes deliberately break it. Telling someone to be quiet in front of a group is a last resort.  
**For a Staff Engineer.** If a colleague posts a wrong number in a launch thread or opens a bad PR, DM them rather than replying in the channel; before shouting out a project at all-hands, check the full contributor list.  
**Sources.** Radical Candor ×3; YouTube: askvinh ×1; The Software Engineer's Guidebook ×1; How to Win Friends and Influence People (updated 2022) ×1; YouTube: JeffersonFisher ×1; YouTube: alexanderlyon ×1; The Hard Thing About Hard Things ×1 · evidence: assertion 5, first-hand 3, anecdote 1 · situations: giving-feedback, meeting-facilitation, design-review, credit-stolen, presenting

> "one of the worst things we could ever do is giving feedback to someone in public in front of their peers especially because then sometimes they could their ego could get hit." — YouTube: askvinh, WvPdhqJF7dw [01:00]

### D10.033 Frame feedback as situation, behaviour and impact, then a request · `core`

**Rule.** Describe the concrete situation and observable behaviour, its impact on you and on the work, then ask for their view or make a specific request.  
**Why it works.** Objective facts are hard to dispute and avoid blanket judgments of intelligence or character, which trigger fight-or-flight and give nothing to fix. Owning the impact in the first person shows it matters and reduces the sense of blame; many people don't see how their work fits the bigger picture. Asking for their ideas makes them co-owner. Interrogating someone you know did wrong sets up a contest; stating facts keeps their dignity.  
**How.** Make clear you're on their side; state situation, behaviour and impact; then ask how they see it, as a 'we' question, or make a direct request if the issue is repeated or time is short, adding consequences if needed. Use the same structure for praise. Combine your observations with colleague input where available, and close on a constructive note.  
**For a Staff Engineer.** 'In Tuesday's review, the long tangent meant we didn't decide on the schema; how do you see it?' works better than 'you derail meetings', and beats asking a peer 'so what happened last night?' after a messy handoff.  
**Sources.** Radical Candor ×3; Think Faster, Talk Smarter ×3; The Software Engineer's Guidebook ×2; YouTube: JeffersonFisher ×1; YouTube: JeffSu ×1 · evidence: first-hand 6, assertion 3, research 1 · situations: giving-feedback, incident-postmortem, conflict-with-peer, 1on1-manager

> "Invitation: Third, extend a collaboration request to address the action or approach on which you are providing feedback." — Think Faster, Talk Smarter, Application #5 — Craft Your Content

### D10.034 Give feedback only from their corner · `standard`

**Rule.** Give feedback as an investment in the person's success, and let them feel you are on their side; never use it to build a case.  
**Why it works.** People take in feedback from someone they believe is in their corner; feedback meant to manipulate or rooted in wanting them to fail is rejected. Feedback that is secretly groundwork for firing feels personal and destroys trust. When people sense you have their interests at heart, criticism shifts from attack to help, and compassion shows in body language.  
**How.** Believe what you say and want them to succeed. If you have decided to let them go, have that separate conversation. Give criticism in private, aimed at behaviour not the person, and give it consistently, not only when upset.  
**Limits.** Inconsistent or mood-driven criticism leaves people unsure what right looks like.  
**For a Staff Engineer.** When reviewing a struggling engineer's design, make clear you want the design to ship and them to grow; if you are actually documenting for a performance case, the feedback will poison the relationship.  
**Sources.** The Hard Thing About Hard Things ×2; The Charisma Myth ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 2, anecdote 1, first-hand 1 · situations: giving-feedback

> "If she feels you and you are in her corner, then she will listen to you." — The Hard Thing About Hard Things, THE KEYS

### D10.035 Deliver serious feedback live, not in writing · `standard`

**Rule.** Give serious or constructive feedback in person or on video, at a moment the person can hear it, not by email, chat or feedback tools.  
**Why it works.** Written snippets strip out tone and relationship, so intent is easily misread; live, you see the reaction, adjust and clarify, which keeps trust intact. Public settings or bad days are nonteachable moments.  
**How.** Prefer in person, then video, then phone; choose the moment; use writing only as a follow-up summary.  
**Limits.** Never deliver something big, like a firing, by text.  
**For a Staff Engineer.** Take serious concerns about a peer's design to a call rather than a long Slack thread or a harsh review comment, and write the summary afterwards.  
**Sources.** Radical Candor ×2; Think Faster, Talk Smarter ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 3, first-hand 1 · situations: giving-feedback, calibration

> "Remember, the clarity of your guidance gets measured at the other person’s ear, not at your mouth." — Radical Candor, In person (if possible)

### D10.036 Make criticism specific, with the why and an example · `standard`

**Rule.** Name the concrete behaviour, explain why it matters, and offer a concrete example or next step instead of vague adjectives.  
**Why it works.** Words like 'complicated' or 'make this clearer' leave people unable to change and can signal the topic is too shameful to discuss; a bare instruction fixes one instance but they won't know what to do next time. With hindsight, the gap between what they did and could have done shows how to improve, even for top performers. 'You' statements feel like an attack.  
**How.** Point to the specific thing, give the reason, and offer a concrete rewrite or next step; open with 'I noticed...'. Include improvement ideas in every review, however well the person did.  
**For a Staff Engineer.** Replace 'unclear' on a design doc with 'I noticed the failure-modes section skips retries; on-call will need it, so a table like this would help'.  
**Sources.** Radical Candor ×1; YouTube: JeffSu ×1; YouTube: NewelOfKnowledge ×1; High Output Management ×1; The Staff Engineer's Path ×1; YouTube: askvinh ×1 · evidence: assertion 4, first-hand 2 · situations: giving-feedback, design-review, calibration

> "it's better to say you lost the room when you shared seven different" — YouTube: JeffSu, 84kPR_NDjI8 [03:02]

### D10.037 Critique the work, not the person · `standard`

**Rule.** Talk about 'the proposal', not 'your proposal'; say what is wrong with the work and why, replace labels with specific gaps, and help the person get back on track.  
**Why it works.** Making the artifact a third object puts you side by side looking at it, so the recipient doesn't feel attacked. Labels like 'not technical enough' describe who someone is rather than what they can change and offer no path; a bare verdict leaves no path either. Criticism lands when it is clear, reasoned and paired with investment in improvement.  
**How.** Refer to the work as a separate object; replace labels with specific missing experience, knowledge or skills; explain the reasoning, then help plan the fix. Use feedback categories to describe guidance, never a person.  
**Limits.** With highly accomplished people you may need stronger language to break through their filters.  
**For a Staff Engineer.** In design review, 'the rollout plan doesn't cover rollback; let's work through options' lands better than 'you didn't think about rollback'; in calibration, ask what specific skill 'not technical enough' means.  
**Sources.** YouTube: JeffersonFisher ×2; Radical Candor ×2; The Staff Engineer's Path ×1 · evidence: assertion 4, anecdote 1 · situations: giving-feedback, design-review, calibration

> "anytime you need to be critical of something try to be critical of the inanimate object" — YouTube: JeffersonFisher, sELt0_QfR0U [15:07]

### D10.038 Make corrections a joint problem-solving conversation · `standard`

**Rule.** Point out the problem, invite the person to challenge your view, and work out the fix together, phrasing requests as what you want rather than as a verdict.  
**Why it works.** The person doing the work usually has more data than the person giving feedback, and criticism without a workable path leaves people nowhere to go. Speaking as an authoritative judge puts people on the defensive; 'can we try' signals the same standard applies to everyone, and people accept conclusions they reach themselves. 'Don't' instructions plant the unwanted behaviour.  
**How.** State the problem, ask what they see, accept they may know more, and agree next steps together. Guide with questions, say 'can we try to…', and state the behaviour you want in positive terms. Calibrate bluntness to the trust you have.  
**Limits.** Feedback that becomes discouraging, or bluntness beyond the trust in the relationship.  
**For a Staff Engineer.** 'I think this sharding scheme will hot-spot; what am I missing?' or 'can we add a test for the retry path?' gets acted on faster than 'you need to test this'.  
**Tensions.** How to Win Friends and Influence People (updated 2022) (How to Win Friends) advises pointing out mistakes indirectly by hinting; Crucial Conversations, see D10.031 and Radical Candor, (Crucial Conversations, Radical Candor) insist on direct delivery.  
**Sources.** The Hard Thing About Hard Things ×1; YouTube: askvinh ×1; Think Faster, Talk Smarter ×1; YouTube: JeffersonFisher ×1; The Charisma Myth ×1; The Software Engineer's Guidebook ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: assertion 5, first-hand 1, anecdote 1 · situations: giving-feedback, design-review

> "your goal should be for your feedback to open up rather than close down discussion. Encourage people to challenge your judgment and argue the point to conclusion." — The Hard Thing About Hard Things, FEEDBACK IS A DIALOGUE, NOT A MONOLOGUE

### D10.039 Be clear and keep their confidence · `standard`

**Rule.** Make criticism unambiguous and actionable while making clear you still believe in the person.  
**Why it works.** Clarity makes the message land; preserving their sense that you believe in them keeps them motivated. Having the conversation at all shows investment, and stating it turns criticism into a vote of confidence.  
**How.** Say exactly what's wrong and give specific coaching on how to improve; talk about direction and ask for their help rather than voicing displeasure; close with 'I believe in you'. If it lands too hard, don't retract: state what you don't think and what you do.  
**Limits.** Harsh shorthand can feel like bullying; only claim the broader positive belief if it's true.  
**For a Staff Engineer.** Telling a tech lead their rollout plan is unsafe: be specific about the gaps, then 'I'm raising this because I want you leading the next one.'  
**Sources.** YouTube: JeffersonFisher ×3; Radical Candor ×1; Crucial Conversations ×1; YouTube: alexanderlyon ×1 · evidence: assertion 3, first-hand 2, anecdote 1 · situations: giving-feedback, 1on1-manager

> "You need to do that in a way that does not call into question your confidence in their abilities but leaves not too much room for interpretation" — Radical Candor, YOUR RELATIONSHIPS ARE CORE TO YOUR JOB

### D10.040 Frame hard feedback with care · `standard`

**Rule.** Set up negative feedback deliberately: right time and place, a caring frame, permission, genuine praise, specifics, and a warm tone that doesn't flip at the critique.  
**Why it works.** Being pulled aside puts people on alert; unframed criticism lands as a verdict on the person. Sincere praise and permission lower defenses and give control; a sudden cold tone after the compliment undoes it.  
**How.** Wait for a gap after high-emotion moments; say it comes from care and is meant to help; ask permission; praise real strengths of comparable weight; give specific improvements; end on how far they've come.  
**Limits.** Trivial praise before serious criticism feels forced; blunt delivery is sometimes needed.  
**For a Staff Engineer.** Debriefing a junior after a rough incident-review presentation: wait until the next day, frame it as growth, then cover what worked and the two things to change.  
**Tensions.** Radical Candor, see D10.063 (Radical Candor) warns against formula praise and the feedback sandwich; most people see through it.  
**Sources.** YouTube: askvinh ×5; How to Win Friends and Influence People (updated 2022) ×1; Think Faster, Talk Smarter ×1 · evidence: assertion 5, first-hand 1, anecdote 1 · situations: giving-feedback

> "you must keep that caring tonality moving forward so I'd start with something positive I'd frame the feedback I'd give the feedback and I'd end again with something great" — YouTube: askvinh, rDHzMk2yTvM [01:00]

### D10.041 Skip the sandwich; get to the point · `standard`

**Rule.** Don't wrap criticism or bad news in praise-criticism-praise or small talk; give a one-line warning, state it in the first sentences, and own it.  
**Why it works.** Experienced people see the sandwich coming: the 'but' cancels the praise, compliments read as untrue, and repeated use teaches people to brace whenever you praise them. A short heads-up prepares the listener, and getting to the point keeps discomfort intense but brief, while small talk prolongs dread. Shielding people from hearing no stunts their growth and implies they can't cope.  
**How.** Label it ('I have hard news'), state it, and own the decision in 'I' terms rather than reciting their failings; keep praise separate and genuine, at a different moment.  
**Limits.** The sandwich can help beginners open up and keeps focus on behaviour, but fails with senior people or when repeated.  
**For a Staff Engineer.** When rejecting a senior peer's proposal, give a one-line heads-up and the decision instead of 'great doc, but... anyway, nice work'.  
**Tensions.** The Charisma Myth, see D3.052 (The Charisma Myth) advises opening a critical conversation by affirming the person's value; D10.040 recommends a caring frame with genuine praise first.  
**Sources.** YouTube: JeffersonFisher ×5; The Hard Thing About Hard Things ×1 · evidence: assertion 4, first-hand 2 · situations: giving-feedback, saying-no, firing

> "It only gets harder if you start with the easy" — YouTube: JeffersonFisher, YmezpHIFmeE [1:07:47]

### D10.042 Criticize with humility · `standard`

**Rule.** Deliver criticism humbly: admit your own similar mistakes, allow that you may be wrong, and keep your own anxieties out of it.  
**Why it works.** Humility removes the status threat in criticism and separates the problem from a fixed personality flaw, showing you're on their side; your own nerves leaking in make the talk about your comfort.  
**How.** Share a similar failure first; say what you see and invite correction; be helpful, immediate, in person; don't personalize.  
**For a Staff Engineer.** When telling a senior engineer their design doc was hard to follow, mention that your first RFCs had the same problem and what fixed it.  
**Sources.** Radical Candor ×2; How to Win Friends and Influence People (updated 2022) ×1; High Output Management ×1 · evidence: first-hand 2, assertion 2 · situations: giving-feedback

> "Be humble, helpful, offer guidance in person and immediately, praise in public, criticize in private, and don’t personalize." — Radical Candor, Understand the perilous border between Obnoxious Aggression and Radical Candor

### D10.043 Earn trust before stepping up criticism · `standard`

**Rule.** Build trust first, through regular genuine praise, career talks, good 1:1s and personal interest, before you increase the criticism you give.  
**Why it works.** Criticism lands as fair only when people trust you care and see you notice their good work; without that base it's heard as hostility.  
**How.** Give genuine positive feedback regularly; ask for feedback; learn about their lives; then raise the bar on critique.  
**Limits.** Feedback given without a base of trust and shared values is heard as criticism.  
**For a Staff Engineer.** Joining a new team as Staff, spend the first weeks recognizing good work and learning people before critiquing their codebase.  
**Sources.** Radical Candor ×1; The Manager's Path ×1; YouTube: theseriouscto ×1; YouTube: alexanderlyon ×1 · evidence: assertion 4 · situations: new-role, giving-feedback, 1on1-manager

> "After you have explained Radical Candor, asked for guidance, had career conversations, and improved your 1:1 conversations, you’ll notice that you are earning your team’s trust and building a better culture." — Radical Candor, PROVE YOU CAN TAKE IT BEFORE YOU START DISHING IT OUT

### D10.044 Tune feedback to how this person receives it · `standard`

**Rule.** Judge your feedback by how the listener hears it and adjust tone, words and format to the person, not to your mood.  
**Why it works.** People differ greatly in sensitivity; the same words can land as useful, too soft, or crushing, and culture changes what feels respectful. Intent is not reception. People new to something take remarks from senior figures very personally, so one careless line can wreck their week. Some people like to prepare and do better reading feedback in advance; anxious people over-interpret written words.  
**How.** Watch each person's reaction and adjust. Choose words carefully. Decide per person whether to send written feedback first or deliver it in person first.  
**For a Staff Engineer.** A blunt review comment that a peer Staff engineer shrugs off can flatten a new grad; adjust to who is reading.  
**Sources.** Radical Candor ×3; The Hard Thing About Hard Things ×1; YouTube: askvinh ×1 · evidence: first-hand 3, assertion 2 · situations: giving-feedback, design-review

> "You have to adjust for each individual. You have to be not just self-aware but relationally and culturally aware." — Radical Candor, PROVE YOU CAN TAKE IT BEFORE YOU START DISHING IT OUT

### D10.045 Limit feedback to one or two points · `standard`

**Rule.** Deliver only the one or two most important messages and save the rest for later.  
**Why it works.** People have finite capacity for messages about their own performance; overload means they walk away with nothing.  
**How.** Pick the highest-impact changes and hold the rest.  
**For a Staff Engineer.** In a design review of a junior's first doc, raise the two issues that would sink it, not all twenty nits.  
**Sources.** High Output Management ×1; Think Faster, Talk Smarter ×1 · evidence: assertion 2 · situations: giving-feedback, design-review

> "You may possess seven truths about his performance, but if his capacity is only four, at best you’ll waste your breath on the other three." — High Output Management, On the One Hand…On the Other Hand…

### D10.046 Point the feedback conversation forward · `standard`

**Rule.** Spend at most half of a feedback conversation on the past, have the person propose the plan, and end on next steps.  
**Why it works.** People, especially high-ego ones, reject information about past deficiencies but are open about future goals. Looking forward stops high performers coasting and low performers despairing; the plan they propose shows whether they took it in. Endings shape memory of the conversation.  
**How.** Frame around what is needed for the next stage. Ask them for the plan. Close with next steps, appreciation for how they took it, and something to look forward to.  
**For a Staff Engineer.** In a post-incident 1:1 with the owning engineer, move quickly to what they'll change and let them draft it.  
**Sources.** Radical Candor ×1; Power: Why Some People Have It and Others Don't ×1; The Charisma Myth ×1 · evidence: first-hand 1, anecdote 1, assertion 1 · situations: giving-feedback, incident-postmortem, 1on1-manager

> "I often thought I had been clear and realized the person hadn’t understood me only when I heard the plans they were formulating as a result of the review." — Radical Candor, Performance reviews

### D10.047 Expect anger when you deliver hard truths · `standard`

**Rule.** Accept that challenging people will sometimes make them angry or tearful; acknowledge it and help, without retreating into softness, ceasing to care, or treating their reaction as proof you did wrong.  
**Why it works.** People avoid ugly truths and whoever forces disenchantment absorbs the resentment. Strong emotion pulls you to give ground, go cold, or both. Guilt makes you defensive, which leads to patronizing or cold behaviour; anger is fleeting when the person knows you care.  
**How.** Expect it in advance. When it comes, acknowledge the hurt, don't minimize the problem, and keep both care and challenge.  
**For a Staff Engineer.** When telling a strong engineer their promo isn't happening this cycle and why, stay with them through the frustration without walking back the feedback.  
**Sources.** Radical Candor ×3; The 48 Laws of Power ×1 · evidence: assertion 3, first-hand 1 · situations: giving-feedback, promo-case, calibration

> "When confronted with somebody who is really upset, really angry, or shutting down, most people retreat to Ruinous Empathy." — Radical Candor, Think of a simple example

### D10.048 Criticism rarely changes behaviour; filter it · `standard`

**Rule.** Don't criticise, condemn or complain about people by reflex; not every critical thought needs saying, and what you say should be measured.  
**Why it works.** Criticism puts people on the defensive, wounds their pride, and can breed resentment that lasts decades even when deserved; it often lands on things they already feel bad about.  
**How.** Hold back unhelpful criticism, look for their virtues, and if you speak, make it kind, measured and supportive.  
**For a Staff Engineer.** A sarcastic code-review comment may be remembered by the author for years; reserve criticism for what matters and phrase it supportively.  
**Tensions.** YouTube: NewelOfKnowledge warns that people who ban all negativity may be dodging criticism - avoiding criticism shouldn't become a no-negativity rule.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×2; YouTube: NewelOfKnowledge ×2; YouTube: askvinh ×1 · evidence: assertion 3, anecdote 1, first-hand 1 · situations: giving-feedback, design-review

> "Criticism is futile because it puts people on the defensive and usually makes them strive to justify themselves. Criticism is dangerous because it wounds a person’s precious pride, hurts their sense of importance, and arouses resentment." — How to Win Friends and Influence People (updated 2022), 1 “If You Want to Gather Honey, Don’t Kick Over the Beehive”

### D10.049 Address the individual, not the group · `standard`

**Rule.** Give behavior feedback to the specific person causing the problem, not via group meetings, blanket reminders or team-building.  
**Why it works.** Offenders either don't know or don't care and assume general messages are about someone else, while everyone else feels punished and loses time.  
**How.** Have a direct private conversation with the people involved.  
**Limits.** An employee who points this out in a meeting may be labelled difficult.  
**For a Staff Engineer.** If one engineer keeps merging without review, talk to them; don't send a team-wide 'reminder about review policy'.  
**Sources.** YouTube: GPlusAnimation ×4 · evidence: anecdote 3, assertion 1 · situations: giving-feedback

> "So, my question is if someone is doing something wrong or something that they shouldn't be doing, and you're addressing everyone as a whole, how is that person going to know that it's their behavior that needs to change?" — YouTube: GPlusAnimation, GXuMT8HM_WQ [08:08]

### D10.050 When the other person cries, carry on normally · `standard`

**Rule.** When someone tears up in a hard conversation, don't comment, act inconvenienced or fuss; keep eye contact, slow down a little and keep engaging.  
**Why it works.** Remarks like 'this again?' shame people, and rushing to comfort makes them manage your discomfort and takes away their choice. Treating tears as a normal reaction respects them, and staying on topic also neutralises tears used to derail.  
**How.** Keep listening and nodding, carry on a little slower, leave choices to them, and defer side issues until after.  
**Limits.** It depends on the person and context; sometimes offering a break is right. Most tears are genuine, not manipulative. Handing tissues instantly can trigger more tears.  
**For a Staff Engineer.** Delivering hard feedback to a mentee or in a postmortem, keep a steady, kind pace if they tear up rather than stopping the meeting or ploughing on coldly.  
**Tensions.** Radical Candor (Radical Candor) and YouTube: JeffersonFisher recommend creating small pauses (fetching tissues, offering water); YouTube: JeffersonFisher and YouTube: JeffersonFisher say offering breaks makes the tears the focus.  
**Sources.** YouTube: JeffersonFisher ×8; Radical Candor ×1 · evidence: assertion 7, first-hand 2 · situations: giving-feedback, 1on1-manager, incident-postmortem

> "You you're taking away their own decision, their own autonomy to choose what they need to do." — YouTube: JeffersonFisher, j_TtRhseqOo [11:09]

### D10.051 Label which comments block · `core`

**Rule.** Say explicitly whether each review comment is blocking, optional, or just information, and say clearly when you approve.  
**Why it works.** From a senior person, a bare suggestion reads as a veto or hidden disapproval, and silence reads as doubt; with many reviewers everyone waits. Labelling lets authors keep ownership and avoids friction over trivia while holding the bar.  
**How.** Mark nits as non-blocking, be firm on principle and flexible in practice, and give an explicit 'approved'.  
**Limits.** Too many nitpicks frustrate authors and distract from important issues.  
**For a Staff Engineer.** On an RFC, prefix comments with 'blocking' or 'non-blocking' and end with a clear approve so the team isn't waiting on your silence.  
**Sources.** The Staff Engineer's Path ×2; The Software Engineer's Guidebook ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 3, first-hand 1 · situations: design-review, written-proposal

> "Make your feedback explicitly non-blocking." — Staff Engineer: Leadership Beyond the Management Track, To lead, you have to follow

### D10.052 Review code without crushing juniors · `standard`

**Rule.** Watch how your review comments land on less experienced engineers, let good-enough approaches stand, and switch to talking when there's a lot to change.  
**Why it works.** Comments from a Staff engineer intimidate regardless of intent; juniors may not push back, and constant overruling makes them feel inadequate and stop seeing you as a resource. You can also see review dynamics and nudge the team's habits.  
**How.** When a change needs heavy rework, pair or talk instead of a wall of comments; keep the tone human. Model good reviews and give feedback on others' reviews.  
**For a Staff Engineer.** If a junior's PR needs a redesign, call them instead of leaving 30 comments.  
**Sources.** The Staff Engineer's Path ×2; The Software Engineer's Guidebook ×1 · evidence: assertion 3 · situations: design-review, giving-feedback

> "Sometimes it’s better to let someone set a pattern that’s *good enough* and not overrule them, even if you would have done it better." — The Staff Engineer's Path, Be an exemplar, but not a bottleneck

### D10.053 Open corrections by removing the worst-case fear · `niche`

**Rule.** Start a corrective conversation by naming it as uncomfortable, ruling out the worst-case fear, and positioning yourself on their side.  
**Why it works.** Removing the worst case (e.g. being fired) defuses anxiety so they can hear the content; 'side of the table' framing makes correction a joint project.  
**How.** Say this is uncomfortable, state what is not happening, then frame the issue as something you'll work on together.  
**For a Staff Engineer.** Before telling a peer their service caused the outage pattern, say plainly this isn't about blame or their standing, then work the fix together.  
**Tensions.** YouTube: JeffersonFisher, see D10.041 says to get to the point fast after a one-line warning; this opening must stay short to fit that.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: giving-feedback, incident-postmortem

> "this is going to be an uncomfortable conversation. No one's getting fired today. But we have some things we need to deal with." — YouTube: JeffersonFisher, L3dID9caPxQ [1:08:47]

### D10.054 Check whether all they hear from you is criticism · `niche`

**Rule.** If you are always the one pushing for change and the other person withdraws, check whether criticism is all they hear from you.  
**Why it works.** One person's effort to improve things can feel to the other like being told they're inadequate, so they pull back further.  
**How.** Balance requests for change with appreciation and clarity.  
**Limits.** If you're already kind, clear and appreciative and they still don't engage, the issue is whether they care.  
**For a Staff Engineer.** If a team you keep sending 'quality' feedback to has stopped responding, try acknowledging what they've improved before the next ask.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: assertion 1 · situations: giving-feedback, cross-team-alignment, conflict-with-peer

> "Or are you being quite harsh, demanding, critical? >> Is all that they hear from you what they're doing wrong?" — YouTube: JeffersonFisher, r5JpRpz7KRw [1:00:52]

### D10.055 Say what's out of scope · `niche`

**Rule.** When giving feedback, state explicitly what you are not going to discuss.  
**Why it works.** Scoping keeps both people focused and keeps the recipient from feeling everything is under attack.  
**How.** Open with the one topic and say what's off the table.  
**For a Staff Engineer.** In a tough review conversation with a mentee, 'this is only about the incident comms, not your technical work' keeps it from feeling like a referendum.  
**Sources.** Think Faster, Talk Smarter ×1 · evidence: assertion 1 · situations: giving-feedback

> "By scoping the conversation this way, you help both the recipient and yourself to focus." — Think Faster, Talk Smarter, Step #1: Provide Information

### D10.056 Use review to pass on judgment · `niche`

**Rule.** Treat code review as transferring judgment rather than a gate, backed by live mentoring.  
**Why it works.** A gate catches one bug; passing on judgment builds an engineer who won't write it next month, so returns compound.  
**How.** Explain the why in reviews; pair live.  
**For a Staff Engineer.** Explain the concurrency reasoning in review comments and offer a pairing session.  
**Sources.** YouTube: theseriouscto ×1 · evidence: assertion 1 · situations: giving-feedback

> "Stop thinking about code review like it's a gate. Start thinking about it like a transfer of judgment. The goal isn't to catch this bug in this PR. The goal is to build an engineer who doesn't write that bug next month." — YouTube: theseriouscto, fFIjrtH6qjc [08:09]

### D10.057 Code review needs a feedback culture underneath · `niche`

**Rule.** Code reviews only work where people can speak without fear and assume good faith.  
**Why it works.** Reviews are structured feedback; if opinions aren't valued or feedback feels like criticism, reviews become unproductive.  
**How.** Build the feedback culture before tightening review rules; keep comments aimed at helping improve.  
**Limits.** Feedback that doesn't help someone improve isn't constructive.  
**For a Staff Engineer.** If reviews on your team are tense, fix trust and norms first rather than adding more reviewers.  
**Sources.** YouTube: theseriouscto ×1 · evidence: first-hand 1 · situations: design-review, giving-feedback

> "feedback culture means that team members can say anything without fear otherwise you don't have a feedback culture" — YouTube: theseriouscto, b-fCAq1b89c [03:03]

## 3. Praise, recognition and credit

_Make appreciation specific, sincere and spoken; give credit and visibility away and sponsor people where career decisions are made._

### D10.058 Say specific, sincere praise out loud · `core`

**Rule.** Actually voice the appreciation you think, naming the exact thing someone did and why it mattered, not 'great job'.  
**Why it works.** Specific praise shows you paid attention, tells people what to keep doing and is believable; generic praise or labels read as flattery and carry no information. People only have access to what you say, and professionals skip compliments assuming they're awkward or unimportant. Naming the contribution is remembered for years. Comparisons to yourself make it about your insecurity, and appearance compliments often land wrong at work.  
**How.** When you notice a positive thought about someone, say or write it that day, in person or in a personal note. Name the concrete act, competence or trait and why it mattered to you. With people who deflect, describe the effect you saw or ask 'how did you come up with that?'. Get creative with rewards, including removing work people don't want. When praised yourself, say thank you rather than deflecting.  
**Limits.** Generic, perfunctory or out-of-character praise reads as fake.  
**For a Staff Engineer.** In a launch thread, call out 'Priya's backfill script that let us cut over with zero downtime' instead of 'thanks team', or write a peer's manager a note naming what they did and what it saved.  
**Sources.** YouTube: JeffersonFisher ×5; YouTube: alexanderlyon ×4; How to Win Friends and Influence People (updated 2022) ×3; YouTube: askvinh ×3; Radical Candor ×3; The Software Engineer's Guidebook ×2; YouTube: NewelOfKnowledge ×2; YouTube: JeffSu ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: assertion 12, first-hand 8, anecdote 2, research 2 · situations: giving-feedback, small-talk, 1on1-manager

> "Don’t fall into the trap of saying nice things you don’t mean." — The Software Engineer's Guidebook, 4. GIVING FEEDBACK — Better ways to give positive feedback

### D10.059 Give credit away and take the blame · `core`

**Rule.** Spread credit broadly and publicly to the people who made the wins, shield your team from blame, and show through decisions that you put them before your own credit.  
**Why it works.** Credit-stealing and blame-shifting come from insecurity; teams notice and stop going the extra mile. When people believe the leader puts them first, they treat the organisation as their own and enforce standards on each other; at senior levels success rides on others, and recognition creates momentum.  
**How.** Name contributors publicly; absorb criticism yourself; fight for their rewards and sacrifice your own when needed.  
**Limits.** It can't be faked.  
**For a Staff Engineer.** In the exec update for a cross-team migration, name the engineers who did the work and push the shout-out to them; in the postmortem, own the gap yourself.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: theseriouscto ×1; The Hard Thing About Hard Things ×1 · evidence: assertion 1, first-hand 1, anecdote 1 · situations: exec-update, incident-postmortem, credit-stolen, team-crisis

> "Spread spread the credit broadly because your team's success is your own success and insulate them from the blame" — YouTube: JeffersonFisher, J6V3oPNBrac [25:15]

### D10.060 Sponsor people where it counts · `core`

**Rule.** Use your position to open doors: create visibility, pass on openings, make introductions, and speak up for people where career decisions are made, even if it means losing them to another team.  
**Why it works.** Access to audiences and senior people speeds careers. Staff engineers hear about venues and openings first and reach closed rooms others can't; sharing costs almost nothing. Helping valued people move keeps talent in the company, and other top performers watch how they are treated.  
**How.** Invite others to present your work, nominate them for programmes, forward opportunities, introduce mentees to people in your network, speak for people in calibration and staffing, and personally drive transfers for people who'd otherwise leave.  
**For a Staff Engineer.** Speak for a senior engineer's promotion in a calibration you sit in, have the builder present at the architecture forum, and introduce a mentee to the Staff engineer leading the area they want to grow into.  
**Sources.** The Software Engineer's Guidebook ×2; Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1; High Output Management ×1 · evidence: assertion 4, first-hand 1 · situations: promo-case, calibration, networking

> "Start thinking intentionally about creating opportunities for other engineers you work directly with to grow their skills and get access and visibility to others in the company that they usually wouldn’t." — Staff Engineer: Leadership Beyond the Management Track, Ras Kasa Williams - Staff Engineer at Mailchimp / What about a piece of advice for someone who has just started as a Staff engineer?

### D10.061 Tell them the impact on you · `standard`

**Rule.** Give appreciation as what they did, its effect on you, and why it mattered to you.  
**Why it works.** Generic praise judges the person and reveals nothing; tying it to an action and your felt impact makes it concrete, credible and gives them the sense of having made a difference.  
**How.** 'When you X, I felt Y, because Z.'  
**Limits.** It's longer than ordinary compliments.  
**For a Staff Engineer.** 'When you wrote the migration runbook, I stopped worrying about the on-call handoff' tells a peer more than 'nice doc'.  
**Sources.** YouTube: NewelOfKnowledge ×2; The Charisma Myth ×1 · evidence: assertion 2, research 1 · situations: giving-feedback

> "The most effective and credible compliments are those that are both personal and specific." — The Charisma Myth, Expressing Appreciation

### D10.062 Praise the strength behind the act; give a reputation to live up to · `standard`

**Rule.** Connect a specific moment of someone at their best to the underlying strength and its result, and treat a trait you want to develop as one they already have.  
**Why it works.** Compliments tell people how you see them and shape their identity; people live up, or down, to the reputation others give them, and focusing on strengths improves performance.  
**How.** Name the moment, the strength it shows, and the result; to grow a trait, say something like 'you're great at making things clear' to someone you want writing clearer docs.  
**Limits.** Calculated compliments aren't sincere; negative labels ('troublemaker') make people live down to them.  
**For a Staff Engineer.** In a promo packet comment: 'her calm triage in the Q3 outage shows the judgment we need from Staff'; tell a mentee they're the person people trust to run incident reviews.  
**Tensions.** YouTube: NewelOfKnowledge says praise effort and specifics rather than general traits; Influence: The Psychology of Persuasion (New and Expanded) says praise the trait behind the behaviour.  
**Sources.** YouTube: alexanderlyon ×3; Influence: The Psychology of Persuasion (New and Expanded) ×1; YouTube: NewelOfKnowledge ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: anecdote 2, assertion 2, research 2 · situations: giving-feedback, promo-case

> "make sure to identify a specific example of when you saw the" — YouTube: alexanderlyon, 4i7YmZ9EDIs [33:27]

### D10.063 Never fake or weaponize praise · `standard`

**Rule.** Only praise what you mean, don't inflate it or use it to get something, and pair it with honest criticism.  
**Why it works.** People detect insincere or leveraged praise and then distrust all of it; a manager who only praises leaves people blindsided at review time. Honest praise and criticism keep the review system credible.  
**How.** Don't follow praise with a request; avoid fixed praise ratios; when reviewing work, praise what's genuinely good and be fully honest about what isn't.  
**Limits.** Overcorrecting into constant critique can become micromanagement.  
**For a Staff Engineer.** When asked to review a colleague's promo doc, don't just say 'looks great'; flag the weak evidence too.  
**Sources.** YouTube: NewelOfKnowledge ×1; YouTube: askvinh ×1; Radical Candor ×1; YouTube: ALifeEngineered ×1; High Output Management ×1; The Staff Engineer's Path ×1 · evidence: assertion 4, first-hand 2 · situations: giving-feedback, calibration

> "I don't want to tell people good job if I don't mean it." — YouTube: ALifeEngineered, o7Asyo9s2_M [12:14]

### D10.064 Praise in front of the group · `standard`

**Rule.** When people meet high expectations, recognize them specifically, by name and in front of others, including quiet contributors.  
**Why it works.** Public, specific recognition makes people feel seen and shows everyone what good looks like, making them want it too.  
**How.** Name the detail they put thought into; thank quiet contributors individually.  
**For a Staff Engineer.** In the all-hands demo, credit the engineer who did the unglamorous data migration by name.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×1; YouTube: JeffersonFisher ×1 · evidence: anecdote 1, first-hand 1 · situations: giving-feedback, meeting-facilitation

> "You're telling people what right looks like and you're encouraging them to do more of that." — YouTube: JeffersonFisher, -vmapZxDk8E [11:05]

### D10.065 Grow behaviour by praising what's working · `standard`

**Rule.** Reinforce and specifically praise the behaviour you want, including small improvements, rather than punishing what you don't want.  
**Why it works.** Rewarded behaviour is learned faster and retained longer; punishment breeds resentment. 'Glass half empty' suggestions land as criticism. Specific encouragement is rare in many workplaces and builds a bond.  
**How.** Notice the specific thing someone already does well and say so, often. Praise each improvement.  
**Limits.** Only works if sincere; flattery fails.  
**For a Staff Engineer.** When a junior writes a clear design doc for the first time, call out exactly what made it clear in the review thread.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×2; YouTube: NewelOfKnowledge ×1; YouTube: alexanderlyon ×1 · evidence: research 2, assertion 1, first-hand 1 · situations: giving-feedback

> "when criticism is minimized and praise emphasized, the good things people do will be reinforced and the poorer things will atrophy for lack of attention." — How to Win Friends and Influence People (updated 2022), 6 How to Spur People On to Success

### D10.066 Praise the specific behaviour, not heroics · `standard`

**Rule.** Make praise sincere and specific about the action and its impact, and stop celebrating firefighting heroics.  
**Why it works.** Generic or insincere praise teaches nothing and is worse than none; naming the action shows you noticed. Praising weekend heroes teaches that the system doesn't need fixing and that preventable messes lead to promotion.  
**How.** Name the behaviour (the verb) and its effect; praise effort and prevention rather than rescue.  
**Limits.** A fake compliment is worse than saying nothing.  
**For a Staff Engineer.** Recognise the engineer whose refactor stopped the pages, not only the one who stayed up fixing an incident.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: theseriouscto ×1 · evidence: assertion 2 · situations: giving-feedback, incident-postmortem

> "Useful recognition names the behavior and the impact." — YouTube: theseriouscto, sC0TWYj8LyU [10:06]

### D10.067 Celebrate by naming the behaviors you want · `standard`

**Rule.** When a project truly succeeds, celebrate visibly and name the specific behaviors that made it work, rewarding completion more than launches.  
**Why it works.** Public recognition of how a win was achieved signals what is valued, gives people visibility and binds the community. Rewarding launches creates incentives to start and abandon work.  
**How.** Verify success first; tell the story with names and behaviors; reserve most recognition for finishing.  
**Limits.** Praise that comes across as forced or fake backfires.  
**For a Staff Engineer.** In a launch email, credit the engineer who wrote the rollback plan, not just the feature lead; and celebrate the finished migration, not the kickoff.  
**Sources.** The Staff Engineer's Path ×1; Think Faster, Talk Smarter ×1; The Manager's Path ×1; An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: assertion 3, first-hand 1 · situations: presenting, promo-case

> "Shout out people who went above and beyond or demonstrated any behaviors you’d like to see more of." — The Staff Engineer's Path, This is the destination!

### D10.068 Give people the stage and close the loop · `standard`

**Rule.** Connect unglamorous work to team goals, let people present their own work, and tell them how it landed in rooms they weren't in.  
**Why it works.** Steady contributors feel invisible; understanding their contribution turns mundane work into pride, and public explanation earns recognition. Without the loop closed, work feels like it vanished into a black hole; first-hand reactions from senior people mean more than relayed ones.  
**How.** Explain how the work ties to goals and its cumulative impact; invite them to present; relay specific reactions after reviews.  
**For a Staff Engineer.** Ask the engineer who quietly fixed build times to demo it at all-hands and say what it saved; when you present a teammate's design, tell them what the VP said, and have them present next time.  
**Sources.** Radical Candor ×3; The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1 · evidence: assertion 2, first-hand 2 · situations: presenting, promo-case, giving-feedback, exec-update

> "A simple way to solve this is to give people on your team who focus on tasks that are important but under-recognized or misunderstood an opportunity to explain their work to their colleagues." — Radical Candor, Public presentations

### D10.069 Leave people feeling bigger · `standard`

**Rule.** Judge your influence by whether people leave interactions with you feeling bigger or smaller; keep attention on their strengths and show in small ways that you trust their judgment.  
**Why it works.** Charisma is largely about how followers feel about themselves while following you: leaders who lift people up earn devotion, those who diminish people lose it. People who feel capable, respected and heard contribute more and speak up. Drawing attention to yourself is the common mistake of people trying to project charisma.  
**How.** Point out others' strengths and potential, defer to their judgment where you can, and ask their view.  
**For a Staff Engineer.** As the Staff engineer on a project, credit the engineer who found the fix in the review and defer to their judgment on implementation details; people will want to work on your next initiative.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: assertion 1, anecdote 1 · situations: giving-feedback, meeting-facilitation, cross-team-alignment

> "how do people feel about themselves in your presence? Do they leave interactions with you feeling bigger or smaller?" — YouTube: alexanderlyon, sfMutOamE0U [05:05]

### D10.070 Coach like a good coach · `niche`

**Rule.** Take no personal credit, be demanding, and know the game from having played it.  
**Why it works.** Not claiming credit earns trust; criticism pushes for best performance; experience gives understanding.  
**How.** Give credit away; push hard; stay hands-on enough to understand.  
**For a Staff Engineer.** Staff engineers coaching a project lead should let them present the win.  
**Sources.** High Output Management ×1 · evidence: assertion 1 · situations: giving-feedback, credit-stolen

> "First, an ideal coach takes no personal credit for the success of his team, and because of that his players trust him." — High Output Management, The Sports Analogy

### D10.071 Appreciate in their currency · `niche`

**Rule.** Show appreciation in the form the other person values, not the form you default to.  
**Why it works.** People give recognition the way they like to receive it (words, time, help), so it gets lost when the other person values something else.  
**How.** Notice how they express care and what they respond to; adapt.  
**For a Staff Engineer.** For an engineer who values autonomy, the reward may be ownership of the next project rather than a shout-out.  
**Sources.** YouTube: askvinh ×2 · evidence: first-hand 2 · situations: giving-feedback

> "You shouldn't treat others the way you want to be treated. You should treat others the way they want to be treated." — YouTube: askvinh, D6uxCDcFxKo [05:03]

### D10.072 Share people's good news too · `niche`

**Rule.** Celebrate others' wins with them rather than competing.  
**Why it works.** Positive empathy builds connection that remains when hard times come; leaders often reserve empathy for problems.  
**How.** Reflect joy and success.  
**For a Staff Engineer.** Congratulate a peer's launch publicly before mentioning your own.  
**Sources.** YouTube: alexanderlyon ×4 · evidence: assertion 3, anecdote 1 · situations: small-talk

> "gets good news, you don't need to compete or share your good news. Just" — YouTube: alexanderlyon, Ton2wuIDmrU [02:00]

## 4. Listening and supporting people

_Find out what the person needs, listen until they feel heard, and turn care into presence or concrete help without taking their problem away from them._

### D10.073 Ask: helped, heard, or hugged? · `core`

**Rule.** When someone brings you a problem or asks for input, find out what they want (advice, support, or to be heard) instead of guessing.  
**Why it works.** Often people only want acknowledgment; a fix leaves them feeling missed, while sometimes they really do want solutions. Asking removes guesswork, gives them autonomy and stops you taking on their problem.  
**How.** Reflect the feeling, then ask 'Do you want ideas, or do you want me to listen?'; when asked for feedback, ask what kind and what concerns they have.  
**For a Staff Engineer.** When a report vents about another team's API, ask whether they want you to escalate or just need to vent before you jump into fixing it.  
**Sources.** YouTube: alexanderlyon ×4; YouTube: JeffersonFisher ×3; YouTube: askvinh ×3; Think Faster, Talk Smarter ×2; The Staff Engineer's Path ×1 · evidence: first-hand 9, assertion 3, anecdote 1 · situations: 1on1-manager, giving-feedback

> "do they want to be helped, heard, or hugged?" — YouTube: JeffersonFisher, aJ24o4IJ_Aw [1:09:51]

### D10.074 Listen until they feel heard · `core`

**Rule.** Treat listening as core work: hold back advice, reassurance and your own stories, show you're tracking, and keep inviting more until the person truly feels heard.  
**Why it works.** Talking clarifies people's thinking and they often already know what to do; early 'shoulds' and 'that happened to me too' feel dismissive and hijack the conversation. Visibly trying to understand, and tracking what they say, makes the speaker feel heard and builds safety. Senior leaders spend far more time listening; it surfaces problems early and prevents hard conversations later.  
**How.** Ask follow-ups, reflect briefly, echo their key word, notice the emotion, ask 'what else?', and pause longer before replying. Reflect back before solving. If they go quiet, drop the questions and stay present.  
**For a Staff Engineer.** In mentoring 1:1s, let the mentee fully describe the conflict with their lead or a rough calibration before offering any playbook.  
**Sources.** YouTube: alexanderlyon ×7; YouTube: askvinh ×5; YouTube: NewelOfKnowledge ×2; How to Win Friends and Influence People (updated 2022) ×1; YouTube: JeffersonFisher ×1; The Software Engineer's Guidebook ×1; Difficult Conversations ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 8, first-hand 7, research 3, anecdote 1 · situations: 1on1-manager, receiving-criticism, team-crisis, giving-feedback

> "especially not right at first. They want to feel truly and sincerely understood." — YouTube: alexanderlyon, Ton2wuIDmrU [06:01]

### D10.075 Ask before advising, and keep the spotlight on them · `standard`

**Rule.** Check that advice is welcome and ask permission before giving it; listen and probe before sharing your own experience, and offer options rather than 'shoulds'.  
**Why it works.** Unrequested advice is heard as criticism or a power move, especially from someone who isn't the person's manager; it ignores context and makes you responsible for their problem. 'I know what you're going through' turns attention to you, and similar-looking problems may need different approaches. People are more receptive to lessons you learned than to instructions, and encouragement builds influence.  
**How.** Ask 'Can I offer a thought?' or 'Can I share what worked for me?'; offer observations and options; otherwise offer help and recognise good work.  
**Limits.** Giving advice is part of a direct manager's job; staged indirect advice can seem disingenuous.  
**For a Staff Engineer.** Before rewriting another team's design in comments, ask their lead if they want input; praise what works and offer to pair on the tricky section.  
**Tensions.** YouTube: alexanderlyon exempts direct managers; others apply the rule universally.  
**Sources.** YouTube: alexanderlyon ×4; YouTube: NewelOfKnowledge ×3; YouTube: JeffersonFisher ×2; The Staff Engineer's Path ×1; The Next Conversation ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 8, first-hand 3, anecdote 1 · situations: giving-feedback, 1on1-manager, cross-team-alignment

> "Ask “Can I offer some advice?” and get their permission." — The Staff Engineer's Path, Who Asked You?

### D10.076 Let silence draw them out · `standard`

**Rule.** After someone finishes, or after you reflect their words back, stay silent an extra beat instead of filling it.  
**Why it works.** People find empty space uncomfortable and fill it, often with deeper, more honest information; silence gives time to think, and feeling heard builds safety and trust faster.  
**How.** Acknowledge the emotion, show understanding, invite more, then wait; don't jump to your own related story or a follow-up question.  
**Limits.** Pivoting to your own topic kills the depth.  
**For a Staff Engineer.** In a skip-level, after 'how's the team really doing?', wait out the pause; the real concern usually comes second.  
**Sources.** YouTube: askvinh ×5; Never Split the Difference ×1 · evidence: assertion 5, first-hand 1 · situations: 1on1-manager, skip-level

> "After you reflect, just pause. Say nothing. Yep. Shut up." — YouTube: askvinh, nomDXFOCSdg [12:16]

### D10.077 Check in with a neutral, open question · `standard`

**Rule.** When someone seems different or reacts unexpectedly, describe what you see and ask a low-key open question instead of guessing or leading.  
**Why it works.** People often don't say what they're going through; leading questions put words in their mouth and suppress honesty, while neutral ones let them name things without defensiveness and show you take their emotions seriously.  
**How.** 'You seem quieter than usual. How are you doing?' or 'That wasn't the reaction I expected. What am I missing?'; avoid 'You're not angry about the reassignment, are you?'.  
**Limits.** Treating the person as a project to fix adds pressure.  
**For a Staff Engineer.** If a usually vocal engineer has gone quiet in reviews, a neutral 'how are things going?' surfaces more than guessing at burnout.  
**Sources.** YouTube: alexanderlyon ×3; YouTube: JeffersonFisher ×2; Difficult Conversations ×1 · evidence: assertion 5, anecdote 1 · situations: 1on1-manager, conflict-with-peer, giving-feedback

> "sometimes, you have to notice if someone's acting a little different, either positive or negative." — YouTube: alexanderlyon, TrbLsa1iDVk [04:02]

### D10.078 Know people's baseline · `standard`

**Rule.** Learn how each person normally behaves, so you notice a cluster of changes and check in.  
**Why it works.** Deviations from someone's pattern signal trouble before they say anything; single cues prove little.  
**How.** Compare against their own baseline; check in.  
**Limits.** A single cue on its own proves nothing.  
**For a Staff Engineer.** If your usually vocal co-lead goes quiet in planning, check in privately afterwards.  
**Sources.** YouTube: alexanderlyon ×3 · evidence: anecdote 1, first-hand 1, assertion 1 · situations: 1on1-manager

> "to communicate more empathetically, you must get better at noticing first and" — YouTube: alexanderlyon, Ton2wuIDmrU [01:00]

### D10.079 Be present for someone in pain rather than fixing it · `standard`

**Rule.** When someone is struggling or shares something painful, offer quiet presence, a few supportive words and your time rather than fixes, probing questions or perfect answers.  
**Why it works.** Holding space says you're with them more than advice does, and supportive words are remembered for years. Advice, 'I know how you feel', forced positivity or questions like 'how are you holding up?' centre you, rush them or make them perform strength.  
**How.** Sit with them; say brief things like 'I'm here'; validate; ask whether they want encouragement; follow up later.  
**For a Staff Engineer.** When a report shares a family loss, skip the workload-reshuffle talk in the moment; be present and follow up later.  
**Sources.** YouTube: JeffersonFisher ×5; YouTube: alexanderlyon ×4 · evidence: assertion 6, research 2, first-hand 1 · situations: 1on1-manager, team-crisis

> "I don't need to fix it. I just need to sit with you." — YouTube: JeffersonFisher, oaZ39TNeYxg [1:15:40]

### D10.080 Turn care into concrete help · `standard`

**Rule.** Channel empathy into specific helping actions: do a concrete thing, offer at most two choices, or relieve the actual load, instead of 'let me know if you need anything' or sitting in shared distress.  
**Why it works.** 'Let me know if' passes the work of naming needs to someone with no capacity for it. Compassion engages different processes than empathic distress and builds resilience; removing the source of distress lets people recover. Policy language feels cold.  
**How.** Ask what the person needs or offer two options; take an item off their plate, redistribute responsibilities or adjust schedules; send low-burden check-ins that need no reply.  
**Limits.** Ask before fixing; if they ask you to stop messaging, respect it.  
**For a Staff Engineer.** When a teammate is drowning in on-call or has a family emergency, rebalance the rotation or take a specific task rather than telling them they're doing great.  
**Sources.** YouTube: alexanderlyon ×4; YouTube: JeffersonFisher ×2; YouTube: askvinh ×1; The Charisma Myth ×1 · evidence: first-hand 4, anecdote 2, research 2 · situations: team-crisis, 1on1-manager, conflict-with-peer

> "And so, what you do when you say, "Let me know if," you pass the burden of needs and thinking and foresight onto them." — YouTube: JeffersonFisher, phpqFcYQ9_8 [04:02]

### D10.081 Reach out one-on-one after hard moments · `standard`

**Rule.** When someone is struggling, or after a stressful event, reach out to each person individually, listen, then offer concrete help or one sincere piece of advice.  
**Why it works.** Often nobody else steps in; individual contact breaks the sense of being alone and reconnects people to the leader. Encouragement lands only after you understand what they're going through.  
**How.** Message or meet each person one-on-one; listen deeply; offer one fitting encouragement or practical support.  
**For a Staff Engineer.** After a gnarly outage, a quick DM to each engineer who was on the call matters more than the group thank-you.  
**Sources.** YouTube: alexanderlyon ×5 · evidence: first-hand 3, assertion 1, anecdote 1 · situations: team-crisis, incident-postmortem, 1on1-manager

> "employee or a colleague who seems to be a little disconnected from work," — YouTube: alexanderlyon, 4i7YmZ9EDIs [52:44]

### D10.082 Let them vent, then hand the problem back · `standard`

**Rule.** Let people empty out their complaint, then ask what the main problem is and what they'll do or how you can help, without taking the problem off their hands.  
**Why it works.** The first complaint is usually a symptom of something bigger, and cutting venting off makes people feel you don't care. Rescuing reinforces the belief that life happens to them; naming the core problem moves them into thinking, and asking for their solution builds self-reliance. An introduction helps even without a solution.  
**How.** Ask 'What else?' until they're done, then 'What's the main problem?', then 'What would you suggest?' or 'How can I help?'; connect them to someone who can help. If the same complaint repeats, name it and ask how you can help.  
**Limits.** Jumping to action before they've vented leaves them feeling dismissed; don't solve it 100% for them.  
**For a Staff Engineer.** When a senior keeps bringing you on-call complaints or blockers, let them list everything, ask which part hurts most, and introduce them to the right owner instead of fixing it yourself.  
**Sources.** YouTube: JeffersonFisher ×7; YouTube: askvinh ×3; YouTube: alexanderlyon ×1; Radical Candor ×1 · evidence: assertion 7, first-hand 4, anecdote 1 · situations: 1on1-manager, team-crisis, giving-feedback

> "empathy sounds like I can see why you're frustrated I understand why you're upset what are we going to do about it whereas enabling sounds like let me call them for you let me handle that for you" — YouTube: JeffersonFisher, pkbzV1_sZik [00:00]

### D10.083 Act on problems, don't commiserate · `standard`

**Rule.** Separate venting from real interpersonal problems; don't let 1:1s become repeated complaint sessions.  
**Why it works.** Addressing every gripe cultivates drama and turns you into the team's therapist; ignoring real issues lets them fester.  
**How.** For each recurring complaint, agree with the person to act on it or set it aside.  
**For a Staff Engineer.** If a mentee's 1:1s keep circling the same reorg complaint, ask what they want to do about it or agree to drop it.  
**Sources.** The Manager's Path ×2 · evidence: first-hand 1, assertion 1 · situations: 1on1-manager

> "There is very little value to repeatedly focusing on drama." — The Manager's Path, The Catch-up

### D10.084 Acknowledge the person before the logistics · `standard`

**Rule.** When someone brings bad news, a concern or a heavy moment, open with a short honest acknowledgment and how you can help before work logistics or explanations.  
**Why it works.** Making your first message about your own needs shows you care about the work, not the person. Empathy doesn't require agreement; a brief acknowledgment makes the practical follow-up land without resentment. When people raise concerns they're really asking 'do you care?', so leading with leadership's good intentions looks performative.  
**How.** One sentence of acknowledgment, then one small concrete step. On complaints about fairness, explore their experience thoroughly before explaining intentions.  
**Limits.** Leading with a challenge alone, without the empathic part, backfires.  
**For a Staff Engineer.** When a key engineer says they need leave mid-launch, ask how they are before handover; when a team says the promo process is unfair, hear their experience before explaining calibration.  
**Sources.** YouTube: JeffersonFisher ×3; YouTube: NewelOfKnowledge ×1; Difficult Conversations ×1 · evidence: assertion 3, anecdote 2 · situations: team-crisis, receiving-criticism, 1on1-manager, deadline-pressure

> "Management’s responses begin to appear performative — check a box — rather than genuine. Problems persist, trust erodes, and claims of good intentions lose credibility." — Difficult Conversations, We Leave Them Feeling Dismissed and Unheard

### D10.085 Empathy is not accommodation · `standard`

**Rule.** Acknowledge people's emotions and treat that as real work, but don't take on their burden or lower standards.  
**Why it works.** Listening and handling emotional needs drives trust and performance. But always accommodating feels kind in the moment and as a pattern quietly erodes standards; rushing to fix someone's disappointment keeps their training wheels on. Work is transactional in a way personal life isn't, so warmth must coexist with accountability and boundaries.  
**How.** Validate disappointment without volunteering to fix it; keep the standard; keep some professional distance.  
**For a Staff Engineer.** When an engineer is upset their design wasn't chosen, acknowledge it fully, then hold the decision.  
**Tensions.** Radical Candor (Radical Candor) frames handling people's emotional needs as core leadership work; YouTube: JeffersonFisher says a core skill is not managing others' emotions.  
**Sources.** YouTube: JeffersonFisher ×2; YouTube: alexanderlyon ×2; Radical Candor ×1 · evidence: assertion 4, first-hand 1 · situations: giving-feedback, 1on1-manager, saying-no

> "understanding somebody's emotions doesn't mean automatically accommodating that person or their situation every time." — YouTube: alexanderlyon, bDvZZMloNS8 [08:07]

### D10.086 Give grace on personal needs and crises · `standard`

**Rule.** When someone you lead has an emergency, is on leave or makes an honest request, acknowledge it, protect them from work even in crunch time, and give more than asked when you can.  
**Why it works.** People remember how they were treated at their worst moments: grace earns years of loyalty, while pressure or refusing reasonable flexibility costs their discretionary effort and sends them job-hunting. Repeated follow-ups feel like pressure, and gaps during planned leave reflect your own planning.  
**How.** For an unexpected absence, make one consolidated handover request, then truly leave them alone; make no requests during planned leave. Accept a 'no' to optional work without pressure, and acknowledge the feeling before the logistics.  
**Limits.** Not every business can grant every request, but the acknowledgement still matters.  
**For a Staff Engineer.** If a key engineer goes out mid-launch, ask once for a handover note, sort the on-call swap yourself, and reroute work rather than pinging them.  
**Sources.** YouTube: GPlusAnimation ×3; YouTube: JeffersonFisher ×3 · evidence: anecdote 5, assertion 1 · situations: team-crisis, deadline-pressure, saying-no

> "You lost that part of a good employee." — YouTube: GPlusAnimation, VyqvgPP-4JQ [04:04]

### D10.087 Empathy from common ground, not pity from above · `standard`

**Rule.** Respond to someone's difficulty by connecting from shared experience, not by pitying them from a distance.  
**Why it works.** Pity ('oh you poor thing') puts you above the person and creates relational distance; empathy signals you're alongside them. Recalling how you felt in a similar spot closes the gap.  
**How.** Recall a similar experience of your own and connect that feeling to what they're going through.  
**For a Staff Engineer.** When a report's project gets cancelled, 'I had a year's work shelved once - it stung' connects far better than 'that's so unfortunate'.  
**Sources.** YouTube: alexanderlyon ×5 · evidence: assertion 4, first-hand 1 · situations: 1on1-manager, layoffs

> "you're clearly not putting yourself in their shoes, and that creates relational" — YouTube: alexanderlyon, Kgi3GGKfC5c [04:00]

### D10.088 See individuals, not stereotypes · `standard`

**Rule.** Read each person's emotions and behaviour as an individual, not through group stereotypes or in-group bias.  
**Why it works.** Empathy comes easily for people who share your views and background and harder for those you see as different, especially when stereotypes take over. Stereotypes about who is 'too angry' or 'too sensitive' distort how you interpret expressed emotion, though groups are more varied than assumed.  
**How.** Notice when your read of someone rests on a group label, and check it against what this person actually said and did.  
**Limits.** Assuming others must be stereotyping you is itself a stereotype.  
**For a Staff Engineer.** Before writing off a colleague from another office or discipline as 'too emotional' in a heated design debate, check whether you would read the same words that way from someone on your own team.  
**Sources.** YouTube: alexanderlyon ×2; Difficult Conversations ×1 · evidence: assertion 2, research 1 · situations: conflict-with-peer, calibration

> "Studies consistently show that groups are less homogeneous than we believe and the differences between groups are less than we imagine." — Difficult Conversations, Listen for Who They Really Are

### D10.089 Give advice as what you would do · `niche`

**Rule.** When giving advice, describe what you would do in their place rather than telling them what they should do.  
**Why it works.** You-language points a finger and triggers defensiveness; I-language feels invitational and lets them pick what applies.  
**How.** Say 'If I were in your spot, I'd probably talk to the PM first' instead of 'You should talk to the PM'.  
**Limits.** Some people still get defensive, but I-language leaves a graceful fallback.  
**For a Staff Engineer.** When mentoring a senior engineer on a stalled proposal, 'what I'd try is...' gets adopted more than 'you need to...'.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: research 1 · situations: giving-feedback

> "That's called you language and it makes people defensive." — YouTube: alexanderlyon, B7I3EcVS5pk [05:04]

### D10.090 Sometimes they want permission to give up · `niche`

**Rule.** When someone rejects every suggestion about a person they find impossible, recognise they may want empathy and permission to stop, not advice.  
**Why it works.** Repeated 'tried that, won't work' signals exhaustion, not a need for tactics; acknowledging their effort meets the real need.  
**How.** Stop offering ideas; acknowledge what they've tried and how hard it's been.  
**For a Staff Engineer.** When a mentee keeps shooting down ways to handle a difficult manager, acknowledge their effort before anything else.  
**Sources.** Difficult Conversations ×1 · evidence: first-hand 1 · situations: giving-feedback, 1on1-manager

> "they were not in fact asking for advice; they were asking for permission to give up." — Difficult Conversations, A Final Thought

### D10.091 Reverse the role to avoid going numb · `niche`

**Rule.** When someone's problem is routine to you, ask what your role is in their life rather than theirs in yours.  
**Why it works.** Familiarity breeds desensitization; reversing the view reminds you this is their first time and you play a small, important part.  
**How.** Before the hundredth similar question, reframe it as their first.  
**For a Staff Engineer.** When a new team asks the same platform question you've answered a hundred times, treat it as their first encounter.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: first-hand 2 · situations: cross-team-alignment

> "Then I'm able to kind of step outside of myself and understand that they had a beginning and they'll have an end and I have a very small part to play in the right now." — YouTube: JeffersonFisher, ajhkVOazCFg [1:16:55]

### D10.092 Treat impulsivity as a trait shaped by context · `niche`

**Rule.** Before calling impulsive behavior a character flaw, consider the environment that made it rational, and set expectations for it.  
**Why it works.** Where resources are uncertain, taking what's available now is adaptive and stabilizes into personality; disinhibition is a stable trait, not a moral failing, and also brings energy.  
**How.** Adjust expectations rather than resenting; design around the trait.  
**For a Staff Engineer.** With an impulsive colleague who commits too fast in meetings, build in a confirmation step rather than repeatedly scolding.  
**Sources.** YouTube: NewelOfKnowledge ×2 · evidence: research 1, first-hand 1 · situations: conflict-with-peer

> "So the key isn't to change it. is simply to accept it in yourself and other people by not putting unrealistic expectations onto yourself or those in your life" — YouTube: NewelOfKnowledge, ZoOpnvvGfF0 [1:29:13]

## 5. Knowing each person: relationships and 1:1s

_Build a real one-to-one relationship with each person, protect regular 1:1s that belong to them, and learn what each wants from work and career._

### D10.093 Build a trusting relationship with each person first · `core`

**Rule.** Invest in a real one-to-one relationship with every person you lead; relationships, not position, determine whether guidance lands.  
**Why it works.** Most people ignore good advice unless there is human connection. Good guidance and well-fit roles build trust in a virtuous cycle. High-quality leader-member relationships, built on visible liking, loyalty and spoken professional respect, are linked to productivity, retention, honest feedback and influence.  
**How.** Talk often to learn needs and motivations; offer the relationship to everyone, not a favoured few; say your respect out loud.  
**Limits.** Your effort doesn't guarantee the relationship; the other person must reciprocate.  
**For a Staff Engineer.** A Staff engineer without reports still needs this with the engineers whose work they direct; technical advice is ignored without it.  
**Sources.** YouTube: alexanderlyon ×4; Radical Candor ×1 · evidence: research 3, first-hand 1, assertion 1 · situations: 1on1-manager, cross-team-alignment

> "Your ability to build trusting, human connections with the people who report directly to you will determine the quality of everything that follows." — Radical Candor, RELATIONSHIPS, NOT POWER, DRIVE YOU FORWARD

### D10.094 Protect regular 1:1s · `core`

**Rule.** Hold 1:1s on a steady cadence matched to the person's experience and pace of change, and don't cancel them, especially in turbulent times.  
**Why it works.** With travel, sickness and special sessions, far fewer 1:1s happen than it seems, so each cancellation is a large share of the relationship. Regular contact stabilizes people and slows the rumor mill during change. One-on-ones let the senior person transfer know-how and the junior surface detailed status and concerns; frequency should match task-relevant maturity and how much context they get elsewhere.  
**How.** Default to weekly, away from Mondays/Fridays and the person's peak maker hours; reduce only by mutual agreement. Give enough time that hard items come up, consider meeting on their turf, and book the next one at the end. During company news, use them to answer questions.  
**Limits.** Fixed slots get skipped around vacations; very experienced people may genuinely need less, but dropping 1:1s entirely leaves managers understanding little of their org.  
**For a Staff Engineer.** Keep 1:1s with mentees and key cross-team partners during an incident-heavy quarter; that's when rumors and misalignment grow.  
**Sources.** The Manager's Path ×2; High Output Management ×2; Radical Candor ×1 · evidence: first-hand 3, assertion 2 · situations: 1on1-manager, team-crisis, layoffs

> "Probably the most important advice for 1:1s is just to show up." — Radical Candor, 1:1 CONVERSATIONS

### D10.095 Know people as whole humans · `standard`

**Rule.** Get to know colleagues' lives and context with no hidden agenda, and let that shape timing, expectations and the work you give them.  
**Why it works.** Genuine interest builds relatedness and the safety to take risks; knowing someone's season of life produces empathy automatically, and knowing strengths makes the team more effective. For most people life outside work ranks higher, and the job stays chosen only while it fits that.  
**How.** Learn family details and current pressures; make some non-work time together; use what you learn when scheduling and assigning work.  
**Limits.** 'Culture fit' hiring for friendliness can slide into discrimination, and bonding won't fix active people problems.  
**For a Staff Engineer.** Knowing a teammate has a newborn changes how you schedule on-call handoffs; knowing what each engineer enjoys shapes who gets which workstream.  
**Sources.** YouTube: JeffersonFisher ×2; The Manager's Path ×1; YouTube: theseriouscto ×1; YouTube: alexanderlyon ×1 · evidence: assertion 3, first-hand 2 · situations: 1on1-manager

> "so long as you make them feel that there's no ulterior motive behind it. What you want to do is that you want to get to know them as a person." — YouTube: theseriouscto, LcjiIdIoSUI [00:00]

### D10.096 Learn what drives each person and fit your approach · `standard`

**Rule.** Find out what motivates each person, how they process and where they're strong, and adjust how you involve and place them instead of assuming one lever works for all.  
**Why it works.** People are driven by different things and experience leadership one-on-one; values show most clearly at moments of change and in what stings when missing. Some react aloud while others need to process first, and treating slowness as reluctance loses their contribution. People forced into their weak areas give less.  
**How.** Ask for their career story and why they made each change; give processors time before asking for input; move people toward work that matches their strengths.  
**Limits.** Only in an atmosphere of trust; guessing values from what hurts isn't fully accurate.  
**For a Staff Engineer.** Send the design doc ahead so quieter engineers can comment, and steer the exploration-loving engineer to the prototype rather than maintenance.  
**Sources.** YouTube: alexanderlyon ×3; The 48 Laws of Power ×1; Radical Candor ×1; YouTube: JeffersonFisher ×1; YouTube: askvinh ×1; YouTube: theseriouscto ×1 · evidence: assertion 4, anecdote 2, first-hand 2 · situations: 1on1-manager, new-role, meeting-facilitation, design-review

> "Then, he advised each manager to focus on changes that people had made and to understand why they’d made those choices. Values often get revealed in moments of change." — Radical Candor, Conversation one: life story

### D10.097 Let the 1:1 belong to the other person · `standard`

**Rule.** Let the report or mentee own the agenda and do most of the talking; come with questions rather than answers, and leave room for the serious issue raised at the end.  
**Why it works.** Half-formed ideas and blockers flow up in listener-led 1:1s, and questions keep ownership of decisions with them; manager-driven 1:1s feel useless. People often raise deep frustrations in the last minutes. Criticism belongs in short timely conversations, not stockpiled for the 1:1.  
**How.** Ask them to bring an outline; prepare questions, not answers; watch for anything dropped near the end; don't unload saved-up criticism.  
**Limits.** Manager-driven 1:1s feel useless.  
**For a Staff Engineer.** In mentoring 1:1s, let the mentee drive and arrive with questions about their decision, not a solution.  
**Sources.** High Output Management ×2; The Hard Thing About Hard Things ×1; Radical Candor ×1; YouTube: JeffSu ×1 · evidence: first-hand 3, assertion 2 · situations: 1on1-manager

> "The key to a good one-on-one meeting is the understanding that it is the employee’s meeting rather than the manager’s meeting." — The Hard Thing About Hard Things, ONE-ON-ONE

### D10.098 Keep a shared running doc for each 1:1 · `standard`

**Rule.** Maintain one shared document per recurring 1:1 with date, agenda, notes and owned action items.  
**Why it works.** A written record preserves context, lets both sides add topics anytime, keeps accountability visible, and shows when and what feedback was given, which becomes evidence for reviews and promotion cases.  
**How.** One running doc, newest on top: date, agenda, notes, action items each with a clear owner. Both people can add items between meetings.  
**For a Staff Engineer.** The same doc with your manager is the backbone of your promo case; with mentees it shows what you advised and when.  
**Sources.** The Manager's Path ×1; YouTube: JeffSu ×1 · evidence: assertion 1, first-hand 1 · situations: 1on1-manager, promo-case, giving-feedback

> "For each person you manage, maintain a running shared document of notes, takeaways, and to-dos from your 1-1s." — The Manager's Path, Mix It Up

### D10.099 Ask people what they want from their career · `standard`

**Rule.** Ask directly and regularly what people want from the job and their trajectory, through stories and long-term dreams, rather than assuming or judging 'potential'.  
**Why it works.** Managers assume others want what they or a predecessor wanted, and 'potential' devalues people who are great and want to keep doing what they do. Career-aspiration questions from a boss draw guarded, ladder-focused answers, while stories reveal what abstract goals really mean; mismatches often hide the most important context. Goals change, so one conversation goes stale.  
**How.** Ask for stories about what matters and several 'dreams' for their career peak; question inconsistencies gently; revisit yearly; end 1:1s by asking how you can support them better.  
**Limits.** Some want more money or recognition without changing how they contribute; you must discern that.  
**For a Staff Engineer.** Ask mentees each quarter whether they want broader scope, deeper specialty or a steady pace, instead of 'do you want to be Staff?'.  
**Sources.** Radical Candor ×5; YouTube: JeffersonFisher ×1 · evidence: anecdote 3, assertion 2, first-hand 1 · situations: 1on1-manager, giving-feedback

> "Because most people don’t really know what they want to do when they “grow up,” Russ suggests encouraging people to come up with three to five different dreams for the future." — Radical Candor, The second conversation: dreams

### D10.100 Don't neglect your strongest people · `standard`

**Rule.** Give regular time, attention and reasoned feedback to top performers and independent seniors, especially when things are on fire.  
**Why it works.** Stars produce a disproportionate share of output, so small gains matter most, yet because they need little they're easy to deprioritise. Smoothness from your side doesn't mean they agree, and not knowing how they're doing is stressful.  
**How.** Keep their 1:1s during crises; give feedback with reasons, including when they pick the wrong battle; be a hands-on partner without micromanaging.  
**For a Staff Engineer.** Keep meeting the senior who 'just handles things' and give them specific notes on which fights to skip; they may be quietly frustrated.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2; Radical Candor ×1; The Manager's Path ×1; High Output Management ×1 · evidence: assertion 2, first-hand 2, anecdote 1 · situations: 1on1-manager, team-crisis, giving-feedback

> "Instead, you want to be a partner—that is, you must take the time to help the people doing the best work overcome obstacles and make their good work even better." — Radical Candor, Be a partner, not an absentee manager or a micromanager

### D10.101 When someone wants to leave, stop and ask why · `standard`

**Rule.** When a valued person resigns or hints they want to leave, make time immediately, ask what's driving it, and listen fully before any counter or escalation.  
**Why it works.** Valued people usually quit because they feel unimportant to you, and postponing confirms it. They may not leave, and the reason (for example burnout from firefighting) may be fixable for them and the team.  
**How.** Put the conversation above the day's meetings; ask about the root cause; see what you can change.  
**Limits.** There's little to do when the motive is purely money or perks.  
**For a Staff Engineer.** If a strong engineer on your project hints they're interviewing, ask what's wearing them down; it may be on-call load you can fix.  
**Sources.** The Software Engineer's Guidebook ×1; High Output Management ×1 · evidence: assertion 1, first-hand 1 · situations: 1on1-manager

> "It’s worth talking to them to understand the root cause of them seeking opportunities elsewhere, and if possible, to try and address the reason." — The Software Engineer's Guidebook, Growing attrition risk

### D10.102 Regular check-ins with self-assessment first · `niche`

**Rule.** Hold regular check-ins with everyone where they self-assess first, then add your view and concrete next steps.  
**Why it works.** Regular meetings with everyone normalise feedback; self-assessment builds ownership; concrete actions turn awareness of weakness into a path forward.  
**How.** About every two weeks, ask them to assess themselves, then add your view supportively and agree specific next steps.  
**Limits.** If people leave knowing only their weaknesses with no course of action, they'll just be discouraged.  
**For a Staff Engineer.** In mentoring 1:1s, ask the mentee how their last design review went before giving your view, then agree one concrete next step.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: assertion 1 · situations: giving-feedback, 1on1-manager

> "let the other person talk about what they think they're doing well and what they think they need work on and then you can chime in about what you think they're doing well and be really concrete" — YouTube: alexanderlyon, SCwOocy4XsQ [01:01]

### D10.103 Reflect their aspirations back to them · `niche`

**Rule.** Discover what someone hopes to become and express genuine belief in that goal and their ability to reach it.  
**Why it works.** People want to believe they can do something extraordinary; being shown who they could become signals attention and gives an ideal to live up to.  
**How.** Ask about their ambitions; show passion for them and a credible path.  
**Limits.** Approached too aggressively, it backfires.  
**For a Staff Engineer.** When mentoring, connect a senior engineer's ambition to lead a platform with a concrete project that gets them there.  
**Sources.** The 48 Laws of Power ×1; Never Split the Difference ×1 · evidence: anecdote 2 · situations: 1on1-manager, giving-feedback

> "So when you ascertain your counterpart’s unattained goals, invoke your own power and follow-ability by expressing passion for their goals—and for their ability to achieve them." — Never Split the Difference, THE POWER OF HOPES AND DREAMS

### D10.104 Show care in the workday, not through organized fun · `niche`

**Rule.** Build relationships through real conversations during normal work rather than socials, and keep any gatherings inclusive and agenda-free.  
**Why it works.** Social events take time, exhaust introverts and aren't efficient; when the boss organizes fun it feels mandatory and alcohol adds risk. Ulterior motives show. Organizers default to their own or the boss's tastes.  
**How.** Invest in conversations; if organizing events, deliberately generate options beyond your preferences.  
**Limits.** Even non-mandatory boss-organized events feel mandatory.  
**For a Staff Engineer.** Real conversations during reviews and pairing build more trust across teams than offsite drinks.  
**Sources.** Radical Candor ×2; YouTube: NewelOfKnowledge ×1; YouTube: JeffSu ×1 · evidence: assertion 3, first-hand 1 · situations: networking, small-talk

> "Radical Candor is not about schmoozing, nor is it about endless extroversion that exhausts the introverts on your team or wears you out if you happen to be the introvert." — Radical Candor, WHAT RADICAL CANDOR IS NOT

### D10.105 Old team ties fade without effort · `niche`

**Rule.** Don't assume close ties with a team you used to work with will last without deliberate effort.  
**Why it works.** Teams slowly change and relationships with them; even unchanged members won't bring you problems about their current manager.  
**How.** Keep regular contact with former teams if you need their candid view.  
**For a Staff Engineer.** After moving from manager to Staff on another team, schedule occasional catch-ups with your old team if you still need their signal.  
**Sources.** The Manager's Path ×1 · evidence: first-hand 1 · situations: 1on1-manager

> "There’s no guarantee that you will keep your close ties with a team just because you used to manage them directly." — The Manager's Path, Skip-Level Meetings

## 6. Using your authority well

_Seniority amplifies everything you say; use it to ask more than pronounce, back your people fairly, and handle the awkwardness of leading former peers and friends._

### D10.106 Your words carry the weight of your position · `core`

**Rule.** Assume your positional power weighs on everyone below you and that casual suggestions land as orders: label opinions, check how direction was received, and still give clear direction when it's your call.  
**Why it works.** Authority makes offhand opinions weighty and honesty hard; about 90% of supervisors rated their style as more delegating than their subordinates did. A sense of superiority makes people resist, while leaders uncomfortable with power leave people lost.  
**How.** Mark suggestions as optional explicitly; watch casual remarks; check how direction was received; decide clearly when it's your call.  
**For a Staff Engineer.** A Staff engineer's offhand 'maybe use X' in a review can redirect a team's quarter; say when it's just a thought, and decide plainly when it is your call.  
**Sources.** Difficult Conversations ×1; Radical Candor ×1; YouTube: alexanderlyon ×1; Power: Why Some People Have It and Others Don't ×1; High Output Management ×1 · evidence: assertion 3, first-hand 2 · situations: design-review, giving-feedback, 1on1-manager

> "In your mind, their response to the project has nothing to do with promotions; to them, your unilateral power is always in play." — Difficult Conversations, The Paradoxes of Unilateral Power

### D10.107 Lead conversations by asking, not dominating · `standard`

**Rule.** Ask for input, listen with undistracted attention, and don't have an answer for everything.  
**Why it works.** A responsive style predicts relationships and performance better than command-and-control. Speakers with undistracted listeners are calmer, sharper and less defensive.  
**How.** Put devices away; ask questions; talk less than others.  
**For a Staff Engineer.** In design reviews, the most senior engineer asking first often gets better proposals than one who pronounces.  
**Sources.** YouTube: alexanderlyon ×2; Think Faster, Talk Smarter ×1 · evidence: research 3 · situations: design-review, meeting-facilitation, 1on1-manager

> "In contrast, a responsive style, better predicted relationships and performance outcomes." — YouTube: alexanderlyon, r1i0a8zQnP0 [06:10]

### D10.108 Gather input before deciding, keep accountability · `standard`

**Rule.** Consult people before deciding, defer buy-in-dependent decisions until implementers are involved, and keep accountability yourself.  
**Why it works.** Consultation creates ownership, so work continues when you're not watching; people resist courses of action they had no part in defining; decisions with more inputs are better informed and executed.  
**How.** Ask for input, make the call, own the outcome; delegate decisions affecting people's own work.  
**Limits.** In a crisis with no time to consult, a judgment call is needed; some decisions can't be delayed.  
**For a Staff Engineer.** Before committing an org to a new architecture, consult the teams who'll build it even if you'll make the final call.  
**Sources.** YouTube: alexanderlyon ×2; The First 90 Days ×1 · evidence: first-hand 1, research 1, assertion 1 · situations: decision-request, design-review, cross-team-alignment

> "They are still responsible for the outcomes and for the team decisions. So they're not handing their power and responsibility over. They can't delegate their accountability" — YouTube: alexanderlyon, -S7j2ZpwExc [20:16]

### D10.109 Be strong on both task and relationship · `standard`

**Rule.** Be clear about priorities, deadlines and owners and also connect, listen and show consideration, switching between modes as the moment needs.  
**Why it works.** Task focus and people focus are independent dimensions, not a trade-off; the most effective leaders are high on both, and adaptability sets the best apart. Task-only leaders drive turnover.  
**How.** Assess yourself on both axes; after an interaction check whether people left knowing what to do and whether they felt heard; be direct when correction is needed and social when that is what people need.  
**Limits.** No style should become permanent, and you can't bring full energy to everything all the time.  
**For a Staff Engineer.** Be crisp in the incident bridge and warm in the retro; a tech plan with crisp owners still fails if partner teams feel steamrolled.  
**Sources.** YouTube: alexanderlyon ×3; YouTube: askvinh ×1 · evidence: first-hand 3, research 1 · situations: meeting-facilitation, cross-team-alignment, incident-postmortem

> "to read the room as they say and know when to be a little more task oriented" — YouTube: alexanderlyon, f7cF_SAG9w4 [05:02]

### D10.110 Drop the combative style once you have authority · `standard`

**Rule.** Once you hold authority, stop sparring aggressively or showing open anger.  
**Why it works.** People who would fight back against a peer feel threatened by a leader; fearing reprimand, they stop asking questions, avoid risks and hide errors.  
**How.** Tone down debate style when you become senior; give critiques privately and calmly.  
**Limits.** A culture of fear can hide behind good times (growth, interesting problems) and surfaces when they end.  
**For a Staff Engineer.** A Staff engineer who tears apart designs in review like they did as a senior IC teaches the team to hide problems.  
**Sources.** The Manager's Path ×1 · evidence: first-hand 1 · situations: design-review, giving-feedback

> "Unfortunately, when you’re the leader, the dynamic changes, and those who may have fought back when you were an individual contributor will feel threatened by you as a leader." — The Manager's Path, Ruling with Fear, Guiding with Trust

### D10.111 Your title hides how others are treated · `standard`

**Rule.** Assume anything borderline you see is worse for less senior people, because difficult people adjust to your status.  
**Why it works.** Senior people see a milder version of bad behaviour.  
**How.** Act on borderline behaviour you witness; ask junior colleagues what they experience.  
**For a Staff Engineer.** If a peer is curt with you in reviews, they are probably harsher with juniors; raise it with their manager.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 1 · situations: giving-feedback, conflict-with-peer

> "If the behavior feels borderline for you, it’s potentially more egregious for others." — Staff Engineer: Leadership Beyond the Management Track, Jerks

### D10.112 Verify complaints before acting on them · `standard`

**Rule.** When someone complains about one of your people or claims 'everybody thinks this', check the evidence, other voices and the complainer's own part before acting, and back your person visibly if they were right.  
**Why it works.** Complainants reconstruct events in their favour, and one person may dress up their own interest as a group concern. Compensating every complaint teaches that escalation works; people only hold boundaries if they trust you won't sacrifice them.  
**How.** Go to notes, logs, recordings and data; talk to a few others; review together with the complainant; back your report publicly when cleared.  
**For a Staff Engineer.** When another team's lead says your engineer 'blocked them', read the PR thread before apologising; if one engineer says 'the whole team hates on-call', check with others and the page data.  
**Sources.** YouTube: GPlusAnimation ×10; YouTube: alexanderlyon ×1 · evidence: anecdote 9, assertion 1, first-hand 1 · situations: being-blamed, conflict-with-peer

> "There's no one higher you're going to be able to speak to that's going to give you a different answer. We back our employees here." — YouTube: GPlusAnimation, Eg7Pm7eM1i8 [02:00]

### D10.113 Don't overturn your team on escalation · `standard`

**Rule.** If you're the escalation point, don't reverse a teammate's correct decision just because someone went over their head; if you're overridden yourself, point leadership at the real cause.  
**Why it works.** When escalating reliably changes the answer, people skip the front line, enforcers lose credibility and give in early.  
**How.** Back correct, policy-backed decisions; show management the override pattern rather than absorbing blame.  
**For a Staff Engineer.** When a team escalates to you to bypass a reviewer's justified 'no' on a schema change, back the reviewer.  
**Sources.** YouTube: GPlusAnimation ×6 · evidence: anecdote 6 · situations: pushback-from-senior, being-blamed, saying-no

> "hold your escalation people accountable for not backing up the front line agents" — YouTube: GPlusAnimation, 9sRMQxB6zBc [00:02]

### D10.114 Step in when someone abuses your people · `standard`

**Rule.** When someone berates a junior on your team, take over the interaction, withdraw the courtesies the abuser got, and coach the junior afterwards.  
**Why it works.** Juniors lack standing to set limits; a senior taking over shows people you have their back and teaches the abuser that rudeness costs.  
**How.** Intervene, then coach the junior on not tolerating it.  
**For a Staff Engineer.** If a partner-team lead rips into a junior in a review, step in, take over the discussion, and follow up with the junior.  
**Sources.** YouTube: GPlusAnimation ×3 · evidence: anecdote 3 · situations: conflict-with-peer, meeting-facilitation

> "No, you lost that privilege when you started berating her over the phone and being extremely rude to someone that was just trying to help you." — YouTube: GPlusAnimation, NDZMETtiURA [01:02]

### D10.115 Handle promotion over former peers deliberately · `standard`

**Rule.** When you are promoted over former peers, name the change openly, ask for their help, and set limits early while meeting tests of your authority firmly and fairly.  
**Why it works.** Former peers watch for favouritism and for signs the promotion went to your head; disappointed rivals may test or undermine you, and limits not set early are hard to set later. Acknowledging the awkwardness and showing some vulnerability defuses resentment and invites candour.  
**How.** Mark the transition, accept that relationships change, and assert authority through consult-then-decide. Name the awkwardness and ask for honest help. When being direct, open with 'I'm telling you this because...' plus a statement of trust in them.  
**Limits.** Consult-then-decide fails if your decisions are uninformed; close personal friendships rarely survive alongside the new reporting line.  
**For a Staff Engineer.** When you become tech lead or Staff over engineers who were your peers, expect someone who wanted the role to push back on your first design call; settle it on the merits, early, and say plainly that you need their help.  
**Sources.** The First 90 Days ×2; The Manager's Path ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 4 · situations: new-role, conflict-with-peer

> "If you’re now managing someone who was truly your peer, acknowledge the weirdness of the transition." — The Manager's Path, ASK THE CTO: MANAGING A FORMER PEER

### D10.116 The tough-review test for friendship · `standard`

**Rule.** Before befriending someone you supervise, imagine giving them a tough review; if you cringe, keep some professional distance.  
**Why it works.** Friendship makes hard judgments painful and creates real or perceived favoritism, and blurs whether you're musing or directing.  
**How.** Stay a bit socially detached while still caring about people as individuals.  
**Limits.** Detachment can slide into treating people as cogs.  
**For a Staff Engineer.** If you're the de facto lead for close former peers, be careful that hanging out doesn't make your design calls look like favoritism.  
**Sources.** High Output Management ×2; The Manager's Path ×1 · evidence: first-hand 2, assertion 1 · situations: new-role, giving-feedback

> "A test might be to imagine yourself delivering a tough performance review to your friend. Do you cringe at the thought? If so, don’t make friends at work." — High Output Management, It’s Not Easy to Be a Good Manager

### D10.117 Treat leadership as a learnable, uncomfortable skill · `standard`

**Rule.** Treat leadership as a set of learnable skills, copy what effective leaders do, and practise the uncomfortable parts until they feel natural.  
**Why it works.** By instinct we do whatever makes people like us now; leadership needs constant evaluation and feedback that upsets people in the short run. People lead badly mostly because nobody taught them; research cited suggests about 70% of leadership comes from learning and experience.  
**How.** Watch effective leaders and deliberately copy them. Practise evaluating work and giving feedback. Treat it as ongoing training, not a one-day course at promotion.  
**For a Staff Engineer.** If giving critical design feedback feels awful, treat it as a skill to rehearse: watch how a respected principal does it and copy their moves.  
**Sources.** YouTube: alexanderlyon ×2; The Hard Thing About Hard Things ×1 · evidence: first-hand 1, assertion 1, research 1 · situations: giving-feedback, new-role

> "Yet to be a good CEO, in order to be liked in the long run, you must do many things that will upset people in the short run." — The Hard Thing About Hard Things, MAKING YOURSELF A CEO

### D10.118 Judge others' slips more leniently than your own · `standard`

**Rule.** Hold yourself to high standards, but don't measure others, especially less experienced people, by your own yardstick.  
**Why it works.** People with high self-control see others' small slips as bigger and hold grudges longer; expecting juniors to behave like you do now becomes constant fault-finding that crushes them and ignores their good qualities.  
**How.** Consciously downweight small slips by others; look for their genuine strengths.  
**For a Staff Engineer.** When reviewing a junior engineer's PR, don't flag every deviation from how you'd write it; focus on what matters.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×1; YouTube: NewelOfKnowledge ×1 · evidence: anecdote 1, research 1 · situations: giving-feedback

> "A principle there is be objective with yourself, subjective with with others." — YouTube: NewelOfKnowledge, fEOvcAsGPfU [27:33]

### D10.119 Name the roles when leading friends · `niche`

**Rule.** When you lead friends, say out loud and repeatedly when you're the boss and when you're the friend, and what the work standard is.  
**Why it works.** Clear, restated boundaries make honest feedback feel normal rather than a betrayal of the friendship.  
**How.** Agree on expectations explicitly and restate them.  
**For a Staff Engineer.** When promoted to lead a project staffed by friends, tell them up front you'll flag problems in reviews directly.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: first-hand 2 · situations: new-role, giving-feedback

> "The boundaries have to be discussed uh many times over just to be even reinstated" — YouTube: JeffersonFisher, ddWwmBaLMO8 [47:29]

### D10.120 Resolve peer complaints with both people in the room · `niche`

**Rule.** When someone complains about a peer's behaviour, resolve it in a joint conversation with both of them present.  
**Why it works.** Hearing one side alone invites manipulation and politics; a joint conversation usually corrects the behaviour and repairs the relationship.  
**How.** Listen briefly, then bring both people together to discuss it rather than adjudicating secondhand.  
**For a Staff Engineer.** When two tech leads each come to you complaining about the other, get them in one room rather than carrying messages.  
**Sources.** The Hard Thing About Hard Things ×1 · evidence: first-hand 1 · situations: conflict-with-peer, team-crisis

> "Do not attempt to address behavioral issues without both executives in the room. Doing so will invite manipulation and politics." — The Hard Thing About Hard Things, HOW TO MINIMIZE POLITICS

### D10.121 Keep an honest distance · `niche`

**Rule.** Don't fake being one of the gang or make caretaking your main role; share goals while keeping an honest distance.  
**Why it works.** People see through false equality and resent it. Constant caretaking positions you as support rather than leader.  
**How.** Build rapport, but don't keep asking whether everyone is OK; be honest about the power difference.  
**For a Staff Engineer.** A Staff engineer facilitating a meeting should lead it, not spend it smoothing everyone's comfort.  
**Sources.** The 48 Laws of Power ×1; YouTube: alexanderlyon ×1 · evidence: anecdote 1, assertion 1 · situations: meeting-facilitation, new-role

> "Leaders who try to dissolve that distance through a false chumminess gradually lose the ability to inspire loyalty, fear, or love. Instead they elicit contempt." — The 48 Laws of Power, LAW 34 / TRANSGRESSION OF THE LAW — Interpretation

### D10.122 Say which hat you're wearing · `niche`

**Rule.** When you play more than one role with someone, say which one you're speaking from.  
**Why it works.** Advice for the organization differs from advice for the person's career; being explicit protects trust.  
**How.** Prefix: 'as your mentor…' vs 'speaking for the org…'.  
**For a Staff Engineer.** When a mentee asks about changing teams, say whether you're advising for them or for your org.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 1 · situations: 1on1-manager

> "I’ve also learned that I have to let folks know which hat I’m wearing sometimes." — Staff Engineer: Leadership Beyond the Management Track, Rick Boone - Strategic Advisor to Uber’s VP of Infrastructure / How do you think about the importance of remaining aligned with your sponsor?

### D10.123 Close the title gap with personal stories · `niche`

**Rule.** If your title creates distance, humanise yourself with personal, vulnerable stories rather than speaking in commands.  
**Why it works.** Stories, especially of non-success, build connection; command-only communication widens the gap.  
**How.** Share a relevant failure or struggle when you set direction.  
**For a Staff Engineer.** Telling juniors about a design you got wrong makes the Staff title less intimidating and invites pushback in reviews.  
**Sources.** YouTube: askvinh ×1 · evidence: first-hand 1 · situations: presenting, design-review

> "storytelling is one of the fastest ways to humanize yourself" — YouTube: askvinh, A6_4MhnbUG4 [00:00]

### D10.124 Narrate how you handled a tense moment · `niche`

**Rule.** After handling a tense moment well, tell your team the internal process you used.  
**Why it works.** Others only see the calm outcome, not the thinking; a short story is memorable, disarming and models self-awareness.  
**How.** Briefly recount what you felt and what you did internally to stay steady.  
**For a Staff Engineer.** After staying calm when an exec challenged your proposal, tell your mentee what went through your head.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: assertion 2 · situations: pushback-from-senior, team-crisis

> "good leadership is also to narrate the short emotional intelligence process that you went through." — YouTube: alexanderlyon, tCLzSAaqsfU [26:25]

### D10.125 Senior wording spreads · `niche`

**Rule.** A senior person's emphatic words get repeated widely, so forceful phrasing spreads a priority fast but also spreads the style.  
**Why it works.** Memorable, forceful phrasing from leaders travels much faster than neutral statements.  
**How.** Use strong wording only when you want both the priority and the style copied.  
**Limits.** Strong language must never be used to intimidate.  
**For a Staff Engineer.** Calling a flaky test suite 'unacceptable' in a Staff all-hands will be echoed in every team, tone included.  
**Sources.** The Hard Thing About Hard Things ×1 · evidence: first-hand 1 · situations: meeting-facilitation, team-crisis

> "“That is not the priority” is radically weaker than “That is not the fucking priority.” When the CEO drops the F-bomb, it gets repeated." — The Hard Thing About Hard Things, CONCERNING THE GOING CONCERN

### D10.126 Match communication mode to the job · `niche`

**Rule.** Be persuasive and inspirational when rallying people, directive and procedural when setting deadlines and accountability.  
**Why it works.** Story-backed confidence spreads commitment; clear directive communication creates accountability.  
**How.** Decide whether you're rallying or assigning, and switch register accordingly.  
**For a Staff Engineer.** Kick off the migration with the why story, then send a crisp owner/date table.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: assertion 1 · situations: presenting, meeting-facilitation

> "Leaders communicate persuasively and inspirationally while managers' communication tends to be directive and procedural." — YouTube: alexanderlyon, ocj8J7_vRO8 [08:05]

### D10.127 Greet people below you first · `niche`

**Rule.** As the senior person, make the first move to acknowledge people lower in the hierarchy, by name and with real interest.  
**Why it works.** A high-status person stopping to greet someone says 'you matter'; being walked past feels disrespectful.  
**How.** Learn names; initiate greetings deliberately.  
**Limits.** Automatic greetings without real interest feel ungenuine.  
**For a Staff Engineer.** Saying hello by name to junior engineers and support staff signals more than any culture memo.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: anecdote 2 · situations: small-talk, networking

> "a leader's responsibility to initiate connection with their people." — YouTube: alexanderlyon, 4i7YmZ9EDIs [15:13]

## 7. Expectations, accountability and performance problems

_Say expectations out loud, define success before judging, raise problems early with no surprises, diagnose before pushing, and make the hard people call when it's due._

### D10.128 Say expectations out loud, both ways, from the start · `core`

**Rule.** At the start of a working relationship and in regular check-ins, state your expectations, non-negotiables and appreciation, and ask what the other person expects and how they like to work.  
**Why it works.** Unspoken expectations become silent resentment people can't see coming. Proactive boundaries are the most assertive yet least harsh, and people appreciate knowing the rules first. Asking what they expect from you creates a mutual bargain, prevents friction and signals care; naming the alignment mechanisms reduces ambiguity and avoids a micromanagement feel.  
**How.** Cover meeting cadence, information sharing, review timing and how long to struggle before asking; ask their preferences on praise, feedback and pet peeves; agree how involved you'll be; in check-ins ask how they feel and say what you're grateful for.  
**Limits.** A list of demands delivered with a superior tone makes people stop listening; if you can't imagine not previewing everyone's work, that signals micromanagement.  
**For a Staff Engineer.** When kicking off a cross-team project, agree how decisions, reviews and escalations will work, and tell a tech lead you expect slips flagged a week early, not on the deadline.  
**Sources.** YouTube: alexanderlyon ×4; The Manager's Path ×2; YouTube: JeffersonFisher ×2; An Elegant Puzzle: Systems of Engineering Management ×1; YouTube: askvinh ×1; How to Win Friends and Influence People (updated 2022) ×1 · evidence: first-hand 5, assertion 5, anecdote 1 · situations: new-role, 1on1-manager, cross-team-alignment

> "It's best to communicate expectations, boundaries, and other non-negotiables upfront when a situation is new." — YouTube: alexanderlyon, EY8FeyXE2kk [11:09]

### D10.129 Define success before holding people accountable · `core`

**Rule.** Make clear upfront what success looks like, with milestones and a regular feedback rhythm, and before calling out a miss, check that you defined it, equipped them and fed back along the way.  
**Why it works.** People can't hit targets they don't know; without defined milestones assessment drifts into impressions, and weaknesses build silently until a review-time surprise. Failures often stem from unclear measures, missing capabilities or absent feedback. Prosecuting every miss teaches people to protect themselves; never holding anyone accountable demoralises those who deliver.  
**How.** Write expectations as outcomes on a timeline, break work into milestones, and schedule follow-ups. Always hold people to effort and simple commitments; judge missed results by seniority, difficulty and whether the risks were reasonable.  
**Limits.** Enforcing unnecessary expectations pushes people out; too strict kills innovation, too lenient demoralises the people who deliver.  
**For a Staff Engineer.** Before a project, agree what 'done' means at each milestone so reviews are objective; when it slips, first ask whether the success criteria you set were clear.  
**Sources.** The Hard Thing About Hard Things ×2; YouTube: alexanderlyon ×1; High Output Management ×1; YouTube: JeffersonFisher ×1; YouTube: JeffSu ×1; The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1; YouTube: NewelOfKnowledge ×1; The Manager's Path ×1 · evidence: assertion 7, first-hand 2 · situations: giving-feedback, calibration, new-role, deadline-pressure, promo-case, incident-postmortem

> "you want to make sure everybody knows exactly what it takes to succeed on that team" — YouTube: alexanderlyon, SCwOocy4XsQ [01:01]

### D10.130 No surprises: raise performance problems early · `core`

**Rule.** Raise performance problems as you see them, specifically, repeatedly and in writing, so no review, rating or firing ever surprises anyone.  
**Why it works.** Surprise criticism at review time destroys trust and shows you weren't paying attention, and feedback held until a boiling point meets a pile of believable excuses. Acting early gives the person time to fix it, reduces shock and legal risk, and protects your credibility: a good rating followed by firing destroys trust.  
**How.** Give frequent informal feedback and set expectations beforehand; name the gap with specifics, in writing, and repeat it; share the written review before the meeting and use it to improve future performance.  
**For a Staff Engineer.** If you give calibration input on someone, or a contributor keeps missing commitments, make sure they've already heard the critical points from you.  
**Sources.** The Manager's Path ×3; Radical Candor ×3; High Output Management ×2; An Elegant Puzzle ×1 · evidence: assertion 6, first-hand 3 · situations: calibration, giving-feedback, firing, promo-case

> "If someone is underperforming across the board, the review should not be his first time getting that feedback." — The Manager's Path, Avoid big surprises

### D10.131 Diagnose can't versus won't before pushing harder · `core`

**Rule.** When someone underperforms, work out whether it's capability or motivation and check your own part (wrong role, too much too fast, unclear expectations, something in their life) before repeating orders or deciding they don't care.  
**Why it works.** 'They just don't care' is rarely true. Capability and motivation are the only two levers on output, with different remedies. A strong person doing poorly is often a mismatch the manager created, and repeating commands is like pressing the gas on a stalled car.  
**How.** Ask what is going on; ask 'could they do it if their life depended on it?'; review role fit and the expectations you set; then train or motivate, or both for a big change.  
**Limits.** If the person genuinely doesn't care, one source says to let them go quickly rather than keep diagnosing.  
**For a Staff Engineer.** If a mentee keeps missing design-doc deadlines, check whether you handed them too much ambiguity too fast or a skill gap you can coach before escalating.  
**Sources.** High Output Management ×3; YouTube: JeffersonFisher ×1; Difficult Conversations ×1; Radical Candor ×1 · evidence: assertion 5, first-hand 1 · situations: giving-feedback, 1on1-manager

> "Joe is struggling because he doesn't care and he's not trying. Like that's rarely the case." — YouTube: JeffersonFisher, -vmapZxDk8E [1:11:38]

### D10.132 State expectations as what the role requires · `standard`

**Rule.** Say expectations out loud, frame them as what the role requires and the outcome they serve, and let the person choose to meet them.  
**Why it works.** Unspoken expectations guarantee disappointment. Making the standard about the role takes it off the person's character and gives them ownership; 'I expect you' sets up a hierarchy, while shared-interest phrasing and 'I hope that's you' show goodwill and win buy-in.  
**How.** Describe the standard as what whoever holds the role must deliver, tie it to the positive outcome, use 'we'/shared-interest language, add 'I hope that's you', and leave the choice with them.  
**Limits.** An expectation given in anger turns into resentment; it must be genuine.  
**For a Staff Engineer.** When mentoring a tech lead who isn't writing design docs, frame it as what the TL role on this project needs rather than a personal failing.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: assertion 2 · situations: giving-feedback, 1on1-manager

> "But this is what I'll need to see from whoever occupies that seat. I hope it's you." — YouTube: JeffersonFisher, r3Dckcm887M [24:15]

### D10.133 Hold your own people accountable directly · `standard`

**Rule.** When someone misses a commitment, raise it with them directly instead of quietly compensating or redirecting frustration elsewhere.  
**Why it works.** Holding people to promises raises motivation and integrity; doing their follow-up yourself acts out low expectations and keeps them from owning work. Conflict-avoidant leaders vent unexpressed criticism of their team onto other teams.  
**How.** Have the direct conversation; negotiate agreements that give responsibility back and give you early warning.  
**For a Staff Engineer.** After a cross-team incident caused by your own team's missed check, address it with your team instead of blaming the other team in the postmortem.  
**Sources.** Crucial Conversations ×2; The Manager's Path ×1 · evidence: assertion 2, anecdote 1 · situations: giving-feedback, incident-postmortem

> "Stop acting out your expectations that others won’t take initiative." — Crucial Conversations, SHOWS NO INITIATIVE

### D10.134 Schedule the follow-up when you make the plan · `standard`

**Rule.** Build an agreed follow-up method and dates into every assignment or improvement plan, and put them on the calendar right away.  
**Why it works.** People feel accountable only when they have a defined opportunity to account for progress; plans without follow-up quietly die.  
**How.** Set milestones tied to a hard deadline, agree how and how often you'll check, and book the check-ins immediately.  
**For a Staff Engineer.** When handing a cross-team action item from a postmortem, book the check-in before the meeting ends.  
**Sources.** Crucial Conversations ×1; Radical Candor ×1 · evidence: assertion 1, first-hand 1 · situations: incident-postmortem, giving-feedback, meeting-facilitation

> "Remember, if you want people to feel accountable, you must give them an opportunity to account." — Crucial Conversations, How Will You Follow Up?

### D10.135 Don't let people stay mediocre · `standard`

**Rule.** Hold a high bar: give steady-but-unexceptional performers a real chance to shine, and if it fails, help them move to a role where they excel; act fast on someone wrong for leadership.  
**Why it works.** Everyone can be excellent somewhere; leaving people in poor-fit roles wastes them and damages the team. Bias makes us extend the benefit of the doubt long after performance shows otherwise.  
**How.** Judge potential by actions and value produced, not credentials or polish; act once a mismatch is clear.  
**Limits.** Someone in a rough patch needs time and space, not pushing.  
**For a Staff Engineer.** If a tech lead you sponsored isn't growing into the role, help them back to an IC track rather than letting the project drift.  
**Sources.** The Manager's Path ×2; Radical Candor ×1 · evidence: assertion 2, first-hand 1 · situations: calibration, giving-feedback

> "In many ways, your job as the boss is to set and uphold a quality bar. That can feel harsh in the short term, but in the long run the only thing that is meaner is lowering the bar." — Radical Candor, Raise the bar—there’s no such thing as a B-player

### D10.136 Don't put off a necessary people decision · `standard`

**Rule.** Set a deadline for deciding about weak performers or a leader who has lost the team, and act when it arrives instead of rationalising delay.  
**Why it works.** Managers more often keep weak performers too long out of hubris or avoidance, leaving strong performers to carry the load. They tell themselves it will get better, somebody is better than nobody, a transfer is the answer, or it would hurt morale. A leader who has lost the organisation's support rarely gets that mandate back, and keeping them out of gratitude passes the cost to everyone under them.  
**How.** Set and keep deadlines for conclusions about people you inherited. Recognise the four excuses when you hear yourself using them. Once reasonably sure someone won't make it, discreetly line up a successor so the team keeps running. Direct your loyalty to the people doing the work.  
**Limits.** Being too hasty is worse than being too cautious; some leaders change teams too abruptly, and constraints may prevent changes.  
**For a Staff Engineer.** When a tech lead on your project has clearly lost the team's trust, raise it with the manager now rather than nursing it along for another quarter; the engineers under them are paying the cost.  
**Sources.** The First 90 Days ×2; The Hard Thing About Hard Things ×2; Radical Candor ×1 · evidence: first-hand 2, assertion 2, anecdote 1 · situations: firing, team-crisis

> "Managers almost always wait too long to fire people." — Radical Candor, Common lies managers tell themselves to avoid firing somebody who needs to be fired

### D10.137 Don't let strong people carry weak ones · `standard`

**Rule.** Don't let a team cover for an underperformer beyond a short crisis, and don't park poor performers in training roles.  
**Why it works.** Prolonged covering exhausts strong performers, makes their work slip and makes them doubt the leader can tell great from mediocre work. Bad managers damage everyone under them. Weak performers as trainers spread bad practice and give training a bad name.  
**How.** Time-box covering for real crises; address the performance issue; staff training with people great at the job.  
**Limits.** Short-term covering is right when someone is going through a real personal crisis.  
**For a Staff Engineer.** If the strongest engineer on your project is silently rewriting a teammate's code, it's time to escalate rather than absorb.  
**Sources.** Radical Candor ×3 · evidence: first-hand 3 · situations: team-crisis, firing, deadline-pressure

> "Covering for people is sometimes necessary for a short period of time—say, if somebody is going through a crisis. But when it goes on too long it starts to take a toll." — Radical Candor, INTRODUCTION

### D10.138 Deal with brilliant jerks early · `standard`

**Rule.** Act quickly on vocal negativity or on a powerful person who bites when issues are raised: give direct feedback with concrete examples, and escalate or act if it continues.  
**Why it works.** One chronically negative person's attitude spreads and drains the team; a respected senior who attacks people silently shuts topics down because the bite comes from someone powerful. Often nobody has told them. Exceptions for everyone produce anarchy; at most one can be tolerated, and only if the leader shields the culture from it.  
**How.** Raise specific examples promptly (peers can give feedback first); name the pattern; escalate to their manager or limit their influence if it continues.  
**Limits.** Managers may protect a jerk for their expertise; isolating someone without standing can provoke retaliation; occasional dramatic impoliteness to make a point is not the problem.  
**For a Staff Engineer.** If a principal engineer savages anyone who questions their system, tell them directly with examples, then raise it with their manager rather than routing around them.  
**Sources.** The Hard Thing About Hard Things ×2; The Manager's Path ×1; The 48 Laws of Power ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 2, anecdote 2, first-hand 1 · situations: conflict-with-peer, design-review, toxic-boss, giving-feedback

> "Make it clear to him that the behavior has to change, bring clear examples, and provide corrective feedback quickly after things happen." — The Manager's Path, People Drama

### D10.139 Rule out the alternatives before firing · `standard`

**Rule.** Before firing someone, make sure they have had clear, caring, repeated guidance, get a second opinion, and consider a clear signal, a role shift or a genuine fit elsewhere.  
**Why it works.** Firing is fair only if the person truly knew the problem; an outside view catches unclear communication. Poor performers often leave on their own after a clear signal, but dumping them on another team damages your reputation.  
**How.** Check three things: guidance was clear and repeated, you understand the impact on colleagues, you have a second opinion. Consider a clear message, a role change, shrinking responsibilities, or a fit you actually believe in elsewhere, and involve HR.  
**Limits.** Moving a problem performer to someone else without believing they will succeed damages your reputation.  
**For a Staff Engineer.** If you are asked for input on whether an engineer should be managed out, first ask whether anyone has told them clearly and specifically what is wrong; often nobody has.  
**Tensions.** Radical Candor, see D10.136 warns that 'a transfer is the answer' is usually a self-deceiving excuse for delay.  
**Sources.** The First 90 Days ×1; Radical Candor ×1 · evidence: assertion 1, first-hand 1 · situations: firing, giving-feedback

> "have you given her Radically Candid guidance, do you understand the impact of Peggy’s performance on her colleagues, and have you sought advice from others?" — Radical Candor, How do you know when it’s time to fire somebody?

### D10.140 Offer a real exit · `standard`

**Rule.** When someone is stuck, disrespectful or half-committed, ask honestly whether they want to be on the team, and make leaving easy and goodwill-preserving.  
**Why it works.** Stuck people lose energy and open disrespect erodes cohesion; clarity lets them find a better place. Making people actively choose to stay strengthens the commitment of those who stay, while the disengaged leave on their own.  
**How.** Be fully honest about the situation, ask directly, and help those who leave. Then set expectations for those who stay.  
**Limits.** Someone happy at their level doing solid work has no reason to move.  
**For a Staff Engineer.** If a senior engineer has missed Staff several cycles on your team, tell them honestly that another team may be their path and help them get there.  
**Sources.** The Manager's Path ×2; The Hard Thing About Hard Things ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: assertion 2, first-hand 1, anecdote 1 · situations: firing, team-crisis, giving-feedback

> "You aren’t firing him, but you are telling him that he needs to move on if he wants to progress." — The Manager's Path, ASK THE CTO: COACHING SOMEONE OUT OF THE COMPANY

### D10.141 Only start a formal plan if you'd accept losing them · `niche`

**Rule.** Put someone on a formal performance plan only if you'd be fine with them leaving.  
**Why it works.** Smart employees read a formal warning as a sign they don't fit and leave quickly, even if they could meet the plan.  
**How.** Use informal feedback first; reserve formal plans for when departure is acceptable.  
**For a Staff Engineer.** When a manager asks your view on formally managing out an engineer on your project, know that the plan itself usually ends the employment.  
**Sources.** The Manager's Path ×1 · evidence: anecdote 1 · situations: firing, giving-feedback

> "A final warning: don’t put anyone on a plan whom you wouldn’t be happy to lose." — The Manager's Path, Challenging Situations: Firing Underperformers

### D10.142 Move an over-promoted person back openly · `niche`

**Rule.** If someone was promoted beyond their capability, move them back to a job they did well, openly and supportively, instead of pushing them out.  
**Why it works.** The failure is management's misjudgment of readiness; done openly, the embarrassment is short-lived and the person often regains confidence.  
**How.** Own the misjudgment, offer the previous role publicly and supportively.  
**For a Staff Engineer.** If an engineer struggles after moving into a TL role, help shape a return to strong IC work without stigma.  
**Sources.** High Output Management ×1 · evidence: first-hand 1 · situations: firing, promo-case

> "I think it is dead wrong to force someone in such circumstances out of the company." — High Output Management, Compensation as Task-Relevant Feedback

### D10.143 Expect a lot and show confidence · `niche`

**Rule.** State high expectations while showing full confidence people can meet them.  
**Why it works.** People act to stay consistent with how they're labelled; a confident high-expectation label pulls behavior up.  
**How.** Say 'I expect X and I know you'll get there'.  
**For a Staff Engineer.** Telling a mentee 'this RFC should be Staff-quality and I think you can do it' raises the bar they hold themselves to.  
**Sources.** The Charisma Myth ×1 · evidence: research 1 · situations: giving-feedback

> "“expressing high performance expectations” of people while “communicating a high degree of confidence” in their ability to meet those expectations was the hallmark of charismatic leadership." — The Charisma Myth, Charisma in a Crisis

### D10.144 Give ownership of the thing they neglect · `niche`

**Rule.** Fix someone's recurring neglect by giving them a title and ownership of exactly that thing.  
**Why it works.** A title confers status and identity; people live up to a public role where reminders fail.  
**How.** Name them owner publicly.  
**Limits.** The newly empowered can overdo it.  
**For a Staff Engineer.** Make the engineer who keeps ignoring flaky tests the test-health owner.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×1 · evidence: anecdote 1 · situations: giving-feedback

> "This new responsibility and title changed the young man’s attitude completely, and he fulfilled his duties satisfactorily from then on." — How to Win Friends and Influence People (updated 2022), 9 Make People Glad to Do What You Want

### D10.145 Talk privately to someone who dominates · `niche`

**Rule.** If someone keeps dominating a group despite hints, talk to them privately and enlist them as a helper rather than scolding them.  
**Why it works.** People who haven't taken the hint won't without a direct talk; framing them as already acting like a leader preserves face and redirects their energy.  
**How.** 'You clearly have a lot of insight; can you help me draw out the quieter folks?'  
**For a Staff Engineer.** In a design review series where one engineer talks over everyone, ask them 1:1 to help invite others' views.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: first-hand 1 · situations: meeting-facilitation, giving-feedback

> "Talk to them and enlist their help." — YouTube: alexanderlyon, rcfnqiD0y8o [05:02]

### D10.146 Answer drama with positive attention · `niche`

**Rule.** Defuse attention-seeking drama by pulling the person closer and voicing the strengths you want them to show.  
**Why it works.** Drama is a bid for attention; supplying positive attention as encouragement removes the need for it.  
**How.** Engage the person directly and name the strengths you want to see from them.  
**For a Staff Engineer.** An engineer who escalates loudly in channels may calm down if you bring them into the design and publicly value their judgment.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: conflict-with-peer

> "I speak the attributes I want them to possess in that moment" — YouTube: JeffersonFisher, We0uDrgyIIQ [00:00]

### D10.147 Redefine success to break a blame spiral · `niche`

**Rule.** To move someone out of a self-defeating or blaming mindset, give them a new, clearly defined standard for success instead of arguing with their complaint.  
**Why it works.** Redefining the rules of the game offers a rational way out of the spin cycle, especially with credibility and genuine care.  
**How.** Acknowledge, don't debate; state a concrete new measure of success they can work toward.  
**For a Staff Engineer.** When a team blames a dependency for every slip, set a new success metric they own (e.g. their own p99) rather than relitigating the dependency.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: anecdote 1 · situations: giving-feedback, being-blamed

> "So Rocky gives him another very compelling rationale. A new way of thinking about what it means to be successful." — YouTube: alexanderlyon, _p3-609g-X8 [06:09]

### D10.148 Rebuild trust on evidence, not promises · `niche`

**Rule.** Keep investing in a strained relationship only on evidence for hope, and after a breach ask what new structure will prevent a repeat, then verify it step by step.  
**Why it works.** A wish is wanting someone to be different; hope needs evidence. A promise alone doesn't give someone the ability to change; a new process plus a checkable track record gives real security.  
**How.** Don't accept 'sorry, it won't happen again' on its own: ask what will be different, check it happens, and restore trust in stages. Judge whether to continue by objective grounds, not by wishing.  
**Limits.** Going straight back to how things were after a promise invites a repeat; if the other person still doesn't see a problem, staying on the current road just repeats it.  
**For a Staff Engineer.** When a partner team misses a commitment again, ask for the concrete process change (owner, check, alert) rather than accepting an apology, and track it before relying on them for the next launch.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: first-hand 1, anecdote 1 · situations: conflict-with-peer, cross-team-alignment, incident-postmortem

> "there's got to be a track record of them showing up and incremental invitation back. Not all or nothing." — YouTube: JeffersonFisher, r3Dckcm887M [26:17]

## 8. Delegating and growing people

_Scale by handing others the important, stretching work with clear goals and escalation signals, matching your style to their maturity, and staying the backstop without hovering._

### D10.149 Scale by handing others the important work · `core`

**Rule.** Grow your impact by delegating the hardest, most important work and trusting people to rise to it, instead of doing it yourself or working longer hours.  
**Why it works.** Leads who do everything become bottlenecks; delegating meaningful work builds ownership, turns followers into leaders, and lets impact grow as your own coding shrinks. Extra hours lead to burnout, whereas growing others costs bandwidth now and returns it later. Visibly working harder than everyone reads as inability to delegate.  
**How.** Set direction, then divide work so others get the hardest parts as stretch opportunities. Delegate up to your manager, sideways to supporting people, and down as growth. Free time for strategic work by growing others to take over what only you can do.  
**For a Staff Engineer.** Instead of personally writing the riskiest piece of the new system, assign it to a strong senior and pair on the design; your job is to make the whole effort succeed.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2; YouTube: alexanderlyon ×2; The Software Engineer's Guidebook ×1; YouTube: ALifeEngineered ×1; The 48 Laws of Power ×1 · evidence: assertion 4, anecdote 2, first-hand 1 · situations: deadline-pressure

> "first, effectively setting technical direction for other engineers; second, mentoring them and developing their talent as a consequence of the work you’re structuring for them." — Staff Engineer: Leadership Beyond the Management Track, Ras Kasa Williams - Staff Engineer at Mailchimp / Can you remember any piece of advice on reaching Staff that was particularly helpful for you?

### D10.150 Delegate stretch problems, then step back · `core`

**Rule.** Hand people whole, ambiguous problems just beyond their current ability and matched to their growth area; back them with support, then trust them and act as a guardrail rather than a pre-scoper.  
**Why it works.** Growth comes from uncomfortable work people don't yet know how to do; pre-scoped tasks teach little and route everything back through you. Hovering removes the ambiguity they need, and taking work back for style differences signals distrust. Owning decisions builds confidence in a way reassurance doesn't, and a well-timed probing question lets the owner see a cliff edge and keep ownership.  
**How.** Pick a stretch just past their level; say specifically how and when you'll help; ask probing questions instead of taking over; don't project your own capacity onto them or dump too much at once.  
**Limits.** Don't give bigger scope to people you don't yet trust to work independently; the wrong difficulty (organisational chaos for a new grad) backfires.  
**For a Staff Engineer.** Give a senior engineer the unscoped cross-team migration plan you could write in a day, coach them on the hard parts, and resist rewriting their doc in your own style.  
**Tensions.** YouTube: JeffersonFisher, see D10.224 stresses telling people directly you believe in them; YouTube: NewelOfKnowledge says responsibility builds confidence more than reassurance.  
**Sources.** YouTube: ALifeEngineered ×4; The Staff Engineer's Path ×2; The Software Engineer's Guidebook ×1; Radical Candor ×1; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 4, assertion 4, anecdote 1 · situations: 1on1-manager, cross-team-alignment, promo-case

> "The key is to give people work that's just barely outside of their abilities." — YouTube: ALifeEngineered, DtSDaD4L3p0 [06:03]

### D10.151 Replace hovering with clear goals and escalation signals · `core`

**Rule.** Make goals, decision rights and the signals that should pull you in explicit, stay available as backup, and don't take over the problem with detailed instructions.  
**Why it works.** Micromanagement starts when there's no clear way to show risk; it removes the autonomy that drives motivation, and meddling teaches owners to narrow their role and escalate instead of solving. Goals and decision rights give a principled trigger for involvement and let a trusted team move fast. Delegation isn't abdication.  
**How.** Agree goals and escalation triggers up front; have the team make its success measure visible; wait a week or two before digging in; stay curious rather than telling them how.  
**Limits.** Juniors who want specific direction, or projects going off the rails, may need closer oversight.  
**For a Staff Engineer.** Leading a cross-team project, agree which calls each tech lead owns and what triggers escalation, instead of reviewing every PR or dictating fixes in their channel.  
**Sources.** The Manager's Path ×2; High Output Management ×1; YouTube: theseriouscto ×1; YouTube: NewelOfKnowledge ×1; Radical Candor ×1 · evidence: assertion 4, anecdote 1, first-hand 1 · situations: cross-team-alignment, 1on1-manager, meeting-facilitation

> "the subordinate will begin to take a much more restricted view of what is expected of him, showing less initiative in solving his own problems and referring them instead to his supervisor." — High Output Management, Leverage of Managerial Activity

### D10.152 Match your style to task maturity · `core`

**Rule.** Match how much direction and encouragement you give to each person's skill and willingness on this specific task.  
**Why it works.** No single style works; beginners flounder without guidance while strong performers feel micromanaged.  
**How.** Tell when maturity is low, coach when medium, set objectives when high.  
**Limits.** Managers slide to extremes.  
**For a Staff Engineer.** Give a new hire step-by-step guidance on the deploy system but give a senior a goal.  
**Sources.** High Output Management ×2; YouTube: alexanderlyon ×2; YouTube: askvinh ×1 · evidence: first-hand 2, anecdote 1, assertion 1, research 1 · situations: 1on1-manager

> "when the TRM is low, the most effective approach is one that offers very precise and detailed instructions, wherein the supervisor tells the subordinate what needs to be done, when, and how" — High Output Management, Task-Relevant Maturity

### D10.153 Stay the backstop through sampling and questions · `standard`

**Rule.** After delegating, check in at a cadence matched to the person's record on the task, spot-check work and ask how it was validated, rather than inspecting everything.  
**Why it works.** You stay responsible for delegated outcomes, so walking away is abdication; but checking everything is costly, makes you the bottleneck and teaches people they aren't responsible for their work. People vary widely, so a fixed cadence smothers or abandons them. Asking for information you could find yourself taxes people and signals distrust.  
**How.** Check tickets, metrics and alerts first; ask how it was tested; sample work and adjust frequency to recent quality; learn each person's cadence in the first weeks; write principles that scale your direction.  
**Limits.** Monitoring that turns into prescribing details is meddling; taking work back too early defeats delegation; some bad work slips through sampling.  
**For a Staff Engineer.** When a senior owns a migration you scoped, a short weekly check plus occasional deep dives into one PR or the rollout criteria beats reviewing every change.  
**Tensions.** High Output Management (High Output Management) stresses close monitoring to avoid surprises; YouTube: ALifeEngineered stresses giving up direct control.  
**Sources.** High Output Management ×4; YouTube: ALifeEngineered ×3; The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1; The Manager's Path ×1 · evidence: assertion 7, first-hand 2 · situations: deadline-pressure, design-review, cross-team-alignment

> "There's delegation and then there's abdication. Abdication is when you hand off the work and walk away from it." — YouTube: ALifeEngineered, 5s5e-CVfKDw [09:03]

### D10.154 Coach others to decide without you · `standard`

**Rule.** Share your objectives and reasoning, and coach people with questions and tradeoffs until they make decisions you would accept without asking you.  
**Why it works.** Delegation only works when others share your information base and problem-solving approach; otherwise they need detailed instructions. A senior who decides everything is the bottleneck, and a tech lead's impact scales only when others have absorbed how to reason about tradeoffs and tailor messages.  
**How.** Communicate priorities and preferred approaches, not only facts. Challenge engineers with questions instead of making the architecture call yourself.  
**For a Staff Engineer.** Rather than deciding every design dispute, ask the authors which tradeoff they are optimising and why, until they settle most questions without you in the room.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; The Software Engineer's Guidebook ×1; High Output Management ×1 · evidence: assertion 2, first-hand 1 · situations: design-review

> "Instead, you should help other engineers make future-proof decisions by challenging and coaching them; asking questions and suggesting tradeoffs to consider." — The Software Engineer's Guidebook, 8. STAY CLOSE ENOUGH TO WHERE THE WORK IS DONE

### D10.155 Choose consciously what to delegate and how · `standard`

**Rule.** For each task, decide deliberately whether to hand it off, collaborate, or keep it, and raise the unit you delegate as your scope grows.  
**Why it works.** Delegating pays off only when briefing and verifying cost far less than doing it and the chance of success is high. As scope grows, holding on to task-level work starves the higher-level issues only you can address. Pretending to delegate something you won't let go of confuses and disempowers the delegatee.  
**How.** Weigh time to do it yourself, likelihood the helper gets it right, and time to brief. Use complexity and frequency as a rule: complex recurring work is a growth opportunity. Move from delegating tasks to projects to whole areas. If you keep something because you enjoy it, admit it.  
**Limits.** Context-heavy work that depends on specific people's politics or backstory is often cheaper to do yourself.  
**For a Staff Engineer.** Keep the politically delicate exec pre-read yourself; hand off the recurring capacity review as someone's growth project.  
**Sources.** YouTube: JeffSu ×1; The Manager's Path ×1; The First 90 Days ×1; High Output Management ×1 · evidence: assertion 3, research 1

> "First, human baseline time. How long would this take you to do manually? Second, probability of success. How likely is AI to get it right? And third, AI process time." — YouTube: JeffSu, s_765enJBy8 [01:01]

### D10.156 Grow delegated trust step by step · `standard`

**Rule.** Start delegates (people, tools or agents) on low-stakes work with check-ins and expand autonomy as they prove themselves.  
**Why it works.** Early check-ins calibrate judgment cheaply; trust doesn't carry over between new helpers; approving a small sample catches errors once instead of everywhere.  
**How.** Have them check in on each action first; then larger chunks; approve a sample before the full batch.  
**For a Staff Engineer.** When a new team takes over a service, review their first few changes closely, then step back.  
**Sources.** YouTube: ALifeEngineered ×2; YouTube: JeffSu ×1 · evidence: first-hand 2, assertion 1 · situations: new-role

> "So I think with this stuff you want to like first get it to check with you each time and give your input, and over time you kind of feel more comfortable with the bot, and then you kind of give it more responsibility over time." — YouTube: ALifeEngineered, OE4lIN235EQ [34:15]

### D10.157 Coach the delegate instead of stepping back in · `standard`

**Rule.** When someone you delegated to struggles, coach them, redirect questions to them, and work your way out of jobs on purpose.  
**Why it works.** Stepping in is faster but keeps the team dependent; answering questions about a handed-off project undermines the new owner and your info gets stale; over-functioning entrenches dependence.  
**How.** Coach rather than redo; forward questions to the new owner; list which jobs you're keeping versus phasing out.  
**For a Staff Engineer.** After handing off a system you built, forward questions to its new owner even when you know the answer.  
**Sources.** The Manager's Path ×1; The Staff Engineer's Path ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 2, first-hand 1 · situations: new-role, cross-team-alignment

> "But answering the question makes you the point of contact, potentially undermining the colleague to whom you handed off the project." — The Staff Engineer's Path, Delegation

### D10.158 Go directive only in a crisis · `standard`

**Rule.** Use a directive, decide-alone style only for crises or leadership voids, and only briefly.  
**Why it works.** A crisis lowers everyone's task maturity; long-term directive style kills initiative.  
**How.** Switch fast, switch back.  
**Limits.** As a default, people wait to be told.  
**For a Staff Engineer.** Take command during a sev-1, then return to consultative style.  
**Sources.** High Output Management ×1; YouTube: alexanderlyon ×1 · evidence: anecdote 1, research 1 · situations: team-crisis, incident-postmortem

> "Sometimes a delayed decision will be much worse than the leader just making a decision on their own." — YouTube: alexanderlyon, -S7j2ZpwExc [15:13]

### D10.159 Don't hold back people who are outgrowing you · `standard`

**Rule.** Keep high-growth people stretched and help them move up, even past you, rather than holding them in place for your convenience.  
**Why it works.** High-growth people stay engaged only when stretched; holding them back breeds resentment and loses them anyway, while helping them up builds a relationship that may repay you. In slow-growth organisations, someone occupying the slot a rising junior needs forces the boss into a choice that may go against them.  
**How.** Keep them challenged and have them teach others so their move doesn't leave a gap. Celebrate it if you end up working for them. Keep growing yourself so you aren't the one blocking.  
**For a Staff Engineer.** If a senior engineer on your project is ready to lead the next big initiative, push for it even if it means losing your best implementer.  
**Sources.** Radical Candor ×2; High Output Management ×1 · evidence: first-hand 2, assertion 1 · situations: promo-case, 1on1-manager

> "Recognize that you’ll probably be working for them one day, and celebrate that fact." — Radical Candor, Don’t squash them or block them

### D10.160 Judge your leadership by how your people grow · `standard`

**Rule.** Measure yourself by how the people around you are doing, and invest in their growth, esteem and room to lead rather than settling for compliance.  
**Why it works.** People who are developed and treated well contribute more fully; engaging higher needs such as esteem and self-actualisation taps personal motivation, while a boss-centred approach leaves people feeling used.  
**How.** Share the vision; invest through training, stretch projects and leadership opportunities; support people as whole people.  
**Limits.** It can be vague and hard to train, and charisma can be abused.  
**For a Staff Engineer.** Measure your year partly by how many engineers you helped level up, and give a senior ownership of part of the technical strategy so they grow toward Staff.  
**Sources.** YouTube: alexanderlyon ×4 · evidence: anecdote 2, first-hand 1, research 1 · situations: 1on1-manager, promo-case

> "the key question for leaders is how are people doing under their leadership" — YouTube: alexanderlyon, siov-yCJzxk [02:01]

### D10.161 Coach new and struggling leads hands-on · `standard`

**Rule.** Invest coaching time in people new to leadership, and jump in to help debug a struggling team rather than calling it their problem.  
**Why it works.** New managers don't know what they don't know; helping teaches them and can expose deeper organizational problems. Leaders who can go deep into the work cope better.  
**How.** Schedule early coaching; dig into the details with them.  
**Limits.** Mindset matters more than technical background.  
**For a Staff Engineer.** Pair with a first-time tech lead on their first planning cycle instead of leaving them to sink or swim.  
**Sources.** The Manager's Path ×2; YouTube: ALifeEngineered ×1 · evidence: assertion 1, first-hand 1, anecdote 1 · situations: new-role, team-crisis

> "it’s OK to jump in and help debug team issues as you see them, particularly when the manager in question is struggling." — The Manager's Path, Jump In to Help

### D10.162 Raise the bar for the people you delegate to · `niche`

**Rule.** Expect the people you hand an area to give you real leverage, and keep scoping and de-risking important work early before passing it on.  
**Why it works.** You tend to think a hire is great before they have done any work, and early stars fall behind as things change. If you are as busy as before you handed over the area, they are below standard. Your leverage is highest at the early stages of a project.  
**How.** Scope, kick off and de-risk important projects, then hand them to someone you grow into the owner, staying on with check-ins. Let your standard rise as you learn.  
**Limits.** Taken too far, you judge someone against a future version of the job.  
**For a Staff Engineer.** Bootstrap a new initiative, write the first plan, then grow a senior into its owner and move on to the next ambiguous problem.  
**Sources.** The Hard Thing About Hard Things ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 2 · situations: new-role

> "I’d be looking to find/grow a person who’ll take over the project pretty soon - after organization is bought in, and there’s a plan with well articulated milestones and controlled risks." — Staff Engineer: Leadership Beyond the Management Track, Dmitry Petrashko - Do you spend time advocating for technology

### D10.163 Delegate only solvable risks · `niche`

**Rule.** Hand off risks that can be solved; keep the ones unlikely to go well on your own plate.  
**Why it works.** Handing unsolvable risk to healthy teams destabilizes them; the senior person is best placed to take responsibility.  
**How.** Sort risks before delegating.  
**For a Staff Engineer.** Keep the politically fraught cross-org migration on yourself rather than giving it to a new tech lead.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: first-hand 1 · situations: cross-team-alignment

> "You do need to delegate some risks, but generally I think it’s best to only delegate solvable risk. If something simply isn’t likely to go well, I think it’s best to hold the bag yourself." — An Elegant Puzzle: Systems of Engineering Management, 2.5 Where to stash your organizational risk?

### D10.164 Manage experienced reports without deferring entirely · `niche`

**Rule.** With someone more experienced than you, learn from them openly but still give your own feedback and keep them aligned with your culture.  
**Why it works.** Working out differences is not the same as deferring entirely; whoever is responsible for the culture must make sure experienced people embody its values.  
**How.** Ask for their expertise, and still give direct feedback where they diverge from team norms.  
**For a Staff Engineer.** Leading a project that includes a principal engineer, learn from them but still flag when their review style clashes with team norms.  
**Sources.** The Manager's Path ×1 · evidence: assertion 1 · situations: giving-feedback

> "Even (or perhaps especially) if he’s been doing it longer than you, be willing to learn from him but don’t be afraid to provide your own feedback." — The Manager's Path, Managing Experienced Managers

## 9. Mentoring and teaching

_Coach with questions, hand skills over in phases, set explicit mentoring goals, and teach through realistic practice rather than lectures._

### D10.165 Coach with questions instead of handing over the fix · `core`

**Rule.** When helping a stuck or less experienced colleague, ask open questions, reflect, leave silence and make them reason it through, pointing out the key moment they missed and the general pattern rather than the fix.  
**Why it works.** Solving it guarantees they come back with every variation; self-generated solutions carry ownership, and expertise comes from struggle. Reflection makes people feel understood and reframes the problem, and one more question gets to the bottom of it. Once someone sees the concept they missed at the critical moment, they can't unsee it.  
**How.** Ask what they've thought about doing; reflect, wait, then probe once more; point out the missed moment and debrief; pair past scary first steps; coach a team's message and let them deliver it.  
**Limits.** Under real time pressure such as a live outage, take the lead, narrate, and teach afterwards; this assumes they asked for help.  
**For a Staff Engineer.** When a mentee's design misses a failure mode, ask 'what happens if this queue backs up?' instead of rewriting it; when a team asks you to pitch for them, coach them and stay silent while they present.  
**Sources.** The Software Engineer's Guidebook ×3; YouTube: ALifeEngineered ×3; The Staff Engineer's Path ×2; YouTube: theseriouscto ×2; YouTube: alexanderlyon ×1; High Output Management ×1 · evidence: assertion 7, first-hand 5 · situations: 1on1-manager, design-review, exec-update

> "It is a low-leverage task if you quickly solve your pair partner’s problem as efficiently as possible, then return to your work." — The Software Engineer's Guidebook, 2. PAIRING / 3. MENTORING

### D10.166 Hand over a skill in phases · `standard`

**Rule.** Teach by moving from them watching you, to doing it together, to them doing it while you watch, and stop jumping in once they lead.  
**Why it works.** Each step shifts ownership to the learner while you can still catch mistakes; letting the learner drive takes longer but levels them up, while a mentor who takes over stalls them.  
**How.** Pick the point on the spectrum that fits; let the less experienced person drive; move from doer to helper to observer and feedback-giver.  
**Limits.** Only mentor where you have real experience; it's hard for people who fear the mentee's mistakes.  
**For a Staff Engineer.** Teach incident command: run one while they shadow, co-run one, then let them run one while you only debrief.  
**Sources.** YouTube: alexanderlyon ×2; The Staff Engineer's Path ×2; The Software Engineer's Guidebook ×1 · evidence: assertion 3, first-hand 2 · situations: incident-postmortem, 1on1-manager

> "in some way, somehow you have to begin letting them do increasing amounts of work on their own and begin to take a backseat where you transition to the role of helper, observer" — YouTube: alexanderlyon, PKS_cRfHArc [08:09]

### D10.167 Set mentoring expectations explicitly · `standard`

**Rule.** Start any mentoring relationship with explicit goals, cadence, duration and time commitment, and treat mentoring as real work.  
**Why it works.** Formal mentoring is often an ambiguous obligation; without agreed purpose sessions drift. Coaching needs a full assessment, so mentees should name a specific need. Unrecognised mentoring is neglected or resented.  
**How.** Run a kickoff to set expectations; have mentees state their specific need; when assigning mentors, define the goal and give them time.  
**Limits.** Unstructured cross-team mentoring programmes often produce little.  
**For a Staff Engineer.** When you take on a mentee, agree on 'six sessions on writing design docs' rather than an open-ended chat.  
**Tensions.** YouTube: ALifeEngineered, see D9.051 advises keeping the initial ask informal and small.  
**Sources.** The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×2; The Software Engineer's Guidebook ×1; YouTube: ALifeEngineered ×1; The Staff Engineer's Path ×1 · evidence: assertion 4, first-hand 1 · situations: 1on1-manager

> "Set expectations, such as that you’ll meet once a week for six weeks." — The Staff Engineer's Path, Mentorship

### D10.168 Your advice may not transfer · `standard`

**Rule.** Understand the person's stage, history and constraints before advising; don't assume what worked for you will work for them, and say plainly when you don't know.  
**Why it works.** Identity, seniority and context change outcomes, and underrepresented people are judged differently; lessons from a later stage often can't be applied earlier. Expertise doesn't transfer across fields, and seniority tempts false authority.  
**How.** Ask about their context first; admit gaps; match mentors on job skills.  
**Limits.** Diversity-focused programmes are a legitimate exception to skills-based matching.  
**For a Staff Engineer.** Before telling a mentee to push back hard in reviews or to follow your own promo path, check whether that works for someone in their position and org.  
**Sources.** The Staff Engineer's Path ×1; YouTube: ALifeEngineered ×1; The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1; YouTube: askvinh ×1 · evidence: first-hand 2, assertion 2 · situations: 1on1-manager

> "Solicited or not, the advice that worked for you might not work for someone else." — The Staff Engineer's Path, Mentorship

### D10.169 Be candid with mentees inside a safe space · `standard`

**Rule.** Normalise struggles by sharing your own, then be brutally honest.  
**Why it works.** Mentees come because something they can't see holds them back; candour lands only if they feel safe, otherwise it reads as condescension. Hearing a respected senior went through the same reduces anxiety.  
**How.** Share earlier struggles first, then deliver hard truths.  
**Limits.** Without safety, candour hurts.  
**For a Staff Engineer.** Tell a mentee about your own rejected first RFC before telling them why theirs isn't ready.  
**Sources.** The Software Engineer's Guidebook ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 1, first-hand 1 · situations: giving-feedback

> "the root cause was that I didn't create a safe space to provide radical Candor and my feedback was received as me being condescending" — YouTube: ALifeEngineered, Wgb3xWca_UQ [03:00]

### D10.170 Structure mentoring toward independence · `standard`

**Rule.** Use mentoring roles deliberately: give newcomers a coach, involve juniors as reviewers, make withdrawn engineers mentors, and count mentoring as done when the mentee no longer needs you.  
**Why it works.** Juniors otherwise use reviews to be told what to do; reviewing signals their input is wanted. Being a newcomer's contact gives a reclusive person a reason to interact. Lasting dependence means the mentoring failed, and that failure is the leader's.  
**How.** Assign a coach who gates review requests; add juniors and mid-levels as reviewers; name a withdrawn engineer as a new hire's mentor; aim for independence within 3-6 months.  
**For a Staff Engineer.** Set a target date by which your mentee runs design reviews without you, and pair a quiet senior with the next new hire.  
**Sources.** YouTube: theseriouscto ×3 · evidence: first-hand 3 · situations: new-role, design-review

> "If they still need me even after 3 to 6 months, then somehow there was a failure. Maybe it was a failure on me, maybe it's a failure on them, but as a leader, the failure would be on me." — YouTube: theseriouscto, kExyosdzTKs [00:00]

### D10.171 Ask for help and pair when stuck · `standard`

**Rule.** When stuck or learning something new, ask someone who's already solved it to pair or teach you, and offer to pair with others who are stuck.  
**Why it works.** Asking isn't admitting you can't do the job; pairing is faster, builds relationships and transfers knowledge both ways. Going first means paying for every dead end yourself.  
**How.** Ask explicitly, say you want to learn their approach, and thank them publicly.  
**For a Staff Engineer.** Before designing a new caching layer, find the engineer who built the last one and ask to walk through their mistakes.  
**Sources.** The Software Engineer's Guidebook ×3; YouTube: ALifeEngineered ×1 · evidence: first-hand 2, assertion 2 · situations: new-role

> "asking to pair is a great way to get things done quicker and learn." — The Software Engineer's Guidebook, 2. PAIRING

### D10.172 Be a prepared mentee · `standard`

**Rule.** As a mentee, know what you want, come prepared, commit to actions and report back.  
**Why it works.** Mentors volunteer scarce time; unprepared sessions waste it, and follow-through closes the loop.  
**How.** Bring an agenda; follow up on what you tried.  
**Limits.** If you can't be bothered to prepare, you may not need a mentor.  
**For a Staff Engineer.** Bring your Staff mentor a specific situation each time and tell them how the last advice worked out.  
**Sources.** The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 1, first-hand 1 · situations: 1on1-manager, networking

> "As you get advice and ideas, commit to actions and follow them through. Let your mentor know how it goes." — The Software Engineer's Guidebook, 3. MENTORING — When you're the mentor

### D10.173 Mentor freely; it compounds · `standard`

**Rule.** Mentor others informally and supportively without expecting anything back.  
**Why it works.** The industry is small; juniors become seniors and remember who helped. Mentoring sharpens your explaining and earns a reputation as the person people go to for advice.  
**How.** Make time for informal mentoring; be supportive rather than transactional.  
**For a Staff Engineer.** The mid-level engineers you mentor today become the tech leads whose support you need for cross-org initiatives in three years.  
**Sources.** The Software Engineer's Guidebook ×2 · evidence: assertion 2 · situations: networking

> "The software industry is surprisingly small, so the junior person you mentor today, will become more senior over time, and you may reconnect later in a different setting." — The Software Engineer's Guidebook, 3. MENTORING — Long-term benefits of mentoring

### D10.174 Teach skills deliberately with supported practice · `standard`

**Rule.** Take responsibility for teaching newcomers the right way and build skills through patient, repeated, supported practice.  
**Why it works.** Letting juniors flail means customers pay their tuition; shared operational values make later delegation possible. Skills come from practice over time, not punishment or exclusion.  
**How.** Teach explicitly; give repeated practice; be patient for a long arc.  
**For a Staff Engineer.** Pair with new on-call engineers on their first shifts instead of letting them learn during a sev-one.  
**Sources.** High Output Management ×1; YouTube: JeffersonFisher ×1 · evidence: first-hand 1, assertion 1 · situations: new-role, incident-postmortem

> "The problem with this is that the subordinate’s tuition is paid by his customers. And that is absolutely wrong." — High Output Management, Task-Relevant Maturity

### D10.175 Train your people yourself, continuously · `standard`

**Rule.** Teach your team yourself, with training that matches how work is actually done here, delivered by practitioners as a recurring series.  
**Why it works.** A few hours of teaching multiplied across many people yields outsized gains. People learn from and emulate someone they see doing the work; canned outside courses that contradict practice demoralise, and sporadic efforts give nothing reliable.  
**How.** Have senior practitioners teach real needs; schedule sessions as a recurring series tied to real practices.  
**Limits.** Generic outside courses underwhelm.  
**For a Staff Engineer.** A monthly Staff-led session on the team's incident-handling practice or design docs beats sending people to a generic course.  
**Sources.** High Output Management ×4; The Hard Thing About Hard Things ×1 · evidence: first-hand 5 · situations: giving-feedback, presenting

> "If your training efforts result in a 1 percent improvement in your subordinates’ performance, your company will gain the equivalent of two hundred hours of work as the result of the expenditure of your twelve hours." — High Output Management, Why Training Is the Boss’s Job

### D10.176 Teach skills through realistic practice and quick feedback · `standard`

**Rule.** Teach one skill at a time by explaining, demonstrating and giving everyone realistic reps, with two or three positives and one tip followed by a retry; ship the first session fast.  
**Why it works.** A lecture alone doesn't build skill; realistic repeated practice carries over to real work, and watching one person practise gives others no reps. One tip is easy to act on and a successful retry locks it in. A deadline and a forgiving first audience break the paralysis of explaining long-held skills.  
**How.** Outline the course, prepare only the first session and deliver it; spend most of the time on practice and feedback; finish each round on a success.  
**Limits.** Don't teach several skills at once; feedback will split between too detailed and too shallow, so use judgment.  
**For a Staff Engineer.** Run incident-commander drills where every on-call engineer takes a turn, with brief targeted feedback and a rerun.  
**Tensions.** YouTube: JeffersonFisher, see D10.041 rejects the compliment sandwich for criticism; this positive-heavy format is for skill practice, not bad news.  
**Sources.** YouTube: alexanderlyon ×3; High Output Management ×1 · evidence: first-hand 4 · situations: giving-feedback, presenting, incident-postmortem

> "The four steps are teach one, show one, do one, and give feedback." — YouTube: alexanderlyon, aR7Gu_XrtlM [00:00]

### D10.177 Match mentoring method to the need · `niche`

**Rule.** Use probing questions for goals, stories plus awareness for behaviour, and direct observation with actionable feedback for skills.  
**Why it works.** What someone wants must come from within; behaviour change depends on awareness; skills improve only from feedback on actual work.  
**How.** Diagnose which kind of need it is, then pick the method and follow up.  
**Limits.** Feedback across companies is limited by sharing internal artifacts.  
**For a Staff Engineer.** Mentoring a senior engineer: ask questions about their goals, but review their actual design doc for skill feedback.  
**Sources.** YouTube: ALifeEngineered ×1 · evidence: first-hand 1 · situations: giving-feedback

> "if people are asking for advice on Behavior change again first listen but instead of asking questions you should instead focus on telling illustrative stories" — YouTube: ALifeEngineered, Wgb3xWca_UQ [05:01]

### D10.178 Mentor through experience and safe feedback · `niche`

**Rule.** When developing others, design experiences that teach the lesson and give consistent, supportive feedback on their attempts.  
**Why it works.** Experiencing a lesson teaches far more than hearing it explained. Mastery depends on feedback, and when people try something new, do it poorly and get crushed, they stop trying to improve.  
**How.** Set up a situation where the mentee discovers the point themselves, then follow every attempt with clear, encouraging feedback rather than harsh judgement.  
**For a Staff Engineer.** Let a senior engineer run the design review you'd normally lead, then debrief kindly; they'll learn more than from any doc you write.  
**Sources.** YouTube: askvinh ×2 · evidence: first-hand 1, assertion 1 · situations: giving-feedback

> "Create an experience that teaches them the very thing they need to learn, which requires you to get really creative as a coach and a teacher." — YouTube: askvinh, HlY0Awdpf9U [22:07]

### D10.179 Expect to learn from juniors · `niche`

**Rule.** Go into mentoring sessions expecting to learn, and use juniors' questions to re-examine your own assumptions.  
**Why it works.** Accumulated best practices and scars cloud thinking; fresh questions expose assumptions and areas you can't actually explain, and open questions surface approaches you didn't know they had.  
**How.** Ask open-ended questions about how they see the problem; when you can't explain why something is done, treat that as a signal.  
**For a Staff Engineer.** When a new engineer asks why the deploy pipeline has a manual gate, take it as a prompt to check whether it still earns its keep.  
**Sources.** The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 2 · situations: giving-feedback

> "You might find areas you thought you understood but cannot explain clearly." — The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change, Be Curious and Open-Minded

### D10.180 Use mentoring to develop future leaders · `niche`

**Rule.** Assign mentoring to grow leaders: introverts gain networks, impatient people learn humility.  
**Why it works.** Helping another person succeed builds patience and empathy and lets you observe leadership potential.  
**How.** Pair growth-needing engineers with mentees deliberately.  
**For a Staff Engineer.** Ask your manager for a mentee as evidence of Staff-level leadership.  
**Sources.** The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1 · evidence: assertion 1 · situations: promo-case

> "Conversely, an impatient young engineer may find a degree of humility when tasked with helping an intern succeed (under your supervision)." — The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change, Tips for the Manager of a Mentor

### D10.181 Make experts the go-to teachers, if they want it · `niche`

**Rule.** Recognize deep experts by officially making them teachers for their skill, as an honor, not a chore.  
**Why it works.** Using experts only to do work caps their leverage; teaching spreads expertise and is satisfying recognition for people who don't want promotion.  
**How.** Offer the role; let them decline.  
**Limits.** For people who dislike teaching it becomes punishment; being the single go-to person can also become a bottleneck.  
**For a Staff Engineer.** Staff engineers can multiply impact by being named teacher for their domain, but should check the role suits them.  
**Sources.** Radical Candor ×2 · evidence: anecdote 1, assertion 1 · situations: promo-case

> "Bosses can be reluctant to use a top performer this way, wanting them to do the job rather than to teach others. However, this attitude prevents an organization from getting as much leverage out of experts as they otherwise would." — Radical Candor, Recognition

### D10.182 Let them feel the right state · `niche`

**Rule.** To fix someone's nervous behavior under pressure, recreate a relaxed state so they feel the difference, rather than telling them what they're doing wrong.  
**Why it works.** Correction mid-stress adds pressure and rarely sticks; experiencing and naming the calm pace gives a reference state to return to.  
**How.** Have a relaxed conversation, then point out 'that pace, that's it'.  
**For a Staff Engineer.** Prepping a junior for their first exec demo, chat casually first, then show them that conversational pace is the target.  
**Sources.** YouTube: JeffersonFisher ×5 · evidence: first-hand 5 · situations: presenting, giving-feedback

> "He had to feel it for me to make him click." — YouTube: JeffersonFisher, i7mvLmc7vDw [09:08]

## 10. Culture, motivation and team norms

_Culture is copied from what you do and tolerate and from what gets rewarded; build a shared 'we', apply standards fairly, and motivate by removing friction and connecting work to purpose._

### D10.183 Model the culture; people copy what they see · `core`

**Rule.** Lead by visibly doing what you want others to do, in your words, your time and small concrete acts, because norms are copied from behaviour, not from memos.  
**Why it works.** Values transmit poorly through talk but are copied readily from observed behaviour, by reports, peers and even bosses. Unexplained inconsistencies teach the opposite of what you preach, and a leader's habitual vocabulary tells the team what matters. A visible act plus a crisp line becomes a story that outlasts you.  
**How.** Decide the norm and make it visible in your calendar and conduct; audit what your habits signal; explain exceptions; publicly change course when an experiment fails; pair actions with a short phrase.  
**Limits.** Small visible lapses set norms too; forcing people to share values invites lying, and an all-agreeing circle becomes an echo chamber.  
**For a Staff Engineer.** If you want design docs before code or blameless incident reviews, do yours that way visibly; if you champion review rigour but rubber-stamp friends' PRs, people notice.  
**Sources.** Radical Candor ×4; High Output Management ×2; YouTube: alexanderlyon ×2; YouTube: askvinh ×1; YouTube: JeffersonFisher ×1 · evidence: first-hand 6, assertion 2, anecdote 2 · situations: team-crisis, meeting-facilitation, new-role

> "Given the level of scrutiny you’re under as the boss, it’s important to clarify what you’re saying—even when you think you’re not saying anything." — Radical Candor, Clarify. Be vigilant about clarifying what you are communicating

### D10.184 What you tolerate, you condone · `standard`

**Rule.** Set explicit norms for how people treat each other, model them, and hold violators accountable privately.  
**Why it works.** Letting behaviour slide signals it is acceptable. Incivility measurably reduces effort, quality, performance and commitment, raises turnover, and spills over to customers.  
**How.** State expectations explicitly, lead by example, refuse to accept misrepresentation, and address violations privately.  
**For a Staff Engineer.** If a senior engineer is dismissive in design reviews and you say nothing, the room learns that's the norm; address it one-on-one.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: research 1, anecdote 1 · situations: design-review, conflict-with-peer

> "What you tolerate, you condone." — YouTube: alexanderlyon, s9uHt3ze3ac [02:03]

### D10.185 Look at what gets rewarded before blaming people · `standard`

**Rule.** When people keep behaving badly, read the dysfunction from what the group rewards, and reward the real outcome rather than a gameable proxy.  
**Why it works.** Incentives predict behaviour: firefighting signals lack of focus, fiefdoms lack of teamwork, rewarding stability lack of innovation; rewarding a proxy can produce more of the problem (the cobra bounty). Individual rewards for interdependent work, or vice versa, send people after the wrong goals.  
**How.** Before blaming, ask what current rewards make rational and what gets praised and promoted. Weight individual versus group rewards by interdependence, fixed versus performance pay by how observable contributions are, and reward outcomes.  
**For a Staff Engineer.** If two teams keep fighting over an API boundary, or incident heroics get people promoted, check what their goals reward before escalating about attitudes; propose a shared metric.  
**Sources.** The First 90 Days ×2; High Output Management ×1; Radical Candor ×1; YouTube: NewelOfKnowledge ×1; The First 90 Days (Updated and Expanded) ×1 · evidence: anecdote 2, first-hand 2, assertion 2 · situations: cross-team-alignment, conflict-with-peer, new-role, team-crisis

> "The best predictor of what people will do is what they are incentivized to do." — The First 90 Days, Grapple with the Trade-Offs

### D10.186 Remove friction instead of adding perks · `standard`

**Rule.** You can't motivate people directly; remove the friction and coordination cost that crush motivation, and judge by performance.  
**Why it works.** Motivation comes from within; attitudes are only an indicator. Engineers mostly want to build good things, and slow CI, too many meetings and priority churn crush that; perks and slogans on top read as theatre. People burn out from low autonomy and high coordination cost more than from unglamorous work.  
**How.** Find and remove blockers, raise autonomy, cut coordination overhead, and measure success by output rather than stated feelings.  
**Limits.** Unfair or unclear pay can't be offset by non-monetary motivators.  
**For a Staff Engineer.** If your org's morale is low, fixing a 40-minute CI pipeline or cutting a cross-team approval step will do more than a team offsite.  
**Sources.** High Output Management ×1; YouTube: theseriouscto ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 3 · situations: team-crisis

> "A lot of teams don't have low motivation. They have high friction." — YouTube: theseriouscto, sC0TWYj8LyU [04:02]

### D10.187 Connect work to purpose, on the person's terms · `standard`

**Rule.** Explain why each piece of work matters and what it enables, and learn how each person finds meaning, rather than imposing slogans.  
**Why it works.** People who can't see what their work contributes disengage, apathy spreads, and the motivated leave; a larger story gives meaning to small tasks. But motivations are personal, and lofty save-the-world slogans ring hollow and add pressure.  
**How.** Give the why when assigning or reviewing work (what it enables and for whom); ask each person what makes work meaningful for them.  
**For a Staff Engineer.** When asking a team to do migration toil, explain what it unblocks for the product and ask the engineer which part interests them.  
**Tensions.** Radical Candor (Radical Candor) warns against imposing purpose; YouTube: askvinh say to give people a purpose bigger than their job.  
**Sources.** YouTube: askvinh ×2; YouTube: alexanderlyon ×2; YouTube: theseriouscto ×1; Radical Candor ×1 · evidence: anecdote 5, assertion 1 · situations: 1on1-manager, cross-team-alignment

> "these objectives act as a Guiding Light helping team members and individual understand the why behind their tasks" — YouTube: theseriouscto, f-LkPHZ2KEA [02:01]

### D10.188 Change culture through systems and your own behaviour · `standard`

**Rule.** Change culture indirectly by changing metrics, incentives and structure, offering a better alternative pattern, and working on your own behaviour, which the team amplifies.  
**Why it works.** Culture is shaped by organizational architecture and leader behaviour, not exhortation; teams mirror and exaggerate the leader's traits. Familiar patterns persist because they deliver benefits, so spotting their limits isn't enough.  
**How.** Adjust incentives and structure; offer an alternative people prefer and build skills for it; solicit feedback on your worst traits.  
**For a Staff Engineer.** If design reviews are combative, change your own review tone first and introduce a review template, rather than lecturing about kindness.  
**Sources.** The First 90 Days ×1; Radical Candor ×1; Difficult Conversations ×1 · evidence: assertion 1, first-hand 1, anecdote 1 · situations: design-review, receiving-criticism

> "Keep in mind that culture is not something you can change directly." — The First 90 Days, Changing Architecture to Change Culture

### D10.189 Make team values explicit and use them · `standard`

**Rule.** Write down your team's values, mapped from company values plus a few of your own, and use them in praise, coaching and reviews.  
**Why it works.** Every subteam develops its own culture anyway; making it explicit lets you hire, praise and review consistently, and turns vague friction into concrete, impersonal feedback.  
**How.** Draft a short values list; cite it when giving feedback.  
**For a Staff Engineer.** Tie design-review feedback to stated engineering principles so it's about the principle, not the person.  
**Sources.** The Manager's Path ×2 · evidence: first-hand 2 · situations: giving-feedback, calibration

> "Using the core values to coach people in areas where they are misaligned can help you articulate what otherwise may feel like just ambiguous friction." — The Manager's Path, Applying Core Values

### D10.190 Build a shared 'we' through interdependence · `standard`

**Rule.** Strengthen team identity through common goals, interdependent work and shared hardship, and treat newcomers as members rather than guests.  
**Why it works.** Interdependence makes allies and coordinated action builds unity; belonging makes people loyal and generous, shared hardship fuses identities, and guest status marks people as separate.  
**How.** Give each person a needed piece; emphasise collective responsibility; include newcomers in real tasks.  
**Limits.** Recognise when family language is used to extract sacrifice; lab effects can be short-lived.  
**For a Staff Engineer.** Structure a cross-team project so each team owns a needed piece, and pull partner engineers into planning and on-call, not just demos.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×5; YouTube: alexanderlyon ×2; Power: Why Some People Have It and Others Don't ×1 · evidence: research 5, assertion 2, anecdote 1 · situations: cross-team-alignment, new-role

> "Group members who completed a ninety-second task requiring them to submerge their hands in ice water became more bonded with one another than did members of groups who completed the identical task with hands in room-temperature water." — Influence: The Psychology of Persuasion (New and Expanded), Suffering Together

### D10.191 Build team identity on shared purpose, not us-versus-them · `standard`

**Rule.** Anchor team identity in the company's purpose and treat peers across the company as your first team.  
**Why it works.** Superiority-based cliques are fragile, resist outside ideas and empire-build; purpose-driven teams are resilient and collaborate.  
**How.** Talk about company goals, not rival teams; prioritize peer relationships.  
**For a Staff Engineer.** Don't rally your team against 'the infra team'; frame the work around shared outcomes.  
**Sources.** The Manager's Path ×1 · evidence: anecdote 1 · situations: cross-team-alignment, team-crisis

> "Leaders who are strong team players understand that the people who report to them are not their first team. Instead, their first team is their peers across the company." — The Manager's Path, Good Manager, Bad Manager: Us Versus Them, Team Player

### D10.192 Go first on building team goodwill · `standard`

**Rule.** Build team cohesion by going first on relationships and goodwill; caring about team health is itself leadership.  
**Why it works.** You can't force cohesion, but going first models the behaviour and greatly raises the odds others follow; people want to work with people they like. Explicit team-building strengthens bonds among people who may be leaving.  
**How.** Initiate relationships and help; hold off formal team-building until the core team is set, but keep meeting on the work.  
**Limits.** Explicit team-building is wasted before the core team is in place.  
**For a Staff Engineer.** On a newly formed cross-team project, be the one who sets up the first informal lunch and offers help, which signals you're leading even without a title.  
**Sources.** YouTube: alexanderlyon ×2; The First 90 Days ×1 · evidence: research 2, assertion 1 · situations: new-role, cross-team-alignment

> "You'll be dramatically increasing the probability that other people will follow your lead and begin to build strong relationships as well. You just have to be willing to go first." — YouTube: alexanderlyon, DtaBf3tSTlQ [16:13]

### D10.193 Apply standards consistently and fairly · `standard`

**Rule.** Back firmness with consistency, visible reasons and fairness; grant privileges carefully, and do what you say.  
**Why it works.** Losing a freedom provokes backlash; firm and flip-floppy can't coexist; people who feel seen accept high demands. Saying one thing and doing another destroys credibility and informal authority.  
**How.** Apply standards the same way each time; give reasons for exceptions; show you know what each person contributes; match actions to words.  
**Limits.** Without firmness you get walked over; firmness without fairness and understanding doesn't bring people along.  
**For a Staff Engineer.** Don't let one team skip review and then enforce it on another; hold your own team to the design standards you require of others.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×2; YouTube: JeffersonFisher ×2; YouTube: JeffSu ×1 · evidence: research 2, first-hand 2, assertion 1 · situations: design-review, cross-team-alignment

> "The difficulty comes when the child is capriciously allowed a treat on some days but not on others and can see no good reason for the difference." — Influence: The Psychology of Persuasion (New and Expanded), Notes: Chapter 6: Scarcity

### D10.194 Announce a new standard and enforce it early · `standard`

**Rule.** If you'll hold a stricter standard, announce it in advance through opinion leaders, then enforce it on a low-stakes first case.  
**Why it works.** Fair warning makes later enforcement legitimate rather than an ambush; enforcing early demonstrates certainty cheaply and the rule rarely needs enforcing again.  
**How.** Communicate the standard widely; enforce consistently on the first small instance.  
**Limits.** Doing it smugly backfires.  
**For a Staff Engineer.** Before requiring design docs for all new services, announce it at the tech leads' meeting, then hold the first small service to it.  
**Sources.** Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook) ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 2 · situations: giving-feedback, design-review

> "If you’re going to speak up when others remain silent, if you’re going to hold people to a standard that differs from that of the masses, get the word out. Send out a warning." — Crucial Accountability (excerpt, ch.1, bundled in Crucial Conversations ebook), Differentiate Yourself

### D10.195 Don't let glue work always land on the same person · `standard`

**Rule.** Rotate, formalize, automate or openly assign office housework, take some yourself as a senior, and redirect juniors toward technical growth.  
**Why it works.** Notes, scheduling, conflict smoothing and process cleanup are real work; always giving it to one reliable person taxes your best people. Glue work reads as leadership from a Staff engineer but is dismissed from juniors and eats their learning years.  
**How.** Track who does it; rotate it; pick some up yourself; steer juniors away from too much.  
**For a Staff Engineer.** As Staff, take the meeting notes and process cleanup yourself and push the junior who always does them back to coding.  
**Sources.** YouTube: theseriouscto ×2; The Staff Engineer's Path ×1 · evidence: assertion 2, first-hand 1 · situations: promo-case, meeting-facilitation

> "Don't let one reliable person become the dumping ground for everyone else's avoidance office housework, scheduling, notes, conflict smoothing, broken process cleanup." — YouTube: theseriouscto, kksvlHbI12k [00:00]

### D10.196 Distribute opportunity openly, not to favourites · `standard`

**Rule.** Use lightweight, consistent processes to hand out scarce opportunities, nudge people who don't self-select, and check your sponsorship isn't only for people like you.  
**Why it works.** Consistent processes build trust and prevent opportunity concentrating on favourites; many won't apply unless invited; each recommendation spends social capital and in-group bias steers it toward look-alikes.  
**How.** Publish criteria, take private applications, invite quiet candidates, sponsor people who want to grow.  
**Limits.** Only works if you respect the process when inconvenient; feels slow initially; unnecessary for abundant, non-critical projects.  
**For a Staff Engineer.** When picking a lead for a high-visibility project, ask for applications rather than pinging your usual go-to.  
**Sources.** An Elegant Puzzle ×2; The Staff Engineer's Path ×1 · evidence: first-hand 2, anecdote 1 · situations: promo-case, hiring

> "If there are no requirements, say so explicitly; otherwise, a lot of folks will assume that there are, and will opt out." — An Elegant Puzzle, 5.2 Select project leads

### D10.197 Take your share of the grungy work · `standard`

**Rule.** As a senior, pick up more than your share of unowned, unglamorous work and do it well.  
**Why it works.** It shows you won't ask the team to do anything you won't do, protects less experienced colleagues, and builds credibility; mundane tasks nobody competes for can also put you at the hub of communication and contact with senior people.  
**How.** When pitching in, choose the most menial task. Absorb politicking and tedium that would otherwise land on juniors.  
**Limits.** Not at the expense of the results people expect from you.  
**For a Staff Engineer.** During an incident, take the status-update writing so the juniors can debug.  
**Tensions.** YouTube: theseriouscto, see D9.105 warn against becoming the expert in low-value work.  
**Sources.** Power: Why Some People Have It and Others Don't ×1; The Staff Engineer's Path ×1; YouTube: JeffersonFisher ×1 · evidence: anecdote 1, assertion 1, first-hand 1 · situations: incident-postmortem, team-crisis

> "just do the most menial thing as often as you can because it's a great way to communicate to your team" — YouTube: JeffersonFisher, -vmapZxDk8E [43:24]

### D10.198 Culture spreads from few relationships · `standard`

**Rule.** Shape culture through your few direct relationships and through performance decisions, aiming for a culture that replicates without you.  
**Why it works.** How you treat a handful of people shapes how they treat theirs; who is promoted or leaves shapes behaviour across the company.  
**How.** Engage in ladders, reviews and calibration instead of avoiding them; invest in direct relationships.  
**For a Staff Engineer.** Join calibration and promo committees: what Staff engineers get rewarded for there defines engineering culture.  
**Sources.** Radical Candor ×2; An Elegant Puzzle ×1 · evidence: assertion 2, first-hand 1 · situations: calibration, promo-case

> "Many managers try to engage with these systems as little as possible, which is a shame." — An Elegant Puzzle, 6.5 Performance management systems

### D10.199 Reward output, not knowledge · `standard`

**Rule.** Recognize tangible output, give people measurable, quantified goals and scoreboards, and steer away from status perks.  
**Why it works.** Knowledge-centered cultures produce motivated people who achieve little; self-actualized people need measures of progress; a visible scoreboard turns mundane work into sport; clear metrics drive accountability.  
**How.** Set quantified, time-bound goals; publish indicators people can race against.  
**For a Staff Engineer.** Recognize the engineer who shipped the latency fix, not the one who knows most about the system.  
**Sources.** High Output Management ×3; The First 90 Days ×1 · evidence: first-hand 2, assertion 2 · situations: calibration

> "if we want to cultivate achievement-driven motivation, we need to create an environment that values and emphasizes *output.*" — High Output Management, Self-Actualization Needs

### D10.200 Motivate with a challenge · `niche`

**Rule.** When pressure fails, give people a challenge that taps their desire to excel.  
**Why it works.** People are driven more by the work itself and the chance to prove their worth than by pay or threats; a visible benchmark or dare engages pride.  
**How.** Set a visible goal or benchmark and invite people to beat it.  
**For a Staff Engineer.** Frame a stalled reliability push as 'can we get to zero sev-2s this quarter?' with a public scoreboard.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×1 · evidence: research 1 · situations: team-crisis

> "That is what every successful person loves: the game. The chance for self-expression. The chance to prove his or her worth, to excel, to win." — How to Win Friends and Influence People (updated 2022), 12 When Nothing Else Works, Try This

### D10.201 Inspire, don't just train · `niche`

**Rule.** Speak openly and enthusiastically about why the work matters instead of trying to look cool.  
**Why it works.** People crave inspiration and passion is contagious; skill without the desire to do the job well never brings out someone's best.  
**How.** When teaching or onboarding, explain the why with visible enthusiasm.  
**For a Staff Engineer.** When kicking off a migration, explain why it matters to users and the team with real energy, not just the runbook.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: presenting

> "people need to stop trying to be so cool and just be really really really excited because that bleeds into those around them." — YouTube: JeffersonFisher, -vmapZxDk8E [25:13]

### D10.202 Rewards for results: clear but limited · `niche`

**Rule.** If you lead by exchanging rewards for performance, define criteria and rewards up front, apply them consistently, and only promise what you personally control.  
**Why it works.** A clear exchange meets basic needs, makes motivation and goals obvious, and is efficient. People discount incentives the promiser can't guarantee directly.  
**How.** Set criteria and rewards, monitor, reward and correct consistently; don't promise things that need your boss's boss's approval.  
**Limits.** As the only mode it is rigid and uninspiring; people must find their own motivation and engagement stays limited.  
**For a Staff Engineer.** Don't promise a mentee a promotion you can't grant; promise what you control, like visible project ownership or sponsorship in calibration.  
**Tensions.** YouTube: alexanderlyon, see D10.160 says developing people beyond compliance requires engaging higher needs and vision.  
**Sources.** YouTube: alexanderlyon ×3 · evidence: research 1, anecdote 1, assertion 1 · situations: promo-case, 1on1-manager

> "you'll see the leader establishing clearly defined criteria for good" — YouTube: alexanderlyon, 6xxwqv9gPxc [04:03]

### D10.203 Consequences: certain, not severe, and short-term · `niche`

**Rule.** If you use consequences, make them certain rather than harsh, and treat punishment-based influence as a short-term tool only.  
**Why it works.** People comply when sure they'll be caught and ignore big penalties they expect to dodge. Coercion requires constant monitoring, casts the leader as the bad guy and drives people away.  
**How.** Enforce small, consistent consequences reliably; switch to other influence as soon as possible.  
**Limits.** A trivially small punishment has no effect at all.  
**For a Staff Engineer.** A CI gate that always blocks a missing test changes behaviour more than an occasional angry review comment.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: research 1, assertion 1 · situations: giving-feedback

> "if you know if you're certain that you will get punished then you're much more likely to comply even if the punishment is a bit small" — YouTube: alexanderlyon, j3Wcz1Z-8G0 [04:03]

### D10.204 Say ethical words out loud · `niche`

**Rule.** If you lead, use plain words like 'integrity', 'right' and 'wrong' openly so others know they're allowed to.  
**Why it works.** When the boss uses ethical labels, silence breaks and the topic becomes discussable.  
**How.** Name ethical concerns in plain language in meetings.  
**For a Staff Engineer.** Saying 'shipping this dark pattern feels wrong' in a product review gives others permission to agree.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: research 1 · situations: meeting-facilitation, pushback-from-senior

> "The research is showing that when bosses use that kind of plain but ethically charged language, it helps everybody else say: Okay, I can talk that way." — YouTube: alexanderlyon, drWWKqn8PuQ [11:09]

### D10.205 Don't tolerate proven dishonesty · `niche`

**Rule.** Act on proven unethical or deceptive conduct, and pair a strong team identity with an explicit, repeated no-tolerance commitment.  
**Why it works.** Tolerated dishonesty spreads and erodes performance, retention and integrity. Members of a close 'we' group expect leniency and exploiters rely on loyalty to shield them.  
**How.** State and repeat the no-tolerance rule; act on proven cases even inside a loyal team.  
**Limits.** The claim is limited to proven misconduct; forbearance and second chances have their arguments.  
**For a Staff Engineer.** If a close teammate fudges metrics in a launch review, loyalty is not a reason to stay quiet.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×2 · evidence: research 2 · situations: team-crisis, conflict-with-peer

> "will experience a trio of costly internal outcomes: declining employee performance, high employee turnover, and prevalent employee fraud and malfeasance." — Influence: The Psychology of Persuasion (New and Expanded), Notes: Chapter 8: Unity

### D10.206 Build belonging with rituals and shorthand · `niche`

**Rule.** Use small shared rituals and short, memorable team sayings to turn values into a sense of belonging.  
**Why it works.** Saying something together creates a feeling of unison, like a team huddle. Coining a phrase signals the idea matters, and private shorthand makes people feel like insiders; the smaller the group, the stronger the effect.  
**How.** Pick a fixed opening or closing line the group repeats; compress the values you care about into short phrases the team can use as shorthand.  
**For a Staff Engineer.** A recurring phrase for an engineering principle (e.g. a design-review mantra) spreads a standard across teams you don't manage.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: first-hand 2 · situations: meeting-facilitation, cross-team-alignment

> "And every time he made an idea into an ism, it was like a meta signal to all of us in the company that that thing mattered." — YouTube: JeffersonFisher, -vmapZxDk8E [17:07]

### D10.207 Use stories to carry values · `niche`

**Rule.** Shape culture by retelling stories of people who embodied caring about others.  
**Why it works.** Repeated reminders of what admired figures stood for become norms people follow.  
**How.** Pick real stories of people who showed the value you want, and retell them in onboarding and team moments.  
**Limits.** Only works if those figures actually lived the value.  
**For a Staff Engineer.** Retell the story of the engineer who stayed to help another team through an outage when onboarding new staff.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: anecdote 1 · situations: new-role

> "never think about yourself always help others" — YouTube: alexanderlyon, GfBtVCAiz9k [01:01]

### D10.208 Signal the culture you want through small details · `niche`

**Rule.** Use small, thoughtful touches in onboarding, environment and process to show the culture you want.  
**Why it works.** Small details signal care and expectations before anyone says anything, making people readier to adapt.  
**How.** Design onboarding materials and rituals deliberately.  
**For a Staff Engineer.** A Staff engineer can shape engineering culture through the onboarding doc and the design-review template, not only through speeches.  
**Sources.** Radical Candor ×1 · evidence: first-hand 1 · situations: new-role

> "When you pay attention to seemingly small details, it can have a big impact on persuading people that your culture is worth understanding and adapting to." — Radical Candor, Persuade. Pay attention to the small things

### D10.209 Don't dilute earned distinctions · `niche`

**Rule.** Don't give an earned marker of distinction to everyone; if you broaden it, give original holders a new one.  
**Why it works.** The symbol's value comes from exclusivity; spreading it does little for new recipients and stings those who earned it.  
**How.** Keep criteria; add a new tier when broadening.  
**For a Staff Engineer.** If 'Staff' titles are handed out broadly, the people who earned it under the old bar feel devalued.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: anecdote 1 · situations: promo-case, calibration

> "He allowed the Rangers to select another color of beret, besides black, to designate membership in their elite group." — Influence: The Psychology of Persuasion (New and Expanded), The Distinctiveness Distinction

### D10.210 Give remote teams extra structure · `niche`

**Rule.** Design cohesion for remote teams: meet in person early, set communication norms, keep a rhythm and celebrate wins.  
**Why it works.** Virtual teams lack natural routines and informal contact, so cohesion must be designed.  
**How.** Set responsiveness norms, assign support roles, hold a regular rhythm.  
**For a Staff Engineer.** For a distributed project, invest in an early in-person kickoff and explicit response-time norms.  
**Sources.** The First 90 Days ×1 · evidence: assertion 1 · situations: cross-team-alignment, new-role

> "It also means having explicit agreements concerning responsiveness—for example, that urgent messages will be responded to within a specified time." — The First 90 Days, Adjust for Virtual Teams

### D10.211 Retros must end in owned actions · `niche`

**Rule.** Make retrospectives produce specific actions with named owners, not abstract observations.  
**Why it works.** Abstract findings make sure nobody is responsible; the same problems come back and top performers disengage.  
**How.** Turn each finding into an action, an owner and a date.  
**For a Staff Engineer.** Reject 'communication could be better' in a postmortem; push for 'X adds a deploy-freeze check by Friday'.  
**Sources.** YouTube: theseriouscto ×1 · evidence: research 1 · situations: incident-postmortem, meeting-facilitation

> "Teams with high-quality retrospectives, meaning specific and actionable actions with actual owners, show velocity improvements of 10 to 25% over teams with low-quality retrospectives." — YouTube: theseriouscto, Ws5DqO8tydc [12:10]

### D10.212 Rotate who runs the team meeting · `niche`

**Rule.** Give team members turns running the regular meeting, with advance notice, so they practise leading and speaking.  
**Why it works.** Public speaking is a leadership skill; people who have run the meeting become more attentive listeners, and quiet people often surprise everyone.  
**How.** Set a rotation, announce it ahead of time, and celebrate people who run it well.  
**For a Staff Engineer.** As a tech lead, let different engineers chair the weekly architecture sync; it grows future leads and takes you off the critical path.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: meeting-facilitation

> "And so the more you can push people outside of their comfort zone and have them actually lead, the more ready they are to become leaders when their days arrive." — YouTube: JeffersonFisher, -vmapZxDk8E [34:16]

### D10.213 Use team meetings to lead, often · `niche`

**Rule.** Use regular team touchpoints to lead and inspire rather than read logistics, and hold them more often than feels comfortable.  
**Why it works.** The huddle is the leader's best chance to lead; consistency makes it work.  
**How.** Move logistics to email; prepare; keep a sustainable cadence.  
**For a Staff Engineer.** Use your project sync for direction and decisions, not status readouts.  
**Sources.** YouTube: JeffersonFisher ×2 · evidence: first-hand 2 · situations: meeting-facilitation

> "you spend the entire time talking about ideas that could easily be communicated via an email like operational concerns" — YouTube: JeffersonFisher, -vmapZxDk8E [22:11]

### D10.214 Help people-pleasers by moving decisions into process · `niche`

**Rule.** Make it safe for a people-pleaser to say no by putting decisions into processes outside their personal discretion.  
**Why it works.** If decisions come from a process, they don't take refusals personally and can point to the process.  
**How.** Create intake rules or prioritization processes they can cite.  
**For a Staff Engineer.** Give a mentee who can't say no a public prioritization doc to point to.  
**Sources.** The Manager's Path ×1 · evidence: first-hand 1 · situations: saying-no, scope-negotiation

> "Help the person feel safer saying no and externalizing more decisions so he doesn’t take failure personally." — The Manager's Path, Good Manager, Bad Manager: The People Pleaser

## 11. Leading through crisis, change and bad news

_Be the calm anchor, deliver bad news and departures personally and with dignity, give the team air cover and context, and help people recover from setbacks._

### D10.215 Be the calm anchor · `core`

**Rule.** In a crisis, stay calm instead of matching the room's frantic energy, and ask 'what happens next?' rather than looking for blame; leave room for others to talk.  
**Why it works.** People look for an emotional anchor in tense moments; calm, forward-looking questions set the room's tone and build authority, while shouting and blame spread panic and look like lost control. Leaders who must prove they're in charge come across as insecure.  
**How.** Slow down, use fewer words, ask the forward question, let others speak.  
**For a Staff Engineer.** During a Sev1, be the voice asking 'what's our next mitigation?' while others hunt for the bad deploy's author.  
**Sources.** YouTube: JeffersonFisher ×14 · evidence: assertion 14 · situations: incident-postmortem, team-crisis, meeting-facilitation

> "The bad leaders will get very hectic and rise to that same level of energy. The great leaders will capture the calm energy." — YouTube: JeffersonFisher, l-yx1ewCwkU [18:19]

### D10.216 Deliver bad news personally, straight, and stay visible · `core`

**Rule.** Tell your team bad news yourself, in person, plainly and with the why first; own the real cause instead of spinning it, then stay around and let people react.  
**Why it works.** If people hear it elsewhere or in big rooms, they sense something hidden and a few upset people can rile everyone; spin breaks the trust leaders rely on. People watch whether you care, and absence reads as indifference. Leveling with people and making a bounded ask you share in earns commitment.  
**How.** Process your own feelings first; tell people individually or brief managers with talking points to cascade; lead with why; admit the failure; accept reactions, even at you; state stakes with a specific, time-limited ask you share; remain visible afterwards.  
**For a Staff Engineer.** When your project is cancelled, tell the team yourself before the announcement, give the real reason ('we misjudged demand') rather than 'strategic pivot', and be around the next days.  
**Sources.** The Hard Thing About Hard Things ×3; The Manager's Path ×2; The Staff Engineer's Path ×1 · evidence: first-hand 3, assertion 3 · situations: layoffs, team-crisis, presenting

> "If you instead communicate information about such events in a straightforward, low-emotion way, you alleviate the gossip and quickly neutralize the impact on your team." — The Manager's Path, The Shield

### D10.217 Let people go yourself, with dignity · `standard`

**Rule.** When you fire someone or take something away, do it yourself, state it clearly, stay emotionally present, protect their dignity, help them see next steps, and check in later.  
**Why it works.** People remember every detail of the day they were let go; facing them yourself honours their effort and protects your reputation, while distancing yourself makes you handle it badly. Humiliating procedures provoke the reaction they aim to prevent. Validating the pain earns trust, talking about next steps moves them from panic toward planning, and following up shows the care was real.  
**How.** Prepare thoroughly; never hand it to HR or a tougher peer. State the news plainly, validate the pain, frame it as a bad fit with this job, and brainstorm next steps. Let them control how colleagues are told. Push back on needlessly humiliating process, and check in about a month later.  
**Limits.** Untrained managers sent into these conversations mostly fail; 'a better job awaits' sounds hollow unless you've thought it through.  
**For a Staff Engineer.** If you must tell an engineer their project is cancelled or they're moving teams, do it yourself and let them decide how it's announced; when a mentee is laid off, reach out afterwards with referrals.  
**Sources.** Radical Candor ×3; The Hard Thing About Hard Things ×2; Think Faster, Talk Smarter ×1 · evidence: first-hand 5, anecdote 1 · situations: firing, layoffs

> "people won’t remember every day they worked for your company, but they will surely remember the day you laid them off." — The Hard Thing About Hard Things, THE RIGHT WAY TO LAY PEOPLE OFF / STEP 4: TRAIN YOUR MANAGERS

### D10.218 Your mood is contagious; don't vent downward · `standard`

**Rule.** Manage the emotions you show, name an off mood aloud, and process stress and frustrations with peers or mentors outside your team rather than with the people who report to you.  
**Why it works.** A leader's mood is disproportionately contagious, even in brief encounters, and unexplained crabbiness is taken personally. Worries people can't mitigate undermine their confidence and turn your problem into theirs; transparency harmless at junior levels becomes damaging when senior.  
**How.** Say 'I'm distracted by something unrelated to you today'; take heavy issues to peers, your manager or a mentor.  
**Limits.** Serious ongoing issues need processing outside the team, not just a public explanation.  
**For a Staff Engineer.** After a bruising exec review, tell standup you're frustrated with the meeting, not with them, and complain about the roadmap to Staff peers, not the engineers building it.  
**Tensions.** D10.219 and D10.220 urge sharing doubts and hard problems with people close to the work rather than projecting certainty.  
**Sources.** YouTube: alexanderlyon ×3; The Charisma Myth ×1; High Output Management ×1; The Manager's Path ×1 · evidence: research 3, assertion 2, anecdote 1 · situations: team-crisis, 1on1-manager

> "One way to manage this is to name your mood aloud." — YouTube: alexanderlyon, tCLzSAaqsfU [31:26]

### D10.219 Don't fake having it all together · `standard`

**Rule.** In a crisis or uncertain decision, name the difficulty honestly and lay out a path forward, and share your doubts with people close to the decision instead of projecting certainty.  
**Why it works.** People trust a leader who isn't pretending; a hard truth plus a path forward builds more confidence than false reassurance. Saying 'I'm worried I'm making a mistake' brings people in, while a front often makes them more anxious.  
**How.** State the hard reality, then the plan. Share doubts with trusted people near the decision.  
**Limits.** Showing all your cards before the relationship has the trust for it.  
**For a Staff Engineer.** In an incident update to leadership, say 'We don't yet know root cause; here's how we'll find it by 3pm' instead of vague reassurance.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 1, anecdote 1 · situations: team-crisis, exec-update, incident-postmortem

> "They don't avoid problems. They speak directly into the need and articulate a path forward. They balance realism and optimism, especially during times of crisis." — YouTube: alexanderlyon, VefLRUUr1Hs [10:06]

### D10.220 Share hard problems with your team · `standard`

**Rule.** Tell your team about hard problems and unpleasant work instead of absorbing them alone, so more people can help fix them.  
**Why it works.** Others handle bad news better than leaders expect, and nobody can solve a problem they don't know about. A leader who absorbs tedious work alone does it slowly and hides the real customer problems from the team. When nobody hides information, the team works from an accurate picture without a layer of politics.  
**How.** Bring existential and ugly problems to the team and get as many brains on them as possible. Don't shield people from bad news or toil; make it visible so the root cause gets prioritised. Own problems openly.  
**Limits.** Some burdens cannot be shared; in systems that reward hiding mistakes, full transparency may be penalised.  
**For a Staff Engineer.** If your org's on-call is drowning in toil, show the team the data instead of quietly grinding through it yourself; they can only prioritise the fix if they see the problem.  
**Sources.** The Hard Thing About Hard Things ×1; The Manager's Path ×1; YouTube: askvinh ×1 · evidence: first-hand 2, assertion 1 · situations: team-crisis, incident-postmortem

> "Nobody takes the losses harder than the person most responsible. Nobody feels it more than you. You won’t be able to share every burden, but share every burden that you can." — The Hard Thing About Hard Things, THE STRUGGLE / SOME STUFF THAT MAY OR MAY NOT HELP

### D10.221 Own what your team owns, publicly · `standard`

**Rule.** Take full responsibility for failures in your area and pull your team out of bad situations even when the cause is elsewhere.  
**Why it works.** Responsibility split across leads, product and other teams makes inaction easy to excuse. A leader who takes the hit removes the defensiveness that blocks honest diagnosis and earns trust; owning outcomes, not just tasks, is what makes people trust you with larger scope.  
**How.** Surface clear problems early instead of hiding them; say 'this is on us' in the postmortem; treat bugs and confused users in your area as yours to fix.  
**Limits.** In blame-heavy or political cultures people may simply agree it is your fault.  
**For a Staff Engineer.** In an incident review for a system you designed, a Staff engineer who opens with 'my design allowed this' unlocks a blameless discussion.  
**Sources.** YouTube: askvinh ×1; The Manager's Path ×1; YouTube: theseriouscto ×1 · evidence: anecdote 1, first-hand 1, assertion 1 · situations: incident-postmortem, being-blamed, team-crisis

> "take full ownership when things fail it's never the team's fault it's always your fault if you're the leader" — YouTube: askvinh, LSxHhhf_jwY [05:04]

### D10.222 Give air cover without hiding context · `standard`

**Rule.** Absorb organisational noise and overhead for your team and back important work under pressure, while passing through the context behind goals and making no empty promises.  
**Why it works.** Time freed from meetings and politics is time to execute, and a named decider with a deadline ends drag. Without the 'why', people can't decide well. Promises of later interesting work disappoint because the roadmap isn't written.  
**How.** Absorb collaboration overhead, cut meetings, name deciders; defend time for root-cause work; share uncomfortable consequences; filter requests, and get important work scheduled or be honest that it competes.  
**Limits.** Total shielding leaves the team without context and can make you a black hole that blocks needed information.  
**For a Staff Engineer.** Absorb cross-team meeting load so your team can build, share why the deadline matters, and don't promise 'you'll get the rewrite next quarter' unless it's on the roadmap.  
**Sources.** The Manager's Path ×3; Radical Candor ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 3, assertion 2 · situations: deadline-pressure, meeting-facilitation, 1on1-manager, giving-feedback

> "You are providing air cover and saying" — YouTube: ALifeEngineered, oNxRxSE_eog [20:15]

### D10.223 In a crunch, be in it and reduce randomization · `standard`

**Rule.** Be visibly in the crunch with the team, cut to one priority queue with clear owners, and prevent the next one.  
**Why it works.** People remember whether their leader shared the stress; context switching consumes scarce time; frequent crunches burn people out.  
**How.** One priority list, single owner per area, blockers escalated to you; help people focus on their top item; afterwards fix causes.  
**Limits.** Crunch becoming frequent rather than exceptional.  
**For a Staff Engineer.** During a launch crunch, a Staff engineer stays late on the bridge and later pushes for the process fix.  
**Sources.** The Manager's Path ×1; YouTube: ALifeEngineered ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 3 · situations: deadline-pressure, team-crisis

> "But they’ll remember whether their manager was with them during the stressful period, or off somewhere else, doing her own thing." — The Manager's Path, Unhappiness Due to Overwork

### D10.224 After a mistake, help fix it, then affirm their strengths · `standard`

**Rule.** When someone is down about a mistake or setback, work the problem with them, then say you believe in them and name their strengths instead of lecturing.  
**Why it works.** A person who already feels the failure doesn't need the lesson repeated; a setback attacks their sense of competence, and authentic belief from a leader at that moment helps them recover and is remembered for years. Making the fault seem easy to correct gives hope.  
**How.** Solve it together first; then say directly 'I'm on your side and I think you can do this' and name specific strengths you've seen.  
**Limits.** It must be authentic.  
**For a Staff Engineer.** After a junior's change causes an outage, help them through the fix, then tell them you trust their judgment; the postmortem will cover the lessons.  
**Sources.** YouTube: alexanderlyon ×4; YouTube: JeffersonFisher ×1; How to Win Friends and Influence People (updated 2022) ×1; The Software Engineer's Guidebook ×1 · evidence: anecdote 4, first-hand 3 · situations: incident-postmortem, giving-feedback, team-crisis

> "should have done better but Alan could see that I was already pretty upset" — YouTube: alexanderlyon, 46bRW1pYgoY [04:05]

### D10.225 Close failures on what went right · `standard`

**Rule.** When someone did their best and still failed, close the incident by acknowledging the real work and lessons, not by piling on criticism.  
**Why it works.** If the person tried their best, criticism adds nothing; recognising what they salvaged preserves confidence and loyalty. You can't control the business outcome but you control how the failure is framed.  
**How.** Wrap up failed projects: acknowledge completed work, share learnings, highlight small wins.  
**Limits.** Applies only when the person actually did their best.  
**For a Staff Engineer.** When a project you sponsored is cancelled, write a closing note crediting what the team built and learned.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×1; The Software Engineer's Guidebook ×1 · evidence: anecdote 1, first-hand 1 · situations: incident-postmortem, team-crisis

> "You cannot fully control the business outcomes of any project, but as project lead you have a big influence on the wrapping up of an unsuccessful project." — The Software Engineer's Guidebook, What about projects which fail more than succeed?

### D10.226 Be fully decided and still acknowledge their view · `standard`

**Rule.** When delivering a decision you have the power to impose, acknowledge their perspective while being clear it is final, and offer a real path forward.  
**Why it works.** Understanding their view doesn't reduce your authority; combining acknowledgement with firmness is the strongest stance. A displaced loyal colleague feels humiliated and betrayed; being completely decided prevents lobbying, while honesty and appreciation preserve the relationship.  
**How.** Decide before the conversation, anticipate embarrassment, listen to their reaction, don't reopen the decision, and offer an alternative role or path.  
**Limits.** If you can't afford to lose them, you can't make the change; they may refuse any alternative.  
**For a Staff Engineer.** When your decision replaces a peer's design or moves them off a project, be decided, acknowledge what they built, and offer a meaningful next role.  
**Sources.** Difficult Conversations: How to Discuss What Matters Most ×1; The Hard Thing About Hard Things ×1 · evidence: assertion 1, first-hand 1 · situations: firing, saying-no, decision-request

> "And the fact that you are willing to try to understand their view doesn’t diminish the power you have to implement your decision, and to be clear that your decision is final." — Difficult Conversations: How to Discuss What Matters Most, Giving Bad News

### D10.227 Make the hard call yourself, now · `standard`

**Rule.** Choose the hard answer to organizational issues now and make awkward, culture-shaping decisions yourself rather than punting them.  
**Why it works.** Easy fixes (equal bonuses, keeping a popular off-strategy project) buy peace but build management debt. Decisions left to HR or lawyers lose human judgment and push culture toward legalism; decisions nobody makes leave a vacuum.  
**How.** Name the easy option and its future cost; decide; own it rather than delegating it to process.  
**For a Staff Engineer.** Killing a beloved but off-strategy internal tool you sponsor is cheaper this quarter than next year.  
**Sources.** The Hard Thing About Hard Things ×1; Radical Candor ×1 · evidence: first-hand 1, assertion 1 · situations: decision-request, saying-no

> "Every really good, really experienced CEO I know shares one important characteristic: They tend to opt for the hard answer to organizational issues." — The Hard Thing About Hard Things, IN THE END

### D10.228 Sequence change announcements by impact · `standard`

**Rule.** Announce disruptive changes privately to the most affected first, then those fielding questions, then everyone, the same day.  
**Why it works.** People don't process upsetting news well in large groups; secondhand news feels like a slight.  
**How.** Use small conversations, then writing; don't spin.  
**For a Staff Engineer.** Before announcing a reorg of your area, tell affected tech leads one-on-one.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×1; The Hard Thing About Hard Things ×1 · evidence: first-hand 1, assertion 1 · situations: layoffs, team-crisis

> "The correct order for informing the company is (1) the executive’s direct reports—because they will be most impacted; (2) the other members of your staff—because they will need to answer questions about it; and (3) the rest of the company." — The Hard Thing About Hard Things, PREPARING TO FIRE AN EXECUTIVE / STEP 4: PREPARING THE COMPANY COMMUNICATION

### D10.229 Tell everyone where they stand · `standard`

**Rule.** When major change hits, tell every affected person their status immediately and speak primarily to those staying.  
**Why it works.** Uncertainty is corrosive; stayers judge leadership by how leavers are treated.  
**How.** Be quick and clear.  
**Limits.** Apologising too much undermines moving forward.  
**For a Staff Engineer.** After layoffs, reassure your project team about their roles that day.  
**Sources.** The Hard Thing About Hard Things ×2 · evidence: first-hand 1, anecdote 1 · situations: layoffs

> "If we hadn’t treated the people who were leaving fairly, the people who stayed would never have trusted me again." — The Hard Thing About Hard Things, IF YOU ARE GOING TO EAT SHIT, DON’T NIBBLE

### D10.230 Keep your best people through uncertainty · `standard`

**Rule.** During uncertainty, tell top performers you value them, and make the team genuinely good to work in, since that is what keeps people when things go wrong.  
**Why it works.** Uncertainty about who stays pushes the best people to leave; in bad times growth, prestige and money become reasons to leave, and only liking the job holds people.  
**How.** Have explicit conversations with key people; invest in team quality before trouble hits.  
**For a Staff Engineer.** During a reorg, a Staff engineer can tell key Senior engineers directly how much their work matters to the roadmap.  
**Sources.** The First 90 Days ×1; The Hard Thing About Hard Things ×1 · evidence: anecdote 2 · situations: team-crisis, layoffs

> "the only thing that keeps an employee at a company when things go horribly wrong—other than needing a job—is that she likes her job." — The Hard Thing About Hard Things, A GOOD PLACE TO WORK / THE DIFFERENCE BETWEEN LIFE AND DEATH

### D10.231 Execute painful decisions fast · `niche`

**Rule.** Once a layoff or reorg is decided, execute it quickly.  
**Why it works.** Delay causes leaks and lobbying.  
**How.** Minimise the gap between decision and action.  
**For a Staff Engineer.** If your team split is decided, announce it this week, not next month.  
**Sources.** The Hard Thing About Hard Things ×2 · evidence: first-hand 1, assertion 1 · situations: layoffs

> "Once you decide, you should immediately execute the reorg: Don’t leave time for leaks and lobbying." — The Hard Thing About Hard Things, HOW TO MINIMIZE POLITICS

### D10.232 Share the hardship visibly · `niche`

**Rule.** Be visibly in the hard work with your people.  
**Why it works.** People identify with a leader they see sharing hardship, even symbolically, and commitment grows.  
**How.** Show up for the hardest parts.  
**For a Staff Engineer.** Join the late-night incident bridge rather than asking for a summary.  
**Sources.** The 48 Laws of Power ×2 · evidence: anecdote 2 · situations: team-crisis, incident-postmortem

> "A gesture of self-sacrifice, for examplea show that you suffer as those around you dowill make people identify witii you, even if your suffering is symbolic or minor and dieirs is real." — The 48 Laws of Power, LAW 43 - KEYS TO POWER

### D10.233 Make must-win stakes unmistakable · `niche`

**Rule.** On a must-win problem, state the stakes, reject excuses, and give the owner full authority over resources.  
**Why it works.** Acknowledging effort while saying excuses don't count resets the frame to winning; full authority removes blockers.  
**How.** Name the owner, grant resources, refuse excuses.  
**For a Staff Engineer.** For a critical reliability push, ask leadership to give one owner real authority over other teams' priorities.  
**Sources.** The Hard Thing About Hard Things ×1 · evidence: first-hand 1 · situations: team-crisis, deadline-pressure

> "This is not a scenario where an excuse will do. This is a must win." — The Hard Thing About Hard Things, SIXTY DAYS TO LIVE

### D10.234 Give time to absorb a surprising decision · `niche`

**Rule.** If a final decision differs sharply from what people expected, announce it, give them time to absorb it, then reconvene to hear their views.  
**Why it works.** People invest energy and emotion in a decision and need time to adjust before they can accept an unexpected outcome.  
**How.** Announce, explain briefly, schedule a follow-up session for reactions.  
**Limits.** Announcing a surprising decision and walking away backfires.  
**For a Staff Engineer.** When the architecture council picks the option your team argued against, schedule a follow-up for questions a few days later.  
**Sources.** High Output Management ×1 · evidence: assertion 1 · situations: decision-request, meeting-facilitation, team-crisis

> "Adjourn, reconvene the meeting after people have had a chance to recover, and solicit their views of the decision at that time." — High Output Management, Striving for the Output

### D10.235 Have someone else deliver a decision you oppose · `niche`

**Rule.** If you can't deliver a decision without showing strong disagreement, get another leader or trusted colleague to help deliver it.  
**Why it works.** Visible disagreement from the messenger undermines the decision and the team's acceptance.  
**How.** Ask a peer leader or HR to co-deliver.  
**For a Staff Engineer.** If you lost an architecture debate and must announce it, pair with the decision-maker so your doubts don't undermine adoption.  
**Sources.** The Manager's Path ×1 · evidence: assertion 1 · situations: team-crisis

> "If you absolutely can’t deliver the news in a way that won’t betray your strong disagreement, you might need to have someone else help you deliver it." — The Manager's Path, Challenging Situations: Delivering Bad News

### D10.236 Use stories to inspire change · `niche`

**Rule.** During change, share a personal story of getting through turbulence instead of only listing what to do.  
**Why it works.** People relate to and are drawn to stories; direct demands are just words.  
**How.** Pair the plan with a short personal story.  
**For a Staff Engineer.** When announcing a painful migration, tell how a past migration you lived through paid off.  
**Sources.** YouTube: askvinh ×2 · evidence: assertion 2 · situations: presenting, team-crisis

> "People relate way more to the story than to just a set of actions that they should take." — YouTube: askvinh, HlY0Awdpf9U [29:09]

### D10.237 Use cautionary tales sparingly · `niche`

**Rule.** Occasionally use a warning story about the cost of current behaviour to make a group face a problem.  
**Why it works.** A vivid warning, especially as an analogy, helps people take responsibility and not repeat mistakes.  
**How.** Tell a concrete story of what happened when this was ignored.  
**Limits.** Don't overuse it; most of the time an inspirational approach should be the norm.  
**For a Staff Engineer.** Retell the outage caused by skipped load testing when a team wants to skip it again.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: anecdote 1 · situations: presenting, incident-postmortem

> "Now, we can't overuse this approach, but once in a while a cautionary tale helps people take responsibility to not repeat the mistakes of the past." — YouTube: alexanderlyon, at5XGyrI3rY [02:11]

### D10.238 Plan realistic timelines and adjust them · `niche`

**Rule.** Plan for only a few meaningful things a day and adjust deadlines to real progress instead of clinging to a date.  
**Why it works.** Expectations are usually too optimistic; real data resets them and ends the sense of failure. A timeline that ignores reality fails anyway.  
**How.** Use calendar data and progress reviews; adjust early.  
**For a Staff Engineer.** Replan the roadmap at each milestone review rather than defending the original date to execs.  
**Sources.** YouTube: askvinh ×1; YouTube: theseriouscto ×1 · evidence: first-hand 1, assertion 1 · situations: deadline-pressure, exec-update

> "adjusting deadlines based on real progress ress isn't just smart it's your secret weapon" — YouTube: theseriouscto, ywsCjPl27Fc [05:06]

### D10.239 Reset a flagging long project · `niche`

**Rule.** When energy flags on a long project, reset with a new phase, charter, kickoff, deadlines or new members.  
**Why it works.** A named fresh start motivates more than promises; newcomers' enthusiasm is contagious.  
**How.** Declare phase two with a kickoff.  
**For a Staff Engineer.** Rename the stalled migration's next stage and hold a kickoff.  
**Sources.** The Staff Engineer's Path ×1 · evidence: assertion 1 · situations: team-crisis

> "resetting with “Welcome to Phase 2 of the project” is somehow more motivational than “Let’s keep doing what we’ve been doing, but I swear it will be different this time.”" — The Staff Engineer's Path, Refuel

## 12. Reviews, calibration, promotion and pay

_Write evidence-based reviews, rate real performance, keep evaluation language free of bias, reward without forcing promotion, and make levels and criteria explicit._

### D10.240 Reward top performers without forcing promotion · `core`

**Rule.** Give strong performers top ratings and the recognition they actually value, honour steady masters as much as climbers, and never make promotion the only or mandatory reward.  
**Why it works.** Who you promote signals your values. Rationing top ratings for promotion candidates underpays steady top performers; promoting people who don't want the next job (Peter principle) or labelling them 'B-player' or 'capped out' drives them away. Teams need stability as well as growth, and steady masters become the people you rely on most.  
**How.** Promote on performance; give every top performer a top rating; ask what they want (stability, time, mastery) and tailor recognition; praise specific work publicly instead of announcing promotions.  
**Limits.** If someone ends up far over their head, recycle them back to a job they did well; avoid grade inflation.  
**For a Staff Engineer.** Argue in calibration that the steady expert who wants to stay hands-on on a critical service deserves a top rating, not promotion pressure.  
**Sources.** Radical Candor ×8; High Output Management ×1 · evidence: assertion 4, anecdote 3, first-hand 2 · situations: calibration, promo-case, 1on1-manager, giving-feedback

> "In some companies, rock stars don’t get the performance review they deserve because all the top ratings are reserved for people who are in line to get promoted." — Radical Candor, Fair performance ratings

### D10.241 Check evaluation language for bias · `core`

**Rule.** Before writing 'abrasive' or similar labels, swap the person in your head and replace loaded words with concrete, counted incidents; if you get the label yourself, check honestly whether you were harsh without dropping direct challenge.  
**Why it works.** Identical behaviour gets labelled differently by who does it, labels follow people, and in-group bias acts even on trained evaluators. Competent women who challenge directly are penalised, and small rating biases compound into large gaps. Yet the label is sometimes earned, especially in how people treat those below versus above them.  
**How.** Ask for specific examples; replace 'often', 'aggressive', 'complains' with counts, time frames and actions; design evaluation processes that counter in-group bias; don't be candid downward but aggressive upward.  
**Limits.** The research doesn't prove the person wasn't actually out of line.  
**For a Staff Engineer.** If calibration notes call a senior engineer 'abrasive in reviews', ask for concrete examples and whether the same behaviour from someone else would earn that word.  
**Sources.** Radical Candor ×2; The Staff Engineer's Path ×1; YouTube: NewelOfKnowledge ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: research 2, anecdote 1, assertion 1, first-hand 1 · situations: calibration, giving-feedback, receiving-criticism

> "Was it “consensus building” or “indecisiveness”?" — The Staff Engineer's Path, Peer reviews

### D10.242 Write reviews from a year of evidence, grouped into a few messages · `standard`

**Rule.** Build performance reviews from concrete examples across the whole year and peer input, distilled into a few core messages, and deliver surprising ones anyway.  
**Why it works.** Reviews are distorted by recency and personal bias; a single evaluator's view is incomplete. Separate observations are often symptoms of one root cause, so grouping them yields a message that explains why. Hiding a surprising pattern defeats the purpose.  
**How.** Dump every observation unedited, group into a few messages with examples, drop any point you can't support. Check your view against a quick peer pulse. If the exercise reveals something unexpected, still deliver it.  
**For a Staff Engineer.** When writing peer feedback or a promo packet for someone, gather a year of artifacts and peer quotes and organize them into two or three themes.  
**Sources.** High Output Management ×2; The Manager's Path ×1; Radical Candor ×1 · evidence: assertion 2, first-hand 1, anecdote 1 · situations: calibration, promo-case, giving-feedback

> "Now, from your worksheet, look for relationships between the various items listed. You will probably begin to notice that certain items are different manifestations of the same phenomenon" — High Output Management, On the One Hand…On the Other Hand…

### D10.243 Rate real performance, including foundational work · `standard`

**Rule.** Judge actual results and how the work sets up the future, not potential, polish, or retention fears.  
**Why it works.** Rewarding someone who looks and talks well but doesn't deliver tells everyone appearance counts. Output alone hides results bought with future capacity, so internal measures matter too. Refusing to judge work without visible output penalizes foundational work. Ratings raised to keep people from leaving permanently reset expectations and weaken the system.  
**How.** Weigh output measures and internal measures explicitly. Judge in-progress foundational work rather than waiting. A leader's rating can't exceed their organization's. Don't inflate ratings for retention.  
**Limits.** Hiring is the exception, where you must judge potential; the weighting shifts over time; in genuine crises people use whatever tools they have.  
**For a Staff Engineer.** In calibration, argue for the engineer who spent the year on an unglamorous platform migration with no launch yet; it's exactly the work the system tends to undervalue.  
**Sources.** High Output Management ×3; An Elegant Puzzle ×1 · evidence: first-hand 2, assertion 2 · situations: calibration, promo-case

> "It is very important to assess actual performance, not appearances; real output, not good form." — High Output Management, Assessing Performance

### D10.244 Spend real time on strengths · `standard`

**Rule.** In reviews and regular feedback, dwell on strengths and recognition rather than rushing to areas for improvement.  
**Why it works.** Strengths are what promotions are based on, and reinforcing them grows the talents you want; focusing on weaknesses undermines performance. Employees rate recognition, respectful treatment and coaching above pay, and the supervisor relationship is the strongest driver of performance.  
**How.** Don't let the person skip to improvement areas; recognize people regularly and specifically.  
**For a Staff Engineer.** When giving a peer review for a promo, write as much about what they're great at as about gaps; committees promote on strengths.  
**Sources.** YouTube: alexanderlyon ×2; The Manager's Path ×1 · evidence: research 2, first-hand 1 · situations: promo-case, giving-feedback, calibration

> "Those strengths are what you’ll use to determine when people should be promoted, and it is important to write them down and reflect on them." — The Manager's Path, Spend plenty of time on accomplishments and strengths

### D10.245 Separate the rating from the development talk · `standard`

**Rule.** Deliver rating and compensation news after, and separately from, the development conversation.  
**Why it works.** Once people hear their rating they focus on what it means for pay and stop listening to anything else.  
**How.** Hold the development conversation first; give the numbers afterwards.  
**Limits.** The separate conversation must not replace regular impromptu feedback.  
**For a Staff Engineer.** If you advise your manager on a report's review, suggest leading with growth and giving the rating last.  
**Sources.** Radical Candor ×1 · evidence: first-hand 1 · situations: calibration, giving-feedback

> "I found that when I announced the rating at the beginning, all too often the person tuned out everything else I said." — Radical Candor, Performance reviews

### D10.246 Don't label people; reassess them · `standard`

**Rule.** Describe what people did instead of labelling them, even positively, and expect ambitions and performance to change, revisiting your view each cycle.  
**Why it works.** People live up to labels and labels blind you to the actual person; life events shift ambition in either direction and performance varies quarter to quarter.  
**How.** Use factual observations rather than identities; revisit each person's trajectory regularly; treat outside commitments as possibly adding value.  
**For a Staff Engineer.** Don't call someone 'the frontend person' in planning; a mentee who coasted during a family event may be ready for a big stretch next year.  
**Sources.** YouTube: NewelOfKnowledge ×3; Radical Candor ×2 · evidence: assertion 3, first-hand 2 · situations: calibration, giving-feedback, 1on1-manager

> "Make sure that you are seeing each person on your team with fresh eyes every day. People evolve, and so your relationships must evolve with them." — Radical Candor, People change, and you have to change with them

### D10.247 Debias talent judgments · `standard`

**Rule.** Have talent judgments checked for bias: use objective rubrics for 'potential', have a less attached person review your talent sort, and listen to dissenters.  
**Why it works.** Judging potential lets bias in; you see the best in people close to you; dissent surfaces concerns consensus hides.  
**How.** Rubric first; outside reviewer; lean into controversial feedback for senior candidates.  
**For a Staff Engineer.** On a Staff promo panel, actively seek the dissenting peer's view of the candidate.  
**Sources.** An Elegant Puzzle ×2; Radical Candor ×1 · evidence: assertion 2, first-hand 1 · situations: hiring, calibration, promo-case

> "Find someone who is familiar with the work of the people on your team but not as emotionally attached as you are—your boss, a peer, an HR person." — Radical Candor, GROWTH MANAGEMENT

### D10.248 Run calibration against the ladder, not pitches · `standard`

**Rule.** Calibrate ratings with peer managers by having everyone read the reviews and compare people with the ladder, not with each other or by live pitches.  
**Why it works.** Without a shared standard, ratings depend on the manager and feel unfair; live pitches reward managers who present well; comparing people creates false equivalences and forced curves distort.  
**How.** Share written reviews in advance; compare against level expectations; check whether your distribution is an outlier.  
**Limits.** Done poorly, calibration becomes a stronghold of bias and politics.  
**For a Staff Engineer.** When you sit in a promo committee, ask the group to judge each packet against the Staff ladder text rather than whose manager argued best.  
**Sources.** An Elegant Puzzle ×1; Radical Candor ×1 · evidence: first-hand 1, assertion 1 · situations: calibration

> "Don’t allow managers to pitch their candidates in the room, but instead have everyone read the manager review." — An Elegant Puzzle, 6.5.2 Performance designations

### D10.249 Show up to calibration prepared and willing to speak · `standard`

**Rule.** In calibration, prepare justifications, keep time strictly, keep your own leveling sense fresh, and voice concerns rather than staying silent.  
**Why it works.** Calibration degrades through silence, which is favour-trading, not neutrality. Prepared participants argue on substance; time limits stop senior cases eating the meeting. Leveling sense drifts without use; interviewing and debriefs keep it sharp and your input credible. Cohorts tend to move up together after new levels are added.  
**How.** Prepare cases; enforce time limits; interview and join debriefs; speak up on concerns; coordinate with peers when a cohort moves up so nobody gets left behind.  
**For a Staff Engineer.** As a Staff engineer giving input on promo packets, interview regularly so your 'this isn't Staff' judgement holds weight, and say it in the room.  
**Sources.** An Elegant Puzzle ×2; Radical Candor ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 2, first-hand 2 · situations: calibration

> "This silence may seem benign, but it isn’t: it pushes all responsibility for consistent outcomes onto the individuals refereeing the calibration process." — An Elegant Puzzle, 6.6 Career levels, designation momentum, level splits, etc.

### D10.250 Make levels, criteria and growth paths explicit · `standard`

**Rule.** Write clear, self-assessable career levels and promotion criteria, share them in advance, and decide through a cross-group review, so advancement looks earned rather than political.  
**Why it works.** Vague criteria invite level arguments and make people guard access and hoard knowledge. Peers judge every promotion and copy the politics if it looks political; people benchmark against the weakest person at the next level, so levels drift down. Single-boss control makes careers depend on loyalty. People perform better when they know the questions.  
**How.** Keep levels distinct and self-contained with a side-by-side summary plus long descriptions tied to bands; share evaluation criteria in advance; run a cross-group review; publish how opportunities are decided.  
**Limits.** Ladders that need deep knowledge of precedent, or levels too close together, fail; rigid gatekeeping rules drive ambitious people out.  
**For a Staff Engineer.** When helping define the Staff ladder or promo rubric, make each level distinguishable by concrete behaviours and push for a cross-org committee.  
**Sources.** The Hard Thing About Hard Things ×3; An Elegant Puzzle ×1; The Manager's Path ×1; Radical Candor ×1; YouTube: theseriouscto ×1 · evidence: first-hand 3, assertion 3, research 1 · situations: calibration, promo-case

> "A good ladder allows individuals to accurately self-access; these ladders are self-contained and short." — An Elegant Puzzle, 6.5.1 Career ladders

### D10.251 Be specific when advocating for or declining a promotion · `standard`

**Rule.** Promotion feedback should name the person's exact contribution and why it shows next-level scope; a 'not now' should spell out the capabilities and results required.  
**Why it works.** Generic praise ('instrumental to the launch') fails to isolate what the person did, so committees kick packets back. A clear no plus a concrete bar converts disappointment into a plan.  
**How.** Write peer/manager feedback with specifics, numbers and the key insight; when declining, say so plainly and list what must be shown.  
**For a Staff Engineer.** When writing peer feedback for a promo, say 'designed the sharding scheme that cut p99 by 40%' rather than 'key contributor'.  
**Sources.** YouTube: ALifeEngineered ×1; High Output Management ×1 · evidence: first-hand 2 · situations: giving-feedback, calibration, promo-case

> "it neglects to isolate the specific contribution of the person in question and to highlight why that contribution demonstrates next level scope" — YouTube: ALifeEngineered, k65UW0gjsgU [06:02]

### D10.252 Write peer reviews for two audiences · `standard`

**Rule.** Write peer reviews both for the colleague who wants to grow and for the managers and committees who will read them.  
**Why it works.** 'What could they do better' is a growth question, but words taken out of context can sink a deserved promotion.  
**How.** Frame growth points constructively and avoid phrases that read as damning out of context.  
**For a Staff Engineer.** In a peer review for a Staff candidate, phrase growth areas as next steps rather than deficits a committee might misread.  
**Sources.** The Staff Engineer's Path ×1 · evidence: first-hand 1 · situations: giving-feedback, calibration

> "If you can’t think of anything, ask yourself why they aren’t one level more senior (or two!), and give them advice on behaviors they should focus on to get there." — The Staff Engineer's Path, Peer reviews

### D10.253 Judge leaders on more than results · `niche`

**Rule.** Assess a leader on whether objectives were set right, how they manage the team, invest in the future and work with peers, and the value they personally added, not just lagging results.  
**Why it works.** Expectation-managers can 'succeed' with low goals and strong performers can 'fail' with high ones; goals can be hit by burning the team out or with a horrible architecture; results lag while knowing what to do and getting it done shows earlier.  
**How.** Check objectives fit the opportunity, then weigh capability and the leader's added value alongside output.  
**Limits.** Early on, objectives are especially misleading because nobody knows the opportunity's size.  
**For a Staff Engineer.** When giving peer feedback on a tech lead, note whether they hit the date by piling on tech debt, not only whether they shipped.  
**Sources.** The Hard Thing About Hard Things ×2; High Output Management ×1 · evidence: anecdote 2, assertion 1 · situations: giving-feedback, calibration

> "This is why you must look beyond the black-box results and into the sausage factory to see how things get made." — The Hard Thing About Hard Things, ONCE THEY ARRIVE

### D10.254 Merit pay requires ranking · `niche`

**Rule.** Accept that pay for performance means ranking people against each other, and use bonuses as feedback split across individual, team and company results.  
**Why it works.** Money is finite: if someone is first, someone else is last; experience-only pay signals performance doesn't matter. Even an imperfect bonus spotlights performance, and splitting it limits risk.  
**How.** Rank honestly; let bonus share grow with seniority; split it across levels of results.  
**Limits.** Subjective criteria can become a beauty contest; pure merit pay is impractical since experience counts and every job has a maximum value.  
**For a Staff Engineer.** In calibration, accept that arguing your reports up implicitly ranks someone else down; argue with evidence.  
**Sources.** High Output Management ×2 · evidence: assertion 2 · situations: calibration, comp-negotiation

> "Merit-based compensation simply cannot work unless we understand that if someone is going to be first, somebody else has to be last." — High Output Management, Compensation as Task-Relevant Feedback

### D10.255 Read whether pay worries are absolute or relative · `niche`

**Rule.** Tell what drives someone by whether they care about the absolute size of a raise or how it compares with others', and don't project your own finances.  
**Why it works.** Caring about absolute amounts suggests money meets basic needs; caring about relative pay suggests money measures worth and achievement.  
**How.** Listen to how they talk about the raise and respond to the underlying need.  
**For a Staff Engineer.** If a report fixates on what a peer got, the conversation is about recognition, not rent.  
**Sources.** High Output Management ×2 · evidence: assertion 2 · situations: comp-negotiation, 1on1-manager

> "You must be especially careful not to project your own circumstances onto others." — High Output Management, Compensation as Task-Relevant Feedback

### D10.256 Counteroffers leak · `niche`

**Rule.** Assume a matched outside offer becomes known, teaching everyone that threatening to quit is how to get a raise.  
**Why it works.** The employee confides in friends to justify staying, and the story spreads, resetting norms across the team.  
**How.** Fix pay through normal processes rather than matching threats.  
**For a Staff Engineer.** If you're tempted to use an outside offer as leverage, know that it may change how leadership sees your commitment and that the story travels.  
**Sources.** The Hard Thing About Hard Things ×1 · evidence: assertion 1 · situations: comp-negotiation

> "And now everyone in engineering knows that the best way to get a raise is to generate an offer from another company and then threaten to quit." — The Hard Thing About Hard Things, MANAGEMENT DEBT / OVERCOMPENSATING A KEY EMPLOYEE BECAUSE SHE GETS ANOTHER JOB OFFER

### D10.257 Know the trade-off in promoting a deputy vs a deep leader · `niche`

**Rule.** Promoting the obvious second-in-command may install a steady deputy rather than a leader, while jumping a strong leader from deeper creates turnover.  
**Why it works.** Natural leaders often sit below the exec team; promoting the number two can slow decisions and push them out.  
**How.** Weigh leadership ability vs disruption when filling top roles.  
**Limits.** In fast-moving tech companies the high-turnover route is especially dangerous; no easy answer.  
**For a Staff Engineer.** When advising on who should lead a new staff group, weigh real leadership over seniority.  
**Sources.** The Hard Thing About Hard Things ×1 · evidence: anecdote 1 · situations: hiring

> "It’s difficult for most board members to even conceive of the possibility that there is a One deep in the organization who is more qualified to run the company than anyone on the executive staff." — The Hard Thing About Hard Things, WHAT HAPPENS AT SUCCESSION?

## 13. Hiring and onboarding

_Define the role, test real work against a rubric, hire on strengths and a strong yes, judge fit against written criteria, and ramp newcomers with structured early work._

### D10.258 Interview on realistic work against a rubric · `core`

**Rule.** Have candidates do job-like work (debugging, code review, design evolution, work samples) against a written rubric, one signal per slot, and write feedback before discussing.  
**Why it works.** Describing work tests polish, not skill; puzzle scores don't predict performance and senior candidates get diplomatic in self-reports. Work samples catch good-on-paper candidates and surface strong ones with weak résumés. Writing first limits anchoring, and consistent panels make comparison possible.  
**How.** Prepare from the rubric; one signal per slot with two interviewers per skill; role-play 1:1s for managers; a consistent panel including an outsider; ask only questions you could answer well yourself; block writing time.  
**Limits.** Role-plays need interviewer buy-in; fully blind assessments are costly; at very high volume a cheap filter may be justified; don't overvalue presentation skill.  
**For a Staff Engineer.** When designing your team's Staff loop, replace the algorithm round with a debugging or design exercise on a realistic past incident.  
**Sources.** An Elegant Puzzle ×3; Radical Candor ×3; YouTube: theseriouscto ×2; YouTube: JeffSu ×1; The Manager's Path ×1; Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 9, research 2, assertion 1 · situations: hiring, interview

> "Whenever possible, prefer tests that have a candidate show their strengths, avoiding formats in which they tell you about it." — An Elegant Puzzle, 6.8 Designing an interview loop

### D10.259 Define the role before interviewing · `standard`

**Rule.** Get interviewers to agree on what the role requires, writing explicit criteria, ideally after learning the job firsthand.  
**Why it works.** Interviewer disagreement about the role is the main reason interviews fail; without knowing what you want you default to look-and-feel; weak need definitions ('adult supervision') lead to bad hires.  
**How.** Restate requirements in every debrief; do the job temporarily or consult experts; decide whether inside or outside knowledge matters more.  
**Limits.** Domain experts lack your company context; senior outside hires bring their own culture.  
**For a Staff Engineer.** Before hiring a Staff engineer onto your team, align the panel on what Staff means here.  
**Sources.** The Hard Thing About Hard Things ×2; An Elegant Puzzle ×1 · evidence: first-hand 3 · situations: hiring

> "this is the primary failure mode for interviews, and preventing it requires reinforcing expectations during every candidate debrief in order to ensure interviewers are “calibrated.”" — An Elegant Puzzle, 6.2.2 What role is this, anyway?

### D10.260 Interview candidates through their own work · `standard`

**Rule.** Probe skill, what they did with it, gaps between capability and results, and values, by drilling into their own projects in terms you understand.  
**Why it works.** Knowing and delivering differ; the gap and values predict performance. You can only judge experience in familiar terms, depth can't be faked about work someone really built, and live reasoning on an unfamiliar problem reveals capacity. Candidates' questions show preparation; references open up once a bond forms.  
**How.** Pick a project from the CV and have them teach it down to implementation; steer toward shared subjects; pose a hypothetical problem when you can't judge their domain; invite their questions; keep references talking long enough to build rapport.  
**Limits.** Shows competence, not productivity at your company; good preparation is no guarantee (Grove hired a superbly prepared candidate who failed).  
**For a Staff Engineer.** On a Staff interview panel, pick one system the candidate built and drill until they reach decisions they made and would change.  
**Sources.** High Output Management ×5; YouTube: ALifeEngineered ×1 · evidence: first-hand 4, assertion 2 · situations: hiring

> "You narrow in on something of their choosing that they have worked on before and you go all the way down to a literal implementation detail and you make them teach you that thing." — YouTube: ALifeEngineered, gZ2V5VtwrCw [29:19]

### D10.261 Assess Staff candidates on judgment, not speed · `standard`

**Rule.** Design Staff+ loops around judgment, self-awareness, collaboration, communication and developing others, not 'a faster senior' or 'someone like us', and give internal candidates a structured process.  
**Why it works.** Staff engineers code less and speed doesn't correlate with impact; culture-fit judgments anchor on how confidence is projected; avoiding a fair internal process only pushes awkwardness into gossip.  
**How.** Include deep-dives and influence scenarios; avoid 'not better than me' panels; give internal applicants a clear way to apply and be evaluated.  
**Limits.** 'Not better than me' bias hits women and minority candidates most.  
**For a Staff Engineer.** When you're asked to design your company's Staff loop, cut speed-coding rounds and add an architecture retrospective and a cross-team conflict scenario.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2; An Elegant Puzzle ×1 · evidence: assertion 2, first-hand 1 · situations: hiring

> "Domain expertise is a major factor in success at all of them, but it’s exercising that expertise in conjunction with other critical skills and behaviors that transition someone from a tenured Senior engineer into a Staff-plus one." — Staff Engineer: Leadership Beyond the Management Track, Signals

### D10.262 Run interviews prepared, honest and on-topic · `standard`

**Rule.** As an interviewer, arrive prepared, present yourself and the environment honestly with no tricks, and let the candidate do most of the talking while you steer the topic.  
**Why it works.** Being unprepared shows you don't care about anyone's time and candidates remember it longer than rudeness; wrong first impressions take a long time to correct after hiring; interview time is your only asset, so sitting through rambling wastes it.  
**How.** Prepare before every interview; describe the job as it really is; aim for about 80% candidate talk and politely interrupt when answers wander.  
**For a Staff Engineer.** On a hiring panel, read the packet beforehand and redirect a rambling candidate to the signal you own.  
**Sources.** High Output Management ×2; An Elegant Puzzle ×1 · evidence: first-hand 1, anecdote 1, assertion 1 · situations: hiring

> "Being unprepared is, in my opinion, the cardinal interview sin, because it shows a disinterest in the candidate’s time, your team’s time, *and* your own time." — An Elegant Puzzle, 6.2.4 Be prepared

### D10.263 Probe senior candidates for builders, values and team-first ambition · `standard`

**Rule.** When hiring leaders, find out whether they designed the processes they describe or only followed them, how they handled disagreeing with a decision from above, and whether their ambition is for the team; judge them on the job at the current scale versus the alternatives.  
**Why it works.** Running someone else's system differs from building one; a disagree-with-decision question reveals whether objections were executional or ethical and how conflict with authority was handled; people optimising for themselves exploit gaps in incentives; prejudging whether someone will scale stunts development and leads to hiring too early.  
**How.** Ask 'did you design that or inherit it?'; ask about a decision they disagreed with that was already made; compare candidates against who else you could realistically get for the job now.  
**Limits.** There is no way to perfectly screen for team-first ambition in an interview.  
**For a Staff Engineer.** On a Staff/Principal panel, ask who designed the incident process they describe; an inheritor and an author will answer very differently.  
**Sources.** The Hard Thing About Hard Things ×3; YouTube: JeffSu ×1 · evidence: first-hand 3, assertion 1 · situations: hiring

> "There is a big difference between people who can write a game plan and people who can follow a game plan." — The Hard Thing About Hard Things, QUESTIONS FOR HEAD OF ENTERPRISE SALES FORCE

### D10.264 Hire for real strengths, not absence of weakness · `standard`

**Rule.** Favour candidates with world-class strength where you need it and vocal advocates over uniformly average ones, and watch how they treat people with less power.  
**Why it works.** Consensus processes undervalue strengths; strong advocates saw something real, uniform average often means nothing exceptional, and unguarded moments show how people treat those with less power.  
**How.** Define the strengths you need; in debriefs ask who would fight for the candidate; note how they treat coordinators.  
**For a Staff Engineer.** In a hiring committee, champion the candidate with exceptional distributed-systems depth despite rough edges rather than averaging scores.  
**Sources.** The Hard Thing About Hard Things ×2; YouTube: ALifeEngineered ×1; YouTube: JeffSu ×1; Radical Candor ×1 · evidence: first-hand 3, assertion 2 · situations: hiring

> "The group will often find the candidate’s weaknesses, but they won’t place a high enough value on the areas where you need the executive to be a world-class performer." — The Hard Thing About Hard Things, PREPARING TO FIRE AN EXECUTIVE / STEP 1: ROOT CAUSE ANALYSIS

### D10.265 Hire only on a strong yes, then sell honestly · `standard`

**Rule.** Make an offer only if you're eager to hire and let strong objections overrule you; then close personally, describing the role accurately in its best light and saying you're excited about them.  
**Why it works.** A bias toward no guards against the high cost of a bad hire. Candidates decide on the role and on feeling wanted, and few companies show enthusiasm on purpose, so personal notes while they weigh an offer matter a lot.  
**How.** Treat lukewarm consensus as a no; spend personal time with candidates you want and tell them directly; have several engineers send notes after the offer.  
**For a Staff Engineer.** As a Staff interviewer, hold the line on a weak signal; for a candidate you want, offer a call about the technical problems they'd own.  
**Sources.** An Elegant Puzzle ×2; Radical Candor ×1; An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: assertion 2, first-hand 2 · situations: hiring

> "resist the temptation to quit closing just before you close: it’s a very powerful human experience to receive a dozen positive emails when you’re pondering if you should accept a job offer." — An Elegant Puzzle, 6.2.5 Deliberately express interest

### D10.266 Judge fit against written criteria, not friendship · `standard`

**Rule.** Define culture fit as explicit shared values and team criteria, and interview against them rather than 'would I enjoy their company'.  
**Why it works.** Undefined fit becomes bias; friendship tests select for shared background and discriminate, and don't predict good work. Pedigree markers admit a narrow group; values admit a broad one. Staffing key roles with friends rather than the most able breeds hidden resentment.  
**How.** Write fit criteria as explicitly as skills, including needed growth trajectory; choose the most competent, not friends.  
**Limits.** A friend can work well if both understand the dangers.  
**For a Staff Engineer.** When interviewing for your team, push the panel to score 'collaboration' against written behaviors rather than gut vibes.  
**Sources.** The Manager's Path ×2; Radical Candor ×1; The 48 Laws of Power ×1 · evidence: assertion 2, first-hand 1, anecdote 1 · situations: hiring

> "You certainly don’t want to hire people that your team can’t stand to be around, but cultural fit is not about hiring friends." — The Manager's Path, Applying Core Values

### D10.267 Take cultural fit seriously in hiring · `standard`

**Rule.** When hiring, weigh cultural fit and transition risk explicitly, and don't let a candidate who looks good on paper override serious doubts about alignment.  
**Why it works.** Onboarding can't compensate for poor hiring; a working style that succeeded in one culture can destroy credibility in another, and fit mismatches generally can't be fixed. Group enthusiasm can talk you into a short-term gain that is costly to unwind.  
**How.** Name the fit risk as a conscious trade-off; if neither culture nor person can change, part ways.  
**Limits.** Distinguish real misalignment from your own closed-mindedness; taking a deliberate risk on a different culture can be fine.  
**For a Staff Engineer.** In a hiring debrief, voice doubts about a strong candidate who dismissed code review norms, even if everyone else is excited.  
**Sources.** The First 90 Days ×1; Radical Candor ×1; YouTube: askvinh ×1 · evidence: assertion 1, anecdote 1, first-hand 1 · situations: hiring, firing

> "every single time when we had those real serious question marks around say call it a lineman or cultural fit yeah or personality fit or whatever it was yeah it always ended up pear-shaped at some point" — YouTube: askvinh, RGfaB8gAFeo [41:28]

### D10.268 Vet leadership hires for fit and attitude · `standard`

**Rule.** For leadership hires, check references thoroughly and weight culture, process fit and attitude above domain expertise.  
**Why it works.** Even friendly references reveal how people succeed and fail; managers create subcultures; leads' success becomes yours, so optimism, conflict resolution and reliability matter.  
**How.** Always do reference checks; probe culture fit; recruit subleads for attitude.  
**Limits.** Sometimes changing culture is the goal, usually at the cost of attrition.  
**For a Staff Engineer.** When picking subleads for a big project, weigh communication and reliability as heavily as technical judgment.  
**Sources.** The Manager's Path ×2; The Staff Engineer's Path ×1 · evidence: assertion 1, first-hand 1, anecdote 1 · situations: hiring

> "It’s easier to gain access to industry information than it is to retrain someone who doesn’t know how to work in your culture." — The Manager's Path, Managing Experienced Managers

### D10.269 Don't clone yourself when building a team · `standard`

**Rule.** Keep people with different styles and a mix of levels instead of hiring people like you or only seniors.  
**Why it works.** Conflicting opinions are irritating but check your blind spots; juniors bring energy and questions; all-senior teams tend toward infighting.  
**How.** Deliberately hire for difference and include entry-level roles.  
**Limits.** Fully remote teams make onboarding juniors harder.  
**For a Staff Engineer.** Argue for a junior slot on your team and keep the reviewer who always disagrees with you.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: first-hand 2 · situations: hiring

> "even good managers tend to hire themselves" — YouTube: ALifeEngineered, Gf0pR4_bv-o [25:19]

### D10.270 Ramp newcomers with structured early work · `standard`

**Rule.** Give new people clear, low-ambiguity first work and a realistic 30/60/90-day plan, with set introductions and question time, co-created more the more senior they are.  
**Why it works.** Newcomers lack shared experience and are judged by early visible contribution; low-ambiguity work builds trust before complex multi-boss work. Clear early milestones show whether they're learning the right things and expose mishires quickly.  
**How.** Write the plan together and check milestones; assign a well-scoped first project; schedule daily Q&A and structured stakeholder meetings for senior hires.  
**Limits.** A senior hire with no questions or not up to speed in about thirty days is likely the wrong hire.  
**For a Staff Engineer.** When a new Staff peer joins your area, hand them a contained first problem and a list of people to meet, not the gnarliest cross-org mess.  
**Sources.** The Manager's Path ×1; The First 90 Days ×1; The Hard Thing About Hard Things ×1; High Output Management ×1 · evidence: assertion 3, first-hand 1 · situations: new-role, hiring

> "Having a clear set of expected goals for your new hires that you believe is achievable in the first 90 days will help you catch mishires quickly" — The Manager's Path, Create a 30/60/90-Day Plan

### D10.271 Make it safe for newcomers to ask and learn · `standard`

**Rule.** Build familiarity so asking questions and admitting ignorance is normal, and take extra care to make a new joiner's first reviews a good experience while holding the same bar.  
**Why it works.** Strangers hesitate to ask clarifying questions or disagree, so misunderstandings stay hidden; new people don't know unwritten conventions, and explanation and celebration early build confidence and belonging.  
**How.** Explain conventions in early code reviews, celebrate first contributions, and create informal contact between team members.  
**Limits.** Fully asynchronous, non-overlapping teams struggle to build this trust.  
**For a Staff Engineer.** When reviewing a new engineer's first design doc, explain the unwritten conventions instead of just requesting changes.  
**Sources.** The Staff Engineer's Path ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 2 · situations: giving-feedback, design-review

> "Aim to get to a place where it’s normal for your team to ask questions and admit what they don’t know." — The Staff Engineer's Path, Talking to each other

### D10.272 Assess an inherited team explicitly · `standard`

**Rule.** Make your criteria for judging people explicit, test judgment directly, and make only high-priority personnel calls once confident.  
**Why it works.** Explicit weighting exposes blind spots; judgment shows in predictions; too much change sinks performance and B-players are tolerable only in non-critical seats; provisional categories force decisions without locking in.  
**How.** Name the threshold criterion; ask for committed predictions and probe reasoning; categorize at 90%+ confidence; change critical seats first.  
**For a Staff Engineer.** When you join as Staff on a struggling project, assess each lead's judgment deliberately before recommending changes.  
**Sources.** The First 90 Days ×4 · evidence: assertion 4 · situations: new-role, hiring

> "Now identify one of these criteria as your *threshold issue*, meaning that if a person does not meet a basic threshold on that dimension, nothing else matters." — The First 90 Days, Establish Your Evaluative Criteria

### D10.273 Hire for character and mission fit · `niche`

**Rule.** When building a team, screen for character first, then competence, then chemistry, and favour people already connected to the mission.  
**Why it works.** Bad character seeps into the team and eventually must be confronted; chemistry prevents high-maintenance friction. Mission-aligned people need less management because you can trust their intentions.  
**How.** Treat bad character as a deal-breaker regardless of skill; probe for genuine connection to the mission.  
**Limits.** Aligned people still need guidance, management and structure.  
**For a Staff Engineer.** In hiring loops, flag a brilliant candidate who dismissed the interviewer's questions; character problems cost the team more than skill gains.  
**Sources.** YouTube: alexanderlyon ×1; YouTube: askvinh ×1 · evidence: assertion 1, first-hand 1 · situations: hiring

> "the first one is character second one competence last one chemistry and he says look if you don't have people with great character for him that's a deal-breaker" — YouTube: alexanderlyon, K7RzA9VhU9w [01:00]

### D10.274 Hire for the next 12–24 months · `niche`

**Rule.** Hire for your specific context over the next one to two years, and treat leadership roles as new jobs after several-fold growth.  
**Why it works.** Someone great at a scale you haven't reached gets rejected before showing value; running a 200-person org differs from a 25-person team.  
**How.** Spec roles for near-term context; ask incumbents to requalify after big growth.  
**Limits.** If genuinely ready to grow very fast, an experienced fast-growth hire can make sense.  
**For a Staff Engineer.** Push back on hiring a 'big company architect' for a 20-person platform team.  
**Sources.** The Hard Thing About Hard Things ×2 · evidence: assertion 2 · situations: hiring

> "There is only a great head of sales for your company for the next twelve to twenty-four months." — The Hard Thing About Hard Things, PREPARING TO FIRE AN EXECUTIVE / STEP 1: ROOT CAUSE ANALYSIS

### D10.275 Treat hiring problems as system problems · `niche`

**Rule.** Root-cause failed hires, unkind interviewers and funnel changes in your process before blaming individuals.  
**Why it works.** Screening filters skill, so failures come from ill-defined roles or hiring for scale too soon; unkind interviewers are usually overloaded; funnel metrics reveal morale and interviewer issues.  
**How.** Do a postmortem on failed hires; fix interviewer load; measure each funnel stage.  
**Limits.** When a company multiplies in size the role itself changes; funnel data is often poor.  
**For a Staff Engineer.** If interview feedback from your team turns harsh, look at how many interviews each engineer is doing.  
**Sources.** An Elegant Puzzle ×2; The Hard Thing About Hard Things ×1 · evidence: first-hand 3 · situations: hiring, incident-postmortem

> "the correct way to view an executive firing is as an interview/integration process system failure." — The Hard Thing About Hard Things, PREPARING TO FIRE AN EXECUTIVE / STEP 1: ROOT CAUSE ANALYSIS

### D10.276 Hold experts to a high bar you've learned · `niche`

**Rule.** Hold experts to a high explicit standard, learning what great looks like from top practitioners.  
**Why it works.** Without knowing what good is you accept a low bar because the expert is better than you.  
**How.** Talk to top practitioners; set explicit expectations.  
**For a Staff Engineer.** When evaluating a security or data specialist outside your expertise, consult the best in that field.  
**Sources.** The Hard Thing About Hard Things ×1 · evidence: first-hand 1 · situations: hiring

> "Once you determine a high yet achievable performance bar, hold your executive to that high standard even if you have no idea how they might achieve it." — The Hard Thing About Hard Things, ONCE THEY ARRIVE

### D10.277 Use newcomers' fresh eyes, carefully · `niche`

**Rule.** Collect new hires' observations and have them fix onboarding docs, but weigh them against missing context.  
**Why it works.** Unspoken rules become invisible to insiders; newcomers see normalized problems but lack context, and their criticism can make the team feel attacked.  
**How.** Ask each new hire to update docs with what surprised them; gather 90-day observations privately.  
**Limits.** Newcomers criticizing processes in a way that attacks the team.  
**For a Staff Engineer.** Ask your newest teammate what confused them about the architecture docs and have them fix it.  
**Sources.** The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×1; The Manager's Path ×1 · evidence: assertion 2 · situations: new-role

> "Unspoken rules don’t just make it harder for new people to join, they can also make it harder for you to do your job well. So take full advantage of this gift of fresh perspective." — The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change, Mentoring a New Hire

### D10.278 Run internships as a talent pipeline · `niche`

**Rule.** Give interns a specific, relevant, non-urgent project sized to half their stay with a final presentation, and treat the program as talent attraction.  
**Why it works.** Without a clear project interns are lost; slack absorbs training; a final presentation gives exposure. Students far from graduation rarely convert.  
**How.** Prepare setup for day one; plan the end presentation; hire students graduating next year.  
**For a Staff Engineer.** If you host an intern, scope a real but non-critical project and help them demo it.  
**Sources.** The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×2 · evidence: assertion 2 · situations: hiring

> "So if he’ll be there for 10 weeks, give him a project you think would probably take a new hire about 5 weeks." — The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change, Ask the CTO: Mentoring a Summer Intern
