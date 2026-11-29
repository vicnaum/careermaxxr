# D8 — Staff+ leverage, influence without authority and technical direction

For a Staff Engineer, this domain is the core of the job: getting large technical outcomes to happen through people you don't manage. Past senior level your own output stops being the measure; what counts is whether teams align on a direction, whether good decisions get made and recorded, whether cross-team work actually finishes, and whether the engineers around you grow. Almost none of that comes with formal authority, so it runs on relationships, credibility, clear writing and judgment about where to spend limited time.

A few big ideas organise the canon. First, leverage: choose the few problems that need someone at your level, finish them, and make yourself unnecessary everywhere else. Second, influence is earned before it is spent: relationships built before you need them, trust from reliable small deliveries, being easy to work with, and visibly living the standards you want copied (remembering that your casual remarks land as instructions). Third, decisions need structure: say who decides and how before debating, push decisions to whoever holds the facts with one accountable owner, size debate to reversibility, decide when it's good enough, then commit. Fourth, direction must be written, explained by its 'why', pre-wired with key people, backed by a sponsor and staffed, or it doesn't exist. Fifth, start from the real problem and the business goal, not the requested solution.

The sources pull in a few directions. Consensus-minded sources (Crucial Conversations, alexanderlyon) favour broad involvement and consensus on big calls, while others (An Elegant Puzzle, The Hard Thing About Hard Things, High Output Management) warn that committees drift to safe, incremental answers and want one informed owner to decide; the reconciliation is broad input with explicit decision rights and a named owner, with consensus reserved for decisions everyone must actively carry. The 48 Laws advises showing only finished work and reading what leaders want to hear, while most engineering sources say share rough work early and tell leaders what you actually think; for a Staff engineer, early sharing with readiness labels and candid-but-request-framed pushback is the default, with tact about timing. Sources also disagree on stretch delegation versus matching people's strengths, bold versus merely achievable targets, and whether being liked or being effective with peers matters more; choose by the stakes and the trust already in place.

Defence-awareness matters too: several entries (dominance contests, promotion-driven complexity, fake urgency, gatekeeping) are there to help you recognise unhealthy dynamics rather than to imitate them.

## 1. What the Staff role is: leverage through others

_Past senior, the job is multiplying impact through people you don't manage: choosing Staff-worthy problems, owning what falls between teams, and acting without waiting for permission._

### D8.001 Past senior, impact runs through influence, not authority · `core`

**Rule.** Beyond senior level, growth comes from multiplying impact through people you don't manage; expect the role to run on persuasion and alliances rather than positional authority, and to be ambiguous.  
**Why it works.** One person's output has a hard ceiling and higher levels are judged on scope of influence. A great system has no impact until others agree and adopt it, so influence is the bottleneck. At higher levels issues are ambiguous, data can't settle them, and outcomes depend on alliances and trust. Skills that worked with direct reports fail with people you don't control, and those who expect authority get frustrated. People route around brilliant engineers who are exhausting to work with.  
**How.** Expect much of the job to be finding the right problems, selling ideas and driving adoption by other teams. Build relationships and alliances, explain ideas clearly, and accept uncertainty as part of the job. Aim to make the people you talk with better rather than proving you're right.  
**Limits.** Doing it only to prove you can may leave you in a job you don't want.  
**For a Staff Engineer.** Your promo case at Staff is the three teams that adopted your design pattern, not the service you wrote; a new Staff engineer can't order teams onto a platform, so the work is building the case and the coalition.  
**Sources.** YouTube: ALifeEngineered ×7; The First 90 Days ×2; The Manager's Path ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 7, anecdote 3, assertion 1 · situations: promo-case, cross-team-alignment, new-role

> "For every project there’s the period where you have the idea and you’re selling it to people, trying to convince them that it is the right approach." — The Manager's Path, Real Life of a Senior Individual Contributor

### D8.002 Past the technical bar, people and leadership skills differentiate · `core`

**Rule.** Treat technical skill as the baseline: at Staff and above, communication, influence, relationships and reaching beyond your lane matter as much as technical depth.  
**Why it works.** Technical ability can be hired; combined with the ability to express ideas and lead it is scarce. Past a competence threshold decision-makers can't distinguish coding quality but notice who connects work to goals, explains trade-offs and makes partners look good. From senior level up the bottleneck shifts to communication, reputation and growing others; Staff engineers with leadership gaps get labelled expensive to involve and sidelined. Part of the value is stepping outside your lane in a crisis and considering long-term impact.  
**How.** Deliberately build communication, explaining trade-offs to stakeholders, managing up and reputation; help peers like PMs succeed. Help wherever needed in a crisis and think about recurrence and maintainability, not just the fix. Don't rely on 'I get my work done'.  
**Limits.** Technical depth still matters: in deeply technical forums non-technical leaders get destroyed.  
**For a Staff Engineer.** At Staff the promo case rests on how you moved decisions across teams; during an incident outside your area, jump in to coordinate and afterwards drive the fix that prevents recurrence.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2; YouTube: theseriouscto ×2; YouTube: ALifeEngineered ×2; How to Win Friends and Influence People (updated 2022) ×1; YouTube: askvinh ×1; YouTube: alexanderlyon ×1; The Staff Engineer's Path ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 6, first-hand 4, research 1 · situations: promo-case, cross-team-alignment, incident-postmortem

> "But he understood how the feature tied to quarterly OKRs. He explained trade-offs to stakeholders. He made PMs look good." — YouTube: theseriouscto, eQ9oV2ARyh0 [04:03]

### D8.003 Act on unowned problems without waiting for permission or a title · `core`

**Rule.** When you see a need nobody owns, take ownership and fix it, without waiting for a title, a promised reward or permission, and persist through pushback.  
**Why it works.** People notice whoever solves visible problems and start treating them as a leader; most people wait for the manager while the manager waits for someone to step up. Waiting for requests makes people ask what you do, and blame-proofing or complaining signals a follower. Drive is noticed slowly, and persistence past excuses is what gets entrenched problems fixed. When a leader visibly fixes small annoyances, people copy the behaviour.  
**How.** Claim problems nobody owns, small or large; launch initiatives yourself, set goals for the group, coach peers and facilitate consensus. In a crisis, own the fix instead of defending yourself, and pair every complaint with a proposed fix.  
**Limits.** Drive can harden into stubbornness; pair it with adaptability. People who believe doing their job very well will get them promoted skip this and stall.  
**For a Staff Engineer.** During an outage, take the incident-commander role instead of proving your service wasn't at fault; organizing the fix for a flaky shared CI nobody owns is exactly the evidence a Staff promo case needs.  
**Sources.** YouTube: alexanderlyon ×9; YouTube: theseriouscto ×2; Radical Candor ×1; The Hard Thing About Hard Things ×1 · evidence: first-hand 6, assertion 4, anecdote 3 · situations: incident-postmortem, team-crisis, promo-case, new-role

> "leaders don't wait for permission they don't wait to be promoted they see a fire they grab the hose they own the outcome" — YouTube: theseriouscto, gL7dmZDEIXo [02:03]

### D8.004 Choose scope and problems that need a Staff engineer · `core`

**Rule.** Agree a defined scope, focus on the highest-leverage duties, and regularly check that your current work actually needs someone at Staff level; if you can't explain why, you're probably on the wrong thing.  
**Why it works.** Staff time is expensive leverage. With too broad a scope everything is your problem: side quests, no story, a bottleneck. A senior person on mid-level work leaves senior problems unsolved, and an extra leader can slow a well-staffed project. Concentration builds knowledge and relationships faster. Overloaded teams say no to off-roadmap work; underallocated orgs spawn competing stalled projects.  
**How.** For each project ask what would go wrong without Staff involvement and hand off what doesn't need you. If scope is too broad, pick one area and solve problems completely; focus on the 5-10% of duties with most leverage; avoid projects already full of senior leaders. In overworked orgs pick work that frees time and needs few commitments; in idle ones back one project and rally others to it.  
**For a Staff Engineer.** In your scope conversation with your manager, name the one area you'll own end to end this half; if you're spending weeks on a feature a Senior could own, hand it over and pick up the cross-team problem nobody is driving.  
**Sources.** The Staff Engineer's Path ×4; Power: Why Some People Have It and Others Don't ×1 · evidence: assertion 4, anecdote 1 · situations: 1on1-manager, promo-case, saying-no

> "Better to choose an area, build influence, and have some successes there. Devote your time to solving some problems entirely." — The Staff Engineer's Path, A scope too broad

### D8.005 Optimize for leverage, not throughput · `core`

**Rule.** Raise your output by changing which work you do, concentrating on the few high-leverage activities, rather than doing the same work faster, alone or for more hours.  
**Why it works.** Output is the sum of each activity times its leverage, so speeding up low-leverage work matters less than choosing the one to three activities that multiply results. Execution volume isn't leverage; leverage is people asking your opinion before deciding, controlling your focus and shaping direction. Aligning many people multiplies impact far beyond your own output, while working alone stalls once your momentum runs out. Knowing evaluation criteria and where decisions are made aims effort.  
**How.** Audit your activity mix and move time to high-leverage work. Say no on purpose, let some fires burn, learn how you're evaluated, show up where decisions are made, and build skills (like automation) that multiply each hour. Use others' skills instead of making shared work a solo mission; treat scaling through alignment as a slow ground war. Keep an exit plan for resilience through reorgs.  
**Limits.** Taking credit for others' work when your position isn't secure looks like pushing people out. Some people can sustain very long hours; that is a skill, just not leverage.  
**For a Staff Engineer.** A week spent fixing bugs a team could fix wastes leverage; the same week aligning three teams on an architecture direction, or getting into the planning meeting where priorities are set, changes hundreds of engineers' work.  
**Sources.** High Output Management ×2; YouTube: theseriouscto ×2; Staff Engineer: Leadership Beyond the Management Track ×1; The 48 Laws of Power ×1; YouTube: NewelOfKnowledge ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 4, assertion 2, anecdote 2 · situations: cross-team-alignment, saying-no, promo-case

> "select from the many activities of seemingly comparable significance the one or two or three that provide leverage well beyond the others and concentrate on them." — High Output Management, Leverage of Managerial Activity

### D8.006 Leadership is the job, not an add-on · `standard`

**Rule.** Treat technical leadership work as your main job: make it formally part of your role, and code only off the critical path.  
**Why it works.** A lead's value comes from aligning people and moving work forward; retreating into code leaves a vacuum others fill. Leads' meeting-heavy time makes them bottlenecks on critical-path code, and familiar coding is a tempting escape from harder design or organizational work. Big-picture work can't be done on top of a full coding load; if judged only on code it goes undone.  
**How.** Get strategy, design review and standards recognized as part of your job. Choose deliberately which role you'll be weaker at. Pick coding tasks nobody waits on.  
**For a Staff Engineer.** Agree with your manager that the cross-team design work counts in your review, and stop taking critical-path tickets you'll block during meeting-heavy weeks.  
**Sources.** The Manager's Path ×2; The Staff Engineer's Path ×2 · evidence: anecdote 2, first-hand 1, assertion 1 · situations: 1on1-manager, promo-case, scope-negotiation

> "This kind of technical leadership needs to be part of the job description of the person doing it." — The Staff Engineer's Path, Why Do We Need Engineers Who Are a Good Influence?

### D8.007 If someone should do something, it's you · `standard`

**Rule.** As Staff, expect the job to be largely people work (reconciling priorities, clearing up miscommunication) and assume that when 'someone should do something', that someone is you.  
**Why it works.** Staff engineers work in a system of technology and people, with biggest impact from influencing both; as peers of managers they're expected to be the grown-ups, and if everyone waits, nothing happens.  
**How.** Get comfortable talking a lot; step in on unowned problems.  
**For a Staff Engineer.** When a cross-team incident review ends with no owner for the follow-up, volunteer to drive it.  
**Sources.** The Staff Engineer's Path ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 1, first-hand 1 · situations: cross-team-alignment, incident-postmortem, new-role

> "Whenever there’s a feeling of “someone should do something here,” there’s a reasonable chance that the someone is you." — The Staff Engineer's Path, You’re Not a Manager, but You Are a Leader

### D8.008 Bring solutions, and offer to own them · `standard`

**Rule.** When you raise a problem, bring concrete proposed steps and volunteer to help implement them, instead of only critiquing or complaining.  
**Why it works.** Many people only point out flaws or complain; the person who proposes an actionable solution is seen as the leader, and when others follow your plan it reads as leadership. Complainers are rarely seen as future leaders and tend to lose influence. Telling others what to do without owning it undercuts you.  
**How.** Spend roughly 20% of a problem discussion on analysis and 80% on solutions. After naming problems, steer toward options. Break your proposal into concrete steps and offer to lead it.  
**Limits.** Communication skills are no substitute for competence in your actual job. A pattern of indecision undercuts you.  
**For a Staff Engineer.** Instead of flagging 'deploys are too slow' in the retro, bring a three-step plan to cut build time and offer to drive the first step.  
**Sources.** YouTube: alexanderlyon ×7 · evidence: first-hand 3, assertion 3, anecdote 1 · situations: meeting-facilitation, 1on1-manager, incident-postmortem

> "when you suggest Solutions be ready to break those Solutions down into a few action steps that demonstrates that you thought carefully about the solution" — YouTube: alexanderlyon, NvT4ZYQIk5k [00:00]

### D8.009 Own the problems and outcomes that fall between teams · `standard`

**Rule.** Treat problems that fall between team boundaries, including culture gaps, as yours, and on cross-team work own the whole outcome rather than your slice.  
**Why it works.** Team boundaries leave some work owned by nobody and some by two teams, and information gets lost between teams; issues like onboarding or isolation have no formal owner, so nobody fixes them unless someone with broad scope steps up. Someone who sees the whole system catches dropped work, mediates conflicts and judges proposals with full context.  
**How.** Scope yourself to a whole system or problem domain; look for unowned cross-team issues, take them on explicitly, and track the gaps between teams.  
**For a Staff Engineer.** Be accountable for end-to-end checkout latency, not just your service's slice; if onboarding across three teams is broken and nobody owns it, claim it.  
**Sources.** The Staff Engineer's Path ×2; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 2, assertion 1 · situations: cross-team-alignment, scope-negotiation

> "I think a key responsibility of Staff-plus is a willingness to own all of the things that contribute to (or block) engineering output, which includes both technical strategy and culture." — Staff Engineer: Leadership Beyond the Management Track, Dan Na - Where do you feel most impactful as a Staff-plus engineer?

### D8.010 Do the important work that won't happen without you · `standard`

**Rule.** When you can't do everything, prioritize work essential to long-term success that nobody else will do, including critical but unglamorous work, and only take on things whose strategic importance you can explain.  
**Why it works.** As scope grows, important work exceeds capacity and every choice has high opportunity cost. Work you're merely faster at can be done by others, while work at the intersection of your strengths and what you care about has no substitute. Important work is often invisible and grungy; owning it makes you costly to lose and builds goodwill.  
**How.** Sort your list by 'would this happen if I didn't do it?' and protect those items, accepting lower quality on routine work. Before taking work, articulate why it matters strategically; volunteer for essential grunt work.  
**Limits.** Unglamorous work may make promotion harder even though you'll be considered safe.  
**For a Staff Engineer.** Hand off the tickets you'd just do faster and spend the time on the migration strategy nobody else is positioned to drive; owning the neglected deploy system is worth it if you can explain how it unblocks every team.  
**Tensions.** YouTube: ALifeEngineered notes such work may hinder promotion; The Staff Engineer's Path argues important invisible work is the job.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; An Elegant Puzzle ×1; The Staff Engineer's Path ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 2, first-hand 2 · situations: scope-negotiation, promo-case

> "Whatever it is, things that simply won’t happen if you don’t do them are your biggest opportunity to work on something that matters" — Staff Engineer: Leadership Beyond the Management Track, What only you can

### D8.011 Judge yourself by the output you influence · `standard`

**Rule.** Measure your contribution by the output of the teams you lead or influence, not by your own activity or knowledge.  
**Why it works.** Business results come from teams; expertise kept in one head has near-zero leverage. An individual contributor who supplies key know-how to other groups is effectively a manager.  
**How.** Ask what changed in other teams' output because of your work; move expertise into others' work.  
**For a Staff Engineer.** In your promo packet, show the three teams whose latency dropped after adopting your caching library, not the lines of code you wrote.  
**Sources.** High Output Management ×2 · evidence: assertion 1, first-hand 1 · situations: promo-case, 1on1-manager

> "individual contributors who gather and disseminate know-how and information should also be seen as middle managers, because they exert great power within the organization." — High Output Management, What Is a Manager’s Output?

### D8.012 Extend your reach through cross-org forums and others' design docs · `standard`

**Rule.** Multiply your expertise by joining cross-org coordinating groups and contributing to other teams' design docs and RFCs.  
**Why it works.** In your own team your knowledge affects one unit; on a coordinating plane it shapes every team doing similar work. Useful input on another team's plan builds a relationship around real work and teaches you how they operate.  
**How.** Join architecture or standards groups; regularly read other teams' RFCs and comment where your expertise helps.  
**Limits.** These roles all compete for your time.  
**For a Staff Engineer.** Reviewing two other teams' RFCs a month builds the network and credibility you'll need when your own cross-team proposal comes up.  
**Sources.** High Output Management ×1; The Software Engineer's Guidebook ×1 · evidence: first-hand 2 · situations: design-review, cross-team-alignment, networking

> "So we see that the existence of such groups is a way for managers, especially know-how managers, to increase their leverage." — High Output Management, Another Wrinkle: The Two-Plane Organization

### D8.013 Grow by taking on scope, not team size or title · `standard`

**Rule.** To grow past senior, take on cross-cutting, hard projects and learn to create and scope projects for others rather than only finishing assigned ones.  
**Why it works.** Team size and titles are inflationary and zero-sum, but organisations always need owners for hard cross-cutting work. Promotions argue for bigger scope; more volume of the same kind of work doesn't widen it, while the next level creates the projects that get handed to others.  
**How.** Learn how projects get scoped upstream; volunteer to own initiatives that span teams; shape work for others.  
**For a Staff Engineer.** Instead of asking for reports, take ownership of a multi-team reliability initiative and write its project breakdown for the teams that execute it.  
**Sources.** An Elegant Puzzle ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 1, assertion 1 · situations: promo-case, cross-team-alignment

> "Project-managing an initiative working with 50 engineering managers is a far better learning opportunity than managing an organization of 50, and it builds the same skills." — An Elegant Puzzle, 4.7 Finding managerial scope

### D8.014 Propose your own high-impact scope · `standard`

**Rule.** Find high-impact work and propose it, or a new role, to your manager instead of waiting to be assigned.  
**Why it works.** At Staff+ nobody hands you a backlog of high-impact work; framing your strengths around value to the company makes it a shared design problem, and a working thing proves you more convincingly than a pitch.  
**How.** Tell your manager what you think is important and what you're good at; ask where you can add most value; build something real in the space you want.  
**Limits.** The company may not need the role, and the path depends on privilege and risk appetite (The Staff Engineer's Path).  
**For a Staff Engineer.** Write a one-pager on the platform gap you see, prototype the fix, and ask your manager to make it your next charter.  
**Sources.** The Staff Engineer's Path ×2; YouTube: ALifeEngineered ×1 · evidence: assertion 1, anecdote 1, first-hand 1 · situations: 1on1-manager, new-role, written-proposal

> "At staff+ levels, your manager should be bringing you information and sharing context, but *you* should be telling *them* what’s important just as much as the other way around." — The Staff Engineer's Path, You Aim to Be Autonomous

### D8.015 Own your domain and show up with a point of view · `standard`

**Rule.** Act as an owner: manage your domain without waiting for mandates, formalize your lead role, push the status quo, and bring a view.  
**Why it works.** Experts who are information nodes shape others' work as much as managers. Authority you don't claim and others don't recognize does not exist. Owners with a view stand out where timidity is the default, and breakthrough contributors are dissatisfied with 'this is how it is'.  
**How.** Apply good practices locally without waiting. Make your lead role explicit and known. Weigh in with a perspective.  
**Limits.** Not being outspoken to an unhelpful degree; stay within the rules.  
**For a Staff Engineer.** Never run a cross-team project as 'unofficial lead'; get your manager to announce your role in the kickoff.  
**Sources.** YouTube: ALifeEngineered ×2; High Output Management ×1; The Staff Engineer's Path ×1 · evidence: assertion 2, first-hand 2 · situations: cross-team-alignment, meeting-facilitation

> "if you’re the lead and nobody else knows you are, you’re not the lead." — The Staff Engineer's Path, Clarify roles

### D8.016 Hold distinctive, well-grounded opinions about direction · `standard`

**Rule.** Be opinionated about where the team should go, with good and distinctive opinions, so you set direction and ideas can be tied to you.  
**Why it works.** Senior roles are leadership without authority; executing well and running standups is management, while seniors are distinguished by setting direction. Influence is your presence in the room when you're not there; if you think like everyone else, nobody can credit the ideas to you.  
**How.** Challenge how others frame the problem; state a clear direction and rally the team to it.  
**For a Staff Engineer.** In planning, propose a specific architectural direction that reframes the debate, rather than adding a slightly different version of the consensus.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: assertion 2 · situations: design-review, cross-team-alignment

> "I do think it's important to be not just opinionated, but opinionated in a different way where you're sort of attacking the frame of how everybody else is thinking about it." — YouTube: ALifeEngineered, _ToZs0OVAUs [32:22]

### D8.017 Find the one high-leverage point and act early · `standard`

**Rule.** Look for the single point where a small action unlocks a lot, and act early when leverage is highest, including on estimates that set direction.  
**Why it works.** Senior impact is measured in outcomes, not volume; untangling one blocking dependency can outweigh a year of work. Setup work done up front helps everyone who follows; scrambling later has little leverage. Early estimates become the roadmap, so whoever writes them shapes scope and architecture.  
**How.** In messy problems, ask what single change unblocks the most. Do setup work in advance and act immediately on time-critical issues. Volunteer for early estimation and planning.  
**For a Staff Engineer.** Writing the first rough estimate for a new initiative quietly lets a Staff engineer set its architecture before anyone else engages.  
**Sources.** YouTube: ALifeEngineered ×2; High Output Management ×1 · evidence: first-hand 2, anecdote 1 · situations: scope-negotiation, written-proposal

> "when you're the one giving the engineering estimates, you get to make the assumptions and come up with the initial tech direction." — YouTube: ALifeEngineered, e2hf--WnJ-Y [09:03]

### D8.018 Own outcomes you guide, but not unauthorized calls · `standard`

**Rule.** Act as if you own the outcomes of decisions you influence, but don't take ownership of business trade-offs leadership hasn't authorized you to make.  
**Why it works.** Leaders without formal authority are still judged on how guided decisions turn out. But seniority can't resolve conflicting business incentives; owning such a call without authority means absorbing consequences you can't control.  
**How.** Drive technical outcomes as an owner; for business trade-offs, structure the options and risks and hand the call to the authorized decider.  
**For a Staff Engineer.** Own the reliability of the migration, but when it forces a choice between a launch date and a customer commitment, lay out the options for your VP rather than choosing.  
**Tensions.** The Manager's Path (The Manager's Path) says to act as owner of decisions you only guide; YouTube: theseriouscto warns not to own decisions you lack authority for.  
**Sources.** The Manager's Path ×1; YouTube: theseriouscto ×1 · evidence: assertion 2 · situations: decision-request, scope-negotiation, exec-update

> "The nature of leadership is that, while you may only have the authority to guide decisions rather than dictate them, you’ll still be judged by how well those decisions turn out." — The Manager's Path, How to Drive Good Decisions

### D8.019 Know your Staff archetype and your peers' · `standard`

**Rule.** Identify which Staff archetype you and each peer fit (tech lead, architect, solver, right hand), choose yours by energy and what the company has, and expect reporting lines to follow it.  
**Why it works.** Each archetype has a different scope, rhythm and source of authority; reporting position decides scope, information access and borrowed authority.  
**How.** Name your archetype; adapt collaboration with peers by theirs; check your reporting line fits it.  
**Limits.** Few organizations fully align reporting with archetypes.  
**For a Staff Engineer.** If you're acting as a right hand to the VP but reporting to a line manager, raise the mismatch since it limits your information access.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2; The Software Engineer's Guidebook ×1 · evidence: first-hand 2, assertion 1 · situations: new-role, 1on1-manager

> "As you think about which of these archetypes would fit you, start by reflecting on the kinds of work that energize you, and then consider which roles are available within your company." — Staff Engineer: Leadership Beyond the Management Track, Which is right for you?

### D8.020 New to Staff: expand gradually, stay gracious · `standard`

**Rule.** When new to Staff, keep doing what got you promoted and expand gradually; if you're left out of rooms, don't complain; if stuck in bad work, tell your manager plainly.  
**Why it works.** Taking on every org problem at once leads to exhaustion and cynicism. Orgs are still figuring out what Staff is for, and grumbling undermines perceived leadership. Staff engineers are expensive to replace, so good managers act when told specifically.  
**How.** Pick a few problems; stay friendly and keep doing good work; be clear and specific with your manager about what's wrong.  
**Limits.** If the team's needs and yours no longer align, you may have to move to grow.  
**For a Staff Engineer.** In your first months as Staff, don't launch five initiatives; if you're excluded from planning, keep shipping and raise it calmly in 1:1.  
**Sources.** The Staff Engineer's Path ×2; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 2, first-hand 1 · situations: new-role, 1on1-manager

> "Don’t think you’re going to solve ALL of the Engineering department’s problems; from what I’ve seen, it’ll get exhausting and you’ll get jaded pretty quickly." — Staff Engineer: Leadership Beyond the Management Track, Ras Kasa Williams - Staff Engineer at Mailchimp / What about a piece of advice for someone who has just started as a Staff engineer?

### D8.021 Give and ask for problem spaces, not tasks · `niche`

**Rule.** Give or ask for unrefined problem spaces rather than tightly scoped tasks.  
**Why it works.** Choosing the right problem is as impactful as solving it; Staff engineers often have better technical context than their managers, so precise scoping wastes their judgment.  
**How.** Ask your manager for the problem, not the solution.  
**For a Staff Engineer.** Ask for 'reduce on-call load' rather than 'build alert dedup'.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 1 · situations: 1on1-manager

> "Picking precisely the right problem creates at least as much impact as finding precisely the right solution, and is only possible when you create space." — Staff Engineer: Leadership Beyond the Management Track, Managing Staff-plus engineers

### D8.022 When your project runs without you, find the next step change · `niche`

**Rule.** If your project would continue the same without you, treat it as a signal to reinvent the work or move on, not to coast.  
**Why it works.** If you add no marginal value, you're not adding value; the scope that justifies the next level comes from creating step changes.  
**How.** Ask what would take this to a new level; otherwise move to more useful work.  
**For a Staff Engineer.** Once the service you led is stable and staffed, propose the next-generation design or pick up a new org problem.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: first-hand 2 · situations: promo-case

> "When things are going very smoothly, and you feel like, oh, it will just keep going whether I'm here or not, then I'm not adding value, right? Then why am I here?" — YouTube: ALifeEngineered, tvHMMIDMnHE [00:00]

### D8.023 Seek cross-team and coordination stints · `niche`

**Rule.** Seek cross-functional projects or a program-coordination stint, framing it as helping your team.  
**Why it works.** Cross-team work is the fastest route to business understanding and network. Herding leaders teaches delivery and stakeholder skills. Team-first framing avoids looking ambitious.  
**How.** Ask your manager framing it as team execution; return with the extra skills.  
**Limits.** How much personal ambition to share depends on trust with your manager.  
**For a Staff Engineer.** Volunteering to coordinate the cross-org launch builds the network your promo packet needs.  
**Sources.** The Software Engineer's Guidebook ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 1, first-hand 1 · situations: 1on1-manager, promo-case

> "Tell them your goal is to help the company and your team to execute better, meaning you put team projects first, and that if there are cross-team initiatives your team can help with, you’d be thrilled to." — The Software Engineer's Guidebook, Work on cross-functional projects

### D8.024 Set your own direction when feedback dries up · `niche`

**Rule.** As scope grows and feedback fades, set your own direction, keep a backlog of long-term projects, find outside coaching and peers, and redefine what success feels like.  
**Why it works.** Muted feedback is a symptom of success in larger roles; leaving recreates it. An executive boss evaluates rather than coaches. Staff work has slow, conflict-heavy feedback loops compared with product teams. Without discretionary projects, free time goes to meddling in others' work.  
**How.** Write your own goals. Keep a backlog of discretionary long-term projects. Get an external coach or peer group. Build deliberate ways to stay energised.  
**For a Staff Engineer.** A Staff engineer whose manager rarely gives feedback can join an external Staff+ peer group and track wins against self-set goals.  
**Sources.** An Elegant Puzzle ×1; Staff Engineer: Leadership Beyond the Management Track ×1; The Manager's Path ×1; High Output Management ×1 · evidence: first-hand 2, assertion 2 · situations: new-role, 1on1-manager

> "This is a symptom of success. You have to learn the lesson it’s trying to teach you: How to set your organization’s direction and your own." — An Elegant Puzzle, 4.8.1 Scarce feedback, vague direction

### D8.025 Help growth areas with execution, stable areas with ideas · `niche`

**Rule.** In fast-growing areas contribute execution and resources; in stable areas fresh ideas are the valued currency.  
**Why it works.** Growth areas have a surplus of obvious ideas and little bandwidth; stable areas have exhausted easy iteration.  
**How.** Read the area's stage before offering help; offer hands or ideas accordingly.  
**For a Staff Engineer.** Joining a hypergrowth team, a Staff engineer should ship and unblock rather than circulate architecture proposals.  
**Sources.** An Elegant Puzzle ×1 · evidence: first-hand 1 · situations: new-role, cross-team-alignment

> "What folks in the growth plates need is help reducing and executing the existing backlog of ideas, not adding more ideas that must be evaluated." — An Elegant Puzzle, 4.4.1 In the growth plates

### D8.026 Filter advice by your own scope · `niche`

**Rule.** Filter staff-engineer advice by your own scope and archetype.  
**Why it works.** Staff roles differ; broad-scoped engineers get little from tools built for deep, stable roles.  
**How.** Check whether advice was written for your kind of role.  
**For a Staff Engineer.** A broad-scoped Staff engineer may skip a multi-year vision doc in favour of reacting to org shifts.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 1 · situations: new-role

> "Your job as a Staff-plus Engineer is specific to your team and organization, and it’s important to avoid taking advice that doesn’t apply to your situation." — Staff Engineer: Leadership Beyond the Management Track, Stripe interview (Michelle Bu) / What about advice for someone who has just started as a Staff-plus engineer?

### D8.027 Fix Staff reporting changes fast; distrust org workarounds · `niche`

**Rule.** When changing how Staff roles report, make the change immediately or on a firm timeline, and treat an early 'Office of the CTO' as a possible workaround for a trust problem.  
**Why it works.** Delayed changes force two transitions and bland reviews; such offices are often created to bypass distrust between Staff engineers and management or a CTO who can't delegate.  
**How.** Push for immediate reporting changes or set a firm timeline; treat Staff org infrastructure as a multi-year fix.  
**Limits.** Expecting an immediate permanent fix causes turbulence.  
**For a Staff Engineer.** If you're moved into a new staff group, ask for the manager switch now, not after the next review cycle.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2 · evidence: assertion 2 · situations: new-role, 1on1-manager

> "If you can’t make them immediately, always set a timeline for reporting to the correct manager after a role change. If you don’t have a timeframe to clearly reopen the structure, it’s relatively less likely to happen." — Staff Engineer: Leadership Beyond the Management Track, How should it work?

## 2. Earning influence: relationships, trust and example

_Without authority, influence comes from relationships built before you need them, trust earned in small things, being easy to work with, and visibly living the standards you ask of others._

### D8.028 Build relationships before you need them · `core`

**Rule.** Map the teams connected to yours and start working relationships through regular, no-agenda, preferably live contact before you need anything from them.  
**Why it works.** In large orgs it's unclear who you depend on; prior relationships let you move fast when you need a change or hit conflict. Closeness grows from frequency and proximity of contact more than shared interests, and relationships start with someone making the first move. With people we don't know we invent motives and cast them in our own story; face-to-face or video reveals the person behind emails and PRs.  
**How.** Draw the dependency map and check it with peers. Hold short intro meetings and regular catch-ups with project leads and managers; start remote relationships with a 1:1 video call. Initiate, keep a steady cadence, use light topics and add depth gradually.  
**Limits.** Don't divulge everything at once. Forced fun backfires, and video is a challenging format for some.  
**For a Staff Engineer.** Set a monthly 20-minute catch-up with the tech lead of each upstream team, so the day you need their API changed it's a favour between colleagues and the next conflict gets resolved charitably.  
**Sources.** YouTube: alexanderlyon ×5; The Software Engineer's Guidebook ×4; YouTube: JeffersonFisher ×1; YouTube: NewelOfKnowledge ×1; YouTube: askvinh ×1; An Elegant Puzzle ×1 · evidence: assertion 7, first-hand 5, research 1 · situations: cross-team-alignment, networking, new-role

> "Build a personal connection. The larger an organization, the more that personal connections with other teams matter." — The Software Engineer's Guidebook, 5. WORKING WITH OTHER ENGINEERING TEAMS — Introduce yourself to other teams

### D8.029 Be easy to work with; relationships are working capital · `core`

**Rule.** Be easy to involve and treat people well, and measure success partly by whether people want to work with you; a difficult brilliant engineer is a liability.  
**Why it works.** Personal conflict derails more projects than technical complexity; a difficult engineer lowers others' output, blocks cross-team collaboration and teaches the wrong behaviour. At Staff level impact runs through collaboration, and relationship capital lets you keep asking 'why' without annoying people. Collaborative relationships feel slow to start but finish work without disruption.  
**How.** Prioritize collaboration over winning points; invest in relationships including with non-engineers; rethink your approach if people avoid you. You can lead as an introvert but not as a jerk.  
**For a Staff Engineer.** Teams stop inviting the Staff engineer who wins every review argument; before challenging a PM's roadmap, a history of coffee chats decides whether it lands as help or attack.  
**Tensions.** The Hard Thing About Hard Things (The Hard Thing About Hard Things) says effectiveness with peers matters more than being liked; The Staff Engineer's Path (The Staff Engineer's Path) makes whether people want to work with you the measure of success.  
**Sources.** The Staff Engineer's Path ×2; Staff Engineer: Leadership Beyond the Management Track ×1; The Software Engineer's Guidebook ×1; The Hard Thing About Hard Things ×1 · evidence: assertion 4, first-hand 1 · situations: conflict-with-peer, design-review, networking, cross-team-alignment

> "This approach is powerful because more complex projects get derailed by personal conflict than by technical complexity, and this is a repeatable way to replace tension with partnership." — Staff Engineer: Leadership Beyond the Management Track, How it helps

### D8.030 Build trust capital · `core`

**Rule.** Build trust by reliably delivering, not exaggerating, and owning small mistakes; spend it on bigger bets, and be openly self-critical when wrong.  
**Why it works.** Trust works like a bank account: great ideas without trust don't get backed; responsibility in small things earns trust in big ones.  
**How.** Deliver what's expected first; admit errors openly.  
**Limits.** Proposing big ideas before building trust fails.  
**For a Staff Engineer.** Ship a couple of reliable wins on your new team before proposing the platform rewrite.  
**Sources.** YouTube: ALifeEngineered ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 1, assertion 1 · situations: new-role, written-proposal

> "And trust sort of a currency, social capital, that you have to use wisely." — YouTube: ALifeEngineered, _ToZs0OVAUs [30:21]

### D8.031 You set the culture by what you visibly do · `core`

**Rule.** Engineers copy what senior people actually do, reward and pay attention to, so model the standards you want, hold yourself to them, and keep asking for them until they become norms.  
**Why it works.** Early-career engineers copy the people they want to become; seniority makes your behaviour the implicit norm, so your shortcuts become team habits. Standards seniors ignore aren't enforceable, and what gets promoted defines culture more than written values. Noisy, visible attention from a senior person signals a process matters, and a surprising rule tied to a core value makes people ask why. Until people believe in a practice you push compliance by hand; once anything else seems weird, it sustains itself.  
**How.** Always be the one who asks for tests, monitoring and docs, and model them in your own work; scale it with templates. Visibly review others' work in processes you care about and send weak versions back. Be open about your mistakes and run blameless reviews. For a behaviour change, pick a small, surprising rule tied to a real value rather than a slogan.  
**Limits.** Blameless learning only works if the culture supports it; a rule or perk that conflicts with your actual values is not culture.  
**For a Staff Engineer.** If you rubber-stamp PRs or merge without tests 'just this once', so will everyone; writing the first good postmortems and leaving one thoughtful review comment a week sets the bar more than a policy page.  
**Sources.** The Staff Engineer's Path ×6; YouTube: ALifeEngineered ×2; Staff Engineer: Leadership Beyond the Management Track ×1; The Manager's Path ×1; The Hard Thing About Hard Things ×1; The Software Engineer's Guidebook ×1; High Output Management ×1 · evidence: assertion 8, first-hand 4, anecdote 1 · situations: design-review, incident-postmortem, giving-feedback

> "But engineering norms are set by the behavior of the most respected engineers on the project. No matter what the standards say, if the most senior engineers don’t write tests, you’ll never convince everyone else to do it." — The Staff Engineer's Path, Why Do We Need Engineers Who Are a Good Influence?

### D8.032 Your casual comments land as instructions · `core`

**Rule.** With a senior title, your offhand remarks, half-formed ideas and preference comments are taken as direction, so choose deliberately when and how you weigh in and label speculation as such.  
**Why it works.** People scrutinise those with power, assume you know what you're talking about and seek your approval, so speculation gets less scrutiny and more weight and throwaway remarks can redirect a project. Preference comments pull decisions toward you and take ownership away, and senior people can steer the org toward pet projects.  
**How.** Before commenting, ask 'does this change the outcome?' and skip style comments. Clarify when something is just a thought, or think it through before voicing it. Periodically audit your pet ideas and check whether you're pushing one for yourself or for the org.  
**For a Staff Engineer.** A Staff engineer's passing 'I'd probably use Kafka here' or 'we should rewrite this in Rust' can send a team off planning it; label musings explicitly as non-binding or skip them.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2; Radical Candor ×1; The Staff Engineer's Path ×1; The Manager's Path ×1 · evidence: anecdote 2, assertion 2, first-hand 1 · situations: design-review, cross-team-alignment, meeting-facilitation

> "Often when you’re the boss you might say or do something you expect to be blown off, whereas in fact you’ve moved way further out on the “challenge directly” axis than you had intended to." — Radical Candor, People are listening. Like it or not, you’re under the microscope

### D8.033 Build trust specifically and give it first · `standard`

**Rule.** Treat trust as topic-specific (motive and ability), rebuild it issue by issue, and build it through consistent good faith, giving it first.  
**Why it works.** All-or-nothing trust overweights one failure; the communication a relationship needs is inversely proportional to its trust. People can only prove themselves trustworthy if given the chance, and people comply with requests when they feel generally listened to and seen.  
**How.** Separate 'do they mean well' from 'can they do this'. Invest in regular 1:1 time without prying too fast; extend trust selectively from a base of 'I'll be fine whatever happens'.  
**Limits.** Prying into deeply personal questions too early feels invasive; you needn't trust people you judge unworthy.  
**For a Staff Engineer.** After a peer's team misses a dependency, you can still trust their motive and their design judgment while adding checkpoints on delivery dates.  
**Sources.** Crucial Conversations ×1; The Hard Thing About Hard Things ×1; Radical Candor ×1; YouTube: NewelOfKnowledge ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 4, first-hand 1 · situations: 1on1-manager, cross-team-alignment

> "Deal with trust around the issue, not around the person." — Crucial Conversations, FAILED TRUST

### D8.034 Build influence that outlives your title · `standard`

**Rule.** Lead through relationships and example, because influence goes with you while positional authority stays with the role.  
**Why it works.** Title authority disappears when the role ends and only compels compliance; influence built on connection makes people want to follow. People willingly follow those they identify with and admire, and that comes from inside the follower, not from rewards or threats.  
**How.** As an IC without formal authority, model the behavior you want and invest in relationships; become someone others want to emulate.  
**For a Staff Engineer.** With no reports, your leverage in a cross-team initiative is how much the other tech leads trust and like working with you.  
**Sources.** YouTube: alexanderlyon ×4 · evidence: assertion 3, first-hand 1 · situations: cross-team-alignment, new-role

> "A leader's power comes from their relationships and their ability to influence others in their expanding network of relationships." — YouTube: alexanderlyon, ocj8J7_vRO8 [02:00]

### D8.035 Influence by knowing more, not by command · `standard`

**Rule.** Build influence by being the best-informed person and making a compelling case, not by positional authority.  
**Why it works.** People resist orders but willingly follow someone who knows more, because deferring to knowledge feels like their own choice. With strong mobile talent, positional authority doesn't produce good outcomes; listening, debating and persuading do. Informational influence isn't tied to position, so anyone with a compelling case can shift a group.  
**How.** Spread well-argued information through docs, presentations and visuals; listen, debate and push others to decide.  
**Limits.** Autonomy is not neglect.  
**For a Staff Engineer.** Without authority over other teams, a well-researched design doc with data is your main lever for changing their direction.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×2; Radical Candor ×1; YouTube: alexanderlyon ×1 · evidence: assertion 3, first-hand 1 · situations: written-proposal, cross-team-alignment

> "Ordering people to do things often generates resistance and resentment. The second type of authority, being viewed as highly informed, avoids this problem" — Influence: The Psychology of Persuasion (New and Expanded), SUMMARY

### D8.036 Turn expertise into influence by explaining it simply · `standard`

**Rule.** Make your expertise visible by presenting and teaching it, simplified until others can absorb it.  
**Why it works.** Expert power exists only when others believe you know more and act on your advice; knowledge in your head gives no influence. Leaders multiply themselves by transferring knowledge. Simplifying doesn't make you look less expert; if you can only explain in complicated terms you haven't fully distilled it.  
**How.** Present on your area; distill explanations until a newcomer (or a child) could follow.  
**For a Staff Engineer.** A clear 20-minute talk on how the storage layer fails earns more influence than being the only person who quietly knows it.  
**Sources.** YouTube: alexanderlyon ×2; YouTube: askvinh ×2 · evidence: assertion 3, first-hand 1 · situations: presenting

> "being intelligent, being smart, having expertise is not enough. You need to be able to share it with other people to really have that influence." — YouTube: alexanderlyon, tsGFTnihtSg [06:05]

### D8.037 Get things done through relationships and exchange · `standard`

**Rule.** Treat getting work done outside your chain of command as negotiation: build cooperative relationships with other leaders, exchange value, and read organizational dynamics.  
**Why it works.** In networked, matrixed orgs responsibility and authority rarely coincide; stakeholders and peers aren't subordinates, so cooperation is earned through give-and-take. Multiple leaders with unclear expectations are a common source of power struggles.  
**How.** Invest in peer relationships; offer value in exchange; avoid power struggles; combine excellent work with understanding of the politics.  
**For a Staff Engineer.** To get another team to adopt your API, help them with their migration first and build a working relationship with their lead.  
**Sources.** YouTube: alexanderlyon ×2; The Staff Engineer's Path ×1; Getting to Yes: Negotiating Agreement Without Giving In ×1; Power: Why Some People Have It and Others Don't ×1 · evidence: assertion 4, anecdote 1 · situations: cross-team-alignment, conflict-with-peer

> "relationships because you can't simply tell them what to do it's there's a back" — YouTube: alexanderlyon, 2_u7Nv7Wh-M [07:04]

### D8.038 Partner with engineering managers · `standard`

**Rule.** Treat EMs, directors and VPs as peer partners: invest in the relationship, show you're on their side, settle overlaps privately, and bring them data when you need investment.  
**Why it works.** Staff+ engineers sit at the same level as EMs and share spheres of influence; the partnership is expected but unspoken. Visible clashes confuse less experienced engineers. EMs control bandwidth and staffing, so a staff engineer who spots a problem must partner with them; understanding their incentives aligns proposals with what gets funded.  
**How.** Build trust with your EM and PM deliberately. Resolve authority overlaps in private. Bring reliability or other asks with data and expected return. Learn what problems and incentives leaders see.  
**For a Staff Engineer.** Take the EM aside when you disagree about who decides on-call changes, and come to their planning with outage-cost data rather than complaints.  
**Sources.** The Software Engineer's Guidebook ×3; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 3, first-hand 1 · situations: 1on1-manager, cross-team-alignment, decision-request

> "take the discussion private and talk through how the two of you can “row in the same direction.” It’s smart to avoid these differences playing out in front of less experienced engineers." — The Software Engineer's Guidebook, 3. COLLABORATING WITH MANAGERS

### D8.039 Partner with your product manager · `standard`

**Rule.** Bring alternatives and product-engineering tradeoffs to your PM, ask for their mentoring, and use their backing to break technical deadlocks.  
**Why it works.** Engineers who understand both the business 'why' and the engineering cost can suggest options few others can. PMs gain from product-minded engineers and care about both short-term needs and long-term maintenance, so their backing carries weight. When PM and engineer each refuse to budge, nothing ships; understanding both sides' incentives finds a pragmatic answer.  
**How.** Offer options instead of just implementing the spec. Ask your PM for feedback on your suggestions. If there's no PM, do the product work yourself. Empathize with both sets of incentives to converge.  
**For a Staff Engineer.** When two senior engineers deadlock on rebuilding versus patching, bring the PM the customer impact and cost of each and let their call break the tie.  
**Sources.** The Software Engineer's Guidebook ×4; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 3, first-hand 2 · situations: conflict-with-peer, scope-negotiation, decision-request

> "Do not settle for simply implementing a specification they receive. Instead, they consider alternatives and approach the product manager with them." — The Software Engineer's Guidebook, Product-minded engineers

### D8.040 Build a staff+ peer network · `standard`

**Rule.** Befriend other staff+ engineers early, keep finding mentors and advisors (including executives), and set up mentoring pairs.  
**Why it works.** Almost all interviewed Staff-plus engineers named peers and mentors, not books or talks, as what changed them most. Peers face the same ambiguous role and are your guide to how the organization really works; advisors become allies when you need to get things done.  
**How.** Meet peer staff engineers in your first weeks; start a staff+ community if none exists; seek non-engineering and executive advisors; pair seniors with staff/principal mentors.  
**For a Staff Engineer.** In a new staff role, set up coffee with every other staff engineer in the org within the first month.  
**Sources.** The Software Engineer's Guidebook ×4; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 2, anecdote 1, research 1, first-hand 1 · situations: new-role, networking

> "If you only have one hour to develop yourself as an engineer, your best bet would be [building a network of people in similar roles](#part0019.xhtml)." — Staff Engineer: Leadership Beyond the Management Track, Your Network

### D8.041 Treat your peers as your first team · `standard`

**Rule.** Treat your peer leadership group, not the team you support, as your first team, putting the business ahead of your own area.  
**Why it works.** Senior leaders optimizing for their own function fragment the company; committing to peers aligns priorities with your manager's, lets you practice the next-level job, and builds trust for wide-scope problems.  
**How.** Prioritize the peer group's shared goals; build community with peers.  
**Limits.** Collaboration without a referee holding people accountable breaks down when one defects; it can feel isolating with few fellow engineers.  
**For a Staff Engineer.** Among Staff peers, back the org-wide priority even when it means your own team's project waits.  
**Sources.** An Elegant Puzzle ×1; The Manager's Path ×1 · evidence: first-hand 1, assertion 1 · situations: cross-team-alignment

> "They are dedicated first and foremost to the business and its success, and secondly to the success of their departments as a way of contributing to the overall business success." — The Manager's Path, Senior Peers in Other Functions

### D8.042 Get out of the engineering bubble · `standard`

**Rule.** Build relationships with product, support, sales, design and business people, and learn their pain.  
**Why it works.** Understanding product direction and business strategy makes your input more relevant and widens your influence. Support knows how the product really behaves, admins know what's going on, and knowing other functions' problems lets you propose fixes that matter to them and earns allies.  
**How.** Hold a regular 1:1 with your PM; sit in product, support and sales meetings; keep some cheap conversations with unrelated groups.  
**Limits.** These conversations rarely pay off short-term; keep them cheap in time.  
**For a Staff Engineer.** Sit in on the support team's weekly escalation review once a month; it will tell you which reliability project to pitch.  
**Sources.** The Software Engineer's Guidebook ×2; YouTube: theseriouscto ×2; The Staff Engineer's Path ×1 · evidence: assertion 3, first-hand 2 · situations: networking, cross-team-alignment

> "Talk to product support sales. Leaders work across teams, not in silos. Sit in their meetings. Learn their pain." — YouTube: theseriouscto, gZbMxUO4QjM [02:03]

### D8.043 Stakeholder management is shared understanding of success · `standard`

**Rule.** Keep stakeholders aligned on what success is, through direct live conversations and regular 1:1s that learn their goals, KPIs and resources.  
**Why it works.** Projects fail when people hold different ideas of what to build; volumes of written updates do not fix it. Live talk and domain fluency produce real alignment and judgment about when risks need a business decision. Direct 1:1s give unfiltered context and build allies. A peer's KPIs show how they are judged and where your work overlaps.  
**How.** Meet cross-functional stakeholders regularly, including directly rather than only via your PM. Ask about their KPIs, personal goals and what they control. Check your roadmap reflects company priorities.  
**Limits.** With an excellent PM who already has strong relationships, an extra contact may only add overhead.  
**For a Staff Engineer.** A monthly 1:1 with the head of support tells you which reliability work actually matters to customers, and makes them an ally when you ask for roadmap space.  
**Sources.** The Software Engineer's Guidebook ×3; Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: JeffSu ×1 · evidence: first-hand 5 · situations: cross-team-alignment, networking

> "The point of stakeholder management is for the project to succeed by keeping everyone on the same page." — The Software Engineer's Guidebook, 1. THE REAL GOAL OF STAKEHOLDER MANAGEMENT

### D8.044 Be team-first, not a competitor · `standard`

**Rule.** Treat teammates as collaborators: engage with everyone's work, help them succeed and share credit, rather than competing for status.  
**Why it works.** Score-keeping, hoarding information or opportunities and building status hierarchies come from believing the team takes from you, and they destroy trust. Perking up only for your own topics signals a me-first stance; combined work beats solo effort.  
**How.** Engage with the whole team's goals, integrate others' ideas, share credit generously and avoid grandstanding in meetings.  
**For a Staff Engineer.** In staff+ forums, engage with other staff engineers' proposals and credit their work publicly instead of treating them as rivals for the next level.  
**Sources.** YouTube: alexanderlyon ×6 · evidence: anecdote 3, first-hand 2, assertion 1 · situations: meeting-facilitation, conflict-with-peer, cross-team-alignment

> "They keep score because they mistakenly believe that the team is somehow taking" — YouTube: alexanderlyon, GqJXrIKeJuI [04:01]

### D8.045 Don't be the smartest person in the room · `standard`

**Rule.** Watch for 'smartest person in the room' behaviour (gotcha-hunting, withholding credit, fighting every correctness battle, belittling mistakes); it costs influence.  
**Why it works.** When intelligence is treated as authority, colleagues feel threatened and go quiet and culture shifts toward fear. Intelligence explains little of who gets ahead; very smart people tend to go it alone, dismiss dissent and miss others' perspectives. Such people often undermine reports and hoard information, so they suit technical strategy more than people management.  
**How.** Give credit; pick which correctness battles matter; respond to mistakes without belittling; share information.  
**Limits.** Highly technical hands-on managers can work for small senior teams, and some learn to manage well.  
**For a Staff Engineer.** In code and design reviews, drop nit-level 'actually' comments and credit good ideas so juniors keep bringing problems to you.  
**Sources.** The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change ×2; Power: Why Some People Have It and Others Don't ×1 · evidence: assertion 2, research 1 · situations: design-review, giving-feedback

> "If you have ever wondered why people don’t seem to come to you for help despite your clearly strong technical skills, ask yourself whether you’re showing some signs of being an alpha geek." — The Manager's Path: A Guide for Tech Leaders Navigating Growth and Change, Good Manager, Bad Manager: The Alpha Geek

### D8.046 Avoid dominance contests · `standard`

**Rule.** Don't fight to 'win' technical direction or join factions; argue on merits, stay flexible, and never pull rank.  
**Why it works.** Promotion pressure turns direction-setting into toxic politicking; deliberate one-up moves escalate into dominance contests; locking to one camp makes you a target; appeals to title signal a personal agenda.  
**How.** Ask whether the other path is wrong or merely different; back trustworthy leaders quickly; default to equal back-and-forth; stay uncommitted in factional fights.  
**Limits.** Don't endorse ideas you believe are dangerous. Flexible people are often criticized.  
**For a Staff Engineer.** If another staff engineer's architecture is merely different from yours, support it publicly and save your capital for the one that's actually unsafe.  
**Sources.** The Staff Engineer's Path ×1; YouTube: alexanderlyon ×1; The 48 Laws of Power ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 3, anecdote 1 · situations: design-review, conflict-with-peer, pushback-from-senior

> "Would you advocate just as hard for the path you want if it had been a colleague’s idea?" — The Staff Engineer's Path, Join an Expedition in Progress

### D8.047 Earn followers through vision, care, competence and honesty · `standard`

**Rule.** Judge leadership by how many good people want to follow you, which depends on a compelling vision, visible care for their interests, competence, and trust built through integrity and humility.  
**Why it works.** People follow when they buy the direction, trust the leader is on their side, and believe the leader can get them there. Research (Kouzes and Posner) finds honesty the most desired leader trait; humble leaders take feedback, which makes people feel free to speak up.  
**How.** Do what you say; be honest about difficult things; ask for and take feedback; show care for people's interests.  
**For a Staff Engineer.** Your influence as Staff shows in whether strong engineers volunteer to join your initiatives; admitting a design mistake openly builds that more than defending it.  
**Sources.** YouTube: alexanderlyon ×2; The Hard Thing About Hard Things ×1 · evidence: research 2, anecdote 1 · situations: receiving-criticism, cross-team-alignment

> "the measure of the quality of a leader: the quantity, quality, and diversity of people who want to follow her." — The Hard Thing About Hard Things, FOLLOW THE LEADER

### D8.048 Emerge as a leader by avoiding disqualifiers and blending task with care · `standard`

**Rule.** In groups without a named lead, first avoid the traits that rule you out (too quiet, rigid, aggressive, bossy, talkative or uninformed), then balance moving the task forward with visible respect and embody what the group stands for.  
**Why it works.** Research on leaderless groups found members strike off candidates one by one and whoever remains leads almost by default; being vague, self-effacing or too focused on feelings to decide also disqualifies. Emergent leaders are chosen for a blend of task efficiency and consideration, and under uncertainty groups pick someone who represents their core values. Leadership is mostly persuading and casting direction rather than controlling.  
**How.** Come informed, contribute and decide, but don't dominate, boss or attack. Move the work forward while listening and bringing others' points in; align visibly with the team's values; persuade rather than command.  
**For a Staff Engineer.** In a new cross-team working group with no named lead, being prepared and decisive without steamrolling, while making sure the quiet team's concern gets airtime, is often what makes the group turn to you.  
**Sources.** YouTube: alexanderlyon ×7 · evidence: research 6, assertion 1 · situations: cross-team-alignment, meeting-facilitation, new-role

> "question of the last person standing becomes the group leader" — YouTube: alexanderlyon, 5bP938HqLv0 [01:01]

### D8.049 Lead by example, calmly; never exempt yourself · `standard`

**Rule.** Earn credibility by visibly doing what you ask of others, never exempting yourself from your own rules, winning the way you want others to work, and being the calm adult in chaos.  
**Why it works.** Words are cheap; people follow what you model, encourage, reward and tolerate. 'Do as I say' reads as hypocrisy and a gap between words and actions is eventually noticed, while exceeding your own standard earns authority. Results achieved manipulatively undermine you; results achieved the right way teach the norm. People trust those who reduce chaos and stop trusting those who add drama.  
**How.** Do what you ask others to do, visibly; deliberately model good Staff behaviour (sponsor someone, write strategy docs that make people feel heard). In chaos stay polite and make the situation easier to understand.  
**Limits.** Leaders who are absent or never seen doing the work get no influence regardless of their message.  
**For a Staff Engineer.** If you demand design docs from teams, write one for your own changes; on a tense incident bridge, summarizing what's known and what's next in a steady voice makes you the person people listen to.  
**Sources.** YouTube: alexanderlyon ×4; The Staff Engineer's Path ×1; The First 90 Days ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 3, assertion 2, anecdote 2 · situations: team-crisis, incident-postmortem, promo-case

> "You will build credibility as a professional every time you take on a chaotic situation and make it easier for everyone else to understand." — The Staff Engineer's Path, Credibility

### D8.050 Set the technical bar explicitly and through your own work · `standard`

**Rule.** Articulate the standards technical decisions are judged by, and embody them in your own code, reviews and on-call behaviour.  
**Why it works.** Explicit standards become an internalized instinct, so teams can decide well without you. Juniors treat seniors' output as the example; a senior cutting corners legitimizes lower standards for everyone.  
**How.** Write down criteria (production readiness, testing, scaling, risk). Hold yourself to them visibly.  
**For a Staff Engineer.** A published production-readiness checklist plus your own PRs meeting it lets teams ship without routing every launch through you.  
**Sources.** The Manager's Path ×1; The Software Engineer's Guidebook ×1 · evidence: first-hand 1, assertion 1 · situations: design-review

> "That doesn’t mean I made all of those decisions, but I guided the standards by which such decisions would be evaluated." — The Manager's Path, True North

### D8.051 As a senior person, your silence speaks · `standard`

**Rule.** Once senior and visible, speak up: cool heated exchanges, correct harmful behaviour publicly and calmly, and say aloud when you have no opinion yet.  
**Why it works.** Your silence reads as approval of bad behaviour or disapproval of a proposal. Visible bad behaviour sets norms unless visibly countered.  
**How.** Step in to refocus group conflicts; correct group-harming behaviour in public but handle slights against you privately; say 'no view yet' when you have none.  
**Limits.** Correcting emotionally, or publicly for personal slights, looks like picking a fight.  
**For a Staff Engineer.** In design reviews, say 'I'm still thinking, nothing wrong yet' so presenters don't read your quiet as a veto, and stop a brilliant jerk's dismissive comments on the spot.  
**Sources.** The Software Engineer's Guidebook ×1; Staff Engineer: Leadership Beyond the Management Track ×1; The Manager's Path ×1 · evidence: assertion 2, anecdote 1 · situations: design-review, meeting-facilitation, conflict-with-peer

> "I’ve been careful since then to always stay engaged during meetings and to give feedback, even if it is just to explicitly say that I haven’t fully formed any opinions yet." — Staff Engineer: Leadership Beyond the Management Track, Michelle Bu - Payments Products Tech Lead at Stripe

### D8.052 Underpromise impact · `standard`

**Rule.** Don't oversell an initiative or broadcast early optimistic predictions; promise conservatively so results beat expectations.  
**Why it works.** People judge results against what was promised: a real 10% win against a 10x anchor reads as failure. Early information is often wrong, and once you've publicly committed to a quick win, surprises embarrass you and push you toward rash moves.  
**How.** Frame expected impact honestly and wait for verified facts before announcing wins.  
**For a Staff Engineer.** Pitch the caching project as 'likely 10-15% p99 improvement' rather than 'will fix latency', so a solid result counts as a win in your exec update.  
**Sources.** Never Split the Difference ×1; YouTube: ALifeEngineered ×1; The First 90 Days ×1 · evidence: assertion 2, first-hand 1 · situations: exec-update, written-proposal, promo-case

> "my fear for them is they do deliver the 10%, but no one can tell." — YouTube: ALifeEngineered, suZ2Gt6i8do [1:15:35]

### D8.053 Give decision-makers the full picture · `standard`

**Rule.** Don't hide inconvenient details to get approval, and don't accept a plan that only works if numbers you privately disbelieve come true.  
**Why it works.** Decisions built on half-truths or vague information turn out worse, and people have a right to an informed choice. Taking resources tied to optimistic projections speeds you toward failure and hides the real problem; acting early on your honest read preserves options.  
**How.** Say plainly what you disbelieve in the plan and choose the harder, focused option.  
**Limits.** The honest path can be very costly; in the source it meant large layoffs.  
**For a Staff Engineer.** If the roadmap assumes a migration finishes in one quarter and you know it can't, say so in planning rather than accepting the headcount and slipping later.  
**Sources.** YouTube: ALifeEngineered ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 1, research 1 · situations: exec-update, scope-negotiation, decision-request

> "When I kind of sat down and looked into my heart of hearts, I was like, I don't believe that we will hit these numbers, you know, and if we take this $10 million, we're basically stepping on the gas." — YouTube: ALifeEngineered, efC1_kSIGhA [30:19]

### D8.054 Your Staff authority is on loan · `standard`

**Rule.** Treat Staff-level authority as loaned by your manager or sponsor, and keep it by staying aligned, trustworthy and predictable.  
**Why it works.** Organizational authority is bestowed by a greater authority and can be retracted; unlike earlier roles, it doesn't come from personal output alone.  
**How.** Stay aligned with your sponsor's direction, avoid surprising them, and behave predictably.  
**For a Staff Engineer.** Before making a strong call in a cross-team review, check it's consistent with what your sponsor has backed, so you don't spend borrowed authority against them.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: anecdote 1 · situations: cross-team-alignment, 1on1-manager

> "What’s bestowed can also be retracted, and retaining organizational authority depends on remaining deeply aligned with the bestowing sponsor, generally your direct manager." — Staff Engineer: Leadership Beyond the Management Track, Stay aligned with authority

### D8.055 Share information and risks early · `standard`

**Rule.** Share relevant information and risks proactively and early, before anyone asks, instead of hoarding it or waiting until it's on fire.  
**Why it works.** Teams can only react to risks they know about; treating information as personal currency erodes trust, while early sharers become trusted.  
**How.** Send simple early flags; share updates unprompted.  
**For a Staff Engineer.** Flag in the weekly update that a dependency's deprecation could slip your launch, months before it becomes urgent.  
**Sources.** YouTube: alexanderlyon ×3 · evidence: assertion 3 · situations: exec-update, cross-team-alignment

> "assume you've already heard about it through another channel, for example." — YouTube: alexanderlyon, GqJXrIKeJuI [01:00]

### D8.056 Hold a higher standard than required · `niche`

**Rule.** Hold yourself to a higher ethical standard than your organization enforces.  
**Why it works.** Leaders are watched closely; people notice corner-cutting even when the organization looks away, and consistent integrity compounds credibility and influence over time.  
**How.** Don't fudge numbers or cut corners just because it's tolerated.  
**Limits.** It won't pay off instantly.  
**For a Staff Engineer.** Report the real SLO numbers in the quarterly review even when a looser measurement would look better and nobody would check.  
**Sources.** YouTube: alexanderlyon ×3 · evidence: assertion 2, first-hand 1 · situations: exec-update, promo-case

> "hold yourself to a higher standard than the organization will hold you to" — YouTube: alexanderlyon, P8uCu7Ioe7Q [00:00]

### D8.057 Step up into gaps, step back when others should lead · `niche`

**Rule.** Adapt to what the team needs now: step up into gaps, step back when someone else should lead, and drop 'that's not my job'.  
**Why it works.** Priorities shift, people leave and deadlines move; rigid adherence to old plans or roles makes you a bottleneck, while flexible coverage keeps the team effective.  
**How.** When something changes, ask what the team needs this week and adjust your role accordingly.  
**For a Staff Engineer.** When the EM leaves mid-quarter, temporarily take on planning and stakeholder updates, then hand them back cleanly when a new manager arrives.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: assertion 2 · situations: team-crisis, new-role

> "Great team members step up when" — YouTube: alexanderlyon, tycEIMnRpxs [47:42]

### D8.058 Back trustworthy leaders quickly · `niche`

**Rule.** Back other trustworthy leaders' improvement efforts quickly, even if you disagree with their initial approach.  
**Why it works.** A trustworthy person almost always reaches a good outcome; withholding support signals distrust.  
**How.** Offer support early and voice disagreement as input.  
**For a Staff Engineer.** When a peer Staff starts an initiative you would have designed differently, endorse it publicly and comment privately.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 1 · situations: cross-team-alignment, conflict-with-peer

> "Even if you disagree with their initial approach, someone trustworthy leading a project will almost always get to a good outcome." — Staff Engineer: Leadership Beyond the Management Track, To lead, you have to follow

### D8.059 Follow a better-qualified junior when they lead · `niche`

**Rule.** Be willing to serve as a foot soldier on a task force led by someone junior to you who is better qualified for that work.  
**Why it works.** Task forces form a separate hierarchy from the org chart; refusing to follow means you can only join groups you run, wasting time and putting less-qualified people in charge.  
**How.** When joining a working group, check who knows the problem best and back them as lead; contribute as a member rather than taking over by seniority.  
**For a Staff Engineer.** On an incident or a working group about a system a senior engineer owns, a Staff engineer who takes orders from the domain expert earns more trust than one who pulls rank.  
**Sources.** High Output Management ×1 · evidence: first-hand 1 · situations: cross-team-alignment, incident-postmortem

> "The multi-plane organization enables me to serve as a foot soldier rather than as a general when appropriate and useful." — High Output Management, Another Wrinkle: The Two-Plane Organization

### D8.060 Act as a trusted proxy for a leader · `niche`

**Rule.** When speaking on an executive's behalf, absorb their worldview so you'd give their answer, advocate only what you believe, and use their name sparingly.  
**Why it works.** People trust a proxy only if confident you'd answer as the leader would; consistency keeps that trust, genuine belief keeps advocacy honest, and overusing the exec's authority weakens it.  
**How.** Learn how they reason; say what they would say; invoke them rarely.  
**For a Staff Engineer.** When driving your VP's platform strategy across teams, explain the reasoning in your own words rather than saying 'the VP wants this'.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2 · evidence: anecdote 1, first-hand 1 · situations: cross-team-alignment, exec-update

> "Over time I’ve learned how to be deliberate with using that hammer, since you don’t want to overuse it." — Staff Engineer: Leadership Beyond the Management Track, Rick Boone - Strategic Advisor to Uber’s VP of Infrastructure / How do you think about the importance of remaining aligned with your sponsor?

### D8.061 Ask what they're measured on · `niche`

**Rule.** To understand what someone's job really demands, ask what they're measured on at review time.  
**Why it works.** Job descriptions are subjective; review metrics show their real priorities.  
**How.** Ask peers and partners about their metrics.  
**For a Staff Engineer.** Before negotiating with an SRE lead, ask what their team is measured on to find shared ground.  
**Sources.** YouTube: JeffSu ×1 · evidence: first-hand 1 · situations: cross-team-alignment, new-role

> "what are you measured on when it comes performance review time? In other words, what's your key performance indicator, KPI." — YouTube: JeffSu, x-4MewJpaso [04:01]

### D8.062 Find the right person via the code · `niche`

**Rule.** In a large org, find who to talk to in another team by checking who last changed the relevant code and contacting them directly.  
**Why it works.** Formal ownership is hard to discover across dozens of teams; the last committer usually has current context.  
**How.** Check commit history for the area and message that engineer.  
**For a Staff Engineer.** Rather than filing a ticket into another team's queue, DM the engineer who last touched the module.  
**Sources.** The Software Engineer's Guidebook ×1 · evidence: assertion 1 · situations: cross-team-alignment

> "Often, the best pointer for whom to talk to is checking who changed a relevant line of code last time, and reaching out to them." — The Software Engineer's Guidebook, 5. WORKING WITH OTHER ENGINEERING TEAMS

### D8.063 Invest in live contact for remote cross-functional work · `niche`

**Rule.** When collaboration is mostly remote, start live, ask for short intro meetings, and use in-person visits to build goodwill.  
**Why it works.** Human connection built by voice or in person buffers text misreadings. Remote work removes chance encounters; a small, specific ask is rarely refused. Face-to-face time makes later remote work smoother.  
**How.** Kick off with a live meeting, schedule live check-ins, and agree to raise concerns early as hypotheses, not accusations. Request 15-minute intros with prepared questions. Book catch-ups when visiting another office.  
**For a Staff Engineer.** When starting with a partner team in another timezone, a 30-minute video kickoff with an agreement to flag concerns early prevents the passive-aggressive PR-comment wars later.  
**Sources.** Getting to Yes ×1; YouTube: JeffSu ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 1, first-hand 1, anecdote 1 · situations: new-role, networking, cross-team-alignment

> "you may want to make a mutual promise to raise even tentative concerns early, in person or by phone, and to raise them as fears, fantasies, or hypotheses, rather than as accusations." — Getting to Yes, Question 7: “How should we communicate?”

### D8.064 Nudge decisions often, without authority · `niche`

**Rule.** Influence decisions through frequent light nudges rather than waiting for formal authority.  
**Why it works.** Nudging advocates without commanding and happens many times for every formal decision.  
**How.** Use calls, notes and comments in presentations to steer.  
**For a Staff Engineer.** A Slack comment on a draft RFC, a quick call to a tech lead, a question in a review: these steer more designs than any approval rights.  
**Sources.** High Output Management ×1 · evidence: first-hand 1 · situations: cross-team-alignment, design-review

> "Let’s call it “nudging” because through it you nudge an individual or a meeting in the direction you would like." — High Output Management, “Daddy, What Do You Really Do?”

### D8.065 Choose how to govern a relationship · `niche`

**Rule.** Pick market, contract or shared-values coordination based on self- vs group-interest and how ambiguous the work is.  
**Why it works.** Market pricing fits clear self-interested exchanges; monitored contracts fit hard-to-price value; shared values work only when group interest dominates.  
**How.** Diagnose interests and ambiguity before choosing how to coordinate.  
**Limits.** Culture is not an efficient control mode everywhere.  
**For a Staff Engineer.** For a vendor integration use explicit SLAs; for a cross-team platform effort lean on shared goals.  
**Sources.** High Output Management ×1 · evidence: assertion 1 · situations: cross-team-alignment

> "When group-interest orientation and the CUA factor are both high, the cultural values mode becomes the best choice" — High Output Management, The Most Appropriate Mode of Control

### D8.066 Lead from your own strengths · `niche`

**Rule.** Lead in a way that uses your own strengths and unusual background rather than forcing yourself into a generic leader template.  
**Why it works.** Copied styles feel inauthentic and underuse what you're good at; hard situations have no recipe, and what you uniquely bring is often what gets you through.  
**How.** Identify your distinctive instincts and lean on them deliberately.  
**For a Staff Engineer.** A staff engineer who leads through deep writing rather than charismatic meetings should play to that, not imitate the extroverted principal.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×1; The Hard Thing About Hard Things ×1 · evidence: assertion 1, first-hand 1 · situations: new-role

> "Embrace your weirdness, your background, your instinct. If the keys are not in there, they do not exist." — The Hard Thing About Hard Things, FINAL LESSON

### D8.067 Be a trusted helper, not the police · `niche`

**Rule.** If your role is spotting quality problems in others' work, act as a helper and fix things with owners directly before escalating.  
**Why it works.** Nobody cooperates with a tattletale; problems surface only to someone trusted to help rather than collect political ammunition.  
**How.** Go to owners first; offer help; escalate only if needed.  
**Limits.** The function loses value if its leader hoards knowledge or plays politics.  
**For a Staff Engineer.** As security champion, bring findings to the owning team privately with a fix before mentioning them in leadership reviews.  
**Sources.** The Hard Thing About Hard Things ×1 · evidence: assertion 1 · situations: giving-feedback, cross-team-alignment

> "Managers must believe that HR is there to help them improve rather than police them. Great HR leaders genuinely want to help the managers and couldn’t care less about getting credit for identifying problems." — The Hard Thing About Hard Things, REQUIREMENTS TO BE GREAT AT RUNNING HR

### D8.068 Let go once you've given advice · `niche`

**Rule.** Once you've given advice without formal authority, let go of whether they take it.  
**Why it works.** Without authority you have no right or control over their decision, and expecting compliance damages the relationship.  
**How.** Offer your view, then step back.  
**Limits.** As their direct supervisor with real authority you may hold them to it.  
**For a Staff Engineer.** After advising another team against their design, let them decide; insisting burns the trust you'll need later.  
**Sources.** YouTube: alexanderlyon ×1 · evidence: first-hand 1 · situations: cross-team-alignment, design-review

> "The outcomes of your advice are none of your business." — YouTube: alexanderlyon, B7I3EcVS5pk [09:09]

### D8.069 Explain your reversals openly · `niche`

**Rule.** Change your mind when the facts change, but name the reversal and explain how you got there.  
**Why it works.** Fear of looking inconsistent keeps leaders from learning; reversals are accepted when reasoning is shared and the change is named openly.  
**How.** Say 'I've changed my view on X; here's what changed.'  
**Limits.** You can't reverse lightly or often without convincing reasons.  
**For a Staff Engineer.** When you reverse your own architecture recommendation, publish a short note explaining the new data so trust survives.  
**Sources.** Radical Candor ×1 · evidence: first-hand 1 · situations: design-review, written-proposal

> "it was important to take a deep breath and share, patiently and repeatedly, how we’d gotten there, and to call out the change in direction explicitly." — Radical Candor, Pressure to be consistent

## 3. Setting technical direction: vision, strategy and written guidance

_Give teams a shared destination and the why behind it, write strategy only where it resolves real recurring decisions, and use writing to make direction durable, staffed and repeatable._

### D8.070 Set a shared technical destination, then let teams steer · `core`

**Rule.** Keep a short, concrete technical vision two to three years out, tied to company strategy, get teams roughly aligned on it, and let them make local decisions on how to get there.  
**Why it works.** Effort from teams pointing different ways largely cancels; aligned effort adds up. Without a known big plan teams go the wrong way, decisions become long debates, cruft accumulates and initiatives compete. People want 'better' but lack a clear target. Teams carrying out the change need ownership, and short docs get read while long ones don't.  
**How.** Take part in company strategy and translate it into your roadmap. Research widely, ground the vision in users and business futures, keep it one to two pages and optimistic rather than audacious, and facilitate the group to agree on it and a rough plan. Pair the long-term target with short-term wins; keep a detailed backlog for the team and a short roadmap for stakeholders. Judge it by whether design docs improve.  
**Limits.** Hard to scale when the change touches very many teams at once. A good vision can feel obvious and gather dust unless you keep investing in adoption; architecture-only plans that ignore the business miss the point.  
**For a Staff Engineer.** Publish a two-page target architecture for the next two years and let each team decide how their service gets there; it has worked when design docs across three teams cite it six months later.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×4; An Elegant Puzzle ×2; The Staff Engineer's Path ×1; Staff Engineer: Leadership beyond the management track ×1; The Manager's Path ×1 · evidence: first-hand 5, assertion 3, anecdote 1 · situations: cross-team-alignment, written-proposal, design-review, exec-update

> "If the team doesn’t know the big plan, either they’ll go to the wrong place, or every decision will be long, complicated, and full of discussion." — The Staff Engineer's Path, Chasing Shiny Things

### D8.071 Keep the why visible: tell the story of why the work exists · `core`

**Rule.** Give every effort a story of why it exists and how it improves others' lives, in terms the organization values; repeat it constantly and check people can state it. Goals and numbers are not the story.  
**Why it works.** Motivation depends on connecting with purpose; people who can't see why their work matters disengage, drift to side projects and are easy to poach. People can't champion what they don't understand or what only benefits your team, and a bare numeric target creates no commitment. Teams that can't explain their value get stuck with low ratings. Clarity comes from consistent leadership communication, so divergent answers show where it broke.  
**How.** Write the 'why' connecting daily work to the bigger purpose and other teams' benefit — some sources say keep it to a few sentences, others (Horowitz, citing Bezos's three-page letter) say it doesn't need to be short; what matters is that it is repeated and understood. Show each person how their work contributes; ask engineers what the goals are and why, and treat divergent answers as a signal.  
**Limits.** Vision statements that read like marketing copy don't land.  
**For a Staff Engineer.** Open a multi-team kickoff or planning cycle with the story of why the migration matters to each team in business terms, not the OKR table, and ask a few engineers to explain it back.  
**Tensions.** Length of the story: The Software Engineer's Guidebook asks for a short story; The Hard Thing About Hard Things says it doesn't need to be short.  
**Sources.** YouTube: alexanderlyon ×2; The Hard Thing About Hard Things ×2; An Elegant Puzzle ×1; The Manager's Path ×1; YouTube: JeffersonFisher ×1; YouTube: theseriouscto ×1; The Software Engineer's Guidebook ×1; The Staff Engineer's Path ×1; YouTube: askvinh ×1 · evidence: assertion 4, first-hand 4, anecdote 3 · situations: exec-update, written-proposal, cross-team-alignment, presenting, meeting-facilitation, team-crisis

> "If they don’t understand the goals of their work, their leaders (manager, tech lead, product manager) aren’t doing a good job engaging the team in the purpose of the work." — The Manager's Path, Ask Questions

### D8.072 Turn a vague mandate into explicit clarity · `core`

**Rule.** When handed a fuzzy goal, first decide what form of clarity you need (a metric, scope boundaries, tenets, success criteria) and work backwards to get it written down.  
**Why it works.** Ambiguity doesn't dissolve through undirected research; naming the missing artifact turns worry into a tractable task. Explicit tenets let many people decide consistently without relitigating the goal. Failure modes are easier to name than a plan. Vague goals can't be recognizably achieved, so they discourage.  
**How.** Ask the asker for expectations and success measures and write them down, as you would for an unclear spec. Draft a few tenets and drive agreement via a doc or workshop. List how you'd guarantee failure, invert each item, and repeat until everything is actionable. Set one or two specific goals.  
**Limits.** Substituting broad research and meeting attendance for this step just spins.  
**For a Staff Engineer.** Given 'improve developer productivity', propose a target metric and three tenets in a one-pager to your VP before doing anything else.  
**Sources.** YouTube: ALifeEngineered ×4; YouTube: NewelOfKnowledge ×2; YouTube: theseriouscto ×1 · evidence: first-hand 4, assertion 2, research 1 · situations: 1on1-manager, written-proposal, new-role

> "I was waiting for clarity to find me instead of thinking about what clarity would look like." — YouTube: ALifeEngineered, HjJQ3qIGXjI [02:01]

### D8.073 A strategy isn't done until it's staffed · `core`

**Rule.** Technical direction only happens if people and headcount are put behind it: bring managers into major decisions, stay involved until the work is staffed, and when needed work has no owning team, stop designing and get it staffed.  
**Why it works.** Managers control headcount, and many plans die at launch because nobody gets headcount or budget; a senior title without control over staffing leaves you dependent on goodwill. Engineers instinctively attack organisational blockers with more technical work, but no design helps until someone is staffed to build it.  
**How.** Co-own direction with managers and track staffing as part of the strategy; before giving up reporting lines or budget, ask how your strategy will get staffed. When you find yourself polishing a design nobody will build, make the ownership gap visible and take it to whoever can assign a team.  
**For a Staff Engineer.** End your architecture vision doc with which teams own which parts and the headcount agreed with their EMs; instead of a third RFC for an orphaned platform piece, take the staffing gap to the director.  
**Sources.** The Staff Engineer's Path ×3; The Manager's Path ×1 · evidence: first-hand 2, assertion 1, anecdote 1 · situations: written-proposal, cross-team-alignment, decision-request, new-role

> "However, there’s another important part of making the document real: actually staffing the work in it." — The Staff Engineer's Path, Make It Official

### D8.074 Have a vision at your level that people can join · `standard`

**Rule.** Spot a gap others miss in your area and describe a concrete, ambitious but possible future state that others benefit from, clearly enough that people want to build it, then act to close the gap.  
**Why it works.** Vision gives people a purpose rather than a task and is needed at every level. People can only ask for improvements to what they know, so a leader must paint the new thing; vague, self-centred statements inspire no one. Followers ask why it matters, whether they belong and why it will succeed. Vision without action is inert, and people commit resources only when they can picture the outcome.  
**How.** Name the gap between how things are and could be; describe an affirmative, inclusive future state; answer the three follower questions consistently; take visible first steps to narrow it.  
**Limits.** Leading without ever following erodes how your contribution is received; you can't manufacture devotion, so if people don't respond the vision isn't working.  
**For a Staff Engineer.** Write a one-page 'where our build system should be in 18 months' describing the world teams will live in (any service deploys safely in minutes) rather than 'migrate to X', then start the first step yourself.  
**Sources.** YouTube: alexanderlyon ×5; YouTube: askvinh ×2; Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 4, research 2, anecdote 2, first-hand 1 · situations: written-proposal, cross-team-alignment, presenting

> "It's about spotting the gap between where things are and where they could be, and communicating that future so clearly that other people want to build it with you." — YouTube: alexanderlyon, r_5rdMLh7xw [00:00]

### D8.075 A vision needs the path, not just the target · `standard`

**Rule.** Pair the vision with the route: prerequisites, migration steps, goals, structures and measures.  
**Why it works.** Inspiration without administration never ships, and administration without vision has nothing to align around; a target diagram without migration steps leaves teams stranded.  
**How.** After rallying people around the target, translate it into concrete goals, structures, metrics and a step-by-step path from today's state.  
**For a Staff Engineer.** A target-architecture diagram is half a technical strategy; the migration sequence and its prerequisites are what teams actually execute.  
**Sources.** YouTube: alexanderlyon ×1; YouTube: theseriouscto ×1 · evidence: anecdote 2 · situations: written-proposal, design-review

> "Technical vision answers three questions. Where are we now? Where do we need to be in two to three years? How do we get there without stopping the business?" — YouTube: theseriouscto, EsB401dN5b4 [04:05]

### D8.076 Make a vision that survives the bad times · `standard`

**Rule.** Articulate a vision compelling enough that people stay when things go badly, and build the expected setbacks into the story.  
**Why it works.** Crisis-driven credibility fades once the crisis ends; a vivid contrast between the flawed present and a better future gives people a lasting reason to follow. When people expect hard stretches, they read problems as part of the journey instead of proof the plan is wrong.  
**How.** Describe the flawed present, the better future and the path; say up front which stretches will be hard; keep investing in the vision even while fighting the immediate fire.  
**Limits.** If you win the crisis but neglect the vision, your standing evaporates once the emergency is over.  
**For a Staff Engineer.** When pitching a long platform rewrite, tell the team in advance that months 3-5 will feel like slower delivery, so the dip doesn't become a reason to abandon it.  
**Sources.** The Charisma Myth ×1; The Hard Thing About Hard Things ×1; The Staff Engineer's Path ×1 · evidence: anecdote 3 · situations: written-proposal, team-crisis, presenting

> "Can the leader articulate a vision that’s interesting, dynamic, and compelling? More important, can the leader do this when things fall apart?" — The Hard Thing About Hard Things, THE ABILITY TO ARTICULATE THE VISION: THE STEVE JOBS ATTRIBUTE

### D8.077 Say where you're going and keep re-explaining it · `standard`

**Rule.** Be able to state concisely where you want to take the group and why, and put as much effort into spreading that message as into the work, re-explaining it for every new audience.  
**Why it works.** Good ideas don't spread on their own; ideas you can't express stay invisible and get misread, and one explanation is never enough. A clear vision with purpose energizes people, fluency comes from repetition, and a shared name or symbol sustains momentum.  
**How.** Write and rehearse a short vision statement and give the effort a rallying name. Restate it with evidence to each new group and build channels (docs, talks, demos) for it.  
**Limits.** Treating popularity as the goal; fame can fool people into thinking they are real experts.  
**For a Staff Engineer.** After an architecture decision, present it again at each affected team's sync and the all-hands; a one-sentence vision repeated in every review aligns better than a 30-page doc.  
**Sources.** YouTube: alexanderlyon ×4; YouTube: askvinh ×1; The 48 Laws of Power ×1 · evidence: anecdote 4, assertion 1, first-hand 1 · situations: presenting, cross-team-alignment, promo-case

> "If you wanna be a thought leader, you have to put as much work or more work into reaching people and promoting your work as you put into the work itself in the first place." — YouTube: alexanderlyon, v06RFbAJ86c [12:08]

### D8.078 Write priorities down and repeat them · `standard`

**Rule.** Keep a short written list of priorities, confirm it with your management chain, repeat it constantly, and keep your picture of company priorities current.  
**Why it works.** Clarity decays in large organizations; repetition keeps people aimed at the same goal and settles 'what should I work on'. Priorities shift and your understanding silently goes stale; silence with stakeholders breeds misalignment.  
**How.** Write priorities, confirm them periodically with managers, repeat them to the team. Refresh your view through all-hands, skip-levels and time with customers and dependent teams; ask for business context. Update stakeholders regularly.  
**For a Staff Engineer.** Pin a three-item priority list in the team channel, re-confirm it with your director monthly, and change your own focus when it changes.  
**Sources.** The Software Engineer's Guidebook ×1; YouTube: JeffersonFisher ×1; YouTube: theseriouscto ×1; The Staff Engineer's Path ×1 · evidence: assertion 3, first-hand 1 · situations: 1on1-manager, skip-level, exec-update

> "A way to ensure you focus on the right thing is to write it down and confirm it with your management chain, every now and then." — The Software Engineer's Guidebook, 3. BOOSTING TEAM FOCUS

### D8.079 Use the lightest artifact that gets alignment · `standard`

**Rule.** Write a vision or strategy document only if you need one; otherwise use the lightest artifact or just make the blocking decision. When you do write one, copy a proven internal structure and do your own thinking.  
**Why it works.** Big documents carry high opportunity cost, and many problems need only a goals section or a decision. Once an org outgrows direct involvement, though, a written vision of a future where today's trade-offs don't conflict lets distributed teams decide coherently. Structures leadership already accepts save inventing a format.  
**How.** Ask what alignment problem exists; if a vision is warranted, start from the end goal and work backwards using the best internal example's structure.  
**Limits.** Two overlapping visions in one area are worse than none; if the team is already aligned, skip it. Copy structure, not content; a real strategy can still take months.  
**For a Staff Engineer.** Before spending a quarter on a 'storage vision', check whether a single decision record on the database choice would unblock the teams.  
**Sources.** The Staff Engineer's Path ×1; An Elegant Puzzle: Systems of Engineering Management ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 2, assertion 1 · situations: written-proposal, cross-team-alignment

> "If everyone can get aligned without the document, you probably don’t need it." — The Staff Engineer's Path, Do You Really Need Vision and Strategy Documents?

### D8.080 Write strategy as diagnosis, policy and actions · `standard`

**Rule.** Build a strategy from a simplified diagnosis, guiding policies that take a real stance on competing goals, and a focused set of actions you'll commit to (and ones you won't).  
**Why it works.** A thorough diagnosis often makes good approaches obvious; policies that pick a side make actions coherent, while listing everything commits to nothing and entrenches confusion.  
**How.** Write the diagnosis, then two or three policies, then concrete actions; name what you won't do.  
**Limits.** Policies that make you think 'so what?' signal fear of conflict (An Elegant Puzzle: Systems of Engineering Management); focus means people won't do things they were excited about (The Staff Engineer's Path).  
**For a Staff Engineer.** An engineering strategy that says 'we optimise for developer velocity over infra cost this year' gives teams something to decide with.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×1; The Staff Engineer's Path ×1 · evidence: first-hand 1, assertion 1 · situations: written-proposal, cross-team-alignment

> "a diagnosis of the problems, a guiding policy, and actions that will bypass the challenges." — The Staff Engineer's Path, What’s a Technical Strategy?

### D8.081 Keep strategy coherent, anchored and realistic · `standard`

**Rule.** A strategy should start from the external environment, connect its parts logically, stay within what you can staff and influence, and compound your existing strengths.  
**Why it works.** Without an external anchor, discussion of strengths and weaknesses becomes navel-gazing. Missing logical links between parts reveal choices nobody thought through. Plans that depend on things outside your control or on unstaffable work are magical thinking. Changing another team's domain without them invites conflict. Strategies that amplify an advantage compound over time.  
**How.** Start with external threats and opportunities, then assess internal strengths against them. Break strategy documents into parts and check each connects. Work around fixed constraints, propose only what can be staffed, and scope the plan to your influence, bringing in owners (or a sponsor) for areas you want to change. Look for a self-reinforcing loop, like freeing capacity that frees more capacity.  
**For a Staff Engineer.** Before publishing a platform strategy, check every proposed workstream has a team that can actually staff it and an owner who agreed; otherwise reviewers will rightly call it a wishlist.  
**Sources.** The Staff Engineer's Path ×3; The First 90 Days ×2 · evidence: assertion 4, anecdote 1 · situations: written-proposal, cross-team-alignment, exec-update

> "A strategy that can’t get staffed in your organization is a waste of your time." — The Staff Engineer's Path, Coherent actions

### D8.082 Write strategy bottom-up from recurring decisions · `standard`

**Rule.** Write a strategy when the same debate keeps recurring, building it from recent design docs, and expect a good one to be a synthesis of somewhat boring ideas.  
**Why it works.** Design docs hold grounded specifics; distilling the repeatedly controversial decisions lets people decide quickly without re-litigating. Where senior people exist there are already plenty of good ideas; the gap is agreement and the courage to decide, and novel brilliant ideas are often wrong.  
**How.** Collect recent design docs, find the decisions that kept being debated, and write the guidance that resolves them. Spend your effort weighing options, aligning people and deciding, not inventing.  
**Limits.** If neither recurring debates nor a hazy future is your problem, skip strategy for now. In very small companies an experienced person sometimes does need to bring the novel solution.  
**For a Staff Engineer.** When the third design review in a quarter re-argues 'which queue/datastore do we use', that is your cue to write a short strategy doc grounded in those reviews.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1 · evidence: first-hand 1, assertion 1 · situations: design-review, written-proposal, cross-team-alignment

> "But usually what’s needed is someone who’s willing to weigh up all of the possible solutions, make the case for what to do and not do, align everyone, and be brave enough to make the (potentially wrong!) decision." — The Staff Engineer's Path, Embrace the Boring Ideas

### D8.083 Hold a clear goal but plan for several futures · `standard`

**Rule.** Fix a clear destination, but plan against several plausible scenarios with alternative routes, and don't lock emotionally into either the optimistic or the doomed story.  
**Why it works.** Rigid plans break under shifts of fortune, yet vagueness and constant improvisation fail too; a clear goal is what makes flexibility possible. Under deep uncertainty you can't know which story is right until later, and leaders who extrapolate the present and stay in firefighting miss changes on the horizon.  
**How.** Write the objective, then sketch two or three scenarios and how you'd adapt in each; reserve time away from short-term deadlines to ask how the environment may change; treat scenario practice with the team as building adaptability.  
**Limits.** Treating the scenarios as the only possible futures leaves you unprepared for truly unforeseen events.  
**For a Staff Engineer.** In a multi-year technical strategy, state the target architecture plainly but show how the plan changes if traffic doubles, the team halves, or a key vendor disappears.  
**Sources.** YouTube: alexanderlyon ×2; The 48 Laws of Power ×1; The Hard Thing About Hard Things ×1 · evidence: assertion 2, research 1, first-hand 1 · situations: written-proposal, exec-update

> "Once you have examined the future possibilities and decided on your target, you must build in alternatives and be open to new routes toward your goal." — The 48 Laws of Power, LAW 29 - Reversal

### D8.084 Build strategic foresight · `standard`

**Rule.** Train strategy by repetition and pattern recognition, watching weak signals to predict problems before they arrive.  
**Why it works.** Strategy comes from accumulated patterns, like chess masters seeing moves ahead; small scattered signals often precede big shifts; anticipating where things will be lets you avoid firefighting, which reads as strategic.  
**How.** Study people whose results show strategy; ask whether small data points indicate a larger shift; track market timing, recurring friction and technology convergence; regularly predict problems five weeks or months out.  
**Limits.** The best craft practitioner is not necessarily a good strategist; pick models by strategic results.  
**For a Staff Engineer.** Flag that three teams independently hit the same scaling wall as an early signal for a platform investment, before it becomes an incident.  
**Sources.** YouTube: theseriouscto ×2; YouTube: askvinh ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 2, assertion 1, anecdote 1 · situations: exec-update, written-proposal

> "the ultimate mindset is what problems are coming? And how can we avoid those problems before they actually become problems? And that's really super strategic thinking." — YouTube: theseriouscto, ruwV8BgnSbQ [00:00]

### D8.085 Carry long cross-team efforts in written artifacts · `standard`

**Rule.** For multi-year cross-team designs, keep a canonical north-star doc, a FAQ, a decision log and one documentation home that links to everything.  
**Why it works.** Written artifacts outlive the original team and carry a vision across people and years. A north star free of legacy constraints gives a durable target for incremental phases. A dated, skimmable decision log lets anyone follow progress without meetings, which builds trust. A single home prevents fragmentation.  
**How.** Write a north-star of idealized abstractions that ignores internal constraints but respects hard external ones, and mark names as provisional to head off bikeshedding. Keep a decision log where each entry is a one-sentence headline, links to the full doc and tags the people involved. Take every question seriously in the FAQ. Agree logistics and one doc home up front.  
**For a Staff Engineer.** On a year-long migration, a decision log with one-line headlines lets a VP or a new team lead catch up in five minutes instead of booking a meeting with you.  
**Sources.** Staff Engineer: Leadership beyond the management track ×2; Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1 · evidence: first-hand 3, assertion 1 · situations: written-proposal, cross-team-alignment, exec-update

> "If two people asked the same question, we immediately added it to a FAQ that we kept." — Staff Engineer: Leadership Beyond the Management Track, Stripe interview (Michelle Bu) / Payment Intents API

### D8.086 Write it down to surface misalignment and claim problems · `standard`

**Rule.** When there are competing plans, no plan, or an unowned problem, be the first to write a short doc stating the facts and constraints.  
**Why it works.** Spelling out the facts makes latent disagreement visible and unavoidable. The first shared write-up of a problem makes others trust you are working on it. Writing down real constraints stops you fighting reality and calibrates everyone's expectations.  
**How.** Write a one-page summary of the confusion or the problem and why it is worth solving, and share it. List the project's real constraints: deadlines, budget, busy dependencies, difficult people, risks. Follow through to earn the credibility.  
**Limits.** Undiplomatic descriptions of people or teams will be forwarded to them; write the most charitable version.  
**For a Staff Engineer.** When two teams are quietly building overlapping services, a neutral one-page 'here are the two plans and where they conflict' doc forces the decision into the open without accusing anyone.  
**Sources.** The Staff Engineer's Path ×2; YouTube: ALifeEngineered ×1 · evidence: assertion 3 · situations: written-proposal, cross-team-alignment, conflict-with-peer

> "to really own a problem what you want to do is you want to write the first page" — YouTube: ALifeEngineered, hQPrILnHlpQ [21:19]

### D8.087 Get a visible endorsement to make your doc the plan · `standard`

**Rule.** Turn your document into the organization's plan by getting a visible, public endorsement from the top authority.  
**Why it works.** A document becomes the plan mostly because people believe it is endorsed; a visible sign-off turns it into a tool people use.  
**How.** Ask the top person to publicly endorse it and make the document look official. If you do not have their support, ask your sponsor to help sell it first.  
**For a Staff Engineer.** After the tech-strategy doc is agreed, ask the VP to post it with 'this is our direction'; without that, teams treat it as one engineer's opinion.  
**Sources.** The Staff Engineer's Path ×1 · evidence: first-hand 1 · situations: written-proposal, exec-update, cross-team-alignment

> "That starts with endorsement from whoever is the ultimate authority for whatever scope your document needs." — The Staff Engineer's Path, Make It Official

### D8.088 Write down direction when decisions are missing · `standard`

**Rule.** When big decisions go unmade or answers drift, push for written shared guidance so teams can decide without waiting.  
**Why it works.** Nobody wants to delay their project for a painful fight, so each team picks by preference or rumor and embeds it, compounding the problem. Written guidelines replace rumor with knowledge and allow independent decisions. Written notes stop people shopping for a softer answer from someone else.  
**How.** Interview widely and publish interim guidelines and approved choices. Record decisions and refusals in shared notes.  
**For a Staff Engineer.** If teams keep asking whether the old queue will be supported, publish a short 'paved road for 2025' page listing approved choices until the full strategy lands.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1; YouTube: GPlusAnimation ×1 · evidence: first-hand 1, assertion 1, anecdote 1 · situations: cross-team-alignment, written-proposal, saying-no

> "The tremendous power of the written word makes it much harder to misunderstand one another." — The Staff Engineer's Path, What’s a Technical Vision?

### D8.089 Encode direction in tools and written defaults · `standard`

**Rule.** Bake desired technical direction into tooling, workflows, onboarding and written defaults (style guides, paved roads) rather than relying on documents or repeated debate.  
**Why it works.** Habits are hard to change once formed and many people never read the vision doc; tooling and onboarding create habits by default. Writing recurring decisions down stops re-arguing and reduces decision fatigue.  
**How.** Make the preferred path the easiest one; decide recurring questions once and publish them; use policies sparingly.  
**Limits.** Too many policies pile up edge cases and get forgotten.  
**For a Staff Engineer.** Ship a service template with the approved logging and auth libraries pre-wired instead of a wiki page asking teams to use them.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1 · evidence: assertion 2 · situations: cross-team-alignment, design-review

> "Deliberate tools create workflows that nurture habits far better than training and documentation." — Staff Engineer: Leadership Beyond the Management Track, Technical vectors

### D8.090 Shared vocabulary scales your influence · `standard`

**Rule.** Agree on shared terms and mental models with the people you work with, because they shape decisions you are not part of.  
**Why it works.** The same terms can mean different things to engineers and business experts, and many projects run late because of it. A common language makes hard conversations efficient and more likely to happen. A good classification spreads on its own and influences many decisions; early help in design steers better than late review.  
**How.** Before designing, define key terms with domain experts. Offer frameworks and vocabulary teams can adopt, and help teams early in design rather than only at review forums.  
**For a Staff Engineer.** Coining a clear taxonomy (e.g. tiers of service criticality) that teams start using in their own design docs is influence at scale that never needs your attendance.  
**Sources.** The First 90 Days ×1; The Software Engineer's Guidebook ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 1, first-hand 1, anecdote 1 · situations: design-review, cross-team-alignment

> "It’s in these moments that I feel like I’m creating leverage and scaling my own impact by disseminating useful mental models and ideas." — Staff Engineer: Leadership Beyond the Management Track, Michelle Bu - Payments Products Tech Lead at Stripe

### D8.091 Write to think and to scale your influence · `standard`

**Rule.** Write down plans, problems and proposals and share them; use whether you can state a problem in one paragraph as a test of readiness.  
**Why it works.** Writing forces more precision than talking and surfaces trouble spots and edge cases; written messages reach many more people and make decisions durable, creating an artifact for alignment and later evaluation.  
**How.** Write a plan for any significant work; try to state the problem in one concise paragraph before pitching.  
**For a Staff Engineer.** Before pitching a cross-org initiative, write a one-page problem statement; if it takes three pages, keep thinking.  
**Sources.** High Output Management ×1; The Software Engineer's Guidebook ×1; YouTube: ALifeEngineered ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 3, assertion 1 · situations: written-proposal, cross-team-alignment, promo-case

> "if it's already detailed and clear writing it's much easier for a manager to get you a good performance review that you deserve" — YouTube: ALifeEngineered, hQPrILnHlpQ [25:22]

### D8.092 Scale yourself through writing, then repeat it · `standard`

**Rule.** Write down your plans, reasoning and standards as docs, FAQs and talks, and repeat important messages several times through different channels.  
**Why it works.** Written material lets you say something once to many and reduces misunderstanding; but communication in organizations is lossy, so people need repeated exposure before a change becomes real.  
**How.** Publish, then reinforce in person; plan on at least three repetitions through different channels.  
**Limits.** Just publishing documents without actively sharing them is not useful.  
**For a Staff Engineer.** After publishing a tech-direction doc, present it at the architecture forum, mention it in reviews, and link it in planning.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1; The Manager's Path ×1 · evidence: first-hand 2, anecdote 1 · situations: cross-team-alignment, presenting

> "Writing down thoughts, plans, reasoning, and standards is the way you will scale yourself." — Staff Engineer: Leadership Beyond the Management Track, Damian Schenkelman - What piece of advice do you have for someone who has just started as a Staff engineer?

### D8.093 Write down your reasoning and principles, not just decisions · `standard`

**Rule.** Make your technical judgment visible and reusable: state the guiding principles and reasoning behind decisions and strategy, in specific, opinionated documents that explain choices, risks and trade-offs.  
**Why it works.** Invisible judgment looks like mysterious genius nobody can learn, and strategy that depends on one oracle is a dependency. Giving leaders your mental model lets them trust how you decide beyond one decision. Generic statements create an illusion of alignment; rationale lets others adapt guidance as context shifts. Authority is trust in your judgment, and written reasoning others can forward builds it.  
**How.** Record how and why you reached a decision, with options rejected; write opinions with the reasoning for each; teach publicly.  
**Limits.** Documents become theater if delivery behaviour doesn't change; if you can't be specific yet, wait until more design docs exist.  
**For a Staff Engineer.** A short ADR for every significant call, or a strategy line like 'we prefer boring managed services because our on-call is thin', guides teams better than 'we value reliability' and becomes promo evidence.  
**Sources.** YouTube: theseriouscto ×3; Staff Engineer: Leadership Beyond the Management Track ×2; An Elegant Puzzle ×1 · evidence: assertion 4, anecdote 1, first-hand 1 · situations: written-proposal, design-review, exec-update, promo-case

> "By writing down the process of finding an answer, as well as the rationale for the answer, folks around us can begin to learn from our decisions rather than simply being directed by them" — Staff Engineer: Leadership Beyond the Management Track, Decisions

### D8.094 Write it down once instead of repeating it · `standard`

**Rule.** Turn knowledge and fixes you keep repeating into documents and shared playbooks that keep paying off.  
**Why it works.** Linear effort pays only for the hours you put in, while residual assets compound. Repeated questions, knowledge silos and 3 a.m. calls are symptoms of missing docs; a playbook with named roles prevents repeated mistakes and lets each role focus on its job.  
**How.** Notice what you explain repeatedly (onboarding, where code lives, how to build and deploy) and document it; turn recurring reactive fixes into a playbook with named roles; present it as strategic, not reactive.  
**Limits.** Teams under about five people often don't need it; docs cost time and go stale where things change fast; some situations (an angry customer) stay case-by-case.  
**For a Staff Engineer.** If you are the walking FAQ for a system, the doc or runbook you write is leverage that scales across every team that touches it.  
**Sources.** YouTube: theseriouscto ×2; YouTube: NewelOfKnowledge ×1 · evidence: assertion 2, first-hand 1 · situations: new-role

> "you need to reduce the pressure on existing team members and avoid turning them into full-time coaches or teachers or walking FAQs" — YouTube: theseriouscto, zQwdt6YQVnA [02:02]

### D8.095 Synthesize findings into explicit conclusions · `standard`

**Rule.** After an investigation, write a brief rollup that gathers scattered facts and states explicit conclusions, even uncomfortable ones, so others see their significance.  
**Why it works.** Synthesizing separate facts surfaces implications nobody connected; stating them clearly gives everyone a chance to react and course-correct, where ambiguity hides problems. Raw findings don't drive decisions; people act on insight laid out as clear evidence.  
**How.** Switch from investigator to storyteller: collect the facts, connect them, and state what they imply.  
**For a Staff Engineer.** After digging through several teams' incident data, a one-page rollup concluding 'our deploy process is the common root cause' can move an org where scattered tickets never did.  
**Sources.** The Staff Engineer's Path ×1; YouTube: theseriouscto ×1 · evidence: anecdote 1, assertion 1 · situations: incident-postmortem, exec-update, cross-team-alignment

> "wrong is better than vague, and you won’t uncover any misunderstandings unless you remove the ambiguity." — The Staff Engineer's Path, Understand and explain

### D8.096 Invert hard problems and disambiguate before grinding · `standard`

**Rule.** When you do not know where to start, list what would guarantee failure and do the opposite, recursively, until only known tasks remain.  
**Why it works.** People find it easier to see what won't work, and inversion exposes wrong assumptions. Complex problems (you don't know what to do) differ from difficult ones (hard work helps); effort on a complex problem does more of the wrong thing. Repeating inversion turns ambiguity into a to-do list.  
**How.** Ask what would ensure failure, reverse it, and repeat on each still-ambiguous sub-problem. Classify the problem as complex or difficult before investing hours.  
**For a Staff Engineer.** Handed a vague 'improve developer productivity' mandate, invert it ('what would guarantee nobody adopts our tooling?') to get a concrete first plan.  
**Sources.** YouTube: ALifeEngineered ×3 · evidence: first-hand 3 · situations: written-proposal

> "Instead of asking what would lead to success, ask what would guarantee failure. Then do the opposite of that." — YouTube: ALifeEngineered, HjJQ3qIGXjI [09:05]

### D8.097 Keep mission, vision and strategy distinct · `niche`

**Rule.** Treat mission as what you do, vision as the long-term future you aim at, and strategy as the practical, detailed plan; write few visions and as many strategies as useful.  
**Why it works.** A simple what/why/how split stops definitional debates. A strategy addresses one specific challenge and must be accurate to act on, while a vision is gentle, aspirational long-term pressure across many teams. Separating present activity from future goal makes each usable.  
**How.** Label documents clearly; keep visions aspirational and few; make strategies concrete and challenge-specific.  
**For a Staff Engineer.** Split your 'platform vision' doc into a short aspirational vision and separate strategies for observability, CI and data.  
**Sources.** The First 90 Days ×1; An Elegant Puzzle: Systems of Engineering Management ×1; YouTube: alexanderlyon ×1 · evidence: assertion 2, anecdote 1 · situations: written-proposal

> "recommends specific actions that address a given challenge’s constraints." — An Elegant Puzzle: Systems of Engineering Management, 019.jpeg — Figure 3.4 Table of differences between strategy and vision.

### D8.098 State a team's mission by what it achieves · `niche`

**Rule.** Write a team's or role's mission as a concise statement of why it exists, whom it serves and how, defined by what it achieves, not by work it takes off others.  
**Why it works.** Defining a function as support for another makes its work look secondary and impact hard to see. A mission covering purpose, audience and method clarifies day-to-day work; fluff turns it into marketing.  
**How.** Write it like a plain job description; avoid both marketing polish and vagueness.  
**Limits.** Too fancy sounds like marketing; too terse can mean anything.  
**For a Staff Engineer.** Describe a developer-platform team as 'cutting time from commit to production for every product team', not 'taking infra work off product engineers'.  
**Sources.** An Elegant Puzzle ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 1, anecdote 1 · situations: written-proposal, promo-case

> "You must be able to frame the role’s work without referencing other existing roles in order for it to succeed long-term." — An Elegant Puzzle, 6.7.2 Facilitating success

### D8.099 Set direction by wide discovery then distillation · `niche`

**Rule.** Set direction by gathering ideas widely, testing a strategy to find key decisions, refining controversy with others, then distilling to a few bullets.  
**Why it works.** Broad discovery avoids parochial ideas, testing exposes the real pivots, distillation makes it consumable.  
**How.** Gather, test, refine, distill.  
**For a Staff Engineer.** Turn a long technical strategy into five bullets leaders will actually read.  
**Sources.** An Elegant Puzzle ×1 · evidence: first-hand 1 · situations: written-proposal

> "Make a clear decision on each of those pivots, write up a document explaining those decisions, and then see if you can get anyone to read it." — An Elegant Puzzle, 4.8.2 Mining for direction

### D8.100 Revisit strategy openly on a schedule · `niche`

**Rule.** Review your technical strategy regularly and update it openly when circumstances change.  
**Why it works.** Context shifts and a stale strategy loses credibility; explaining the change keeps trust.  
**How.** Set a review cadence and publish what changed and why.  
**For a Staff Engineer.** Revisit your multi-year platform strategy each planning cycle and post a changelog.  
**Sources.** The Staff Engineer's Path ×1 · evidence: assertion 1 · situations: written-proposal, exec-update

> "If the vision or strategy is no longer solving your business problems, don’t be afraid to iterate on it." — The Staff Engineer's Path, Keep It Fresh

### D8.101 Don't trade long-term position for short-run optimality · `niche`

**Rule.** Guard against being hyper-rational in the short run at the expense of long-term position; read where things are moving early.  
**Why it works.** Locally optimal short-term decisions can systematically miss disruptive shifts. Power accrues to those aligned with where things end up, and the loudest current signals often mislead.  
**How.** In planning, ask what the decision does to position in 2–3 years; look for the real trend beneath the noise.  
**For a Staff Engineer.** In roadmap planning, argue for a small investment in the emerging platform even if current customers don't ask for it.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×1; The 48 Laws of Power ×1 · evidence: assertion 1, anecdote 1 · situations: written-proposal

> "A look at how being hyper-rational in the short run has led many great companies to failure. These days, I think about this constantly when doing strategic planning." — An Elegant Puzzle: Systems of Engineering Management, 7.2 Books I’ve found very useful

### D8.102 Match and gently shift the org's writing culture · `niche`

**Rule.** Fit your writing to the documentation culture: short in oral cultures, full docs in deliberate ones; to move toward writing, start with one small meaningful change.  
**Why it works.** In conversational cultures long docs go unread and draw pushback; in mature companies skipping paperwork looks sloppy. Sweeping demands create resistance; a small visible win builds momentum.  
**How.** Read the culture first; introduce one lightweight artifact rather than mandating documentation.  
**Limits.** Jumping to 'write everything down' at once won't win you friends.  
**For a Staff Engineer.** In a startup with no RFC habit, start with one-page decision records for big changes.  
**Sources.** The Staff Engineer's Path ×2 · evidence: first-hand 1, assertion 1 · situations: new-role, cross-team-alignment

> "If yours prefers quick conversations, you may get pushback if you take the time to write a decision down—and a design document longer than a page just won’t get read." — The Staff Engineer's Path, Oral or written?

### D8.103 Map ambiguity with a question log · `niche`

**Rule.** In an ambiguous problem, log every question with its answer and who might know, and use the chain of answers to bring others along.  
**Why it works.** Answered questions make progress, unanswerable ones mark the boundary of knowledge, and both spawn sharper questions; the chain makes your reasoning shareable.  
**How.** Keep a question spreadsheet; hunt down answers; share the log.  
**For a Staff Engineer.** Handed a vague 'fix our data platform' mandate, a shared question log turns ambiguity into a map stakeholders can see.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: first-hand 2 · situations: new-role, written-proposal

> "All you have to do is create three columns. the question, the answer, and who might know." — YouTube: ALifeEngineered, aZpQaJEnfng [00:00]

### D8.104 Pair vision with executors · `niche`

**Rule.** Pair visionaries with strong executors; if you're not the vision person, solid execution still wins.  
**Why it works.** Leaders inspire with vision while managers administer; both are needed. Genuine vision leaders are rare and often can't execute, and execution quality dominates outcomes.  
**How.** Know which you are; partner with the other.  
**For a Staff Engineer.** A visionary Staff engineer should partner with a strong TPM or EM who turns the direction into milestones.  
**Sources.** YouTube: alexanderlyon ×1; YouTube: askvinh ×1 · evidence: anecdote 1, assertion 1 · situations: cross-team-alignment

> "if you just execute an average idea at a 10 it's probably going to outstrip the outcomes off a" — YouTube: askvinh, RGfaB8gAFeo [1:01:48]

## 4. Winning buy-in: pre-wiring, sponsors and the business case

_Being right is less than half the battle: plan who must care, win key people one-on-one, secure a sponsor, and pitch technical work in the business terms and proof that make it easy to say yes._

### D8.105 Pre-wire decisions one-on-one · `core`

**Rule.** Win over key stakeholders individually before the decision meeting, so the meeting confirms a consensus that already exists.  
**Why it works.** People hearing a proposal for the first time in a group tend to resist it; in private they raise real concerns more readily, so objections get fixed early and they arrive feeling ownership. One-on-one you can tailor to each person's context instead of handling everyone's at once plus group dynamics. Once a sizable share is visibly convinced, their agreement persuades the rest. Difficult blockers are less likely to derail a group if they feel heard in advance.  
**How.** Meet each key stakeholder or a representative of each affected group before (or right after) presenting and ask what you're missing. Convince a critical mass rather than everyone yourself. For a colleague who blocks group decisions, align with them privately beforehand or invite someone they won't act up in front of.  
**Limits.** It is extra work and some people see it as try-hard. On a stage, the spotlight can offset the group handicap. For someone you work with often, use direct feedback instead of managing around them.  
**For a Staff Engineer.** Before the architecture review for a controversial migration, walk each affected tech lead through the doc privately; comments that never appear in the doc will come out in those chats.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×3; YouTube: JeffSu ×2; The Charisma Myth ×1; The Staff Engineer's Path ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: first-hand 4, anecdote 2, assertion 2 · situations: cross-team-alignment, design-review, decision-request, written-proposal

> "If there’s someone who’ll need to give a thumbs-up to your plan, you’ll want those people to show up to any decision-making meeting already convinced that the change is the right thing to do." — The Staff Engineer's Path, Nemawashi

### D8.106 Build a critical mass of allies, not unanimity · `core`

**Rule.** Don't count on a strong case alone; find and equip supporters, keep allies engaged, and when you lose, check whether the other side made the better case.  
**Why it works.** Some people are too invested in the status quo to ever agree; proposals must fit the political landscape. Armed supporters multiply reach and allies of convenience add weight. Allies who feel included support adoption. Blaming every loss on politics hides gaps in your case.  
**How.** Identify supporters, give them arguments, interview allies, send updates and invite early comments.  
**Limits.** Taking supporters for granted lets their backing erode.  
**For a Staff Engineer.** Before the architecture council, line up the three tech leads who'll champion your RFC, and send them early drafts.  
**Sources.** The First 90 Days ×2; The Staff Engineer's Path ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 3, anecdote 1 · situations: cross-team-alignment, decision-request, written-proposal

> "She would not have assumed that the strength of her business case would carry the day, nor would she have felt compelled to win over every single stakeholder." — The First 90 Days, Defining Your Influence Objectives

### D8.107 Secure an executive sponsor by serving their goals · `core`

**Rule.** For big efforts, recruit an empowered executive sponsor by tying the work to their success metrics, review progress with them, and treat failing to find one as a verdict.  
**Why it works.** Organizations act as they do because it's optimal for their constraints; only someone powerful can shift those constraints. Sponsors commit resources when the work unblocks their goals. New functions hit rough edges in their first headcount cycles and need backing.  
**How.** Pitch in terms of the sponsor's goals; give each team specific goals and tooling; hold regular sponsor reviews.  
**Limits.** Except in grassroots cultures, efforts without high-level support rarely succeed; leaders protecting their teams' time may decline even ideas they like.  
**For a Staff Engineer.** Pitch the observability overhaul to the VP whose OKR is reducing incident minutes, and set up a monthly progress review with them.  
**Sources.** The Staff Engineer's Path ×2; Staff Engineer: Leadership Beyond the Management Track ×1; An Elegant Puzzle ×1 · evidence: assertion 2, anecdote 1, first-hand 1 · situations: written-proposal, exec-update, cross-team-alignment

> "While a proposal that’s good for the company is a great start, you’ll get further with one that matches the director’s own goals or solves a problem they care about." — The Staff Engineer's Path, Get a Sponsor

### D8.108 Work in the open: share rough work early and label readiness · `core`

**Rule.** Make big efforts visible with kickoff docs, milestones and updates, share skeletal designs and scrappy first versions early, iterate in small steps, and say explicitly which parts are ready for feedback.  
**Why it works.** Long stretches without feedback yield huge reviews nobody can evaluate and late discoveries, while early feedback surfaces missing pieces and better approaches while change is cheap; real users often find a tool less valuable than predicted. Visibility draws in information and helpers, flushes out competing efforts and builds trust; secrecy often signals missing support. Readiness labels keep premature critique from swamping early work, and responding to feedback on the spot cuts listening short.  
**How.** Publish outlines and half-formed design docs with a status banner marking finished vs work-in-progress; ship to a few real users and iterate; offer to cut scope for an earlier milestone; in reviews take notes and synthesize later.  
**Limits.** Research, some infra work and prototypes may not need feedback cycles; some cultures require quiet work first, so make it official as soon as you can; a permanently low bar stalls mastery.  
**For a Staff Engineer.** Post a one-page design sketch marked 'not ready for detailed review' to the affected teams in week one instead of a polished 20-page RFC in week six; a visible project page also surfaces the other team quietly building the same thing.  
**Tensions.** The 48 Laws of Power (48 Laws) says to show only finished work to those who judge it, versus The Software Engineer's Guidebook/Staff Engineer: Leadership Beyond the Management Track/The 48 Laws of Power favouring early, open sharing.  
**Sources.** The 48 Laws of Power ×2; YouTube: ALifeEngineered ×2; The Software Engineer's Guidebook ×1; Staff Engineer: Leadership Beyond the Management Track ×1; Think Faster, Talk Smarter ×1; YouTube: askvinh ×1; YouTube: theseriouscto ×1; The Staff Engineer's Path ×1; Staff Engineer: Leadership beyond the management track ×1 · evidence: first-hand 6, anecdote 3, assertion 2 · situations: design-review, written-proposal, cross-team-alignment, receiving-criticism, scope-negotiation

> "being extremely transparent but also explicit about whether or not you’re ready for feedback has landed well with folks who care about the topic" — Staff Engineer: Leadership Beyond the Management Track, Stripe interview (Michelle Bu) / Payment Intents API

### D8.109 Pitch technical work in business terms · `core`

**Rule.** Pitch technical investments, including tech debt, like product initiatives: by the features they unlock, their quantified business impact, or a measured result you already achieved, or bundle them into work the business already funds.  
**Why it works.** Business projects come with value propositions and technical ones usually don't, so they lose. Data on reliability, cost, speed and bugs makes the trade-off decidable. High-priority projects touch the most debt-laden systems, so debt removal can ride on funded work. A concrete result from a side initiative makes leaders want to scale it, and directors find it easier to staff a team around an existing volunteer.  
**How.** Think two steps ahead on the roadmap and name the capabilities the work enables; show size, importance and effort. Reframe (pay once to drop the bug backlog to zero). Fix small debt as you go and attach improvements to feature work in the same code. Run a small side initiative, show a measurable result, then ask boldly for resources, offering to mentor or join.  
**Limits.** Hard when the value is real but hard to measure or the partner is non-technical. Debt in code about to be deprecated isn't worth large effort; early products should take on debt.  
**For a Staff Engineer.** Instead of 'we need to refactor billing', pitch 'this unblocks usage-based pricing next half', or fold the queue refactor into the Q3 launch that touches that code anyway and quote the incident hours saved.  
**Sources.** The Software Engineer's Guidebook ×4; The Manager's Path ×2; YouTube: ALifeEngineered ×2; The Staff Engineer's Path ×1 · evidence: assertion 5, first-hand 4 · situations: written-proposal, exec-update, decision-request, scope-negotiation

> "The value of these questions is that you start to treat big technical projects the same way as product initiatives." — The Manager's Path, Strategies for Handling Roadmap Uncertainty

### D8.110 Spread a practice by proving it and making results visible · `core`

**Rule.** To spread a practice without authority, do it yourself on your own team, measure and document the result, and make it visible until others ask, rather than lobbying, asking permission or mandating.  
**Why it works.** A request invites debate and refusal; a working, measured result removes objections and signals initiative. Seeing someone succeed creates a desire to copy without triggering resistance to being told, while forcing people doesn't make them value a practice. Good ideas alone don't reach people.  
**How.** Quietly pilot on your own team, measure it, write a usable guide, and share it without lobbying; put as much effort into getting results seen as into the work; for small improvements, build them and present them as done.  
**Limits.** It sometimes goes nowhere; it suits slow, decentralized change, not cases needing speed.  
**For a Staff Engineer.** Instead of proposing org-wide contract testing, adopt it on your service, publish the incident or defect-rate drop and a setup guide, and let other teams come to you.  
**Sources.** YouTube: askvinh ×3; YouTube: alexanderlyon ×2; An Elegant Puzzle ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 4, first-hand 2, anecdote 1 · situations: cross-team-alignment, written-proposal

> "Don’t ask everyone to adopt the practice, don’t lobby for change, just present the approach and your experience following it." — An Elegant Puzzle, 3.11 Model, document, and share

### D8.111 Get into decisions early, while they can still change · `core`

**Rule.** Join planning, reorgs and big decisions while the problem, options and criteria are still being defined, bring the engineering perspective, and involve the people whose support you'll need afterwards.  
**Why it works.** Big decisions are shaped upstream, so by decision time the outcome is often set and momentum is hard to reverse; organizations make unusual decisions without key input, and brief input beforehand is cheap and disproportionately valuable. Even a great choice fails if the people around it sabotage it.  
**How.** Engage when problem framing and evaluation criteria are drafted; bring senior engineers into prioritization and, when pulled into a time-sensitive decision, speak for engineering as a whole. Include the people who must support and execute the choice, not just those who evaluate it.  
**Limits.** Using the seat to push your own interests instead of engineering's.  
**For a Staff Engineer.** Get into the planning conversation where platform requirements are written, not the review that approves the finished proposal; when asked for quick input on a reorg, point out the on-call ownership gap before the announcement.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2; The First 90 Days ×1; The Hard Thing About Hard Things ×1 · evidence: assertion 4 · situations: decision-request, cross-team-alignment, exec-update, scope-negotiation

> "By the time the problem and the options have been defined, the actual choice may be a foregone conclusion." — The First 90 Days, Crafting Influence Strategies

### D8.112 Treat getting agreement as the work · `standard`

**Rule.** Being right about a change is less than half the battle; plan who will care, who sponsors it and how it gets over the line.  
**Why it works.** Ideas only become real through momentum built by other people; an insight the organisation won't adopt is worthless, like a design that ignores physics. Technical correctness alone creates no momentum.  
**How.** For each idea, plan how to make people care, who can sponsor it, and how to finish; budget time for alignment as core work.  
**For a Staff Engineer.** Before writing the RFC for a new data platform, map the sponsors and skeptics and plan the conversations; the doc is the smaller part.  
**Sources.** The Staff Engineer's Path ×2 · evidence: assertion 2 · situations: cross-team-alignment, written-proposal

> "That means knowing how to build momentum within your organization: figuring out who can sponsor your idea or help it spread, and how you can get it over the finish line and make it “real.”" — The Staff Engineer's Path, Rough Terrain

### D8.113 Make alignment two-way and build shared ownership · `standard`

**Rule.** Interview widely, test a straw man, and change your plan based on what stakeholders say, so they own the result.  
**Why it works.** Your own group only knows its own experiences; interviews uncover unseen problems and make interviewees feel part of the plan. Listening improves the plan, and dropping points nobody cares about removes friction. Consultation on the negotiable parts creates ownership; inconsistent leader behaviour destroys credibility.  
**How.** Interview many people beyond your friends, start broad, then test a straw man; drop what doesn't resonate and reinforce what does; consult on negotiable parts; carry the vision with stories and live it yourself.  
**Limits.** A vision undercut by your own inconsistent behaviour is worse than none.  
**For a Staff Engineer.** For a technical strategy, run 20 short interviews across teams, share a straw-man doc, and visibly revise it with their input before asking for sign-off.  
**Sources.** The Staff Engineer's Path ×2; The First 90 Days ×1 · evidence: assertion 2, first-hand 1 · situations: cross-team-alignment, written-proposal

> "Don’t forget that aligning doesn’t just mean convincing people of things. It goes both ways." — The Staff Engineer's Path, Nemawashi

### D8.114 Shop drafts around and write disagreement into the doc · `standard`

**Rule.** Iterate strategy docs with several stakeholders, write unresolved disagreements explicitly, and when there are parallel drafts, declare they all feed one document with a named merger.  
**Why it works.** First drafts are bad; iteration improves content and builds buy-in. Acknowledging dissent addresses it openly. Authors of competing drafts get invested and attack others' drafts if one is expected to win.  
**How.** Share early; add an 'open disagreements' section; name who merges and tiebreaks up front.  
**For a Staff Engineer.** For a technical strategy, collect input drafts from three tech leads, say up front you'll synthesise them, and list the unresolved points.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×1; The Staff Engineer's Path ×1 · evidence: first-hand 1, anecdote 1 · situations: written-proposal, cross-team-alignment

> "If there is feedback you disagree with, embrace the vision as an opportunity to address conflict by explicitly acknowledging disagreements within the vision text." — An Elegant Puzzle: Systems of Engineering Management, 3.3.3 Vision

### D8.115 Keep your sponsor aligned · `standard`

**Rule.** Check in with your sponsor at major checkpoints with short prepared summaries, keep confirming their support, and agree up front who breaks ties.  
**Why it works.** Sponsorship quietly wanes as circumstances change and is harder to regain than maintain; sponsors have little time and need highlights; deadlocks need a decider, and a distant sponsor deciding may pick a path nobody likes. Favourites who forget their position depends on a sponsor lose it.  
**How.** Summarise at milestones, not raw drafts; reconfirm support; set the tie-breaker early and use the sponsor as last resort; don't take your position for granted.  
**Limits.** Some sponsors want work in progress (The Staff Engineer's Path).  
**For a Staff Engineer.** For a multi-team migration, send your VP sponsor a one-page checkpoint each phase and agree early that the two tech leads decide before escalating.  
**Sources.** The Staff Engineer's Path ×3; The 48 Laws of Power ×1 · evidence: anecdote 2, assertion 2 · situations: cross-team-alignment, exec-update

> "If your sponsor believes you’re on the wrong path, you’ll want to find out before you spend a lot more time on it." — The Staff Engineer's Path, Get Aligned and Stay Aligned

### D8.116 Have a 50-word pitch a sponsor can repeat · `standard`

**Rule.** Before seeking a sponsor, polish an elevator pitch short and sharp enough to convince them and for them to repeat upward and sideways.  
**Why it works.** Executives are busy and rarely give a second try; detail doesn't create caring, the right angle does. A sponsor must defend the spend to their own peers.  
**How.** If you can't convince in about 50 words, rework the angle.  
**For a Staff Engineer.** Before asking a director to sponsor a reliability program, write the 50-word version they could say in their staff meeting.  
**Sources.** The Staff Engineer's Path ×2 · evidence: first-hand 1, assertion 1 · situations: decision-request, exec-update

> "if you can’t convince them in 50 words, you may not be able to convince them at all." — The Staff Engineer's Path, Get a Sponsor

### D8.117 Explain the concrete why instead of leaning on authority · `standard`

**Rule.** Give the purpose and concrete pain behind a request or change, and involve the people affected, instead of relying on authority or 'it's obviously right' to carry it.  
**Why it works.** People juggling priorities drop what they don't understand; authority lets weak justifications pass but people switch off or leave. Change that feels small to the driver feels scary to those affected, and people won't execute decisions they neither shaped nor understand. A tangible consequence is hard to argue with, and understanding the why lets people make better judgment calls and disagree usefully.  
**How.** State why it matters in concrete terms (lost time, money, extra work) when assigning, delegating or changing things, and bring affected people into the decision.  
**For a Staff Engineer.** When asking teams to adopt a new deployment standard, lead with the incident cost it addresses and let them shape the rollout, not 'leadership wants this'.  
**Sources.** An Elegant Puzzle ×1; The Hard Thing About Hard Things ×1; YouTube: JeffSu ×1; Radical Candor ×1; YouTube: NewelOfKnowledge ×1; YouTube: theseriouscto ×1 · evidence: assertion 4, first-hand 2 · situations: cross-team-alignment, written-proposal

> "while I had told the team “what” to do, I had not been clear about “why” I wanted them to do it. Clearly, my authority alone was not enough to get them to do what I wanted." — The Hard Thing About Hard Things, A GOOD PLACE TO WORK

### D8.118 Market internal tools until users spread them · `standard`

**Rule.** Actively market internal tools, using concrete success stories and real adoption data, until users recommend them to each other.  
**Why it works.** Useful solutions with cute names and buried docs go unused. A clear before/after story persuades other engineers and adoption grows team by team. Popularity precipitates popularity, so hiding usage data hurts uptake.  
**How.** Turn a fix for your team into reusable infrastructure, tell the 'we broke X, built this, prevented an outage' story, share real usage numbers, and make it discoverable wherever people search.  
**For a Staff Engineer.** Your internal testing library will not spread from a README; demo it at other teams' syncs with the outage it prevented, and post adoption numbers.  
**Sources.** The Staff Engineer's Path ×1; YouTube: ALifeEngineered ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: first-hand 2, anecdote 1 · situations: presenting, cross-team-alignment

> "I think a lot of career growth and socializing things really, like are dependent on the story that you tell." — YouTube: ALifeEngineered, _ToZs0OVAUs [10:10]

### D8.119 Move teams with metrics they can see · `standard`

**Rule.** Lead org-wide change without authority by making a metric explorable, attributing it to the responsible teams, benchmarking them and notifying them when it changes.  
**Why it works.** Most teams want to be responsible; contextual data about their own behaviour moves them without orders. Dashboards get ignored, but a timely push with a relevant change gives them something to act on.  
**How.** Build per-team metric views; send notifications on changes (absolute and vs peers); involve an exec only for laggards.  
**Limits.** The final stage usually needs an executive sponsor to reprioritize lagging teams.  
**For a Staff Engineer.** Send each team a monthly note on their cloud-cost change vs peers rather than lobbying for a cost mandate.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×2 · evidence: first-hand 2 · situations: cross-team-alignment

> "In particular, I’ve found metrics to be an extremely effective way to lead change with little or no organizational authority, and I wanted to write up how I’ve seen that work." — An Elegant Puzzle: Systems of Engineering Management, 3.5 Guiding broad organizational change with metrics

### D8.120 Build influence by owning one metric · `standard`

**Rule.** Before the title, pick one costly metric, set a small dated target and own it end to end with reversible slices.  
**Why it works.** A measured, undeniable win creates receipts that substitute for authority; small reversible changes avoid committees; diffuse effort leaves no story.  
**How.** Choose one expensive metric, set a ~30-day target, ship reversible improvements and report the result.  
**For a Staff Engineer.** Cut CI time by 40% in a month and show the graph; it buys credibility for the bigger platform proposal.  
**Sources.** YouTube: theseriouscto ×2 · evidence: assertion 2 · situations: promo-case

> "Set a small target and a date. Cut pages from 8 to 5 in four weeks. Undeniable beats ambitious." — YouTube: theseriouscto, 6FfEhsEsblU [00:00]

### D8.121 Back big proposals with real analysis and adjacent-team knowledge · `standard`

**Rule.** Ground any large cross-team proposal in deep design and in real knowledge of adjacent teams' priorities and capacity.  
**Why it works.** Persuaded teams expect a payoff; if things get worse, your credibility drops. Big architectural projects need other teams' work and alignment, so a proposal blind to their resources fails.  
**How.** Do the design work and analysis before pitching; talk to adjacent teams about priorities and capacity; describe a credible approach.  
**For a Staff Engineer.** Before pitching an event-bus re-architecture, map each consuming team's roadmap and staffing so the proposal includes a realistic adoption plan.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: assertion 2 · situations: written-proposal, cross-team-alignment

> "many teams it's going to take a lot more than a good idea to get that project off the ground" — YouTube: ALifeEngineered, kpK1YHq2iUg [09:04]

### D8.122 Time advocacy to the planning cycle · `standard`

**Rule.** Push new teams, investments and initiatives during planning, not right after plans are locked.  
**Why it works.** Prioritization is decided through headcount at specific points; outside that window ideas wait a quarter or more.  
**How.** Know your org's planning calendar and have your proposal ready before it opens.  
**For a Staff Engineer.** Draft the platform-team proposal a month before annual planning starts.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1 · evidence: first-hand 1, assertion 1 · situations: written-proposal, decision-request, cross-team-alignment

> "Prioritization ultimately means staffing, and staffing decisions happen during planning." — Staff Engineer: Leadership Beyond the Management Track, Do you spend time advocating for technology, practice, process or architectural change?

### D8.123 Only invest in initiatives the org actually backs · `standard`

**Rule.** Before putting serious time into a working group or cross-team initiative, check that leadership treats it as a real priority.  
**Why it works.** Groups without buy-in, time commitments, exit criteria and a decision process become talking shops; organizations optimize against visible misses and short horizons, so unbacked long-term fixes and 'glue' wins erode through indifference.  
**How.** Join a working group only if it has organizational buy-in, a clear time commitment, exit criteria and a way to decide. Test priority by trying to get the initiative onto quarterly goals; if leadership won't, reconsider. Do ignored work (glue, tooling) when it matters, as little as you can and no less.  
**Limits.** Teaching a company to value something it doesn't care about often fails.  
**For a Staff Engineer.** Before volunteering for a migration guild or a reliability working group, ask whether it is on the org's OKRs and who decides; if not, keep your investment small or push to get it prioritized first.  
**Sources.** The Staff Engineer's Path ×2; Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 3, first-hand 1 · situations: cross-team-alignment, saying-no, scope-negotiation

> "Working groups can be effective if there’s organizational buy-in, a clear time commitment, exit criteria, and a process for making decisions." — The Staff Engineer's Path, You’re invited to join a grassroots effort

### D8.124 Sell cross-org change at two levels · `niche`

**Rule.** Pitch an org-wide change with concrete how-to for engineers and worth-the-effort arguments for directors at the same time.  
**Why it works.** Engineers adopt when the change is usable; directors fund and mandate when they see value.  
**How.** Prepare two versions of the message and broker between the groups.  
**For a Staff Engineer.** For a new testing standard, give engineers a migration guide and directors the reduced incident rate.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 1 · situations: cross-team-alignment, exec-update

> "I think a key role for me was being able to both talk with engineers about the new tools at a concrete, how-do-I-use-this level, while also convincing director-level folks that it would be worth their effort to speak in SLOs." — Staff Engineer: Leadership Beyond the Management Track, Stephen Wan - Can you share a story of influencing your organization?

### D8.125 Sell change by the pain it removes for them · `niche`

**Rule.** To get another team on board, frame your change around the pain it removes for them.  
**Why it works.** People support initiatives that solve their own problems; asking about their pain turns them into advocates.  
**How.** Ask the other team what hurts, then present your change as the fix for that.  
**For a Staff Engineer.** Pitch a platform migration to product teams as 'no more Friday deploy freezes', after asking them what slows them down.  
**Sources.** YouTube: theseriouscto ×1 · evidence: first-hand 1 · situations: cross-team-alignment, written-proposal

> "One way that I would get tech support on board is okay, every time we do an update, you probably get slammed with tickets. Do you like that?" — YouTube: theseriouscto, AQx7qNHAK34 [00:00]

### D8.126 Hand your methods to believers with their own credibility · `niche`

**Rule.** When others must carry work whose value is tied to you, pick people who already succeeded with your approach and who bring credible experience of their own.  
**Why it works.** People helped by your methods trust them and can show results, and their own seniority keeps them from looking like stand-ins for you.  
**How.** Recruit adopters who have seen results; prefer experienced ones.  
**For a Staff Engineer.** To spread a new incident-review practice, ask leads from teams where it already worked to champion it in their orgs.  
**Sources.** YouTube: ALifeEngineered ×1 · evidence: first-hand 1 · situations: cross-team-alignment

> "I went back to my client roster and found happy clients that I had helped get promoted to the principal level." — YouTube: ALifeEngineered, Rm3noBbrSSc [07:02]

### D8.127 Shadow strategy meetings to learn how decisions are made · `niche`

**Rule.** Ask to shadow product, business and strategy meetings you're not normally in, observe without input, and track what actually gets resources.  
**Why it works.** Staff engineers usually see only engineering planning; seeing the system behind decisions lets you predict outcomes and act early. Decision quality depends on knowledge built up continuously before the decision arrives. The cost of asking is at most a no.  
**How.** Request to listen and learn; ask business questions; gather decision-relevant information in every conversation.  
**For a Staff Engineer.** Ask your director if you can silently attend the quarterly product prioritization meeting.  
**Sources.** The Software Engineer's Guidebook ×2; YouTube: theseriouscto ×1; The Hard Thing About Hard Things ×1 · evidence: assertion 3, first-hand 1 · situations: networking, skip-level

> "Sit in the meetings you're not required for. Ask business questions. Track what gets resources and what doesn't." — YouTube: theseriouscto, t2qRxvXSFjA [03:01]

### D8.128 Change org policy through a coalition and a written proposal · `niche`

**Rule.** To change a company-wide policy without authority, confirm peers agree it's a problem, then write a proposal framed in costs leaders care about and route it through the formal owners.  
**Why it works.** Agreement builds a coalition and evidence; a written doc backed by respected peers and tied to a business cost gives executives an easy yes.  
**How.** Gather agreeing peers; quantify the cost; partner with the policy's formal owners.  
**For a Staff Engineer.** To change the interview loop, gather fellow Staff engineers, quantify interviewer hours lost to attrition, and bring the proposal to recruiting leadership together.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: first-hand 2 · situations: written-proposal, cross-team-alignment

> "Essentially, we wrote a white paper, got feedback from a bunch of bar racers, got feedback from other people, worked with HR, who coincidentally was also writing a transfer policy paper" — YouTube: ALifeEngineered, AJq-bo9tSCs [40:31]

### D8.129 Let the doers present and answer hard questions candidly · `niche`

**Rule.** To build buy-in across a large group, let the teams doing the work present it, and have leaders answer hard questions candidly and unscripted.  
**Why it works.** Decisions look mysterious or sinister to people far from them; honest answers to tough questions persuade more than polished presentations.  
**How.** Put the implementers on stage; leave real time for open questions; answer without scripts.  
**For a Staff Engineer.** At an all-hands on a platform migration, have the engineers who built it demo it and take the skeptical questions alongside you.  
**Sources.** Radical Candor ×1 · evidence: first-hand 1 · situations: presenting, cross-team-alignment

> "When handled well, the answers the leaders give to the questions, which are often quite challenging, are usually more persuasive than the presentations." — Radical Candor, ALL-HANDS MEETINGS

### D8.130 Win small battles first; don't fight for every position · `niche`

**Rule.** When you can't win head-on, win small battles to improve your position, and be willing to give up contested local positions to win overall.  
**Why it works.** Attacking where opposition is strongest tends to fail; small wins build position step by step. Fighting over every area wastes effort and makes you predictable.  
**How.** Map the whole board: which fights matter for the overall goal; concede the rest; pick winnable early fights that strengthen your standing.  
**For a Staff Engineer.** If a platform consolidation is blocked by one powerful team, migrate the willing teams first and concede minor API-style disputes so the big change keeps momentum.  
**Sources.** The 48 Laws of Power ×1; YouTube: askvinh ×1 · evidence: anecdote 1, assertion 1 · situations: cross-team-alignment, scope-negotiation

> "don't take the battles head on where the enemies is its strongest when the little battles first take it one step at a time" — YouTube: askvinh, 7A0zt9sJMBw [00:00]

### D8.131 Follow more than you lead · `niche`

**Rule.** Save your push for true priorities and let others lead on things that won't matter to you in six months.  
**Why it works.** Leaders who always lead get early success that erodes; alternating preserves goodwill for what matters.  
**How.** Ask whether a topic will matter to you in six months before pushing.  
**For a Staff Engineer.** In a new team, defer on coding-style debates and save your capital for the data-model decision.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 1 · situations: new-role, design-review

> "I think this is the most important lesson I’ve learned over the past few years: the most effective leaders spend more time following than they do leading." — Staff Engineer: Leadership Beyond the Management Track, To lead, you have to follow

## 5. Leading change across teams

_Change lands when you learn the existing culture first, sequence it in waves, lower the cost for the teams who must move, and resolve cross-team friction directly and early._

### D8.132 Learn the culture and respect what exists before changing it · `core`

**Rule.** In a new team or role, absorb context first, keep and praise what works, treat today's low quality as normal history rather than someone's failure, and introduce change gradually even when you were hired to change things.  
**Why it works.** Newcomers lack information, so early moves misfire and cost credibility. A mandate from the top doesn't oblige peers to cooperate, and changes that ignore local norms trigger the organization's immune system. Cultures give people predictability and pride, so trashing everything removes energy you need; blame narratives land on the least powerful. People absorb only so much change, and in a once-successful group that still sees itself as successful, bold top-down moves fail.  
**How.** Spend at least a couple of weeks learning dynamics and local concepts; resist visible changes made to leave your mark. Name the good elements of the existing culture out loud and describe tech debt as the normal result of growth. Socialize your approach, build alliances sideways and down, and advocate your own view gradually.  
**Limits.** In a genuine turnaround, where everyone sees the crisis, bold top-down moves are allowed; replacing your vision wholesale with the leader's sacrifices the judgment that made you effective.  
**For a Staff Engineer.** In your first month as Staff in a new org, ship small fixes, map the politics, and open your first architecture review by naming what the current system gets right before proposing to replace it.  
**Sources.** The First 90 Days ×4; Staff Engineer: Leadership Beyond the Management Track ×2; The 48 Laws of Power ×1; The Software Engineer's Guidebook ×1; YouTube: ALifeEngineered ×1; The First 90 Days (Updated and Expanded) ×1 · evidence: assertion 7, anecdote 2, first-hand 1 · situations: new-role, cross-team-alignment, design-review

> "Even in situations (such as turnarounds) when you have been brought in explicitly to import new ways of doing things, you still have to learn about the organization’s culture and politics to socialize and customize your approach." — The First 90 Days, Overcoming Learning Roadblocks

### D8.133 Learn why things exist before changing them · `standard`

**Rule.** Before changing an existing structure or practice, or building something new, find out why it came to be and how the problem has already been solved.  
**Why it works.** Existing arrangements encode constraints and past efforts you can't see; tearing them down blindly destroys value and insults their builders. Most problems aren't new, and prior art leads to better solutions. Humility and curiosity earn respect and reveal safeguards that make local practices rational.  
**How.** Ask the history of a process before proposing changes; research internal and external prior art; in a new environment, seek to understand before imposing your playbook.  
**For a Staff Engineer.** Before proposing to remove a 'weird' deploy gate, ask who added it and after which incident.  
**Sources.** The First 90 Days ×1; The Staff Engineer's Path ×1; The Software Engineer's Guidebook ×1 · evidence: anecdote 2, assertion 1 · situations: new-role, design-review

> "Otherwise, you risk tearing down existing structures or processes without knowing why they were put there in the first place." — The First 90 Days, Overcoming Learning Roadblocks

### D8.134 Study why past attempts failed, plan around the obstacle · `standard`

**Rule.** Before starting or joining an initiative, learn its history and why earlier attempts failed, and plan around or attack the main obstacle first.  
**Why it works.** Past failures leave half-built systems and resentment; ignoring history alienates people whose enthusiasm you need. Many projects have an obstacle that defeated earlier attempts; clearing it convinces others. Contested problems stall because nobody plans buy-in. Considering obstacles up front links to higher achievement.  
**How.** Have many conversations first; ask what would guarantee failure and make its opposite your focus; define the end goal and plan to it including obstacles; treat organizational alignment as the core problem.  
**Limits.** A rigid plan can't handle sudden shifts; build in alternatives.  
**For a Staff Engineer.** Before proposing the third attempt at a monorepo, interview people from the last two and solve the build-time problem that killed them.  
**Sources.** The Staff Engineer's Path ×3; YouTube: NewelOfKnowledge ×1; The 48 Laws of Power ×1 · evidence: assertion 2, anecdote 2, research 1 · situations: new-role, cross-team-alignment

> "if you know where people got stymied in the past, you can take a different path or solve the hardest part of the problem first, so other people will be convinced the project is worth their effort." — The Staff Engineer's Path, Rough Terrain

### D8.135 Don't copy a recipe; learn the current context · `standard`

**Rule.** Don't assume a predecessor's or your old context's recipe will work here; borrow only from people who achieved the outcome, adapt it, and learn the new context by shipping to real users.  
**Why it works.** Circumstances never repeat exactly, and copying appeals mainly because it is easy. Requirements carried from a previous environment reflect that environment; only exposure to real users in the new one teaches what to build, and shipping forces you to learn what actually matters.  
**How.** Check whether the source of a method has actually achieved what you want; add something of your own; get a small version in front of real users (even ten) early rather than finishing requirements from memory.  
**For a Staff Engineer.** When joining a new org, resist re-implementing the platform you built at your last company; ship a thin slice to the new users and let their behaviour shape the design.  
**Sources.** The 48 Laws of Power ×1; YouTube: askvinh ×1; The Hard Thing About Hard Things ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 2, anecdote 1, first-hand 1 · situations: new-role, design-review

> "Paradoxically, the only way to do that was to ship and try to sell the wrong product. We would fall on our faces, but we would learn fast and do what was needed to survive." — The Hard Thing About Hard Things, THIS TIME WITH FEELING

### D8.136 Check readiness, then change in paced waves · `standard`

**Rule.** Before pushing a change, find which precondition is missing (awareness, diagnosis, a solid model, a plan, enough support) and work on that; then introduce change in distinct waves, one process change at a time, consolidating between them.  
**Why it works.** Change efforts stall at whichever stage was skipped: no awareness means denial, no support means a good plan never lands. Teams have little appetite for new process, and stacking changes causes resistance and nominal compliance. Pauses let people recover and show what works; nonstop change hides cause and effect.  
**How.** Check the conditions in order and work on the first missing one. Change one thing per project and wait for adoption before the next. Plan an initial burst, a learning lull, a bigger reshaping around months six to nine, then consolidation; staff early-win projects with skilled people and representatives of key groups.  
**For a Staff Engineer.** If your migration proposal keeps getting 'interesting, but not now', the missing step is awareness or support, not a better doc; and roll out the new design-doc template this quarter and the review board next, not both at once.  
**Sources.** The First 90 Days (Updated and Expanded) ×3; An Elegant Puzzle ×2; The First 90 Days ×1 · evidence: assertion 3, research 2, first-hand 1 · situations: new-role, cross-team-alignment, written-proposal

> "try to roll out one change at a time, and don’t roll out the next change until the previous change has enthusiastic compliance." — An Elegant Puzzle, 7.1 Tools for operating a growing organization

### D8.137 Introduce process with the why, framed in values people hold · `standard`

**Rule.** Explain why when introducing new process, frame it in values people already like (learning, transparency), and don't impose many at once.  
**Why it works.** Process imposed without explanation feels like bureaucracy and breeds resentment, even among people who would accept each practice individually. Engineers who hate 'structure' accept it when it connects to learning from failure and sharing lessons.  
**How.** State the purpose; call it learning and transparency, not structure; introduce changes one or two at a time.  
**For a Staff Engineer.** Roll out design-review templates as 'so we stop relearning the same lessons', one practice per quarter, not as a governance framework.  
**Sources.** The Manager's Path ×2 · evidence: first-hand 2 · situations: meeting-facilitation, cross-team-alignment

> "Instead of talking about structure, I talk about learning. Instead of talking about process, I talk about transparency." — The Manager's Path, Chapter 9. Bootstrapping Culture

### D8.138 Pull before you push · `standard`

**Rule.** Motivate with incentives and a shared vision first, and add pressure or mandated structure only where pull isn't enough.  
**Why it works.** Pull tools (shared vision, teamwork, incentives) create intrinsic desire and preserve goodwill; push tools (reporting, procedures, mandates) create accountability. Starting with the carrot keeps the stick available as an escalation.  
**How.** Combine push and pull deliberately, weighted to the situation; try incentives first and escalate to pressure only if they fail.  
**Limits.** Push alone fails in a realignment where people see no problem.  
**For a Staff Engineer.** To get teams onto the new observability stack, first offer better dashboards and free migration help; only then ask the VP to set a deadline.  
**Sources.** The First 90 Days (Updated and Expanded) ×1; YouTube: theseriouscto ×1 · evidence: assertion 1, anecdote 1 · situations: cross-team-alignment, team-crisis

> "In realignment situations, however, it may be challenging to create a sense of urgency. When this is the case, focus more attention on the pull side of the equation—for example, by defining a compelling vision for what the organization could become." — The First 90 Days (Updated and Expanded), 001.jpeg - FIGURE 7-2 Using push and pull tools to motivate people

### D8.139 Use shared diagnosis when people don't see the problem · `standard`

**Rule.** If people don't yet accept the problem, run a collective learning process instead of imposing a plan.  
**Why it works.** Imposing a plan on people who don't see the problem triggers silence or resistance; shared discovery erodes denial and makes it hard to refuse tough decisions.  
**How.** Involve people in diagnosing the problem, then options, then evaluation criteria; use plan-and-implement only when awareness, vision and alliances exist.  
**Limits.** Unnecessary when people already accept the problem and fixes are technical.  
**For a Staff Engineer.** Run a joint review of six months of incidents with the affected teams before proposing ownership changes.  
**Sources.** The First 90 Days ×2 · evidence: assertion 2 · situations: cross-team-alignment, team-crisis

> "Rather than mount a frontal assault on the organization’s defenses, you should engage in something akin to guerrilla warfare, slowly chipping away at people’s resistance and raising their awareness of the need for change." — The First 90 Days, Planning Versus Learning

### D8.140 Adapt your style to the situation · `standard`

**Rule.** Match your leadership style to the situation and mood: command in crisis, persuasion in drift; lead when you know the terrain, defer when others do.  
**Why it works.** People in crisis want direction; those who feel no crisis resist commands and must be persuaded through shared diagnosis. Each situation has a typical mood (confusion, despair, denial, complacency) that blocks progress. A change too far ahead of its time stirs anxiety. Healthy deference and assertiveness both fit context.  
**How.** Diagnose the mood and shift it; offer stability in turbulence, reform in stagnation.  
**Limits.** Crisis-style leaders move too fast in drifting orgs; consensus leaders too slow in crises. Deference can become submission; leadership can become bossy.  
**For a Staff Engineer.** During a major outage, give direct orders; in a complacent org with mounting tech debt, build shared diagnosis first.  
**Sources.** The First 90 Days ×2; The 48 Laws of Power ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 3, anecdote 1 · situations: team-crisis, new-role

> "The experienced turnaround person facing a realignment is at risk of moving too fast, needlessly causing resistance." — The First 90 Days, Managing Yourself

### D8.141 Make sense of change before you explain it · `standard`

**Rule.** Privately work out what a change means for the team and business, then give people an honest interpretation of it.  
**Why it works.** Followers want to know what leaders see coming and plan to do; honest sense-making helps the organization adapt. Sense-giving only works after real sense-making, so homework first lets you offer a coherent meaning instead of raw facts.  
**How.** Scan for internal and external changes; interpret expectations and business impact privately; then roll out your interpretation and direction.  
**Limits.** It fails when it turns into spin or PR.  
**For a Staff Engineer.** After a reorg announcement, take a day to work out what it means for your systems' ownership before posting your read to the team.  
**Sources.** YouTube: alexanderlyon ×5 · evidence: assertion 3, research 2 · situations: layoffs, team-crisis, exec-update

> "Before a CEO says anything publicly about what they're noticing, they have to read the situation, interpret what's expected of them, and figure out what they actually think" — YouTube: alexanderlyon, r1i0a8zQnP0 [02:03]

### D8.142 When direction shifts, negotiate the transition · `standard`

**Rule.** When strategy changes or the team is hit by attrition or many new hires, push for a controlled transition and renegotiate expectations with stakeholders early, then explain the change calmly.  
**Why it works.** Abrupt changes make people feel like cogs and expose a middle leader as powerless; structural shocks temporarily reduce output, and early expectation-setting prevents the team being judged against its old pace.  
**How.** Ask for time to finish in-flight work and early involvement in the new work; tell leadership how output will dip; explain reasons to the team calmly and with enthusiasm.  
**For a Staff Engineer.** When a reorg moves your team to a new product area, negotiate two weeks to land the in-flight migration and tell the new stakeholders explicitly that velocity will dip for a quarter.  
**Sources.** The Manager's Path ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 2 · situations: scope-negotiation, team-crisis, 1on1-manager

> "The calmer you can be in the face of these changes, and the better you can show (or fake) enthusiasm for the new direction, the easier the transition will be for your whole team." — The Manager's Path, Strategies for Handling Roadmap Uncertainty

### D8.143 Heal team rivalries with shared goals · `standard`

**Rule.** Expect us-versus-them hostility between groups and counter it with goals that can only be reached together, not with more pleasant contact.  
**Why it works.** Splitting people into named groups is enough to trigger in-group favoritism; competition and perceived threats to the group's welfare or reputation escalate it to open hostility. Cooperation toward common goals makes rivals experience each other as allies. Seeing an in-group member's friendship with someone from the other group softens onlookers, as does evidence that the others share the same emotional reactions.  
**How.** Create shared goals requiring both groups. Make your good relationships with the rival group visible. Show you share their basic reactions.  
**Limits.** Social contact alone while the rivalry remains can make things worse; light connections are often fragile and short-lived.  
**For a Staff Engineer.** When platform and product teams blame each other, set up a joint goal like a shared reliability target, and be seen pairing with the other team's lead.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×5 · evidence: research 5 · situations: cross-team-alignment, conflict-with-peer

> "The crucial procedure was the researcher’s imposition of common goals on the groups." — Influence: The Psychology of Persuasion (New and Expanded), Contact and Cooperation

### D8.144 Run cross-team migrations to completion · `standard`

**Rule.** Design migrations with the hardest teams first, stop new usage of the old way, push status to managers, apply pressure on holdouts, finish the long tail yourself, and never leave one half-done.  
**Why it works.** Easy teams give false confidence while hard cases reveal flaws and convince others. Blocking new usage turns time into an ally; managers prioritize, so a non-migrating team means leadership hasn't prioritized it. Holdouts need costs to move. Teams adopting your migration bet their trust; one abandoned effort makes everyone suspicious.  
**How.** Embed with atypical teams; freeze legacy usage; report to management chains; withdraw support or hand holdouts ownership of the old path; finish.  
**Limits.** Hardball tactics need organizational support and must not break customers.  
**For a Staff Engineer.** For a logging migration, pilot with the oddest service, block new use of the old library in CI, and send status to directors.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×3; The Staff Engineer's Path ×1 · evidence: first-hand 3, assertion 1 · situations: cross-team-alignment, exec-update

> "This is always the first step, because it turns time into your friend. Instead of falling behind by default, you’re now making progress by default." — An Elegant Puzzle: Systems of Engineering Management, 3.6.2 Running good migrations

### D8.145 Drive migrations by lowering the cost for other teams · `standard`

**Rule.** Get teams through a breaking change by shrinking its blast radius, automating the easy majority, treating docs and tools as products, doing the migration work for them where you can, and telling both sides' stories.  
**Why it works.** Client teams have no incentive to spend time migrating, and org-wide change fails when it depends on every team's goodwill. The more teams forced to act, the more pushback. Lower cost raises success and earns permission for future changes, and reversible tools reduce fear. Narratives get distorted ('infra wants new toys') when both sides are usually reasonable.  
**How.** Estimate blast radius and look for ways to reduce it; automate and build self-service; make the right thing easy and the wrong thing hard; open the PRs in their repos yourself; explain why the work matters and why it's hard for the teams asked to do it.  
**Limits.** Doing the PRs requires consuming repos to have decent CI/CD; the smallest-blast-radius option isn't always right.  
**For a Staff Engineer.** Ship a codemod that migrates 80% of call sites, or open migration PRs in 30 consumer repos yourself, rather than asking 40 teams to update manually.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×2; YouTube: ALifeEngineered ×1; The Staff Engineer's Path ×1; The Software Engineer's Guidebook ×1 · evidence: first-hand 3, assertion 1, anecdote 1 · situations: cross-team-alignment, conflict-with-peer

> "And so we eventually came up with the conclusion that if we opened a PR on every single person's repo doing the migration for them, it would probably work." — YouTube: ALifeEngineered, hOYzvUQKq8s [38:22]

### D8.146 Telegraph direction changes early · `standard`

**Rule.** Signal a direction change (like a deprecation) before details are ready, and ask teams to list what it affects.  
**Why it works.** Early signals stop new investment in the old path and let some teams move on their own. Making managers enumerate impact forces real planning and gives you concrete material to communicate upward; knowing the originator's goals lets you merge them with work in flight.  
**How.** Announce intent early, even without dates. Ask teams to list affected projects, and ask the initiative's originator for its goals.  
**For a Staff Engineer.** Announce 'we intend to deprecate the v1 service next year' now; teams stop building on it today, making the later migration smaller.  
**Sources.** The Staff Engineer's Path ×1; The Manager's Path ×1 · evidence: assertion 2 · situations: cross-team-alignment, exec-update

> "Be clear about what your broad direction is, even if you don’t know the details yet." — The Staff Engineer's Path, Telegraph what’s coming

### D8.147 Talk to dependents before changing shared systems · `standard`

**Rule.** Before changing a shared system, talk to the teams that depend on it and keep your work visible with updates and docs.  
**Why it works.** Technical elegance built in isolation breaks other teams' workflows and leaves no one able to help; silence turns a strong engineer into a liability.  
**How.** Consult dependent teams first, then post regular updates and documentation as you go.  
**For a Staff Engineer.** Before refactoring the shared auth library, review the plan with its top consumers and post weekly progress in their channels.  
**Sources.** YouTube: theseriouscto ×2 · evidence: first-hand 2 · situations: cross-team-alignment, written-proposal

> "Mistake number one, zero stakeholder communication. Didn't talk to you. Didn't ask how other teams use the system. My perfect API broke five internal workflows instantly." — YouTube: theseriouscto, CS-NR5qYoPg [00:00]

### D8.148 Don't throw work over the wall · `standard`

**Rule.** Involve partner and operating teams from planning and work side by side, shipping in small increments.  
**Why it works.** Handoffs without shared planning cause rework, outages and finger-pointing; early collaboration uses partner expertise and catches problems sooner.  
**How.** Bring QA, SRE and other partners into planning.  
**For a Staff Engineer.** Bring SRE into the design of a new service rather than handing them a finished system to run.  
**Sources.** The Software Engineer's Guidebook ×1; YouTube: theseriouscto ×1 · evidence: first-hand 1, assertion 1 · situations: cross-team-alignment

> "The core idea is simple: get developers and operations to collaborate early and often." — YouTube: theseriouscto, gcUyKx4pN58 [02:07]

### D8.149 Connect the dots across silos · `standard`

**Rule.** Build an org-wide view of what teams are doing and act as the connector between teams that don't talk: listen across silos, send the summary nobody sends, make overdue introductions and document how projects connect.  
**Why it works.** Each team sees only its slice and organizations drift into silos that stop sharing information; most slowdowns are human and poor working relationships usually come from information gaps. Someone with the global picture can spot the dependency that will block a goal, and small ambiguous signals spotted early let you act before change is obvious.  
**How.** Keep connections with teams you no longer work with; write cross-team summaries; introduce people; talk about how parts of the organization fit together; treat small data points as possible early signals. If you design orgs, put badly-coordinating teams close together.  
**Limits.** Jumping from one or two instances to a big conclusion can be wrong; this context is much harder to build if you start late in a large organization.  
**For a Staff Engineer.** Noticing three teams each building their own retry logic, write the one-page 'how these efforts interact' doc, introduce the leads and propose one shared library before they diverge.  
**Sources.** YouTube: alexanderlyon ×5; Staff Engineer: Leadership Beyond the Management Track ×2; An Elegant Puzzle: Systems of Engineering Management ×1; The Staff Engineer's Path ×1 · evidence: assertion 4, first-hand 2, anecdote 2, research 1 · situations: cross-team-alignment, exec-update, written-proposal

> "bridge gaps by sending the email summary nobody is sending, introducing two people who should have spoken a month ago, or writing a document to show how projects connect to each other." — The Staff Engineer's Path, If the Terrain Is Still Difficult to Navigate, Be a Bridge

### D8.150 Resolve team-to-team conflict directly and from their side · `standard`

**Rule.** Resolve inter-team conflict by engaging the counterpart yourself with a low-downside ask, and by having each side experience the other's constraints.  
**Why it works.** Each side's complaints come from not seeing the other's problems. Resolving from your own level, instead of relaying through managers and waiting, shows senior influence.  
**How.** Go directly to the counterpart; make the ask cheap to accept. For persistent conflicts, have leaders swap roles or shadow each other.  
**For a Staff Engineer.** When your roadmap collides with another team's goals, talk to their tech lead directly with a small ask instead of escalating through PMs.  
**Sources.** The Hard Thing About Hard Things ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 2 · situations: cross-team-alignment, conflict-with-peer

> "you have to work through your product manager, or through your management, instead of directly with the counterpart on the other side." — YouTube: ALifeEngineered, v3Pn71WQmOI [39:21]

### D8.151 Fix misalignment with a direct conversation first · `standard`

**Rule.** When someone's direction seems misaligned, talk to them directly before proposing process, and show work in phases so misalignment surfaces early.  
**Why it works.** Misalignment usually comes from missing context on both sides; a quick conversation avoids years of process. Early feedback catches mismatch before effort is wasted.  
**How.** Have the conversation; share intermediate work.  
**For a Staff Engineer.** If a team is building a parallel queue system, call their lead before writing a governance proposal.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: theseriouscto ×1 · evidence: assertion 2 · situations: cross-team-alignment, design-review

> "As much as they’re missing your context, you’re missing theirs, and a quick conversation can often prevent years of unnecessary process." — Staff Engineer: Leadership Beyond the Management Track, Technical vectors

### D8.152 Unblock cross-team dependencies peer to peer, offering to do the work · `standard`

**Rule.** When another team won't prioritise what you need, talk engineer to engineer first, state what you need, why and the impact, and offer to do the work yourselves with their review before escalating.  
**Why it works.** Peer contact is faster and preserves the relationship. Teams prioritise requests whose stakes they understand; the other team has already committed to its stakeholders and often over-estimates your request, so offering your own engineers removes the blocker. Empathy for their constraints avoids defensiveness, and stepping in builds a network that makes future asks easier.  
**How.** Reach out directly; explain need, reason and consequence; offer to do the work with their review; escalate to managers for roadmap priority only once direct options are exhausted, with context and acknowledgment of their constraints.  
**Limits.** Doing the work yourself takes longer than expected because you need their context (The Software Engineer's Guidebook).  
**For a Staff Engineer.** When the auth team can't fit your change, pair with their engineer on a PR instead of escalating to both directors.  
**Sources.** The Software Engineer's Guidebook ×3; YouTube: ALifeEngineered ×1 · evidence: assertion 3, first-hand 1 · situations: cross-team-alignment

> "Pull in help from above by escalating to managers to help prioritize work on the other team’s roadmap. Before doing this, I suggest always trying engineer-to-engineer communication." — The Software Engineer's Guidebook, Engineering dependencies

### D8.153 Co-create alignment in the room · `standard`

**Rule.** Do early alignment and co-creation live, with every affected role present, before moving to async.  
**Why it works.** Face-to-face carries tone, expression and real-time back-and-forth so people build shared meaning; conversation produces joint understanding rather than delivering pre-formed ideas; people commit to timelines they helped set and disagreements surface while fixable.  
**How.** Hold one kickoff with every role touching delivery and set expectations together; meet live in early stages, then move routine work async.  
**Limits.** Face-to-face is costly for routine transmission; issuing directives and disappearing ('seagull management') gets ignored.  
**For a Staff Engineer.** Kick off a cross-team project with a live session including PM, QA, SRE and consumers rather than circulating a finished doc for sign-off.  
**Sources.** YouTube: alexanderlyon ×2; YouTube: theseriouscto ×1 · evidence: first-hand 2, research 1 · situations: cross-team-alignment, meeting-facilitation

> "you don't want to be going around like a bully or a seagull manager and just telling people what to do and then disappearing you need to sit down with these folks and really understand discuss what needs to be done" — YouTube: theseriouscto, whC4Vjn7uUw [05:05]

### D8.154 Hold back a pivot until you're ready to execute · `niche`

**Rule.** Don't reveal a contingency plan or pivot before you're ready to execute it if it would undermine the work people must keep doing now.  
**Why it works.** Once people know a different future is coming, everyone wants to work on it, collapsing the current effort you still depend on.  
**How.** Prepare the contingency privately with those who need to know; announce when ready to act.  
**Limits.** Staff without the full picture may worry and push back on decisions that look irrational from their vantage point.  
**For a Staff Engineer.** If you're scoping a replacement for a system the team must keep stable this quarter, keep the exploration small until the plan is approved and staffed.  
**Sources.** The Hard Thing About Hard Things ×1 · evidence: first-hand 1 · situations: team-crisis

> "Doing so would have instantly doomed the only business we were in, as everyone would want to work on the future and not the past." — The Hard Thing About Hard Things, IF YOU ARE GOING TO EAT SHIT, DON’T NIBBLE

### D8.155 Win the executor before escalating · `niche`

**Rule.** Before escalating over someone's head, win the buy-in of the person who will actually do the work.  
**Why it works.** Even if their leader backs you, the direct report executes; winning them through shared goals, resources and rapport is what gets the work done.  
**How.** Build rapport with the doer; offer resources.  
**Limits.** In more top-down cultures, earlier escalation may work.  
**For a Staff Engineer.** Winning the senior engineer on the partner team matters more than their director's nod.  
**Sources.** YouTube: JeffSu ×1 · evidence: first-hand 1 · situations: cross-team-alignment

> "it's usually their direct report who is responsible for the actual execution so" — YouTube: JeffSu, j9YeEQR8nKQ [04:00]

### D8.156 Respect other teams' processes when you need something · `niche`

**Rule.** Before demanding another team 'just click the button', recognize your request is one of many and that approving it shares responsibility; use their standard process.  
**Why it works.** The other team may be understaffed or rebuilding its process; approvals transfer accountability, so they're cautious.  
**How.** Go through their intake; make it easy and low-risk for them to say yes.  
**For a Staff Engineer.** File the firewall change through the security team's queue with risk notes instead of pinging their lead to approve it now.  
**Sources.** The Staff Engineer's Path ×1 · evidence: first-hand 1 · situations: cross-team-alignment

> "Bear in mind that other teams often take on accountability when they give approval." — The Staff Engineer's Path, Blocked by a Single Button Click

### D8.157 Don't commit another team's time for them · `niche`

**Rule.** Get the owning team's agreement before adding something they must maintain.  
**Why it works.** Listing a team in code owners doesn't mean they understood or agreed to own a change; unagreed ownership is hidden debt.  
**How.** Ask explicitly before handing a team new maintenance burden.  
**Limits.** Overkill for local, reversible refactors that keep contracts and patterns.  
**For a Staff Engineer.** Before adding a new shared library to the platform team's CODEOWNERS, get their lead's explicit yes.  
**Sources.** YouTube: theseriouscto ×1 · evidence: research 1 · situations: cross-team-alignment

> "You can propose another way to do it, but you can't commit another team's time or accept their risk for them." — YouTube: theseriouscto, VMqv_3FbVFY [03:01]

### D8.158 Share history selectively · `niche`

**Rule.** Filter historical context for what helps, and leave room to retry past failures.  
**Why it works.** Long history discourages useful attempts, though some failures point to still-present hard problems.  
**How.** Share the lessons that bear on the current plan, not everything.  
**For a Staff Engineer.** When a new team proposes something tried before, explain the specific obstacle instead of 'we tried that'.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 1 · situations: design-review, giving-feedback

> "It would take deliberate effort to review that history and ask myself, “Why is this information helpful or relevant to them?”" — Staff Engineer: Leadership Beyond the Management Track, Did you ever find that your context made it harder to move forward?

### D8.159 Land technical strategy with the whole business · `niche`

**Rule.** Drive org-wide technical change by integrating with sales, ops and marketing and winning buy-in at every level.  
**Why it works.** Technology chosen in isolation fails to land; departments acting alone produce disconnected efforts and blame; change sticks only when execs, managers and staff believe it's essential.  
**How.** Co-design implementation with the non-engineering functions it touches, present one unified strategy, and actively sell it at each level while expecting resistance.  
**For a Staff Engineer.** For an observability or data-platform overhaul, involve support and sales ops early so the rollout fits how they work rather than surprising them.  
**Sources.** YouTube: theseriouscto ×2 · evidence: first-hand 1, assertion 1 · situations: cross-team-alignment, written-proposal

> "A CDO has to get buy-in from every corner of the company—convincing execs, managers, and employees that this digital transformation isn’t just another passing trend, but essential for survival. And yeah, there’s resistance. Always." — YouTube: theseriouscto, uDLtt4cI0jg [02:03]

### D8.160 Judge belief and execution by behaviour, not words · `niche`

**Rule.** Judge whether people believe in something, or whether a strategy is being carried out, by what they do, not what they say.  
**Why it works.** Opinions cost nothing; behaviour shows conviction and reveals whether a problem lies in the plan or its execution.  
**How.** Watch actions and resource allocation over statements.  
**For a Staff Engineer.** If teams say they support the new API but keep shipping on the old one, treat that as the real signal.  
**Sources.** The First 90 Days ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 2 · situations: cross-team-alignment

> "Look at how your group’s strategic direction is being implemented—what people are *doing* and not what they are saying." — The First 90 Days, Assess Implementation

### D8.161 Be ready to drop your own idea · `niche`

**Rule.** Be willing to drop even your own 'perfect' idea mid-execution when real feedback from users or other teams points elsewhere.  
**Why it works.** Attachment to your plan makes you defend it against signal; staying flexible keeps you credible and the work relevant.  
**How.** Watch real-time feedback and pivot openly when it contradicts your plan.  
**For a Staff Engineer.** Publicly retiring your own RFC when pilot teams show it does not fit their needs builds more credibility than defending it.  
**Sources.** YouTube: JeffSu ×1 · evidence: first-hand 1 · situations: design-review, cross-team-alignment

> "so you can't really let your ego get in the way which is something i may or may" — YouTube: JeffSu, NL-pmvydNe8 [04:04]

## 6. Making decisions: rights, methods and timing

_Make explicit who decides and how before debating, push decisions to whoever holds the facts with one accountable owner, size deliberation to reversibility, decide when it's good enough, then commit._

### D8.162 Say how the decision will be made before discussing it · `core`

**Rule.** Before discussion starts, make explicit what decision is needed, by when, who decides, who is consulted, who can veto and who is informed, and whether a conversation is advice or decision; when you ask for input, mean it.  
**Why it works.** Inviting everyone to share views creates an implied expectation of shared decision rights, so when someone then decides alone people feel betrayed. People can tell when a decision is already locked, and fake consultation produces venting and lower trust. Divergent unspoken assumptions escalate into power battles and surprise vetoes; groups with an explicit shared process decide better (Hirokawa). Consensus isn't required: people commit to decisions they understand.  
**How.** State whether you are deciding, consulting or seeking consensus. Separate open discussion from the decision; when ownership is unclear, agree jointly on 'who decides and how'. Involve people who care, know or must agree, and as few as still gives quality and support. When you own a decision, decide; when they own it, give your view once and respect the call.  
**Limits.** This is not a call for consensus on every decision; involving people who add nothing slows things, and without organizational support for the deciding role you may not be set up to succeed.  
**For a Staff Engineer.** At the top of an RFC write 'feedback closes Friday, the platform lead decides, security has a veto', and before a cross-team design debate say whether you're advising or deciding.  
**Sources.** Crucial Conversations ×6; Difficult Conversations ×2; YouTube: askvinh ×1; YouTube: alexanderlyon ×1; High Output Management ×1; The Staff Engineer's Path ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 6, anecdote 5, research 1, first-hand 1 · situations: decision-request, meeting-facilitation, cross-team-alignment, design-review, written-proposal

> "Once you’ve decided how you’ll decide, make sure everyone knows." — Crucial Conversations, Say It Out Loud

### D8.163 Push decisions to the people closest to the facts · `core`

**Rule.** Delegate decisions to the lowest competent level, to those with the most relevant knowledge, with experienced judgment present and balanced representation; aim for a team that can decide without you.  
**Why it works.** People with direct knowledge decide better and faster, and the team isn't bottlenecked on the leader; when whoever is senior in the room decides, decisions get worse and smart people disengage. Experience tempers technical expertise. Each side of a shared decision leans to its own concerns, so balance gives an even-handed result. Tight control without exit conditions keeps you the bottleneck.  
**How.** Delegate to people whose incentives point to the org's good and who see wider implications. Mix technical knowledge with experienced judgment and let everyone speak as equals; publish agendas; give two orgs sharing a decision roughly equal representation. If you must take control, state when and how you'll hand it back.  
**Limits.** People given scope who don't understand the larger implications of their choices may make unwise calls.  
**For a Staff Engineer.** Let the team that owns the data decide schema questions within agreed principles, and instead of escalating a two-team API dispute, put both tech leads plus an experienced engineer from each side in a room with equal voice.  
**Sources.** Radical Candor ×3; High Output Management ×3; The First 90 Days ×1; The Software Engineer's Guidebook ×1; YouTube: theseriouscto ×1 · evidence: first-hand 7, assertion 2 · situations: decision-request, design-review, cross-team-alignment, meeting-facilitation

> "kick-ass bosses often do not decide themselves, but rather create a clear decision-making process that empowers people closest to the facts to make as many decisions as possible." — Radical Candor, You’re not the decider (usually)

### D8.164 Broad input, then one named owner decides · `core`

**Rule.** Avoid design by committee and stalled consensus: agree goals and criteria first, gather wide input, then let one fully informed owner make the call and take the heat.  
**Why it works.** Committees almost always produce incremental change and consensus drifts toward the safe, weakness-free option or stalls; a small owner can make bold choices and restores momentum. Shared criteria move disagreement from people to standards, so even losers feel it was fair. When options are tied, the person who builds and maintains it carries the burden, so their call is fair.  
**How.** Write down requirements and decision criteria, name the owner, and list who is consulted and informed. The owner consults widely, decides, and tests widely. Break ties by letting the builder/maintainer choose.  
**For a Staff Engineer.** When the org has argued about the service mesh for months, propose: 'Let's agree the requirements, X owns the decision by a date, and we'll record who was consulted.' It ends bikeshedding without anyone pulling rank.  
**Sources.** The Software Engineer's Guidebook ×2; An Elegant Puzzle ×1; Staff Engineer: Leadership Beyond the Management Track ×1; The First 90 Days ×1; The Hard Thing About Hard Things ×1; The Manager's Path ×1 · evidence: assertion 6, first-hand 1 · situations: decision-request, design-review, cross-team-alignment, conflict-with-peer

> "identifying that a short–term piece of “org work” is at a standstill because consensus wasn’t achieved, encouraging an involved peer to take ownership of making a decision (with proper feedback from interested parties), and drive it to completion." — Staff Engineer: Leadership Beyond the Management Track, Ras Kasa Williams - Staff Engineer at Mailchimp / Where do you feel most impactful as a Staff-plus engineer?

### D8.165 Decide when it's good enough · `core`

**Rule.** Don't let a decision drift: consult, weigh the trade-offs, and decide once you're past about 51% confident, timebox research, or deliberately choose to wait.  
**Why it works.** Not deciding keeps the status quo and its uncertainty, and every dependent decision must hedge. Certainty rarely arrives and decisions always involve incomplete information, time pressure and politics; people who wait for certainty stall. A good-enough decision lets work move and produces new information. Leaders who decide and explain their reasoning build trust.  
**How.** Consult affected people, list trade-offs, decide, explain your reasoning and own being wrong. If no decision comes, keep options open, make a documented best guess shared with the decider, or agree with your sponsor to stop. In uncertain phases pick a strategy and change it if it fails.  
**Limits.** For high-stakes, long-term decisions 51% is too low; postponing is reasonable when deciding costs more than it returns. Frequent reversals get expensive in large organizations, and keeping options open makes solutions costlier.  
**For a Staff Engineer.** When a design debate has looped for three weeks, write 'decision by Friday; here is my call and reasoning' and move the team forward instead of commissioning more research.  
**Sources.** YouTube: NewelOfKnowledge ×4; The Staff Engineer's Path ×3; YouTube: alexanderlyon ×2; The Manager's Path ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 8, first-hand 3 · situations: decision-request, design-review, deadline-pressure

> "Not deciding is in itself a decision to maintain the status quo, as well as the uncertainty that surrounds it." — The Staff Engineer's Path, Not deciding is a decision (just usually not a good one)

### D8.166 Match debate and design care to reversibility · `core`

**Rule.** Decide cheap-to-reverse choices fast and put discussion time and design care into the few one-way decisions and lasting leverage points like interfaces and data models.  
**Why it works.** Almost no software decision is final; with a rollback plan the cost of being wrong is low while deadlock costs time for certain. Trivial issues are easiest to discuss and absorb attention, leaving hard questions unexamined, while under-investigating one-way doors causes lasting damage. Interfaces, stateful systems and data models are hardest to change later, and in fast-moving fields today's good choice can flip within months.  
**How.** Classify each decision as reversible or one-way and size debate and prototyping to match; redirect meetings from reversible details to irreversible ones. Concede on reversible choices rather than stay deadlocked; build course-correction in. Invest extra in interfaces, schemas and data models, and avoid locking into fast-changing tools.  
**Limits.** Telling the two kinds apart takes experience; for a decision very expensive to reverse, don't concede just to break deadlock.  
**For a Staff Engineer.** In a design review, label the library choice a two-way door behind a feature flag and spend the hour on the schema and public API, which will outlive everything else in the doc.  
**Sources.** YouTube: ALifeEngineered ×4; The Software Engineer's Guidebook ×2; The Staff Engineer's Path ×2; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 6, first-hand 2, anecdote 1 · situations: design-review, decision-request, meeting-facilitation, conflict-with-peer

> "For two-way doors, there’s little point in debating the decision too much, or doing extensive prototyping." — The Software Engineer's Guidebook, 4. ONE-WAY DOOR VS TWO-WAY DOOR DECISIONS

### D8.167 Disagree, then commit fully · `core`

**Rule.** Argue your case before the decision, then commit to it and present a united front, even if you disagreed.  
**Why it works.** Honest, informed people often still disagree; organizations run on commitment, not universal agreement. Visible splits among leaders confuse and divide the wider organization, so disagreements belong in the forum where strategy is hashed out. Insisting on agreement often serves the persuader's comfort rather than the work.  
**How.** Speak up and state your case clearly while understanding the other side; air disagreements with peers one-on-one or in the leadership forum. Once decided, commit and stop trying to convince people who have committed. If evidence later shows the decision was wrong, reopen it through a fresh open discussion, not quiet resistance. Don't use 'disagree and commit' to force a commitment when there was no real debate.  
**Limits.** Letting go is hard when you feel unheard. Weaponized disagree-and-commit bulldozes people and costs goodwill; forcing through may be efficient short-term or in wartime but rarely wins friends.  
**For a Staff Engineer.** After losing the build-vs-buy debate, back the chosen vendor publicly in your team's channel; if the integration data later shows it failing, bring that evidence back to the decision forum.  
**Sources.** High Output Management ×3; The Manager's Path ×2; The Software Engineer's Guidebook ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 4, first-hand 3 · situations: decision-request, cross-team-alignment, conflict-with-peer

> "so long as the participants commit to back the decision, that is a satisfactory outcome." — High Output Management, 016.jpeg - The ideal decision-making process

### D8.168 Choose the decision method to fit the stakes · `standard`

**Rule.** Pick command, consult, vote or consensus per decision by trading involvement and commitment against speed: consensus for important calls everyone must back, private rankings to narrow options, a coin flip for trivia, and don't hide behind votes for decisions you should own.  
**Why it works.** More involvement raises commitment but slows things; consult-and-decide is faster but you may spend the time later selling it. Voting leaves losers who may not commit and, as a routine, breeds coalitions; consensus forces people to voice views and combine alternatives, and heard holdouts usually go along. Averaged private rankings quickly show favoured options. For low stakes, deliberating costs more than choosing well.  
**How.** Use voting only when everyone agrees to support the outcome; aim for consensus or a heard two-thirds supermajority on big calls; use private ratings to shortlist but not decide; own bad-news decisions yourself; let the group discuss fully even with expert input.  
**Limits.** Overusing involvement grinds things to a halt; consensus can tip into groupthink or, with an inexperienced team, end in an imposed decision anyway; random choice is not for important decisions.  
**For a Staff Engineer.** For a language choice affecting five teams, consult each lead and decide as the owner rather than running a poll that leaves a resentful minority; use a quick private vote to drop weak options in an architecture forum.  
**Sources.** YouTube: alexanderlyon ×5; Crucial Conversations ×2; The First 90 Days ×1; The Manager's Path ×1 · evidence: first-hand 4, assertion 3, research 1, anecdote 1 · situations: decision-request, meeting-facilitation

> "Increased involvement brings the benefit of increased commitment, but also the curse of decreased decision-making efficiency." — Crucial Conversations, The Four Methods of Decision-Making

### D8.169 Sort who decides what · `standard`

**Rule.** Sort decisions into ones you make, ones you delegate to the person with the most information, and ones the group resolves; calibrate as trust grows.  
**Why it works.** Deciding everything alone breeds resentment and blame; deciding nothing lets quick decisions drag. The engineer closest to the problem usually has the best answer, and backing them builds trust. As stakeholder trust grows you can merely inform on small decisions and consult only on high-impact ones.  
**How.** State the question clearly, decide who decides, and communicate the outcome. Consult the team and let the most informed person make the call, then back it. Judge which calls you can make on the spot instead of deferring everything to your manager.  
**For a Staff Engineer.** As tech lead for a multi-team project, write down which choices you own, which each team owns, and which go to the group, so nobody waits on you for a schema field name.  
**Sources.** The Software Engineer's Guidebook ×2; The Manager's Path ×1 · evidence: assertion 3 · situations: decision-request, 1on1-manager, cross-team-alignment

> "Determine which decisions must be made by you, which decisions should be delegated to others with more expertise, and which decisions require the whole team to resolve." — The Manager's Path, Lead Technical Decisions

### D8.170 One owner and a default for every decision · `standard`

**Rule.** Give each decision one accountable owner, a due date and the default that happens if nobody decides.  
**Why it works.** Shared ownership means nobody decides; naming the default exposes the risk of not deciding; routing everything through a manager accumulates waiting and duplication.  
**How.** Track open decisions with owner, date and default; give recurring decisions an owner, response time and escalation path; kill meetings and reports that change no decision.  
**For a Staff Engineer.** Keep a decision log for your cross-team initiative; 'owner: X, due Friday, default: we keep the old schema' gets stalled calls made.  
**Sources.** YouTube: theseriouscto ×3 · evidence: assertion 3 · situations: decision-request, cross-team-alignment

> "Teams love pretending no decision has been made. But inaction is a decision. Naming the default exposes the risk." — YouTube: theseriouscto, Nq3D8cnULHo [07:04]

### D8.171 Give every leadership role a single owner · `standard`

**Rule.** Don't put two people jointly in one leadership role; name a single final decision maker even when the conversation is awkward.  
**Why it works.** Shared authority spares the leaders an uncomfortable conversation but makes everyone else get double approval, slows direction setting and removes accountability; the lines blur further over time.  
**How.** Have the 'who's in charge' conversation; pick one owner.  
**Limits.** Extra meetings or carving up the job mitigate it only very briefly.  
**For a Staff Engineer.** If you and another Staff engineer are both 'tech lead' on a project, agree which of you breaks ties, or ask your manager to decide.  
**Sources.** The Hard Thing About Hard Things ×2 · evidence: assertion 1, first-hand 1 · situations: cross-team-alignment, decision-request

> "Because the founders do not have the courage to decide who is in charge, every employee suffers the inconvenience of double approval." — The Hard Thing About Hard Things, THE FINE LINE BETWEEN FEAR AND COURAGE

### D8.172 Decentralize architecture decisions with advice and records · `standard`

**Rule.** Let anyone make an architecture decision if they consult those affected and record it with reasons.  
**Why it works.** A single architect is a bottleneck and total freedom is chaos; the advice process keeps speed with accountability; recorded reasons survive people leaving.  
**How.** Consult the people who will live with it; write an ADR with the reasoning.  
**For a Staff Engineer.** Staff engineers can scale by coaching teams through the advice process and ADRs instead of approving every design themselves.  
**Sources.** YouTube: theseriouscto ×2 · evidence: first-hand 1, assertion 1 · situations: design-review

> "Anyone can make a call, but they have to talk to the people who live with it." — YouTube: theseriouscto, P1YtHRfJQX4 [01:01]

### D8.173 Announce intent with an objection deadline · `standard`

**Rule.** Instead of asking permission, announce what you're going to do, that it's reversible and when, and invite objections by a deadline.  
**Why it works.** Waiting for explicit approval lets decisions drift and open-ended feedback rounds invite bikeshedding; long approval rounds can kill time-sensitive opportunities. A stated default moves the burden onto anyone who disagrees while giving people context, a voice and a real chance to stop risky changes, and keeps responsibility with you.  
**How.** Write a one-page decision; state the plan, its reversibility and the objection deadline; proceed unless someone raises good reasons; then measure and adapt openly.  
**Limits.** It looks arrogant if you guess and hide; it only works when done transparently.  
**For a Staff Engineer.** Post 'We'll switch the default build to the new toolchain on the 15th unless someone flags a blocker' rather than waiting for every team to approve.  
**Sources.** YouTube: ALifeEngineered ×2; YouTube: theseriouscto ×2; The Staff Engineer's Path ×1 · evidence: assertion 4, first-hand 1 · situations: decision-request, written-proposal

> "The ‘radiator’ keeps responsibility if things go sour. It doesn’t transfer the blame the way seeking permission does." — The Staff Engineer's Path, Take Ownership

### D8.174 Aim for rough consensus, not unanimity · `standard`

**Rule.** Test for objections rather than approval, and don't force agreement when people are too far apart; move the topic to a smaller group or escalate.  
**Why it works.** Waiting for everyone to agree can take forever, which quietly picks the status quo; lack of strong disagreement is enough to move forward. Pushing for agreement when positions are far apart puts so much pressure on the discussion that it rarely ends well.  
**How.** Ask 'can anyone not live with this?' instead of 'does everyone agree?'. Read the room; when the gap is too big, take it offline to a smaller group or escalate.  
**Limits.** If rough consensus still cannot produce an answer, someone with authority has to make the call.  
**For a Staff Engineer.** In a cross-team RFC, close the comment period by asking for blocking objections only, and escalate to the owning director when two teams are truly deadlocked rather than grinding through another meeting.  
**Sources.** The Staff Engineer's Path ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: anecdote 1, assertion 1 · situations: cross-team-alignment, decision-request, meeting-facilitation

> "Do try to get aligned, but don’t block on full consensus: you might be waiting forever, and so you’re back to implicitly choosing the status quo." — The Staff Engineer's Path, Building consensus

### D8.175 When consensus fails, the accountable person decides · `standard`

**Rule.** Let the real issues be aired, push for consensus, and if it doesn't come, the person with the full picture and accountability decides on incomplete information, naming the disagreement openly.  
**Why it works.** Early comments are superficial, so premature closure misses the real issues, but endless searching for consensus lets a group drift. Decisions are always made with a fraction of hindsight's information; people without all the pieces give advice logical from their view but wrong for the whole, and the accountable person can't hedge responsibility. Naming the disagreement and grounding the call in your role lets others comply without conceding they were wrong.  
**How.** Let discussion run until substantive issues surface, then call for consensus; if none emerges, decide or escalate to the senior decider. Collect all data, stop soliciting recommendations from people who lack context, decide, acknowledge the disagreement and secure commitment.  
**Limits.** Most things should still be delegated; invoke authority only after genuine attempts to resolve the disagreement fail. Reluctance to use position power prolongs discussion (High Output Management).  
**For a Staff Engineer.** On a rollback-vs-fix-forward call, gather facts fast and say 'I know some of you disagree; we're rolling back, here's why'; in a contentious RFC, surface the real objections, then ask the accountable director to decide.  
**Sources.** The Hard Thing About Hard Things ×2; High Output Management ×2 · evidence: first-hand 3, assertion 1 · situations: decision-request, incident-postmortem, team-crisis, meeting-facilitation, design-review

> "The most difficult decisions (and often the most important) are difficult precisely because they will be deeply unpopular with the CEO’s most important constituencies (employees, investors, and customers)." — The Hard Thing About Hard Things, HOW TO EVALUATE CEOs

### D8.176 Make decisions final and stop relitigating · `standard`

**Rule.** Treat most decisions as single-owner calls, make them final once made, and when a constraint comes from outside, make it work instead of reopening it.  
**Why it works.** Decisions that can be appealed are just more debate; frequent overrides make the decision process meaningless. Much of what looks like a boss's choice is passing on external demands, so debating it wastes effort.  
**How.** Name one owner; once decided, close it; use any veto rarely and announce it in advance; channel energy into execution of imposed constraints.  
**Limits.** If veto power is used often, decision meetings become meaningless.  
**For a Staff Engineer.** When leadership fixes a launch date for regulatory reasons, stop arguing the date in design reviews and redirect the discussion to what scope fits it.  
**Sources.** Crucial Conversations ×1; Radical Candor ×1 · evidence: assertion 2 · situations: decision-request, deadline-pressure

> "It’s important that the decisions are final, otherwise they’ll always be appealed and will really be debates, not decisions." — Radical Candor, “BIG DECISION” MEETINGS

### D8.177 Pick your battles by the cost of being wrong · `standard`

**Rule.** Decide whether to keep fighting by the consequences of being wrong and whether it touches core values; disagree and commit on the rest.  
**Why it works.** Being right rarely changes minds and a won argument can cost the goodwill you need. Most disputes are about which workable path to take; reserving firmness for what matters keeps credibility and shows judgment.  
**How.** Ask: would giving in change who I am, or cause unacceptable harm? If not, argue execution freely then commit.  
**Limits.** Wanting to die on every hill is immaturity.  
**For a Staff Engineer.** Commit on the team's choice of ORM; make a big deal of skipping auth on a public endpoint.  
**Sources.** How to Win Friends and Influence People (updated 2022) ×1; YouTube: ALifeEngineered ×1; YouTube: JeffersonFisher ×1 · evidence: first-hand 2, assertion 1 · situations: design-review, pushback-from-senior

> "this was not the hill that I wanted to die on because the consequences weren't as bad, so I strongly disagreed with the decision, but I decided to lean into it." — YouTube: ALifeEngineered, v3Pn71WQmOI [42:23]

### D8.178 Ignore sunk costs · `standard`

**Rule.** Decide whether to continue an effort by its future value, not by what has already been invested.  
**Why it works.** The more effort invested, the stronger the urge to continue, because we hate admitting we were wrong and loss aversion makes stopping feel like waste, even though past investment is irrecoverable and irrelevant. The same fallacy keeps people in the wrong career path for decades.  
**How.** Periodically revisit commitments and ask whether you still have a reason to persist. Be willing to reverse course, including on career paths that turn out wrong.  
**Limits.** Sometimes persisting is worth it; judge on prospective benefit. Some people genuinely find one lifelong path.  
**For a Staff Engineer.** When a year-old migration keeps slipping, argue for continuing or stopping on remaining cost and benefit, not on 'we've already spent four quarters on it'.  
**Sources.** YouTube: NewelOfKnowledge ×4; YouTube: askvinh ×1 · evidence: assertion 3, first-hand 2 · situations: decision-request, scope-negotiation

> "don't think about the benefits this investment has already brought you but think about the potential benefits or lack their of this investment could bring you in the future" — YouTube: NewelOfKnowledge, bXG2FSzR6VQ [03:02]

### D8.179 Make sure decisions get made and recorded · `standard`

**Rule.** Your job in technical direction is to ensure decisions get made, made well and written down, not to make them all: keep a searchable decision log with context, owners and the 'obvious' knowledge behind each.  
**Why it works.** Organizations stall on unmade or unrecorded decisions; written owners and decisions prevent drift and re-litigation. Turnover erases the people who remember why things are the way they are. A tight recurring decision forum with partners from other functions forces decisions, stress-tests them, builds allies and keeps you from being the bottleneck.  
**How.** Run a short weekly decision review, ideally with a rotating partner from another function; record outcomes with named owners committed in writing, where people will search for them.  
**For a Staff Engineer.** A 30-minute weekly decision review with an ADR per decision lets you point to 'we decided this in March, owner X, because Y' instead of re-arguing it every reorg.  
**Sources.** The Staff Engineer's Path ×2; YouTube: theseriouscto ×2; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 3, first-hand 1, anecdote 1 · situations: decision-request, cross-team-alignment, design-review, new-role

> "All decisions were documented in a decision log and we committed specific owners – in writing – to carry them forward." — Staff Engineer: Leadership Beyond the Management Track, Damian Schenkelman - Can you share a story of influencing your organization?

### D8.180 Write down the trade-offs you chose · `standard`

**Rule.** Record decisions and proposals with explicit trade-offs (cost, risk, value, and who chose them), translated into the other side's terms, so compromises are deliberate.  
**Why it works.** Architecture is trade-off accounting; others can only engage when costs and benefits are explicit. Stakeholders silently optimize for different trade-offs, and unacknowledged ones lead to over-engineering or debt nobody chose. Recording cost from day one stops unexamined drift.  
**How.** Before proposing or arguing with another team, write the trade-offs, including dollar cost, and who chose them; add a trade-offs section to ADRs and design docs.  
**Limits.** ADRs should make decisions visible, not slow them down.  
**For a Staff Engineer.** Put a 'trade-offs chosen' section in every design doc (monthly cost, operational risk, expected latency gain) so the business owns the speed-over-flexibility call with you.  
**Sources.** YouTube: theseriouscto ×4 · evidence: anecdote 3, assertion 1 · situations: written-proposal, design-review, decision-request

> "Before you propose some solution, write down the trade-offs. Before you argue with another team, translate your point into cost, risk, and value." — YouTube: theseriouscto, EsB401dN5b4 [05:05]

### D8.181 Settle contentious issues with a crisp either/or · `niche`

**Rule.** When a group is stuck on a contentious issue, make a clear, enforceable either/or decision and illustrate it with one vivid example rather than a fuzzy compromise.  
**Why it works.** Often the discomfort comes from ambiguity, not the policy; a crisp rule people can remember settles it, while a middle ground can't be enforced.  
**How.** State the rule in binary terms with a memorable example.  
**Limits.** Notice your own bias if you're the one most affected.  
**For a Staff Engineer.** Instead of 'minimise direct DB access', rule 'no service reads another service's tables - e.g. billing can't query users'.  
**Sources.** The Hard Thing About Hard Things ×1 · evidence: first-hand 1 · situations: decision-request, cross-team-alignment

> "Sometimes an organization doesn’t need a solution; it just needs clarity." — The Hard Thing About Hard Things, CONCERNING THE GOING CONCERN

### D8.182 Decide for company, team, then yourself · `niche`

**Rule.** Make decisions by what's right for the company, then the team, then yourself, while checking that the team actually wants to continue and not just you.  
**Why it works.** The ordering checks externalities and avoids self-serving choices; caring for yourself guards against burnout leaking onto the team. A leader's drive can mask team exhaustion.  
**How.** Apply the ordering; quietly check with trusted reports before major continue-or-exit decisions.  
**Limits.** Asking too widely can panic the organization.  
**For a Staff Engineer.** Before volunteering your team for another quarter of a draining migration, ask your leads honestly if they have the energy.  
**Sources.** An Elegant Puzzle ×1; The Hard Thing About Hard Things ×1 · evidence: first-hand 2 · situations: decision-request, team-crisis

> "do the right thing for the company, the right thing for the team, and the right thing for yourself, in that order." — An Elegant Puzzle, 4.3.5 Your company, your team, yourself

### D8.183 Back careful evaluation over consensus and market signals · `niche`

**Rule.** Trust a careful technical evaluation, and your own view of what is possible, over popular opinion or what customers currently ask for.  
**Why it works.** Consensus is efficient at agreeing, not at being right, and popular metrics can mislead about quality. Customers only know what they want from the current product; the innovator sees what is possible.  
**How.** Do the evaluation yourself and act on it even when conventional wisdom points elsewhere; be willing to override existing requirements when you can see further.  
**Limits.** Requires the courage to go against data you know; misjudging it is costly.  
**For a Staff Engineer.** When the org is about to pick a vendor because 'everyone uses it', a Staff engineer's rigorous bake-off is the evidence that can override the herd.  
**Sources.** The Hard Thing About Hard Things ×2 · evidence: first-hand 2 · situations: design-review, pushback-from-senior

> "No, markets weren’t “efficient” at finding the truth; they were just very efficient at converging on a conclusion—often the wrong conclusion." — The Hard Thing About Hard Things, SURVIVAL OF THE FITTEST

### D8.184 Decide build vs buy before code is written · `niche`

**Rule.** Make build-vs-buy decisions before anyone writes code, accounting for engineers' bias toward building.  
**Why it works.** Once people invest in an internal effort, attachment distorts evaluation; building is more fun and more rewarded at promotion than vendor work.  
**How.** Decide upfront; name the incentive bias.  
**Limits.** There is no universal rule; successful companies often ignore 'own the core, buy the rest'.  
**For a Staff Engineer.** Before the team starts prototyping an in-house feature-flag system, run the buy analysis.  
**Sources.** The Hard Thing About Hard Things ×1; The Software Engineer's Guidebook ×1 · evidence: first-hand 1, assertion 1 · situations: design-review, decision-request

> "Early in my career as an engineer, I’d learned that all decisions were objective until the first line of code was written. After that, all decisions were emotional." — The Hard Thing About Hard Things, SURVIVAL OF THE FITTEST

### D8.185 Check whether others are mirroring your hesitation · `niche`

**Rule.** When the people around you favour the opposite of what you believe, check whether they are just reflecting your own visible ambivalence before giving in.  
**Why it works.** Advisers often back the option they think the decision-maker wants; your hesitation becomes their data, and crowd pressure makes a 70-30 call feel like 51-49.  
**How.** Notice how much doubt you have shown. Ask advisers for their independent view, then weigh it against your own conviction.  
**For a Staff Engineer.** If your team suddenly prefers the design you were wavering on, check whether your own doubts in the last review steered them.  
**Sources.** The Hard Thing About Hard Things ×1 · evidence: anecdote 1 · situations: decision-request, design-review

> "It turns out that the most important data point driving their earlier preference for selling the company was Hamlet’s initial ambivalence—the team supported the decision they thought the CEO wanted." — The Hard Thing About Hard Things, WHEN MAKING THE RIGHT CHOICE REQUIRES INTELLIGENCE AND COURAGE

### D8.186 Surface the time horizon behind priority conflicts · `niche`

**Rule.** When people disagree about priorities, name the time frame each side is optimising for.  
**Why it works.** Most priority conflicts come from unstated, differing assumptions about time frame, not facts; naming the horizon turns a clash into a shared question.  
**How.** Ask 'are we optimising for this quarter or two years out?' and agree the horizon before arguing options.  
**For a Staff Engineer.** In a roadmap fight between shipping a feature and paying down a migration, ask each side what horizon they're judging by.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: first-hand 1 · situations: cross-team-alignment, design-review, scope-negotiation

> "When folks disagree about which problems to work on, I find that the conflict is most frequently rooted in different assumptions about the correct time frame to optimize for." — An Elegant Puzzle: Systems of Engineering Management, 3.2.2 Problem selection

### D8.187 Depersonalize with data · `niche`

**Rule.** Ground contentious decisions in rigorous data and analysis.  
**Why it works.** When facts dominate, discussions become less about personalities and feelings, reducing resistance from those losing out.  
**How.** Bring the analysis to the table before the argument becomes about people.  
**For a Staff Engineer.** When deciding which team's service gets deprecated, lead with usage and incident data so it isn't read as a judgment on the team.  
**Sources.** Power: Why Some People Have It and Others Don't ×1 · evidence: anecdote 1 · situations: decision-request, conflict-with-peer, cross-team-alignment

> "so that facts would dominate the discussion and make strategic issues less about personalities and feelings." — Power: Why Some People Have It and Others Don't, DON’T TAKE THINGS PERSONALLY—MAKE IMPORTANT RELATIONSHIPS WORK

## 7. Debate, dissent and pressure-testing ideas

_Take a position, question confident claims, make dissent safe and expected, seek evidence you're wrong, and stress-test plans before committing; aim for the best outcome, not the win._

### D8.188 State your own position, with reasons · `core`

**Rule.** In meetings and design debates, engage disagreement and state a clear position with your reasons at least once, then open it for discussion, instead of only asking questions, staying neutral or staying silent.  
**Why it works.** Only about 20% of group members ever state a view; a reasoned position stands out and builds credibility, and a positive case for one option sounds more decisive than arguing against another. Disagreement is inevitable given different incentives and information, and surfacing it lets people learn why each thinks as they do. Neutrality feels safe but signals indecision and fear of being wrong, and over time people stop asking your opinion. Silence lets bad decisions proceed.  
**How.** Say 'I'd go with X because Y. What am I missing?' rather than 'either could work'. Argue for your option, raise technical concerns out loud even against your boss, and talk to the people you disagree with. If not ready to go first, explicitly back someone else's view with your own reasons.  
**Limits.** Stating a position is riskier than asking questions, because your own view is on the line.  
**For a Staff Engineer.** In a design review, say which option you'd pick and why ('option B because of the failure modes, but I want to hear objections') rather than giving a balanced non-answer.  
**Sources.** YouTube: alexanderlyon ×4; YouTube: theseriouscto ×1; The Software Engineer's Guidebook ×1; Power: Why Some People Have It and Others Don't ×1; YouTube: askvinh ×1 · evidence: first-hand 4, assertion 4 · situations: design-review, decision-request, meeting-facilitation, pushback-from-senior, conflict-with-peer

> "So if you're ready to stretch your assertiveness, start sharing your point of view at least once per meeting." — YouTube: alexanderlyon, G02sSztvpG4 [05:05]

### D8.189 Seek the best outcome, not the win · `core`

**Rule.** Go into contested discussions to understand needs and reach the best decision, not to win people over to your solution.  
**Why it works.** Trying to win makes the meeting zero-sum: even if you win you learn nothing, nobody leaves energized, and peers often just give up. Conviction plus charisma can win arguments even when you're wrong, and urgent one-way persuasion hardens resistance. A senior leader who argues purely on technical merits becomes just another engineer and loses the strategic vantage only they bring.  
**How.** Agree on the problem and everyone's needs first; be willing to leave your starting position; assume missing context explains conflicting views. State the other side's reasons as rationally as your own. Argue with humility, restrain your persuasive force with your own team, and second-guess decisions you pushed. Frame technical debates with strategic and non-technical context.  
**For a Staff Engineer.** In a heated design review, open by restating the other team's constraints fairly and ask what would make both work, rather than out-arguing them with benchmarks.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2; The Manager's Path ×1; The Charisma Myth ×1; Difficult Conversations ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 3, anecdote 2, assertion 1 · situations: design-review, conflict-with-peer, cross-team-alignment

> "The most effective engineers go into each meeting with the goal of agreeing on the problem at hand, understanding the needs and perspectives within the room, and identifying what needs to happen to align on an approach." — Staff Engineer: Leadership Beyond the Management Track, Listen, clarify and read the room

### D8.190 Tell powerful people what you actually think · `core`

**Rule.** Use your vantage point to tell leaders uncomfortable truths candidly and early, including objecting to directives you believe are harmful, framed as a request rather than blame.  
**Why it works.** Leaders are surrounded by yes-people and can't see what your position shows you; staying silent while a bad directive plays out makes you part of the failure. People who raise risky issues without triggering defensiveness become the ones others rely on. New ideas are easily heard as an indictment of past decisions, which triggers defensiveness, and people-pleasing is exhausting and unhelpful.  
**How.** Say what you see and why it matters, with evidence; phrase changes as requests; raise issues early and calmly rather than after long frustration; decide yourself which requests get your time.  
**Limits.** Speaking out abruptly after long frustration can hurt your career; you'll only be heard if you've built a reputation for being trustworthy and correct.  
**For a Staff Engineer.** When a VP's pet initiative has a scaling flaw only you can see, raise it in your 1:1 as 'can we look at X before launch' with the data, rather than quietly executing a plan you think will sink the quarter.  
**Tensions.** The 48 Laws of Power, see D2.059 (48 Laws) advises reading leaders' desires and framing changes as their wishes, versus YouTube: ALifeEngineered saying to state your view rather than anticipate what they want.  
**Sources.** Difficult Conversations ×2; YouTube: ALifeEngineered ×2; Crucial Conversations ×1; The Staff Engineer's Path ×1 · evidence: first-hand 2, assertion 2, research 1, anecdote 1 · situations: pushback-from-senior, 1on1-manager, skip-level, exec-update, saying-no

> "One of the most commonly cited skills people associated with them was their ability to raise emotionally and politically risky issues in a way that others couldn’t." — Crucial Conversations, Increase Your Influence

### D8.191 Question the assumptions under confident claims · `standard`

**Rule.** When someone states a confident claim, surface and test the assumptions underneath it before accepting it.  
**Why it works.** Rooms defer to confident speakers, especially leaders, and people treat their own assumptions as facts; unexamined assumptions drive many big decisions. Challenging premises (strategy, metrics, rules of evidence) forces others to renegotiate what was taken for granted and draws attention to you. Simply agreeing with the room adds no signal.  
**How.** Ask the obvious questions; name the assumption behind the claim and ask what it rests on. Question the frame everyone takes for granted rather than only arguing within it.  
**For a Staff Engineer.** When a director asserts 'we need to rewrite this service', ask which load, cost or team assumption makes that true before the room starts planning the rewrite.  
**Sources.** YouTube: alexanderlyon ×2; Power: Why Some People Have It and Others Don't ×1; YouTube: theseriouscto ×1 · evidence: assertion 3, research 1 · situations: design-review, decision-request, pushback-from-senior

> "unexamined assumptions drive" — YouTube: alexanderlyon, tycEIMnRpxs [09:08]

### D8.192 Treat easy agreement as a warning; stress-test the favourite · `standard`

**Rule.** Get all views, including controversial ones, into the open, and when a group agrees quickly, assign someone to dissent or argue a credible opposite yourself so candidate solutions are stress-tested rather than passed on popularity.  
**Why it works.** Groups converge too easily and unanimity often hides untested assumptions; a group decides only as well as the information it shares. Effective groups are better at identifying solutions that won't work, while ineffective ones overvalue harmony (Hirokawa). A formal duty to dissent legitimizes pushback, and a confident counter-view shows whether conviction is real.  
**How.** Ask explicitly for dissent; make someone responsible for it; float a credible opposing idea and see whether people can explain why it's wrong; run a structured critique of each option before selecting.  
**Limits.** A truly absurd counter-position gets dismissed and teaches nothing; keep it credible.  
**For a Staff Engineer.** When an architecture review nods a proposal through in five minutes, argue the strongest case for the rejected alternative and require each option's failure modes in writing.  
**Sources.** YouTube: ALifeEngineered ×2; YouTube: alexanderlyon ×2; Radical Candor ×1; Crucial Conversations ×1 · evidence: anecdote 3, research 2, first-hand 1 · situations: design-review, meeting-facilitation, decision-request

> "If everyone around the table agreed, that was a red flag. Somebody *had* to take up the dissenting voice." — Radical Candor, Create an obligation to dissent

### D8.193 Make dissent safe and expected · `standard`

**Rule.** Explain why you want debate and make contributing a requirement, so quiet or harmony-minded people put their disagreements on the table.  
**Why it works.** People key off the leader's mood and hold back when unsure whether pushback is wanted; some experience debate as aggression unless they understand its purpose. Members who value cohesion hide disagreement, producing false consensus and worse decisions, and the best idea may never surface.  
**How.** Set a positive tone and explain up front that the debate is meant to improve the work. Make contribution an explicit expectation rather than an invitation, and make it clearly safe to disagree.  
**Limits.** Only works if people in the room are genuinely safe, with aligned goals and trust.  
**For a Staff Engineer.** When running a design review with mixed seniority, open by saying you expect each person to name their biggest concern, so juniors are not left guessing whether challenging you is welcome.  
**Sources.** Radical Candor ×1; YouTube: JeffersonFisher ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 2, assertion 1 · situations: meeting-facilitation, design-review

> "Because if somebody sits over there and holds their stuff and they don't put it in the middle of the table while everybody else is out beating stuff in the middle of the table, the best idea still hasn't made it out yet." — YouTube: JeffersonFisher, L3dID9caPxQ [09:06]

### D8.194 Silence is not agreement · `standard`

**Rule.** Do not read a group's calm or silence as agreement; everyone may be watching everyone else and mistaking shared hesitation for a verdict.  
**Why it works.** In ambiguous moments each person looks to others for cues while trying to appear unflustered, so the group 'learns' that inaction is correct. When many follow the crowd, each may only be reacting to the others, so an innocent error can snowball into confident consensus.  
**How.** When you are going along with the group, periodically check its direction against the facts and your own judgment. Treat the absence of reaction as unknown, not as approval.  
**For a Staff Engineer.** In an incident channel where nobody is escalating, don't assume someone else has it; and in a review, no comments does not mean the doc was read and endorsed.  
**Sources.** Influence: The Psychology of Persuasion (New and Expanded) ×3 · evidence: research 2, anecdote 1 · situations: meeting-facilitation, incident-postmortem, decision-request

> "Each Jonestowner looked to the actions of surrounding individuals to assess the situation and—finding calmness because everyone else, too, was surreptitiously assessing rather than reacting—“learned” that patient turn-taking was the correct behavior." — Influence: The Psychology of Persuasion (New and Expanded), Monkey Island

### D8.195 Invite real disagreement with your proposals · `standard`

**Rule.** Bring proposals with your reasoning and an explicit invitation to disagree, and gather views privately before people commit publicly.  
**Why it works.** A senior author's draft anchors reviewers, who defer unless invited to push back. People who announce a view resist changing it publicly, causing deadlock. Recommendations backed by context-aware analysis persuade and keep people committed; orders by authority rarely work. Inclusion teaches less experienced engineers how decisions are made.  
**How.** Present research, trade-offs and a recommendation people are free to reject. Flag which choices in your draft are arbitrary. Collect positions privately (written comments, anonymous poll) before discussion. Let junior engineers challenge your reasoning.  
**Limits.** When time is very short, decide-and-announce is faster. 'Strong opinions weakly held' only works if you make it crystal clear that is what is happening.  
**For a Staff Engineer.** When you post a design as Staff, add a section 'decisions I'm unsure about' and ask for written comments before the review meeting, so juniors critique the doc instead of nodding along to your title.  
**Sources.** The Software Engineer's Guidebook ×1; The Staff Engineer's Path ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 2, assertion 1, research 1 · situations: design-review, written-proposal, decision-request

> "Make absolutely sure that anyone who has more knowledge than you on this system will feel safe disagreeing with you." — The Staff Engineer's Path, Writing

### D8.196 Hunt for evidence you're wrong, especially as you gain power · `standard`

**Rule.** Actively seek information that contradicts your view, keep a few trusted people whose job is to question you, and make it safe to bring you bad news, while still holding a view of your own.  
**Why it works.** Once we see a pattern we overweight confirming evidence, and strong expectations filter out anomalies. People avoid passing bad or contrary news upward, so rising influence creates an echo chamber where you believe your own hype. Deep listening reliably yields fresh perspective even when it doesn't change your mind.  
**How.** Name two or three people to poke holes; listen to opposing ideas fully before responding; seek facts that contradict your story, including your own contribution; publicly admit mistakes and judge ideas on data, not on who proposed them; when pieces don't add up, assume your frame is wrong.  
**Limits.** Openness does not mean abandoning your point of view.  
**For a Staff Engineer.** When your proposal gets no pushback, send it to the peer most likely to disagree and ask what would make it fail; at Staff level people stop volunteering it.  
**Sources.** YouTube: alexanderlyon ×5; YouTube: askvinh ×1; Crucial Conversations ×1; Power: Why Some People Have It and Others Don't ×1; Never Split the Difference ×1 · evidence: anecdote 5, research 2, first-hand 1, assertion 1 · situations: design-review, receiving-criticism, incident-postmortem

> "once you increase an influence most people surround themselves with others that are going to agree with them" — YouTube: askvinh, 1mtniSaH2Ns [00:00]

### D8.197 Seek people who think differently · `standard`

**Rule.** Deliberately bring specialists and people with different backgrounds or clashing problem-solving styles into your plans and reviews.  
**Why it works.** A room of people who think like you can't beat your own answer and constant agreement breeds an echo chamber. Outsiders bring patterns from other domains, and someone who asks about what you find obvious exposes hidden assumptions and gaps.  
**How.** Invite people better than you in their discipline, or who always question your premises, to review plans early; for something new, put diverse people together under focused time pressure; ask for dissent when everyone defers to you.  
**Limits.** Diversity pursued for appearances rather than better ideas doesn't help.  
**For a Staff Engineer.** Before finalising a technical strategy, have a Staff engineer from another org, an SRE and a product lead poke holes in it.  
**Sources.** YouTube: askvinh ×3; YouTube: JeffersonFisher ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 5 · situations: design-review, written-proposal

> "Because if everybody in the room is as dumb as me, how are we going to get a better solution than I could have got by myself, right?" — YouTube: JeffersonFisher, L3dID9caPxQ [16:09]

### D8.198 Plan from what can go wrong: run a pre-mortem · `standard`

**Rule.** Before committing to an approach, imagine it has failed and ask how; require every proposal and launch to answer 'how can this fail?'.  
**Why it works.** Most 'planning' is a hoped-for outcome; anticipated problems no longer surprise you. Asking for failure stories makes raising problems the expected task, so concerns surface that a normal review never hears. If owners can't say what could go wrong they haven't thought it through, and requiring the answer keeps the risk with them.  
**How.** Run a pre-mortem ('six months from now this failed; why?'); list unhappy endings and remote risks; make failure modes a required section in design docs and don't approve work whose owners can't answer.  
**For a Staff Engineer.** Open a risky migration's design review with a 15-minute pre-mortem so quieter engineers raise risks, and add 'failure modes' as a mandatory heading in the template you review.  
**Sources.** YouTube: theseriouscto ×3; The 48 Laws of Power ×2 · evidence: assertion 4, anecdote 1 · situations: design-review, written-proposal, incident-postmortem

> "Before you agree to an approach, assume it already failed. Then ask the group to explain how." — YouTube: theseriouscto, Ws5DqO8tydc [10:07]

### D8.199 Stress-test decisions from deliberately different views · `standard`

**Rule.** Test big decisions from distinct perspectives (customer, skeptic, operator, other groups) and look for alternative narratives and analogies.  
**Why it works.** One friendly viewpoint misses the value question, hidden risks or execution reality. Viewing events through other groups' lenses separates facts from perception, and a plausible alternative scenario sustains hope. Dropping default rules opens unexpected options.  
**How.** Assign explicit roles: does the customer care, what assumptions are shaky, how would we execute. Write alternative explanations from radically different perspectives. Ask what unusual resource you hold or borrow from an analogous field.  
**Limits.** Without distinct roles, perspectives converge.  
**For a Staff Engineer.** Before sending a big proposal, write a short skeptic's critique and an operator's 'how do we actually run this' section; reviewers will raise them anyway.  
**Sources.** YouTube: ALifeEngineered ×1; The Hard Thing About Hard Things ×1; Think Faster, Talk Smarter ×1 · evidence: first-hand 2, anecdote 1 · situations: written-proposal, decision-request

> "Yeah, so the three default bots are a customer one which is like speak as the intended user or buyer." — YouTube: ALifeEngineered, OE4lIN235EQ [24:12]

### D8.200 Refuse to sign off on what you can't back · `standard`

**Rule.** Don't put your name on work you can't stand behind; say so early, offer reduced-scope alternatives, and assume the person asking isn't a villain.  
**Why it works.** Your sign-off is valuable because of your name; trading it destroys trust. A hacked prototype lacks production practices, so labelling it throwaway upfront protects quality. Most uncomfortable asks come from people solving their own problem.  
**How.** Label prototypes as throwaway; refuse to ship them; propose alternatives; frame it as business.  
**For a Staff Engineer.** When a director wants to ship your demo as v1, say it's throwaway and propose the smallest production-ready scope.  
**Tensions.** YouTube: JeffersonFisher says to decline by pointing to a policy; YouTube: alexanderlyon, see D3.190 says to name the ethical reason rather than hide behind policy when the request is unethical  
**Sources.** YouTube: ALifeEngineered ×2; The Software Engineer's Guidebook ×1; YouTube: JeffersonFisher ×1 · evidence: first-hand 2, assertion 1, anecdote 1 · situations: saying-no, pushback-from-senior, deadline-pressure

> "In this case, stand your ground and refuse to ship a prototype." — The Software Engineer's Guidebook, 2. PROTOTYPING AND PROOF OF CONCEPT — Build with the intent to throw it away

### D8.201 Teach by asking a question with your knowledge built in · `standard`

**Rule.** Instead of lecturing or announcing conclusions, ask a question whose premise contains what you know.  
**Why it works.** A question shows depth without a lecture, lets others reach the insight themselves, probes what they know, avoids starting an argument and protects you if you are wrong.  
**How.** Turn 'this won't scale' into 'what happens to this queue at 10x traffic?'.  
**For a Staff Engineer.** In design reviews, raising concerns as pointed questions lets the author find the flaw and own the fix.  
**Sources.** YouTube: ALifeEngineered ×1 · evidence: first-hand 1 · situations: design-review, pushback-from-senior, giving-feedback

> "Show up with questions that have your knowledge and experience baked in as the premise." — YouTube: ALifeEngineered, awI5nf2ZQoQ [04:04]

### D8.202 Build on ideas, don't shoot them down · `standard`

**Rule.** In group problem-solving, treat everyone as a partner: invite other perspectives, build on contributions and hold criticism until later.  
**Why it works.** Team problem-solving only works if people feel free to speak; a pattern of shooting down each idea short-circuits the process and silences contributors. Treating others as adversaries sours the group even if your solution wins, and you lose the benefits of collaboration.  
**How.** Actively ask for other views, build on what's offered, and let go of controlling the outcome.  
**For a Staff Engineer.** In a brainstorm about an outage fix, add to a junior's half-formed idea rather than listing why it won't scale; critique comes in the evaluation step.  
**Sources.** YouTube: alexanderlyon ×4 · evidence: assertion 4 · situations: meeting-facilitation, incident-postmortem, design-review

> "point out what's wrong with an idea too early in the process." — YouTube: alexanderlyon, NKnwekjII2Q [06:06]

### D8.203 Generate ideas individually before the group meets · `standard`

**Rule.** Have people generate ideas alone before meeting, keep the leader's ideas back, and use group time to build on and select ideas.  
**Why it works.** People are most creative alone; open brainstorming suffers group pressure, anchoring on the first or loudest speaker, and extroverts. A dominant leader's pressure makes the group pick what the leader would have chosen anyway. When the group does brainstorm, removing judgment and fear lets ideas build. People also drop good ideas because carrying them out is too much friction.  
**How.** Collect individual lists in advance; use a facilitator and no-criticism rule for live sessions; as leader, speak last; remove friction for acting on ideas.  
**For a Staff Engineer.** Before a design workshop, ask each engineer to submit two approaches in writing, then hold your own until the others are on the table.  
**Sources.** YouTube: alexanderlyon ×2; YouTube: JeffSu ×1; Getting to Yes ×1; YouTube: JeffersonFisher ×1 · evidence: research 2, assertion 2, first-hand 1 · situations: meeting-facilitation, design-review

> "they're not going to be unduly influenced by the first person who talks" — YouTube: alexanderlyon, EUAKPg4uIFE [04:02]

### D8.204 Generate genuinely different options before choosing · `standard`

**Rule.** Don't hunt for the one right answer early: create several markedly different options, moving between problem, diagnosis, general approach and specific actions and borrowing approaches from other disciplines, then choose.  
**Why it works.** Settling early cuts off a better decision; wise decisions come from choosing among varied options, which also gives room to negotiate. Every concrete action applies a general approach, so naming it opens families of alternatives and stops jumping from complaint to single fix; much creative problem-solving is applying a known approach from elsewhere.  
**How.** Separate generating options from evaluating them. Cycle through problem, causes, broad approaches and actions; ask how an economist, designer or ops person would see it.  
**For a Staff Engineer.** In a design doc, list at least three genuinely different approaches, including 'do nothing' and one borrowed from another domain, so the review is about trade-offs rather than defending one plan.  
**Sources.** Getting to Yes ×3; Getting to Yes: Negotiating Agreement Without Giving In ×1; The Software Engineer's Guidebook ×1 · evidence: anecdote 3, assertion 2 · situations: design-review, written-proposal

> "The key to wise decision-making, whether in wine-making, sports, or negotiation, lies in selecting from a great number and variety of options." — Getting to Yes, Broaden your options

### D8.205 Read and write before you talk · `standard`

**Rule.** For big decisions, have everyone read a detailed written document and record their position before discussion starts.  
**Why it works.** Detailed prose exposes gaps that slides and talk hide. Recording positions first prevents herding toward the loudest voice or apparent consensus, and people can't quietly slide away from what they wrote.  
**How.** Start the meeting with silent reading; ask each person to write down their recommendation before anyone speaks.  
**For a Staff Engineer.** Run the architecture decision meeting with ten minutes of silent doc reading and written votes before discussion, so the principal's opinion doesn't set the room.  
**Tensions.** Radical Candor (Radical Candor) says to ask for facts rather than recommendations, because recommendations become egos and lines in the sand; YouTube: theseriouscto asks everyone to write down a recommendation up front.  
**Sources.** YouTube: theseriouscto ×2; Radical Candor ×1 · evidence: assertion 1, first-hand 1, anecdote 1 · situations: decision-request, design-review, meeting-facilitation

> "Before anyone says anything, everyone needs to write their recommendation." — YouTube: theseriouscto, Ws5DqO8tydc [10:07]

### D8.206 Be skeptical of hype and bold predictions · `standard`

**Rule.** Judge claims and demos by real counterfactual output and original sources, and base direction on what demonstrably works today.  
**Why it works.** Confident multi-year forecasts repeatedly miss and nobody is held accountable. Accurate engineering write-ups get inflated by marketing and half-briefed execs. Rebuilding something that already exists proves little, and unfair baselines flatter demos. Usage metrics are easy to fake; output gaps are not (one informal estimate put AI's boost at around 20%, not 10x).  
**How.** Read the original write-up. Ask whether a demo delivers something you could not already get and compare fairly. Estimate AI value by comparing six-month output with the no-AI counterfactual.  
**Limits.** This judges usefulness, not whether an experiment was worth running.  
**For a Staff Engineer.** When an exec forwards a viral 'AI wrote a compiler' post, a calm read of the original paper and a fair baseline is the Staff engineer's contribution.  
**Sources.** YouTube: ALifeEngineered ×4 · evidence: assertion 2, anecdote 1, first-hand 1 · situations: exec-update, pushback-from-senior

> "as engineers like it's good to look at what's working" — YouTube: ALifeEngineered, o7Asyo9s2_M [39:32]

### D8.207 Test arguments on four checks · `niche`

**Rule.** Evaluate any argument on clarity of position, quality of evidence, logic, and selective inclusion or bias.  
**Why it works.** Many workplace positions are confident opinions with little backing; simple probing reveals whether the reasoning holds.  
**How.** Ask: what exactly is claimed, what's the evidence, does the conclusion follow, what's left out?  
**For a Staff Engineer.** In a design review where a senior asserts 'Kafka won't scale for this', ask for the evidence and the workload assumptions.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: first-hand 2 · situations: design-review, pushback-from-senior

> "simply a claim supported by reasons and evidence." — YouTube: alexanderlyon, 01_kyKpfM20 [02:01]

### D8.208 Tell a team its architecture is wrong · `niche`

**Rule.** Build the skill of clearly telling a team its architecture is wrong.  
**Why it works.** Staff+ criteria weigh influence without authority and driving technical decisions, all of which need candid disagreement; staying 'civil' keeps problems hidden.  
**How.** Say plainly what is wrong and why.  
**For a Staff Engineer.** If a partner team's design will not scale, say so directly in the review rather than hinting.  
**Sources.** YouTube: theseriouscto ×1 · evidence: assertion 1 · situations: design-review, promo-case

> "Being able to tell a team their architecture is wrong, especially in a very clear way, in in ways that moves the team forward, is a skill that directly converts to career advancement." — YouTube: theseriouscto, Ws5DqO8tydc [13:10]

### D8.209 Ask about alternatives instead of silently deferring · `niche`

**Rule.** When a senior colleague prescribes an approach you don't understand, ask what alternatives were considered.  
**Why it works.** Assuming the senior knows best skips evaluation; a quick question can avoid a costly rewrite.  
**How.** Ask 'what alternatives did you consider, and why this one?' early.  
**For a Staff Engineer.** When a principal engineer says 'just use Kafka here', ask what else they weighed before you build on it.  
**Sources.** The Software Engineer's Guidebook ×1 · evidence: first-hand 1 · situations: pushback-from-senior, design-review

> "I would have saved so much time if I’d only questioned the initial approach and evaluated alternatives." — The Software Engineer's Guidebook, 1. STAY CURIOUS

### D8.210 Your experience stops being typical · `niche`

**Rule.** As you get more senior, rely on metrics and direct user observation, because your own experience no longer represents most people's.  
**Why it works.** Senior people already know the rough edges and get help first, so their intuition goes stale and misleads them about what most people face.  
**How.** Check your sense of a pain point against data and by watching ordinary users work.  
**For a Staff Engineer.** Before declaring the dev environment 'fine', look at onboarding metrics or sit with a new hire setting it up.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 1 · situations: design-review, written-proposal

> "as you become more senior at your company, your experience will no longer reflect most other folks’ experiences." — Staff Engineer: Leadership Beyond the Management Track, Technical quality team

## 8. Running meetings and facilitating groups

_Hold fewer, purposeful meetings, give group problem-solving a structure that starts from an agreed problem, and facilitate from any seat by drawing people in, summarizing and closing with named owners._

### D8.211 Only meet with a clear outcome, owner, agenda and time limit · `core`

**Rule.** Check a meeting is really needed; if so give it a defined outcome, a named leader, an agenda sent in advance and a time limit, and put most effort into preparation and follow-through.  
**Why it works.** A defined outcome dictates who must attend and how to run it; the person with most at stake owns the result. Meetings that could be an email waste time and goodwill, and without decision makers they can't decide. A pre-sent agenda lets people prepare and a time limit forces pace. Success depends on prep and follow-through; regular meetings batch issues, and heavy reliance on ad hoc ones signals malorganization.  
**How.** Skip the meeting if it's only an update, key deciders can't attend, or feedback need not be live. Send the agenda with an open slot; only discuss topics affecting more than two people present. Aim roughly 40% prep, 20% meeting, 40% follow-through, and route most issues into recurring meetings.  
**Limits.** These prerequisites prevent pointless meetings rather than guarantee great ones; more than about 25% of time in ad hoc meetings indicates poor organization.  
**For a Staff Engineer.** Before calling an architecture sync, write down the decision it must produce; if you can't, or the director who owns the call can't come, send a doc instead.  
**Sources.** High Output Management ×3; YouTube: JeffSu ×3; YouTube: alexanderlyon ×2 · evidence: first-hand 5, assertion 3 · situations: meeting-facilitation, decision-request

> "The absolute truth is that if you don’t know what you want, you won’t get it." — High Output Management, Mission-Oriented Meetings

### D8.212 Agree the problem before discussing solutions · `core`

**Rule.** Before a group proposes solutions, get agreement on a short written problem statement and desired outcome, describing what each team wants in words they'd accept, and keep an open mind until it's agreed.  
**Why it works.** Teams jump into solution mode while holding different mental models, hidden constraints and vocabulary, so they end up solving different problems; factions argue solutions because the destination is undefined. A vague problem produces off-target solutions, and leads who arrive with an architecture cling to it.  
**How.** Ban implementation talk until the problem statement is agreed; write the problem and desired outcome concisely, check everyone agrees, and phrase it as 'How might we...?'. Set the expectation that any strategy makes trade-offs, and seriously consider existing or boring solutions.  
**Limits.** The rule never entirely works, but keep trying.  
**For a Staff Engineer.** When two teams are fighting over microservices vs monolith, pause and get both to sign off on a written problem statement and constraints first.  
**Sources.** YouTube: alexanderlyon ×4; The Staff Engineer's Path ×3 · evidence: assertion 5, first-hand 2 · situations: meeting-facilitation, cross-team-alignment, design-review, conflict-with-peer, incident-postmortem

> "Have we identified some root causes, or are we still talking about symptoms?" — YouTube: alexanderlyon, qOp3vv0JIZA [01:00]

### D8.213 Give each meeting one purpose; separate debating from deciding · `standard`

**Rule.** Design each meeting to serve one stage of the decision cycle (listen, debate, decide, review status), make clear when a debate will end, and don't cut debate short just because it's uncomfortable.  
**Why it works.** Each stage needs different norms; debating in a status meeting lets a few talk while others disengage. Friction comes from half the room wanting to decide now and half wanting to keep arguing; a known end point relieves that and stops endless lobbying. Moving through listen-clarify-debate-decide-persuade-execute-learn without skipping or dragging avoids both wasted work and a collaboration tax. Ending debate prematurely to relieve discomfort undermines whoever runs it.  
**How.** Keep status meetings to metrics, updates and naming upcoming decisions; push debates to a separate forum. Announce whether a meeting is for debate or decision, or attach a decide-by date. Give off-sites one or two goals.  
**Limits.** If any step drags out, the team feels it is paying a collaboration tax.  
**For a Staff Engineer.** Title the first architecture session 'options discussion, no decision today' and calendar the decision meeting for next week; keep the weekly sync to status.  
**Sources.** Radical Candor ×6; The First 90 Days ×1 · evidence: first-hand 6, assertion 1 · situations: meeting-facilitation, decision-request, design-review

> "The purpose of a 1:1 meeting is to listen and clarify—to understand what direction each person working for you wants to head in, and what is blocking them." — Radical Candor, 034.jpg (GSD wheel with meetings mapped to stages)

### D8.214 Run group problem-solving as an explicit process · `standard`

**Rule.** Guide groups through stated steps (understand the problem with data, agree acceptance criteria, then examine each option's downsides) rather than a free-for-all.  
**Why it works.** Research shows free-flowing discussions feel good but don't reliably reach effective solutions; understanding the problem, setting criteria and examining downsides best predict quality. Pre-agreed criteria make evaluation objective, devil's advocates stop attractive bad options, and proposing process is seen as leadership.  
**How.** Propose the steps up front; build a shared problem picture (root causes, history, is-not, data); agree criteria before evaluating; assess every option's downsides. If you're not the leader, give them a moment first and offer the structure as a question.  
**Limits.** Imposing process when you're not the leader may not be received well.  
**For a Staff Engineer.** In a postmortem going in circles, ask 'should we first agree on the timeline, then causes, then actions?'; in a design review, agree non-negotiables before comparing proposals.  
**Sources.** YouTube: alexanderlyon ×6 · evidence: research 6 · situations: meeting-facilitation, incident-postmortem, design-review, decision-request

> "Asking it as a question is a lower-risk" — YouTube: alexanderlyon, tycEIMnRpxs [21:15]

### D8.215 Facilitate from any seat · `standard`

**Rule.** Even when you aren't running the meeting, help the group: draw in quiet people, ask good questions, and summarize the main themes when discussion drifts.  
**Why it works.** Scattered discussions feel like a pile of random problems; a synthesis gives everyone a common platform to move forward from. Summarizing and steering is rare, visible value-add that observers read as leadership. You don't need the big original idea; linking others' ideas keeps progress going.  
**How.** At least once per meeting, listen for two or three dominant themes, crystallize them in a short summary and check it with the group. Connect others' ideas.  
**For a Staff Engineer.** When a cross-team sync wanders, say 'I'm hearing three issues: ownership, rollout order and cost; is that right?' and you've given the room its next step.  
**Sources.** YouTube: alexanderlyon ×5; Think Faster, Talk Smarter ×1 · evidence: assertion 3, research 2, first-hand 1 · situations: meeting-facilitation, cross-team-alignment

> "Listen for the themes and crystallize the discussion at least once per meeting for the team." — YouTube: alexanderlyon, 3TCbjSnMWa0 [05:05]

### D8.216 Facilitate: start it, steer it, then step back · `standard`

**Rule.** When a meeting stalls or drifts, step in to drive it (agenda, purpose, who decides), then pull back and let participants do the work.  
**Why it works.** Most attendees hesitate to take charge; a senior or accountable person gives the group confidence to decide. A silent group needs a push, but a facilitator who keeps talking competes with participants and drags the topic around. Pontificating shuts down the discussion that is the meeting's purpose. Noticing a gap and filling it in a way that fits the room's mood rescues the moment.  
**How.** Make sure there is an agenda and drag discussion back to the purpose. If peers circle without deciding, the person with most at stake takes charge or asks the senior person to steer. Kick-start a dead discussion, then go quiet once others engage. Moderate pace rather than lecture.  
**For a Staff Engineer.** In a cross-team meeting with no owner, a Staff engineer saying 'let's spend 10 minutes on options and then decide who owns this' is often the most valuable contribution of the hour.  
**Sources.** High Output Management ×3; The Staff Engineer's Path ×1; Think Faster, Talk Smarter ×1 · evidence: assertion 3, anecdote 1, first-hand 1 · situations: meeting-facilitation, cross-team-alignment

> "Ideally, the supervisor should keep things on track, with the subordinates bearing the brunt of working the issues." — High Output Management, 015.jpeg - The supervisor's effort at a staff meeting should go into keeping the discussion on track

### D8.217 Facilitate a web, not a hub · `standard`

**Rule.** As discussion leader, don't respond first to every comment; leave space and invite others so participants respond to each other.  
**Why it works.** A leader who answers everything turns the meeting into a series of one-on-ones and kills collaboration.  
**How.** Pause after comments; look around; invite another member to respond.  
**For a Staff Engineer.** In an RFC review you chair, redirect a question to the team most affected rather than answering it yourself.  
**Sources.** YouTube: alexanderlyon ×3 · evidence: first-hand 3 · situations: meeting-facilitation

> "To start it, when you ask a question or when somebody says something, resist the temptation to jump in. Leave more time and space for the other team members to respond." — YouTube: alexanderlyon, iQsw3cdJbbM [09:02]

### D8.218 Suggest a process to lead from the side · `standard`

**Rule.** Show emerging leadership by suggesting a process for the discussion, but give the formal leader room first and offer it as a question.  
**Why it works.** If the group adopts your process, they are following your lead; it can step on the official leader, so framing it as a question lowers risk while steering a drifting discussion.  
**How.** Wait for the leader to add focus; then ask 'Should we go round for opinions?' or similar.  
**Limits.** Skip it if the leader already routinely suggests processes or seems sensitive.  
**For a Staff Engineer.** When a cross-team meeting drifts, ask 'Would it help to list the options and pros and cons first?'  
**Sources.** YouTube: alexanderlyon ×3 · evidence: assertion 3 · situations: meeting-facilitation

> "Asking it as a question is a lower-risk move." — YouTube: alexanderlyon, NKnwekjII2Q [05:05]

### D8.219 Bring people in by name · `standard`

**Rule.** To widen participation, ask more questions than you make statements and invite one specific person at a time by name.  
**Why it works.** Questions make it easier for others to contribute. 'Does anybody have thoughts?' lets the room go silent, and calling on several at once confuses; naming one person directs the meeting. Knowing everyone's names makes addressing and involving people easier.  
**How.** Learn every person's name in the first meeting of a new group. Then invite quiet people one at a time with a statement ('Priya, you've seen this failure mode...').  
**For a Staff Engineer.** In a cross-team design review, call on the quiet on-call engineer by name rather than asking the room for concerns.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: JeffersonFisher ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 2, assertion 1 · situations: meeting-facilitation, design-review

> "If you see someone in the meeting who isn’t participating, pull them into the discussion. It works best to pull exactly one person at a time into the discussion." — Staff Engineer: Leadership Beyond the Management Track, Discussions

### D8.220 Park tangents respectfully and follow up · `standard`

**Rule.** Keep meetings on track by stating each item's purpose and time box up front, then parking or time-boxing tangents and actually returning to them.  
**Why it works.** Known outcomes and time limits let people self-manage; a purpose reminder is a non-personal redirect. Writing a tangent down respects the person who raised it while protecting the agenda. Parking items and never returning destroys trust.  
**How.** Announce what each agenda item must produce and how long it gets. When people drift, remind them of the purpose, give a short verbal time box or a last word, or park the point with a specific later time. Follow up on everything parked.  
**Limits.** The purpose reminder only works if you set the purpose up front; a parking lot used as a brush-off damages trust. Humour as a redirect only if it's natural to you.  
**For a Staff Engineer.** In a design review, put the 'should we rewrite the auth layer' tangent in a visible parking lot and schedule it, instead of letting it eat the decision time.  
**Sources.** YouTube: alexanderlyon ×3; YouTube: JeffSu ×1 · evidence: first-hand 2, assertion 2 · situations: meeting-facilitation

> "the trick here is to actually follow up or people will lose trust in" — YouTube: JeffSu, LCiQFwAwJvI [05:03]

### D8.221 Close with named owners and deadlines · `standard`

**Rule.** End every meeting by assigning each action item to one named person with a concrete deadline, starting with your own.  
**Why it works.** 'We' lets everyone believe someone else owns it, so responsibility evaporates and turns into finger-pointing. Without a deadline other urgencies take over. Going first sets the example, and naming each person surfaces ambiguity before the meeting ends.  
**How.** State your own action items first, then confirm each person's next step by name. Never assign to 'we'; attach a date to each.  
**For a Staff Engineer.** At the end of an incident review, read out 'Ana: add alert by Friday; me: draft runbook by Wednesday' instead of 'we'll improve monitoring'.  
**Sources.** Crucial Conversations ×2; YouTube: JeffSu ×1 · evidence: assertion 3 · situations: meeting-facilitation, incident-postmortem

> "When it’s time to pass out assignments, remember, there is no “we.” “We” when it comes to assignments actually means “not me.” It’s code." — Crucial Conversations, Who?

### D8.222 Take the notes as the senior person · `standard`

**Rule.** As a senior person, volunteer to take notes and follow up on action items.  
**Why it works.** Notes taken by a senior read as leadership, not admin; it frees someone else to speak, and the note-taker shapes the record of what was decided and controls the pace.  
**How.** Offer to take notes in key meetings; use them to frame decisions and send the follow-up.  
**For a Staff Engineer.** Taking notes in a contentious architecture meeting lets you write down the decision as agreed and send it out, which is often where alignment is actually set.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1 · evidence: first-hand 1, assertion 1 · situations: meeting-facilitation, decision-request

> "You can record the facts you think are most important, document decisions made, and be the first to frame the decision." — The Staff Engineer's Path, Drive meetings

### D8.223 Kick off with a brief and every stakeholder · `standard`

**Rule.** Before kickoff, write a short project brief and invite everyone with a relevant say, including business functions like support.  
**Why it works.** Shared context, objectives and success metrics prevent cross-functional misalignment. The extra meeting cost is small compared to discovering a stakeholder's misunderstanding late.  
**How.** Write why the project exists and what success looks like, then invite all stakeholders with a say to the kickoff even if the meeting gets expensive.  
**For a Staff Engineer.** A one-page brief and a kickoff that includes support and sales engineering catches the 'but customers need X' objection in week one instead of at launch.  
**Sources.** YouTube: JeffSu ×1; The Software Engineer's Guidebook ×1 · evidence: assertion 2 · situations: cross-team-alignment, written-proposal, meeting-facilitation

> "it's extremely important to have a good brief before kicking out the project so that everyone involved knows exactly why the project is necessary and the objective of said project" — YouTube: JeffSu, Q07rFZtc2Ao [02:01]

### D8.224 Name the decision in the meeting invite · `niche`

**Rule.** Frame the meeting invite around the decision you want, so the discussion starts from your option.  
**Why it works.** An open agenda invites a full re-debate; a title naming the outcome and option turns the meeting into risk mitigation for your proposal.  
**How.** Title the invite with the proposed decision ('Decide: adopt X for Y') and structure the agenda around risks to it.  
**For a Staff Engineer.** Retitle 'Discuss storage options' as 'Decision: move service X to Postgres' so the review stress-tests your proposal rather than reopening every option.  
**Sources.** YouTube: theseriouscto ×1 · evidence: assertion 1 · situations: meeting-facilitation, decision-request

> "Your calendar invite has to contain what outcome you want. Title it decision launch Q3 strategy option B risk review. You framed the discussion around your option." — YouTube: theseriouscto, Go6dFoXoXC4 [00:00]

### D8.225 Invite one representative per function and write their brief-back · `niche`

**Rule.** Bring one representative from each affected function, and draft the email or slide each needs to brief their team afterwards.  
**Why it works.** Small meetings stay focused, and named representatives become responsible for carrying information both ways. Ready-made material means nothing is lost in translation and cuts colleagues' effort so they actually pass it on, moving your agenda forward.  
**How.** Ask each representative to gather their team's input beforehand. After the meeting, send them a draft summary tailored for their team.  
**For a Staff Engineer.** For a cross-team API change, invite one engineer per consuming team and send each a ready-to-forward summary afterwards.  
**Sources.** YouTube: JeffSu ×2 · evidence: assertion 2 · situations: meeting-facilitation, cross-team-alignment

> "you have literally decreased the friction for your" — YouTube: JeffSu, LCiQFwAwJvI [06:05]

### D8.226 Run recurring meetings from a shared agenda · `niche`

**Rule.** Use a shared agenda where each contributor adds topic, owner, time and pre-reads, keep notes in one place, and make the convening team own notes and action items.  
**Why it works.** Structured agendas separate topics, set time expectations, force presenters to prepare takeaways, and save the organizer time; clear ownership prevents action items falling through.  
**How.** Create a shared sheet; assign a note-taker; keep cross-team notes centralized.  
**For a Staff Engineer.** Run the weekly cross-team architecture sync from a shared agenda doc where each team adds items with pre-reads.  
**Sources.** YouTube: JeffSu ×3 · evidence: first-hand 3 · situations: meeting-facilitation, cross-team-alignment

> "as these sharings are taking place it's best practice to have one person be responsible for taking notes each meeting." — YouTube: JeffSu, T0qhJdHLJTc [05:03]

### D8.227 Drive discussion with a concrete stimulus and one question · `niche`

**Rule.** To spark discussion, put shared material (a report, data, feedback) in front of the group and ask one clear, prepared question at a time.  
**Why it works.** Groups discuss best when they have something specific to react to and a specific prompt; missing either produces weak discussion.  
**How.** Prepare the stimulus and your questions in advance; show the material, then ask one question and wait.  
**For a Staff Engineer.** Open a reliability review by showing last month's incident graph and asking 'which of these could one platform change have prevented?'  
**Sources.** YouTube: alexanderlyon ×2 · evidence: first-hand 2 · situations: meeting-facilitation

> "first, the leader provides some sort of information, a stimulus, we'll call it. Second, the leader then asks a clear prepared question to get a response." — YouTube: alexanderlyon, iQsw3cdJbbM [06:02]

### D8.228 Focus on levers you control · `niche`

**Rule.** Prioritize the controllable levers that drive most of the impact and spend little discussion on variables outside your control.  
**Why it works.** An 80/20 view concentrates effort where it changes outcomes instead of venting about constraints like budget.  
**How.** List the levers; mark which you control; rank by impact.  
**For a Staff Engineer.** In a planning session stuck on 'we need more headcount', redirect to the three changes the team can make with current people.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: first-hand 2 · situations: meeting-facilitation

> "your time too much talking about variables that are out of your control," — YouTube: alexanderlyon, Qe00Ldpq8wA [26:19]

### D8.229 Be explicit about what you want · `niche`

**Rule.** Hold a kickoff and, throughout a project, say explicitly what you want people to do rather than hinting.  
**Why it works.** Seeing faces creates momentum; vague hints force everyone to guess how much your request matters, creating more work.  
**How.** State the ask, the priority and the owner plainly.  
**For a Staff Engineer.** Kick off a cross-team migration with a meeting and explicit asks per team instead of hoping a doc nudges them.  
**Sources.** The Staff Engineer's Path ×1 · evidence: assertion 1 · situations: cross-team-alignment, meeting-facilitation

> "if you’re ambiguous, you’re making *more* work for everyone else as they try to figure out how much the thing you’ve asked for matters. Be explicit about what you want people to do." — The Staff Engineer's Path, Having a kickoff meeting

### D8.230 Treat meeting attendance as a choice and a signal · `niche`

**Rule.** Don't treat being in the room as status: leave or split forums where you add little, sponsor someone else into your seat, and use who attends as a deliberate signal.  
**Why it works.** There are endless rooms but the work doesn't happen in any of them; routine reporting meetings have too many people, so splitting attendance frees time while information still flows. Membership is a visible signal: smaller says focus, broader says no favourites.  
**How.** Periodically review standing meetings and hand off those where you add little to someone who'd benefit from the exposure; agree with your manager who covers which recurring meetings and brief each other; shrink bloated forums and open exclusive ones on purpose.  
**For a Staff Engineer.** Handing your seat in the weekly architecture forum to a senior engineer, or alternating the ops review with your EM, frees time for design work and gives others visibility.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2; The First 90 Days ×1 · evidence: assertion 2, first-hand 1 · situations: meeting-facilitation, 1on1-manager

> "If any given room doesn’t feel useful, exit the room. While exiting, sponsor someone else into the opportunity you’re leaving behind." — Staff Engineer: Leadership Beyond the Management Track, Exiting the room

### D8.231 Be low-cost to include · `niche`

**Rule.** Once invited into a room, come prepared, speak concisely and be low-friction.  
**Why it works.** Every attendee slows the group; if you make it slower at deciding, you won't be invited back.  
**How.** Read the pre-reads; make crisp contributions.  
**For a Staff Engineer.** Being concise in a director's staff meeting is how a Staff engineer keeps a standing invitation.  
**Sources.** The Staff Engineer's Path ×1 · evidence: assertion 1 · situations: meeting-facilitation, exec-update

> "show up prepared, speak concisely, and be a collaborative, low-friction contributor." — The Staff Engineer's Path, Asking to join in

### D8.232 Run peer learning formats · `niche`

**Rule.** Build shared knowledge through facilitated peer sessions and reading groups rather than lectures.  
**Why it works.** People want to learn from each other more than from a lecturer; small groups feel safe and involve everyone. Shared reading gives a team common vocabulary and a low-stakes forum for debating design ideas.  
**How.** Give a few minutes of content, short small-group discussion, then share back. Host reading groups on influential technical papers.  
**Limits.** Topics too far from people's experience are hard to discuss and push learning back onto the facilitator.  
**For a Staff Engineer.** A fortnightly papers group on distributed-systems classics gives engineers across teams shared vocabulary for later design reviews.  
**Sources.** An Elegant Puzzle ×1; An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: first-hand 2 · situations: meeting-facilitation

> "Folks want to learn from each other more than they want to learn from a single presenter. Step back and facilitate." — An Elegant Puzzle, 3.15 Communities of learning

## 9. Framing problems and exercising business judgment

_Find the real problem and the business goal behind every request, work backwards from users, decompose and test hypotheses, and judge work by outcomes and money rather than activity or hype._

### D8.233 Find the problem behind the request · `core`

**Rule.** When handed a request, spec or ticket, ask what the requester is actually trying to achieve, who benefits and what it costs, and dig until you reach a need you both agree on before building or estimating.  
**Why it works.** Requests are often a guessed solution; software has subtle limits that make simple-looking solutions unworkable, and engineers who only know the solution push back and look uncooperative. Once you understand the need you can say no to the want and still meet the need, often more cheaply. Leaders sketch plans from a distance, so literal execution misses intent; a requester who can't state the goal usually hasn't thought it through.  
**How.** Ask 'What problem are you trying to solve, and for whom?' until the need is clear; look for a better way to the goal; tell stakeholders exactly what you need decided before work starts, and treat a failure to answer as a red flag.  
**Limits.** People find the question annoying and can get emotional because it forces them to justify the request; ask with care.  
**For a Staff Engineer.** When a VP asks for a specific system by a date, or a PM for a nightly export, ask what outcome or decision it supports; often a smaller change or a dashboard meets it and you can decline the original spec.  
**Sources.** YouTube: theseriouscto ×4; The Software Engineer's Guidebook ×2; YouTube: ALifeEngineered ×1; An Elegant Puzzle ×1; YouTube: JeffSu ×1 · evidence: first-hand 4, assertion 3, anecdote 2 · situations: scope-negotiation, saying-no, decision-request

> "one of my world-class questions that everybody hates is what problem are you trying to solve?" — YouTube: theseriouscto, kGwOev6Opc8 [00:00]

### D8.234 Solve the right problem before building · `core`

**Rule.** Before building, establish who is affected, what is unacceptable now, what real pain it solves, how you'll know it worked, and whether it's worth building at all.  
**Why it works.** A good solution to the wrong problem is worse than nothing, and most features are rarely used. Most coding problems are not coding problems; building verbatim locks in the requester's guess, and stakeholders can agree on a feature while disagreeing about why. As code gets cheap, deciding what should exist is the bottleneck, and questioning is a senior skill that earns influence.  
**How.** Question tickets: what business problem, is this the highest-leverage fix, what if we don't build it. Explore problems broadly before picking one, write a lightweight problem statement, challenge the premise if it won't meet the goal, and avoid rabbit-holing on fun but unimportant craft.  
**For a Staff Engineer.** Before reviewing a proposed rewrite's design, ask what customer pain it removes and how success will be measured; over time PMs come to you earlier because you shape the right thing.  
**Sources.** YouTube: theseriouscto ×7; YouTube: ALifeEngineered ×2; The Staff Engineer's Path ×1; An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: first-hand 5, assertion 4, anecdote 1, research 1 · situations: design-review, written-proposal, scope-negotiation

> "Most developers thinks questions are a sign of weakness or incompetence Like admitting you don't understand the requirements makes you look stupid But here's what actually makes you look stupid spending three days building a perfect solution to the wrong problem" — YouTube: theseriouscto, vv8dJU-yMZM [00:00]

### D8.235 Trace every investment to the business goal · `core`

**Rule.** Before proposing or backing work, trace it up the chain of 'because' to the real business goal, and check it is worth the effort given how the company makes money.  
**Why it works.** Much work is an intermediate step; forgetting the goal leads to building for its own sake. Engineers frame problems around a preferred solution and can sell pet projects even to themselves. At senior levels you are accountable to the business first, and headcount has opportunity cost. Leadership reads effort spent beyond the return as poor judgment. Long-ignored backlog items were probably not worth it.  
**How.** Ask 'yes, but why?' until the work maps to the goal. Choose direction on real needs, not technologies you want to learn. Know whether times are good or lean and propose accordingly. Compare effort with return. Ask what clearing an old backlog item would actually bring.  
**Limits.** Obsessing about budget can freeze you in indecision.  
**For a Staff Engineer.** Spending a quarter of team time to save $5k a month reads to directors as poor judgment; do the arithmetic in the proposal before they do.  
**Sources.** The Staff Engineer's Path ×3; YouTube: ALifeEngineered ×2; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 5, first-hand 1 · situations: written-proposal, design-review, decision-request

> "When you know the real goal, you can step back and evaluate whether any proposed work will get you closer to it." — The Staff Engineer's Path, Why are you doing whatever you’re doing?

### D8.236 Fix the root cause · `standard`

**Rule.** Dig past symptoms to the root cause, for example by asking 'why' repeatedly, before proposing fixes.  
**Why it works.** Fixing surface symptoms ('we ran out of time') leaves the driver ('unclear ownership') in place, so the problem recurs and keeps costing; a root fix removes the whole chain.  
**How.** Ask 'why' several times until you reach a cause you can change; fix that once instead of handling the symptom repeatedly.  
**For a Staff Engineer.** In an incident review, don't stop at 'the deploy had a bug'; keep asking why until you reach the missing test gate or ownership gap.  
**Sources.** YouTube: alexanderlyon ×3; YouTube: NewelOfKnowledge ×1 · evidence: assertion 4 · situations: incident-postmortem, meeting-facilitation

> "Strong problem-solvers dig down a few layers." — YouTube: alexanderlyon, NKnwekjII2Q [02:01]

### D8.237 Structure the problem from the gap and decompose it · `standard`

**Rule.** Define the gap between the result you get and the one you want, then break the problem into an exhaustive logic tree or fishbone, including people, process and environment causes, to find the few sub-problems that matter.  
**Why it works.** Defining the gap stops jumping to solutions, and looking at the structure producing it finds causes, not symptoms. Decomposition reveals every place a cause could be, and teams instinctively jump to technical explanations and miss process or human factors. A mutually exclusive, collectively exhaustive breakdown ensures no lever is missed; downstream fixes are wasted while upstream stages are broken.  
**How.** Ask what the gap is, which elements could cause it and what could be changed. Build a MECE tree; check the easiest-to-eliminate causes first; include people and process branches; fix the earliest broken stage first.  
**Limits.** Overly elaborate frameworks become too complex and get dropped.  
**For a Staff Engineer.** Asked 'should we add caching?', reframe to 'p99 is 800ms, target 200ms; where does the time go?'; in a postmortem, a fishbone that includes 'rushed deadline' stops the team blaming only the database.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×5; YouTube: alexanderlyon ×2; YouTube: theseriouscto ×1 · evidence: assertion 4, anecdote 3, first-hand 1 · situations: design-review, written-proposal, incident-postmortem

> "people often jump straight to Tech issues but forget to look at processes or human factors" — YouTube: theseriouscto, 9aHoDA085fw [02:02]

### D8.238 Drive analysis with hypotheses and decisive tests · `standard`

**Rule.** Form hypotheses before gathering data, frame them as yes/no questions, and test with experiments that clearly confirm or kill them.  
**Why it works.** Gathering everything first produces mountains of irrelevant facts (one firm estimated 60% wasted effort). Yes/no questions narrow the field and define when you are done. Changing things to 'see what happens' cannot keep or discard a hypothesis. Good hypotheses need real subject knowledge; frameworks do not replace it.  
**How.** List plausible causes, collect only data that bears on them, ask yes/no questions, and design decisive tests.  
**Limits.** Generating good hypotheses requires deep knowledge of the area.  
**For a Staff Engineer.** In a perf investigation, writing 'if it's GC, p99 will drop with heap X' before profiling saves days of dashboard browsing.  
**Sources.** The Minto Pyramid Principle (3rd ed.) ×4 · evidence: anecdote 3, assertion 1 · situations: incident-postmortem

> "they force themselves to think up the likely possible reasons to explain why the problem exists" — The Minto Pyramid Principle (3rd ed.), Starting with the Data

### D8.239 Work backwards from real users · `standard`

**Rule.** Find problems worth solving by talking to and watching the users (including internal users of a platform) before and while building, ask for the 'so that', and absorb complexity so they get something simple.  
**Why it works.** Teams build for imaginary or assumed users, and building to spec is no defence if real users can't use it; designs on untested assumptions can fail at launch. Users hide confusion when spoken to in jargon, giving false confirmation. Value is judged at the interface, and problem finding separates Staff from senior.  
**How.** Validate requirements, APIs and mockups with real users early; frame requirements as 'X so that customers can Y'; listen to what they say, not what you hoped; measure whether anyone uses what you made; keep messy internals behind a simple interface.  
**For a Staff Engineer.** Before designing a new internal deployment API, sit with three product teams and watch them deploy; it often reveals the real Staff-level problem no ticket would show.  
**Sources.** YouTube: ALifeEngineered ×4; The Staff Engineer's Path ×2; The Software Engineer's Guidebook ×2 · evidence: first-hand 6, anecdote 1, assertion 1 · situations: design-review, written-proposal

> "Dude, you spent 6 months of your life working on something, don't you? Wouldn't know if somebody's getting any use out of it?" — YouTube: ALifeEngineered, _ToZs0OVAUs [47:28]

### D8.240 Learn the business and what it worries about · `standard`

**Rule.** Feed yourself company goals, customer complaints, PRDs, competitors, financials and other functions' concerns, and attach that context to your work.  
**Why it works.** You can't connect tech to business without knowing its worries; business understanding is table stakes at Staff+. PRDs reveal upcoming goals and how infrastructure must evolve; earnings calls and board priorities reveal what isn't shared internally. Knowing stakeholders' domains lets you explain projects in their terms, and asking why a piece exists turns tickets into remembered influence.  
**How.** Read company goals, support tickets, other teams' updates and PRDs in your area; research competitors; use financial disclosures to decide what to say yes to; state the business context when delivering work.  
**Limits.** Harder remotely; state your intent and schedule focused sessions.  
**For a Staff Engineer.** Reading last quarter's earnings call before planning tells you which proposals leadership will fund; frame promo-packet items by the business problem they addressed.  
**Sources.** The Software Engineer's Guidebook ×4; YouTube: theseriouscto ×2 · evidence: assertion 4, first-hand 1, anecdote 1 · situations: written-proposal, promo-case, exec-update, cross-team-alignment

> "When you understand what they do, their domain, and their challenges, it’s easier to be empathetic and to express details about your project in terms they understand." — The Software Engineer's Guidebook, 6. LEARNING FROM STAKEHOLDERS

### D8.241 Build product sense: judgment about what to build · `standard`

**Rule.** Understand the product, customers and business well enough to propose simpler trade-offs, decide what to work on and argue what not to build; as building gets cheaper, that judgment differentiates engineers.  
**Why it works.** Engineers are paid to solve business problems and product understanding lets you build less. As AI cuts the cost of producing software, people who know what to build pull ahead; product, design and engineering are converging, and stakeholders don't care about frontend/backend splits.  
**How.** Learn the business model and product; practise product decisions; break problems down across the whole stack; engage with PM, design and data work rather than waiting for specs.  
**Limits.** Some deep technologists on hard technical problems still succeed.  
**For a Staff Engineer.** A Staff engineer who knows which customers drive revenue can propose dropping a costly edge case nobody pays for, and carries more weight arguing which feature not to build.  
**Sources.** YouTube: ALifeEngineered ×5; The Software Engineer's Guidebook ×2 · evidence: assertion 5, first-hand 2 · situations: scope-negotiation, design-review, promo-case

> "if you're bottlenecked on someone else telling you what to work on next or to make decisions, you're going to move so much more slowly than someone who can be more autonomous." — YouTube: ALifeEngineered, 58mpmDJkFI8 [21:15]

### D8.242 Put a number on value · `standard`

**Rule.** Prioritize by attaching money, ROI and usage data to features, requests and meetings.  
**Why it works.** Once items carry values, precedence is obvious and switching has a visible cost; adoption data shows whether you solve the right problem; estimated-versus-actual cost makes ROI conversations concrete.  
**How.** Estimate dollar value per item; compare logged cost to estimate; use usage metrics to decide what to build, fix or scrap; tie tech initiatives to strategic performance, balancing running costs and innovation.  
**For a Staff Engineer.** Argue for a reliability investment with the revenue at risk per hour of downtime rather than 'it's cleaner'.  
**Sources.** YouTube: theseriouscto ×4 · evidence: assertion 3, first-hand 1 · situations: decision-request, scope-negotiation, exec-update

> "And then when he can say that this is a $2 item and this one is a $1,000 item, then it is very clear which one takes precedence." — YouTube: theseriouscto, NSWFGiHpWUo [00:00]

### D8.243 Speak one level above your function · `standard`

**Rule.** Talk about how work moves the organization's goals across teams, in plain language, and respect other functions.  
**Why it works.** Turf-war jokes peg you as a narrow contributor; framing work at the enterprise level and translating out of jargon is what makes someone sound like a leader and lets non-experts work with you.  
**How.** Drop jargon; describe coordination across teams and concrete goals; speak knowledgeably and appreciatively about what other functions contribute.  
**Limits.** Tying work to an overworked vision statement instead of concrete goals falls flat.  
**For a Staff Engineer.** In exec updates, explain a platform project in terms of the product and sales outcomes it unblocks; never join 'PMs don't get it' jokes.  
**Sources.** YouTube: alexanderlyon ×3 · evidence: assertion 2, first-hand 1 · situations: exec-update, cross-team-alignment

> "If you are able to talk about the business not just your area now you're sounding like a leader." — YouTube: alexanderlyon, MxVvs8BTytk [03:03]

### D8.244 Broaden beyond your specialty and think in trade-offs · `standard`

**Rule.** Learn neighbouring fields, keep consuming ideas about your craft, and treat design as trade-offs you can explain rather than right answers.  
**Why it works.** Broad understanding of business, design and neighbouring layers shows the wider effects of technical choices. Engineers who stop taking in ideas get stuck on one approach. Design has no optimal solution; engineers used to binary correctness struggle when principals call designs good or bad.  
**How.** Set regular time to learn. Explain decisions as trade-offs to users, including internal ones. Accept judgment-based critique of designs.  
**For a Staff Engineer.** In design reviews, presenting 'option A costs X but buys Y' rather than 'A is correct' is what makes a Staff engineer's recommendation persuasive.  
**Sources.** YouTube: ALifeEngineered ×2; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 3 · situations: design-review

> "It's all trade-offs. There is really no optimal and I think that is maybe the first step to learning system design." — YouTube: ALifeEngineered, 58mpmDJkFI8 [52:26]

### D8.245 Judgment over cleverness · `standard`

**Rule.** Define senior value by judgment and risk-adjusted outcomes, and ask 'should we?' as well as 'can we?'.  
**Why it works.** Intelligence can serve unwise decisions; AI shortens idea-to-draft but not draft-to-safe-production, and that gap is where senior value lies.  
**How.** For big decisions weigh long-term outcomes; measure yourself on risk-adjusted results rather than code volume or framework recall.  
**For a Staff Engineer.** In design reviews, the staff contribution is often 'should we build this at all?', not a faster implementation.  
**Sources.** YouTube: theseriouscto ×1; YouTube: alexanderlyon ×1 · evidence: research 1, anecdote 1 · situations: design-review, promo-case

> "The senior response is to redefine seniority around risk-adjusted leverage." — YouTube: theseriouscto, tRHi4jG_PAY [06:08]

### D8.246 Value the work you prevent · `standard`

**Rule.** Much senior value is in killing features, simplifying, deleting code and saying no to bad trade-offs.  
**Why it works.** Unbuilt features never become debt; software is a liability; silent compliance makes engineers ticket-checkers instead of partners, and people only delete if it's recognized.  
**How.** Push back on features whose debt outweighs value; celebrate decommissioning as much as shipping.  
**For a Staff Engineer.** Include deleted systems and features you talked the org out of in your promo case, and praise deletions in team reviews.  
**Sources.** YouTube: theseriouscto ×3 · evidence: assertion 2, anecdote 1 · situations: saying-no, promo-case

> "Every experienced developer has some graveyard of features they killed before they were born. Systems they simplified before they became monsters. And technical debt they avoided just by saying no at the right time." — YouTube: theseriouscto, tz7NwvDQqGE [04:04]

### D8.247 Ask what you're not doing and whether it needs to exist · `standard`

**Rule.** Regularly ask 'what are we not doing?' and question whether work needs to exist at all, rather than just improving it.  
**Why it works.** Recurring meetings review existing work, so old drop decisions are never revisited; questioning necessity can replace weeks of work with a tiny change.  
**How.** Add the question to planning; ask what happens if we don't do this.  
**Limits.** Questioning everything into analysis paralysis.  
**For a Staff Engineer.** In roadmap planning, ask which neglected opportunity matters more than the current list, and whether a feature could be removed rather than fixed.  
**Sources.** The Hard Thing About Hard Things ×1; YouTube: theseriouscto ×1 · evidence: first-hand 2 · situations: scope-negotiation, meeting-facilitation

> "how smart you are and definitely not to corner people The goal here is to get the real info and get the job done" — YouTube: theseriouscto, vv8dJU-yMZM [07:21]

### D8.248 Go to the primary source before diagnosing · `standard`

**Rule.** Interview the people affected, verify convenient explanations with the primary source, and study outperformers before settling on a diagnosis.  
**Why it works.** Brainstormed assumptions drift from reality. People blame external factors to avoid scrutiny and leaders believe them. Outperformers often have exportable methods or tools.  
**How.** Talk to affected people before deciding the cause. Check 'the competitor gave it away' style stories directly. Look at what the best teams do differently.  
**For a Staff Engineer.** Before proposing a fix for 'slow CI', interview five engineers; the real pain may be flaky tests, not build speed.  
**Sources.** The Staff Engineer's Path ×1; The Hard Thing About Hard Things ×1; The First 90 Days ×1 · evidence: assertion 2, anecdote 1 · situations: incident-postmortem, written-proposal

> "Before you jump into solutions, you want to be *really* clear about what problems you’re solving." — The Staff Engineer's Path, The Writing

### D8.249 Measure outputs, not activity · `standard`

**Rule.** Judge and present work by countable outputs, not by the activity or inputs that went into it.  
**Why it works.** Output measures clarify objectives, add objectivity and allow comparison; activity and input measures (lines of code, tokens burned, tickets tagged as AI) can rise while results fall. Once a number is watched people chase it, so a proxy gets gamed without real improvement. Output also lags activity: today's numbers can reflect work done a year ago.  
**How.** Pick the outcome you actually want and measure that. Allow for the lag between effort and results when reading numbers. Review regularly whether a tracked measure has turned into the goal itself.  
**Limits.** A proxy can be a reasonable short-term nudge (e.g. to get people experimenting) as long as everyone knows it is a proxy.  
**For a Staff Engineer.** When asked to report AI adoption or team productivity, push back on token or LOC dashboards and propose outcome measures (lead time, incidents avoided, features used).  
**Tensions.** Radical Candor, see D9.057 (Radical Candor) argues for measuring activities too, because results alone hide who drives success.  
**Sources.** YouTube: ALifeEngineered ×3; High Output Management ×2; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 4, assertion 2 · situations: exec-update, promo-case

> "Obviously, you measure a salesman by the orders he gets (output), not by the calls he makes (activity)." — High Output Management, 2 Managing the Breakfast Factory — Indicators as a Key Tool

### D8.250 Pair every metric with a counter-metric · `standard`

**Rule.** Question every metric brought to the table: test it against the behaviour it will create, pair each goal with counter- or baseline metrics that must not degrade, and include qualitative goals.  
**Why it works.** People optimize what is measured, so incomplete metrics produce what you asked for, not what you wanted; any target can be hit without real improvement (doubling a cluster to hit a speed target). A paired metric keeps things in the middle and gives an agreed trigger for reprioritizing. Simple definitions get acted on.  
**How.** Before rolling out a metric, imagine how it will be gamed and add a counter-metric (speed with quality); keep investment goals to about three, each with baselines; prefer the simplest usable definition; watch for side effects.  
**Limits.** Substituting metrics for product vision won't get you what you want; easily measured system characteristics can hide customer frustration.  
**For a Staff Engineer.** If you propose 'deploys per week' as a platform KPI, pair it with change-failure rate, and be the engineer who asks how product's new OKR could be gamed before the quarter starts.  
**Sources.** The Hard Thing About Hard Things ×2; An Elegant Puzzle: Systems of Engineering Management ×2; High Output Management ×1; The Software Engineer's Guidebook ×1 · evidence: first-hand 3, assertion 2, anecdote 1 · situations: written-proposal, exec-update, design-review

> "Indicators tend to direct your attention toward what they are monitoring. It is like riding a bicycle: you will probably steer it where you are looking." — High Output Management, 2 Managing the Breakfast Factory — Indicators as a Key Tool

### D8.251 Push back with the measured constraint · `standard`

**Rule.** When pushed to deliver more, or offered a costly change, point to the single specific, measured constraint with data instead of vague labels like 'tech debt' or borrowed big-tech scale talk.  
**Why it works.** Without a framework people suggest changes everywhere, some of which add load. 'Tech debt' and 'toil' are overused and read as dodging responsibility. Teams also adopt big-company architecture without the scale problem and pay the full cost for no benefit.  
**How.** Map how work actually gets finished, name the one core constraint and back it with numbers. Don't accept an expensive architectural change until someone names the measured constraint it solves.  
**Limits.** Real cases exist (very large engineering orgs, extreme scaling differences between components) that justify big changes like microservices.  
**For a Staff Engineer.** When leadership asks why the team isn't faster, show the measured bottleneck (e.g. review latency or deploy queue) instead of a generic tech-debt slide.  
**Sources.** An Elegant Puzzle ×1; YouTube: theseriouscto ×1 · evidence: first-hand 1, anecdote 1 · situations: pushback-from-senior, design-review, exec-update

> "However, the specters of technical debt and toil have been used to shirk so much responsibility that simply naming them tends to be unconvincing." — An Elegant Puzzle, 4.2.2 Velocity

### D8.252 Model problems as stocks and flows · `niche`

**Rule.** Model hard problems as stocks, flows and feedback loops to find the real constraint before investing.  
**Why it works.** Big visible changes come from slow accumulations; a model exposes which flow is the constraint, so you don't speed up a step with no backlog.  
**How.** Sketch the stocks and flows; gather real values; invest where the binding constraint is.  
**Limits.** Without real values you may invest in a step that isn't constrained.  
**For a Staff Engineer.** Before adding reviewers to fix slow code review, model the flow and check whether the bottleneck is actually CI wait time.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: first-hand 1 · situations: written-proposal

> "Creating an arena for quickly testing hypotheses about how things work, without having to do the underlying work beforehand, is the aspect of systems thinking that I appreciate most." — An Elegant Puzzle: Systems of Engineering Management, 3.1 Introduction to systems thinking

### D8.253 Speak the language of OKRs and ladder up · `niche`

**Rule.** Learn North Stars, KPIs and OKRs, start from leadership's objectives, and co-write team goals that ladder up.  
**Why it works.** Leadership coordinates through these abstractions; goals that ladder up get support and make engineering legible. Engineers tune out unless someone translates.  
**How.** Map your team's work to top-level objectives with PM and EM.  
**Limits.** Obsessing over OKRs fixates the team on a number.  
**For a Staff Engineer.** Frame the platform team's reliability work as contributing to the company's retention North Star.  
**Sources.** The Software Engineer's Guidebook ×2 · evidence: assertion 2 · situations: exec-update, written-proposal

> "If your company uses OKRs, understand which objectives and key results the leadership cares about, by starting at the top. Figure out how your team contributes to which objectives." — The Software Engineer's Guidebook, 1. NORTHSTARS, KPIS, OKRS

### D8.254 Go to the frontline when you don't know why · `niche`

**Rule.** When an initiative is failing for unclear reasons, do the frontline work yourself to see the causes.  
**Why it works.** First-hand exposure reveals causes that reports and dashboards miss.  
**How.** Instead of asking for another report, sit in the on-call rotation, use the tool, or do the task the initiative was meant to change.  
**For a Staff Engineer.** If a platform migration stalls, migrate one service yourself or pair with a team doing it to find the real blockers instead of reading status dashboards.  
**Sources.** YouTube: JeffersonFisher ×1 · evidence: first-hand 1 · situations: cross-team-alignment

> "cuz sometimes the best way to solve a problem is to actually just get in there yourself." — YouTube: JeffersonFisher, -vmapZxDk8E [1:07:37]

### D8.255 Look across teams for costs others miss · `niche`

**Rule.** Before backing a team's choice, check what it costs other teams, and see friction between functions as healthy.  
**Why it works.** Teams optimize for their own goals and miss costs landing on legal, security or platform. Different functions' standards force the org to weigh all risks.  
**How.** Ask which teams pay for the option. Welcome tension between product, finance and engineering.  
**For a Staff Engineer.** A Staff reviewer asking 'what does this do to the security team's audit load?' is often the only cross-team view in the room.  
**Sources.** The Staff Engineer's Path ×1; The Manager's Path ×1 · evidence: assertion 2 · situations: design-review, cross-team-alignment

> "B is only slightly worse for the team, but much better overall. Those extra two sprints will pay for themselves within a quarter, but this fact is only obvious when the team has someone who can look through a wider lens." — The Staff Engineer's Path, Why Do We Need Engineers Who Can See the Big Picture?

### D8.256 Steer technical investment with questions · `niche`

**Rule.** Steer where technical bets go by asking informed questions, and keep room for engineering's own needs.  
**Why it works.** Probing surfaces weak justifications. If engineering only executes, platform health and new ideas suffer.  
**How.** Ask about justification; reserve capacity for engineering-originated work.  
**For a Staff Engineer.** In roadmap reviews, ask what each project unlocks and argue for a tech-health budget.  
**Sources.** The Manager's Path ×2 · evidence: assertion 2 · situations: design-review, scope-negotiation

> "You need to know enough about the work to sniff out misguided efforts and evaluate proposed investments." — The Manager's Path, Ask Informed Questions

### D8.257 Broadcast a precisely defined problem · `niche`

**Rule.** Once you've pinned down a hard problem precisely, share it with the wider expert community instead of solving it alone.  
**Why it works.** Defining the problem turns unknown unknowns into known unknowns, and a precisely stated problem draws useful answers.  
**How.** Write the problem crisply and post it to the relevant experts.  
**For a Staff Engineer.** Writing up an unexplained latency issue precisely and posting it to the infra forum often gets the answer faster than a solo investigation.  
**Sources.** YouTube: ALifeEngineered ×1 · evidence: first-hand 1 · situations: written-proposal, cross-team-alignment

> "But I think the reality is that like a problem defined is 80% solved." — YouTube: ALifeEngineered, 2_HxguGi3Ek [43:19]

## 10. Planning and delivering cross-team work

_Concentrate on a few things and finish them, agree success and roles up front, ship in small demonstrable slices, make dependencies explicit, unblock relentlessly, and handle incidents and launches deliberately._

### D8.258 Concentrate on a few things and finish them · `core`

**Rule.** Pick a few priorities (one or two big pushes, two or three things tied to the core) and fund them to completion one after another, improving the biggest constraint first, instead of spreading effort thinly.  
**Why it works.** Returns on most projects are back-weighted and only arrive at completion; partially done work delivers nothing and spreading effort moves nothing across a threshold. Attention, not ideas, is the scarce resource, and broad context shows you thirty worthwhile things. Throughput is set by the bottleneck, and complex plans break under pressure. Advice given early then abandoned leaves teams with stale assumptions and an advisor with no skin in the game.  
**How.** Choose one or two problems to push hard and deliberately ignore the rest unless a team owns one you can unblock; limit concurrent initiatives so each has critical mass; sequence resources across teams rather than sharing them for fairness; take on fewer things so you can stay through implementation.  
**Limits.** When you're the weaker side against a stronger force, dispersal can be better; extra capacity tempts you into more things instead of better ones.  
**For a Staff Engineer.** Name the one or two problems you'll drive to completion this half and say which you're not taking on; rather than advising on six projects, commit to two and stay through launch.  
**Sources.** The 48 Laws of Power ×3; An Elegant Puzzle: Systems of Engineering Management ×3; YouTube: askvinh ×2; The First 90 Days ×2; Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: ALifeEngineered ×1; High Output Management ×1; The Software Engineer's Guidebook ×1; YouTube: theseriouscto ×1 · evidence: first-hand 7, assertion 5, anecdote 3 · situations: saying-no, scope-negotiation, exec-update, deadline-pressure, written-proposal

> "you’re going to have much better luck picking one of them at a time and really focusing your effort rather than pushing a little across many different projects at once." — Staff Engineer: Leadership Beyond the Management Track, Can you share a piece of advice on being a Staff engineer that was helpful for you?

### D8.259 Make project roles explicit at kickoff · `core`

**Rule.** At project start, make leadership roles explicit (who leads, who decides what, what your manager expects), and remember the lead owns every unfilled role.  
**Why it works.** Senior roles blur (staff engineer, EM, TPM); implicit roles cause two people to claim the same role, decisions without consultation, or dropped work. A neutral framework like a responsibilities table lets you raise 'who decides what' without it feeling personal. Pulling rank unannounced breeds resentment, so if you want tiebreaker authority later, establish it at kickoff.  
**How.** Write a responsibilities table or RACI; clarify your manager's expectations first; claim the lead role up front if you'll need it, then let the group drive; fill gaps yourself or recruit someone.  
**Limits.** Implicit roles can work in teams with good communication; RACI can be overkill; filling every gap can add up and create a single point of failure.  
**For a Staff Engineer.** On a cross-team launch, spend the kickoff agreeing that you own technical decisions, the EM owns staffing and the TPM owns the schedule, and note who covers the missing PM role.  
**Sources.** The Staff Engineer's Path ×3; The Software Engineer's Guidebook ×1 · evidence: assertion 2, first-hand 1, anecdote 1 · situations: cross-team-alignment, new-role, 1on1-manager

> "The uncontroversial structure is the real superpower here. It gives you a way to broach the conversation without it being weird." — The Staff Engineer's Path, Defining roles

### D8.260 In incidents: mitigate first, name the coordinator · `core`

**Rule.** In a crisis, restore service before investigating, and make roles explicit: announce who coordinates, who updates stakeholders, and give specific people specific tasks.  
**Why it works.** Wanting to understand before acting delays recovery. Without an explicit coordinator responders duplicate work and stakeholders go uninformed. Groups fail to help because they are unsure, not unkind: unsure whether help is needed, who is responsible and what to do.  
**How.** Mitigate, then analyse. Say out loud 'I'm coordinating' and make it valuable. Name a stakeholder-update owner. Single out one person and tell them exactly what to do instead of a general call for help.  
**Limits.** Mitigation steps can make an outage worse, so verify each.  
**For a Staff Engineer.** When a sev-1 channel fills with twenty people speculating, a Staff engineer saying 'I'm IC; Ana, roll back the deploy; Raj, post updates every 15 minutes' is the highest-leverage move available.  
**Sources.** The Software Engineer's Guidebook ×2; The Staff Engineer's Path ×1; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: assertion 3, research 1 · situations: incident-postmortem, team-crisis

> "If you don’t take charge explicitly*,* you’ll just be one more person making noise." — The Staff Engineer's Path, Step up in an emergency

### D8.261 Agree success and goals with the sponsor in writing upfront · `standard`

**Rule.** Before building, define 'done' as users achieving their goal, test a written hypothesis of goals and measurable success with the sponsor, and get stakeholders to endorse a roadmap.  
**Why it works.** Projects fail from misaligned expectations surfacing at the end; a concrete written statement surfaces mismatches that open questions miss. Code written says nothing about problems solved, and internal metrics can look fine while customers fail. Self-initiated projects lose support when credibility dips unless trends are measurable; a roadmap resists scope creep.  
**How.** Meet the sponsor early with a written hypothesis; write user-level success criteria and get leads to agree; hold a kickoff where stakeholders confirm goals; build a roadmap with milestones, risks, check-ins and retro; celebrate landings, not launches.  
**For a Staff Engineer.** For a self-initiated reliability project, send the director a half-page 'here's what success looks like' with a metric like checkout success rate; it protects the project when priorities shift.  
**Sources.** The Staff Engineer's Path ×4; The Software Engineer's Guidebook ×2; YouTube: theseriouscto ×1 · evidence: first-hand 3, assertion 2, anecdote 2 · situations: written-proposal, exec-update, cross-team-alignment, promo-case

> "Go in prepared with a clear (ideally, written) description of what *you* think they’re hoping to achieve from the project and what success looks like. Ask them if they agree." — The Staff Engineer's Path, Talk to your project sponsor

### D8.262 Find and sort stakeholders early · `standard`

**Rule.** Identify all stakeholders, including hidden ones, as early as possible, sort them into upstream dependencies, downstream dependents and strategic stakeholders, and keep primary ones involved throughout.  
**Why it works.** Nobody has the full map in a large company, and an important person discovering a project at the end can block it or demand major changes. Each stakeholder type needs different communication.  
**How.** Ask known stakeholders who else cares, read which code and services you'll touch, check a list of usual suspects; notify dependents, confirm plans with providers, use strategic people to unblock; bring secondary stakeholders in when relevant.  
**For a Staff Engineer.** For a schema change, check ownership files to find downstream consumers and loop in security at design time, not at launch review.  
**Sources.** The Software Engineer's Guidebook ×3; YouTube: alexanderlyon ×1 · evidence: first-hand 2, assertion 2 · situations: cross-team-alignment, design-review, written-proposal

> "The best time to figure out the key stakeholders in your project is as soon as possible. The worst time is when you are ready to ship" — The Software Engineer's Guidebook, STAKEHOLDER MANAGEMENT

### D8.263 Ship in small, demonstrable slices · `standard`

**Rule.** Break big projects into dated milestones of a few weeks, each a usable or demonstrable slice defined by its end result, and use tight deadlines and early launches to get something real in front of users.  
**Why it works.** Plans change and all estimates are off; milestones show by how much, and incremental deliverables bank value even if the grand vision never lands. People don't act urgently until a deadline is near, work expands to fill time, and demonstrable slices yield early feedback that reveals what was built wrong.  
**How.** Cut work into vertical slices with standalone value and defined outcomes; keep the task list visible; set a hard date for a first launch, then iterate; if stuck, pick one stakeholder to make happy and deliver.  
**Limits.** Each increment may change requirements for the next, so stay flexible.  
**For a Staff Engineer.** Replace a six-month migration plan with monthly demos of one migrated service each, so a Q3 reprioritization doesn't leave nothing shipped.  
**Sources.** The Staff Engineer's Path ×2; The Software Engineer's Guidebook ×1; YouTube: JeffSu ×1; The Manager's Path ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 4, assertion 2 · situations: deadline-pressure, exec-update, scope-negotiation, written-proposal

> "I’ve also found again and again that people don’t act with a sense of urgency until there’s a deadline that they can’t avoid thinking about." — The Staff Engineer's Path, Agreeing on scope

### D8.264 Make dependencies explicit early, then diagnose stalls · `standard`

**Rule.** Tell teams you depend on what you need before their planning, get explicit agreed commitments, and when they slip, diagnose the reason with enough technical depth to tell real constraints from stalling.  
**Why it works.** Other teams plan capacity in advance, late requests compete with committed work, and implicit needs get deprioritized; public tracking motivates delivery. Most stalls come from lost information, capacity or different priorities, not indifference, but a perpetual 'next quarter' without specifics reveals real priorities. Busy teams resist with technical excuses a knowledgeable coordinator can see through.  
**How.** Send dependency asks before quarterly planning; define exact steps, back-schedule and agree with that team's manager, then track and publish. When it slips, check misunderstanding, misadventure or misaligned priorities and move to a live conversation; if promises keep slipping without specifics, postpone or escalate.  
**For a Staff Engineer.** If the data team has promised your pipeline work 'next quarter' three times, tell your sponsor it's unfunded; when the auth team says your change is impossible, knowing their system lets you propose the two-day version.  
**Sources.** The Staff Engineer's Path ×3; High Output Management ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 2, first-hand 2, anecdote 1 · situations: cross-team-alignment, scope-negotiation, deadline-pressure, conflict-with-peer

> "The later you tell other teams you’ll need something from them, the less likely you are to get what you need." — The Staff Engineer's Path, Estimating time

### D8.265 Unblock relentlessly · `standard`

**Rule.** Make removing blockers your job: run frequent blocker check-ins, probe dependencies immediately, and do the unglamorous conversations the org needs.  
**Why it works.** Large projects stall on single people's small hesitations, and a regular cadence caps how long anyone stays stuck. An expected blocker stops you as much as a real one and is invisible to others; actually trying either removes it or proves it. Sometimes the critical work is a dozen unblocking conversations.  
**How.** Hold a short recurring meeting only for blockers. Never declare yourself blocked until you've triggered the real error; probe dependencies on day one. Do whatever the org needs, even off-job-description.  
**For a Staff Engineer.** Spending a week of a Staff engineer's time getting a security approval and a stuck API decision through can matter more than any code you'd write.  
**Sources.** The Hard Thing About Hard Things ×1; YouTube: ALifeEngineered ×1; The Staff Engineer's Path ×1 · evidence: first-hand 3 · situations: deadline-pressure, cross-team-alignment

> "Never declare yourself blocked until you've triggered an error message. You need physical proof of being blocked. I called this the proof of failure rule." — YouTube: ALifeEngineered, gZv6QSUZNQg [02:01]

### D8.266 Coach stalled teams to rescope · `standard`

**Rule.** Help teams with stalled or over-scoped plans restructure into something finishable that keeps most of the value, and lend your clout to clear blockers.  
**Why it works.** Value arrives only when projects finish; less experienced engineers often cannot create buy-in or rescope alone and over-scope for lack of context.  
**How.** Coach the owner to cut scope, restructure to show impact sooner, and use your privilege to clear organizational blockers.  
**For a Staff Engineer.** When a mid-level engineer's project is six months late, help them cut it to a shippable first phase and run interference with stakeholders, rather than taking it over.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2 · evidence: assertion 1, first-hand 1 · situations: scope-negotiation, giving-feedback

> "It’s surprisingly common that coaching a teammate on how to tweak a project into something finishable and then lending them your privilege to budge the right friction points will transform a six-month slog into a two-week sprint with almost an identical impact." — Staff Engineer: Leadership Beyond the Management Track, Finish things

### D8.267 Few short-cycle objectives with milestones · `standard`

**Rule.** Set a small number of objectives with key results as milestones, over short periods, so you notice early when you are off track.  
**Why it works.** Milestones tell you you are lost while there is still time; feedback only helps if it arrives soon after the work. Too many objectives come from an inability to say no and dilute focus.  
**How.** Set objectives quarterly or monthly, attach measurable key results, keep the list short and use it to signal what you are not doing. Keep the objective itself in view.  
**Limits.** All key results can be met while the objective is missed.  
**For a Staff Engineer.** When drafting your team's OKRs, cut to three and make the cut list explicit; it is your written 'no' to stakeholders.  
**Sources.** High Output Management ×3 · evidence: assertion 3 · situations: saying-no, scope-negotiation

> "if we try to focus on everything, we focus on nothing." — High Output Management, Management by Objectives: The Planning Process Applied to Daily Work

### D8.268 Plan against the gap in demand · `standard`

**Rule.** Plan by estimating what the environment will demand, what you will produce if nothing changes, and what to add or drop to close the gap.  
**Why it works.** Treating your group as a business with customers forces planning against real demand, not current activity. Only the change in demand needs new effort. Mismatched units hide gaps and assuming every project completes overstates output. Knowing the ceiling makes goals realistic. Formal plans cannot anticipate everything, so a capable team is the real hedge.  
**How.** Estimate demand a year out, measure current output in the same units, assume some projects will die, and decide additions or cuts. Size the total headroom, narrow to a focused segment, then pick tactics. Invest in a team able to respond to the unexpected.  
**For a Staff Engineer.** In annual planning, show the platform team's capacity against the demand delta from product roadmaps, in the same units, instead of re-justifying existing work.  
**Sources.** High Output Management ×4; YouTube: JeffSu ×1 · evidence: first-hand 3, assertion 2 · situations: scope-negotiation, written-proposal

> "Step 1 is to establish projected need or demand: What will the environment demand from you, your business, or your organization? Step 2 is to establish your present status: What are you producing now?" — High Output Management, The Planning Process

### D8.269 Plan early: today's gap is yesterday's planning failure · `standard`

**Rule.** Put effort into early-stage planning and actions today that prevent tomorrow's problem; separate what you need to do from what you can do.  
**Why it works.** By the time a gap is visible, cheap fixes are behind you; scrambling is like looking for gas after the tank is empty. Mixing necessity with feasibility quietly lowers ambition, while separating them surfaces the residual gap to escalate or accept. Too-frequent replanning destroys the feedback needed to judge decisions.  
**How.** Judge plans by actions they trigger now; know scaling bottlenecks a year or two ahead; commit only to the part before the next planning cycle; don't replan so often you can't see effects.  
**Limits.** Anticipating infra limits years ahead isn't what a startup still searching for product-market fit would normally do.  
**For a Staff Engineer.** Track capacity headroom so the database sharding project is scheduled a year before it's needed, not started during an outage.  
**Sources.** High Output Management ×4; YouTube: ALifeEngineered ×1 · evidence: first-hand 3, assertion 2 · situations: written-proposal, exec-update

> "What do I have to do *today* to solve—or better, avoid—*tomorrow’s* problem?" — High Output Management, The Output of the Planning Process

### D8.270 Spot slowly worsening problems and raise risks early · `standard`

**Rule.** Actively look for problems whose warning signs already exist, judge choices on a one-to-three-year horizon, and raise risks before they explode, with a plan.  
**Why it works.** Problems that degrade a little each quarter are easy to ignore until they explode, and their signals are split across silos or sit in uncomfortable areas. Leaders value prevention and seeing what's next; reacting, however skilfully, reads as execution, and people infer who's lead from how they frame issues.  
**How.** Ask what your future self in two to three years will wish you had done; go into the uncomfortable areas and connect information across teams; describe a healthy steady state and flag risks with mitigation plans.  
**For a Staff Engineer.** Raise the database capacity cliff, growing on-call load or creeping build time six months ahead in a one-pager with a plan, rather than heroically fixing it during the outage.  
**Sources.** YouTube: ALifeEngineered ×2; YouTube: theseriouscto ×2; The First 90 Days ×1; The Staff Engineer's Path ×1 · evidence: assertion 4, first-hand 2 · situations: incident-postmortem, written-proposal, exec-update, design-review

> "These are situations in which people have all the information necessary to recognize and defuse a time bomb but fail to do so." — The First 90 Days, Avoiding Predictable Surprises

### D8.271 Schedule around the critical step; attack unknowns first · `standard`

**Rule.** Plan around the longest or riskiest step, decouple work with agreed interfaces, and tackle the least-understood part first.  
**Why it works.** The limiting step determines the shape of the work. Agreed interfaces let dependent pieces start early and shrink the critical path. Confusion on day one leaves time to resolve it; on day 90 it blows the deadline. The urge to stop breaking work down when bored is exactly when hidden unknowns remain.  
**How.** Back-schedule from the delivery date around the critical step. Agree interfaces up front to parallelize. Run a throwaway spike on the least-understood area before production code. Keep breaking the project down until more digging stops yielding value.  
**For a Staff Engineer.** As tech lead, defining the API contract in week one so three teams build in parallel, and spiking the scariest integration first, is often the whole schedule win.  
**Sources.** The Manager's Path ×2; High Output Management ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 3, assertion 1 · situations: deadline-pressure, cross-team-alignment

> "identify the one part of the project you understand the least and throw yourself at it until you're physically blocked." — YouTube: ALifeEngineered, gZv6QSUZNQg [08:04]

### D8.272 Estimate anyway, and learn from the misses · `standard`

**Rule.** Plan and estimate big uncertain work even though the plan will be wrong; separate the 'how' from the 'when' and refine estimates from observed pace.  
**Why it works.** The value is the forced thinking about dependencies, risks and success. Estimates surface complexity to the business and train instincts. Each project differs, so estimates become reliable only after seeing the team's actual pace. When dates are set during design, teams take shortcuts and create debt.  
**How.** Do engineering planning first, then set dates. Update the timeline after each delivered slice and practise estimation over time.  
**Limits.** Detailed project management on every small effort is overkill. Resistance to estimates is reasonable when requirements are unknown or the work fits in a sprint.  
**For a Staff Engineer.** Push back on a VP's date until the design is sketched, then give a range and promise an update after the first milestone.  
**Sources.** The Manager's Path ×2; The Staff Engineer's Path ×1; The Software Engineer's Guidebook ×1 · evidence: first-hand 2, assertion 1, anecdote 1 · situations: deadline-pressure, scope-negotiation

> "if you set engineering’s dates and milestones at the planning stage, there’s a high chance the team will immediately add shortcuts and make decisions that create tech debt." — The Software Engineer's Guidebook, Establishing milestones

### D8.273 A yes is worthless until execution is aligned · `standard`

**Rule.** After agreement, plan the implementation across every team involved and make sure everyone on your side who touches execution knows the plan and tells one story.  
**Why it works.** Deals fail after the 'yes' through bit players, misunderstandings and unowned next steps; anyone not briefed acts on assumptions and can break the agreed mechanics. Multiple presenters with different stories dilute the message.  
**How.** Map who must do what after the agreement, assign next steps and share details across teams; brief every person who touches execution; pre-align internal speakers on one narrative.  
**For a Staff Engineer.** Getting VP sign-off on a migration is the start; before presenting it to partner orgs, get your EM, PM and the other tech lead to agree the story and the per-team plan.  
**Sources.** Never Split the Difference ×3; YouTube: JeffSu ×1 · evidence: anecdote 2, first-hand 2 · situations: cross-team-alignment, presenting

> "internally we work with all the speakers to align on a single narrative to align" — YouTube: JeffSu, NL-pmvydNe8 [02:03]

### D8.274 Pick a reasonable direction and execute; clarity comes from action · `standard`

**Rule.** Choose a decent plan or best assumption, move fast, and let real feedback and mismatches correct the course, rather than waiting for certainty or polishing strategy.  
**Why it works.** Real feedback from execution teaches more than extended planning; you can't solve problems that haven't happened, waiting for certainty costs weeks, and people who insist on clarity first never start. Strategy without execution goes nowhere.  
**How.** State the assumption, build, hold the end goal loosely and correct course.  
**Limits.** Too rigid goals demoralize; too loose reduce effort.  
**For a Staff Engineer.** Code against the draft API contract now, or ship the migration's first phase, rather than polishing the strategy doc for another month.  
**Sources.** YouTube: askvinh ×2; YouTube: JeffSu ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 2, first-hand 2 · situations: deadline-pressure

> "you pick a reasonable Direction move quickly to learn what works" — YouTube: JeffSu, 84kPR_NDjI8 [06:02]

### D8.275 Break deadlocks with a prototype · `standard`

**Rule.** When debate over unknowns stalls, build a quick throwaway prototype or experiment so people argue about something concrete.  
**Why it works.** Abstract debates don't converge; a prototype resolves unknowns and redirects the conversation. You lack essential information at the start, and cheap experiments surface problems full builds would find too late. A proof of concept makes an unusual idea concrete.  
**How.** Build a spike; validate cheaply; for multi-team root causes, build a POC and proposal and hand it to a team.  
**Limits.** Conference talks on prior art can mislead; prefer people you know.  
**For a Staff Engineer.** End a two-week argument about caching strategy with a one-day benchmark.  
**Sources.** The Software Engineer's Guidebook ×1; Staff Engineer: Leadership Beyond the Management Track ×1; An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: first-hand 3 · situations: design-review, cross-team-alignment

> "After all, it’s a lot more productive to reason about concrete code than abstract ideas." — The Software Engineer's Guidebook, 2. PROTOTYPING AND PROOF OF CONCEPT

### D8.276 Make requesters choose the trade-off · `standard`

**Rule.** When a new request arrives, agree it matters and then jointly look at what would have to stop or which of two things should come first.  
**Why it works.** A yes/no on a single request is adversarial; a choice between options is easier. Making the trade-off explicit lets people discover themselves that they don't want their request at the cost of current priorities.  
**How.** Keep a backlog full of context and ask 'which of these should we do next?' rather than 'is this worth doing?'.  
**For a Staff Engineer.** When a team asks you to take on their problem, put it next to your current commitments and let them pick, rather than refusing outright.  
**Sources.** An Elegant Puzzle ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 2 · situations: scope-negotiation, saying-no, cross-team-alignment

> "where a person would frequently discover that, while they would like us to address their pain point, they don’t want it addressed at cost of us deprioritizing our current projects." — Staff Engineer: Leadership Beyond the Management Track, Dmitry Petrashko - How do you keep in touch with how things really work

### D8.277 Every problem gets an owner · `standard`

**Rule.** For each problem, close it, solve its whole category, delegate it, or consciously deprioritize it; tie goals to named owners and never assume someone else has it.  
**Why it works.** Grinding through problems personally doesn't scale; problems slip when everyone assumes another owner.  
**How.** Assign named owners; decide explicitly which battles to drop.  
**Limits.** Don't try to do everything yourself.  
**For a Staff Engineer.** After an incident review, make sure each action item has a named owner, and fix the class of bug rather than just the instance.  
**Sources.** An Elegant Puzzle ×1; Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: theseriouscto ×1 · evidence: first-hand 2, assertion 1 · situations: incident-postmortem, cross-team-alignment

> "For every problem that comes your way—an email asking for a decision, a production problem, a dispute around on-call, a request to transfer from one team to another—you must pick one of three options:" — An Elegant Puzzle, 4.9 Close out, solve, or delegate

### D8.278 Close the learning loop after incidents and launches · `standard`

**Rule.** End postmortems with one or two prioritized, owned follow-ups, protect time to do them, and check whether past justifications came true.  
**Why it works.** Laundry lists overwhelm teams so nothing gets done; follow-ups get deprioritized once the fire is out, so incidents recur. Filing a report captures only a fraction of possible learning. Reviewing project hypotheses builds judgment for future proposals.  
**How.** Commit to the highest-risk follow-ups and say which you are dropping. Rank feedback and route it to owners. Protect follow-up time over other tasks. Spread lessons across the org. After shipping, check the hypotheses used to justify the project.  
**For a Staff Engineer.** Run the postmortem so it ends with two owned action items and a sentence on what you are explicitly not doing; then check in two weeks later that they shipped.  
**Sources.** The Manager's Path ×2; The Software Engineer's Guidebook ×2; YouTube: JeffSu ×1 · evidence: assertion 3, anecdote 1, first-hand 1 · situations: incident-postmortem

> "Pick the one or two that are truly high-risk and highly likely to cause future problems, and acknowledge the ones that you are going to let go for now." — The Manager's Path, The Outage Postmortem

### D8.279 Prepare risky launches: premortem, rollback, heads-up · `standard`

**Rule.** Before a major launch or risky change, run a premortem, set a 'good enough' line, define phases and rollback, and warn the people who could notice problems.  
**Why it works.** Imagining failure upfront lets you build detection and prevention. An explicit cutoff stops endless polishing. Warned stakeholders become early detectors, and peer buy-in on rule-bending shares the decision.  
**How.** Run a premortem, publicly commit to a good-enough line, define success metrics, phases, bake time and rollback. Give heads-ups to adjacent teams. If bypassing normal process, get teammates' support first.  
**Limits.** At mature companies with many dependent users, breaking rules to move fast can do more harm than good.  
**For a Staff Engineer.** Before flipping a risky flag, post in the dependent teams' channels with the rollback plan; you turn potential blamers into early warning.  
**Sources.** The Software Engineer's Guidebook ×2; The Manager's Path ×1 · evidence: assertion 3 · situations: incident-postmortem, cross-team-alignment

> "If a rollout fails, what could the causes be? Map out possible scenarios, then figure out how to detect such failures, and prevent them from happening." — The Software Engineer's Guidebook, 4. SOFTWARE ARCHITECTURE THAT SHIPS — Roll out changes properly

### D8.280 Don't fix late projects with heroics · `standard`

**Rule.** Treat project failure and structural problems as slow accumulations: don't answer them with working harder or rewarding heroes, spread knowledge, and don't bail early on a committed fix.  
**Why it works.** Projects slip one sprint at a time and debt piles up over months, so a short burst is tiny next to the deficit. Hero mode gets a burst from long hours and skipped communication, burns out the heroes and makes them single points of failure. Structural fixes take months to show results; bailing via reorg or job change kills the fix and the learning.  
**How.** Look for the structural cause; distribute knowledge; stop praising all-nighters; commit to the slow plan and set expectations that recovery takes as long as decline.  
**Limits.** Sometimes the problem really is that people aren't trying.  
**For a Staff Engineer.** When leadership wants a two-week tiger team to fix a quarter-late platform, explain the deficit and propose a sustained plan; in the retro, highlight the missing runbook rather than thanking the engineer who stayed up all night.  
**Sources.** An Elegant Puzzle ×2; An Elegant Puzzle: Systems of Engineering Management ×1; YouTube: theseriouscto ×1 · evidence: assertion 3, first-hand 1 · situations: deadline-pressure, team-crisis, incident-postmortem

> "Working at a frenetic pace for a couple of weeks or a month may feel like a major outpouring of effort and energy, but it’s near impossible to quickly counteract a deficit created over months of poor implementation or management choices." — An Elegant Puzzle, 5.6.3 A long time coming, a long time going

### D8.281 Adjust course like a rudder, against clear objectives · `niche`

**Rule.** Assume plans will meet resistance; keep clear objectives and make small composed course corrections, rather than abandoning the plan at each new input or locking into rigidity.  
**Why it works.** Every plan meets opposing forces and teams expecting this adapt faster; objectives give the benchmark for whether a change is needed. Abandoning the plan at every input is bad leadership, rigid systems blind you to change, and calm adjustments steady others.  
**How.** Write objectives explicitly, anticipate pushback, keep the destination fixed and adapt the route; re-plan quickly and keep the new plan simple.  
**Limits.** Don't drop the whole plan for one spur-of-the-moment request.  
**For a Staff Engineer.** When an exec requests a feature mid-quarter or a migration hits an unexpected dependency, use the stated objectives to adjust scope without discarding the architecture direction.  
**Sources.** YouTube: alexanderlyon ×2; The 48 Laws of Power ×1; YouTube: askvinh ×1; YouTube: theseriouscto ×1 · evidence: first-hand 2, assertion 2, anecdote 1 · situations: deadline-pressure, written-proposal

> "That's just bad" — YouTube: alexanderlyon, tycEIMnRpxs [31:27]

### D8.282 Give a clear starting point, not a full plan · `niche`

**Rule.** Give the team a work plan with a clear initial focus and actionable starting point rather than specifying every detail.  
**Why it works.** As people dig in they learn things that change focus; over-specified plans go stale, and clarity on where to start is what matters.  
**How.** Define the first concrete step and focus; revisit as learning arrives.  
**For a Staff Engineer.** Kick off a new initiative with 'first two weeks: prototype the ingestion path' instead of a full Gantt chart.  
**Sources.** YouTube: alexanderlyon ×2 · evidence: assertion 2 · situations: meeting-facilitation

> "The key to a good work plan is that it has an initial focus, a" — YouTube: alexanderlyon, Qe00Ldpq8wA [27:20]

### D8.283 Track progress with trusted leading indicators · `niche`

**Rule.** Track a few indicators you trust enough to act on, compare progress against a straight line to the deadline, and keep successive forecasts visible.  
**Why it works.** Leading indicators give time to act, but untrusted ones produce anxiety, not action. Comparing cumulative progress to ideal linear progress reveals shortfalls and end-loaded plans early. Showing each forecast next to earlier ones and actuals makes forecasters serious and turns drift into a signal.  
**How.** Pick a small set tied to goals and review them daily. Only track indicators you will act on. Plot actual against linear progress. Keep a forecast history alongside actuals.  
**For a Staff Engineer.** On a migration, a simple burn-up chart against a straight line shows leadership in month two, not month five, that the plan is end-loaded.  
**Sources.** High Output Management ×4 · evidence: assertion 2, first-hand 2 · situations: exec-update, deadline-pressure

> "Thus, the linearity indicator flashes an early warning, allowing us time to take corrective action. Without it, we would discover that we had missed our target in June, when nothing can be done about it." — High Output Management, 2 Managing the Breakfast Factory — The Black Box

### D8.284 Split ownership with your TPM · `niche`

**Rule.** Let the TPM own on-time delivery while you own design and engineering quality.  
**Why it works.** TPMs aren't expected to write designs or dig into legacy systems; splitting covers both.  
**How.** Agree the split explicitly at kickoff.  
**For a Staff Engineer.** On a big program, say up front 'you own the schedule, I own the technical soundness'.  
**Sources.** The Staff Engineer's Path ×1 · evidence: assertion 1 · situations: cross-team-alignment

> "Ultimately, though, TPMs are responsible for delivery, not design, and not engineering quality." — The Staff Engineer's Path, Why Do We Need Engineers Who Lead Projects That Cross Multiple Teams?

### D8.285 Keep the core working group small · `niche`

**Rule.** Keep the core group to two to four people with a real time commitment, and give others lighter involvement.  
**Why it works.** A small group provides accountability, pooled contacts and early disagreement; a time commitment filters casual members.  
**How.** Define core vs advisory roles and require real time from core.  
**For a Staff Engineer.** For a cross-org RFC, a three-person core plus reviewers beats a twelve-person committee.  
**Sources.** The Staff Engineer's Path ×1 · evidence: assertion 1 · situations: cross-team-alignment

> "keep the core group manageable: two to four people (including you) is ideal." — The Staff Engineer's Path, Choose Your Core Group

### D8.286 Make the small nudge that unsticks a project · `niche`

**Rule.** Look for projects one small change or conversation from success and make that intervention, selectively, then step away.  
**Why it works.** Your relationships and perspective make small interventions high-leverage and motivating. But side quests can crowd out your accountable work.  
**How.** Pick where your help is uniquely valuable; plan to exit.  
**Limits.** Done poorly, editing someone's approach is demotivating; don't let nudging fill your time.  
**For a Staff Engineer.** An introduction between a stuck team and the one engineer who knows the legacy API can save them a month.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1 · evidence: assertion 1, anecdote 1 · situations: cross-team-alignment

> "A surprising number of projects are one small change away from succeeding, one quick modification away from unlocking a new opportunity, or one conversation away from consensus." — The Staff Engineer's Path, The Project Isn’t Moving—Should It Be?

### D8.287 Don't drive-by: leave sustainable fixes · `niche`

**Rule.** When you step into a struggling project, leave sustainable fixes, hand off with care, and stay long enough to own the upheaval you cause.  
**Why it works.** Rescuing at-risk teams is high-impact, but a senior person who swoops in, dumps a hack and leaves is resented and damages their reputation.  
**How.** Before leaving, make sure the team can maintain what you built, hand off deliberately, and stay through the consequences of your involvement.  
**Limits.** If the team experiences it as 'seagull management', the help backfires.  
**For a Staff Engineer.** If you parachute into a sev-1 cleanup, stay for the follow-ups and hand over runbooks; otherwise the owning team remembers only the mess.  
**Sources.** The Software Engineer's Guidebook ×1; Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1 · evidence: assertion 3 · situations: team-crisis, incident-postmortem

> "so long as the team doesn’t see your intervention as a case of “seagull management” where someone from above intervenes in a team and “poops” on its work" — The Software Engineer's Guidebook, Jump into struggling projects

### D8.288 Time-box discovery · `niche`

**Rule.** Bound discovery with a question, an output artifact and an end date.  
**Why it works.** Unbounded discovery becomes procrastination and none is gambling; bounding it turns it into learning.  
**How.** Define the question, the deliverable (doc, prototype) and the date before starting.  
**For a Staff Engineer.** Frame a spike as 'by Friday, a one-page answer to whether X can hit our latency target'.  
**Sources.** YouTube: theseriouscto ×1 · evidence: assertion 1 · situations: scope-negotiation

> "Unbounded discovery is procrastination. No discovery is gambling. Bounded discovery is learning." — YouTube: theseriouscto, Nq3D8cnULHo [08:04]

### D8.289 Write a short spec and test plan before building · `niche`

**Rule.** Insist on a short written spec and test plan before building, writing them yourself if needed, and get stakeholders to confirm.  
**Why it works.** Many bugs are misunderstandings between expectations and builds; writing surfaces errors and edge cases early; inviting others reveals better approaches.  
**How.** Draft spec and test plan; share with product, engineers, QA.  
**For a Staff Engineer.** A one-page spec reviewed by the consuming team before coding saves a rework cycle.  
**Sources.** The Software Engineer's Guidebook ×2 · evidence: assertion 2 · situations: written-proposal

> "If there is no spec, discuss how the feature is expected to work with the product person or business stakeholder, and summarize this in a page or two with bullet points, then confirm with them that this is how things should work." — The Software Engineer's Guidebook, When it’s done, it’s properly done

### D8.290 Defend priorities with shared selection rules · `niche`

**Rule.** List every incoming ask, agree with stakeholders on the principles for choosing, and test disputed requests against those principles together.  
**Why it works.** A validated list plus explicit selection principles turns a priority argument into a shared evaluation; deferring changes to the next planning session limits churn.  
**How.** Collect all asks into one list, get agreement on guiding principles, and when someone disputes a priority, walk through the principles with them. Push changes to the next planning cycle.  
**For a Staff Engineer.** For an infra roadmap with ten competing team requests, the Staff Engineer publishes the full list and the ranking criteria, so a rejected team argues with the criteria, not with them.  
**Sources.** An Elegant Puzzle ×1 · evidence: first-hand 1 · situations: scope-negotiation, cross-team-alignment, saying-no

> "Understand their requests, and sit down with them to test their ask against your guiding principles and your currently prioritized work." — An Elegant Puzzle, 4.2.3 Priorities

### D8.291 Push back on fake urgency and out-of-scope asks · `niche`

**Rule.** Hold priorities unless there is a real emergency, define what counts as one, and decline requests that aren't yours.  
**Why it works.** Constant reprioritization destroys finishing; a clear emergency test makes it possible to push back. Saying you're not the right person is direct but framed around the requester's benefit, and asking what solution they have so far checks they are not just offloading.  
**How.** Agree a test for emergencies (losing a client is one, an upcoming demo is not). For out-of-scope asks, say 'I'm not the person you want' or ask what solution they have so far.  
**For a Staff Engineer.** When a team pings you to urgently review their design for tomorrow's demo, use the agreed emergency test and redirect or ask what they've already tried, protecting your committed priorities.  
**Sources.** YouTube: theseriouscto ×1; YouTube: JeffersonFisher ×1 · evidence: assertion 2 · situations: saying-no, deadline-pressure, scope-negotiation

> "If you're about to lose a client, that is an emergency. If you're about to demo a client, that is not an emergency." — YouTube: theseriouscto, GXzNe8OJM0Q [00:00]

### D8.292 State true demand and document the gap · `niche`

**Rule.** Report the demand you face honestly, then close as much of the gap as you can and use the documented remaining shortfall as the case for resources.  
**Why it works.** If demand is pre-shrunk to match perceived capacity, nobody tools up for the real need and the gap stays invisible. A request backed by evidence that you already shed, borrowed and squeezed is far more credible than a bare ask.  
**How.** List the real demand undiscounted; show what you cut, borrowed and optimized; present the residual gap as the headcount request.  
**For a Staff Engineer.** When asked for platform roadmap capacity, show the full set of team requests, what you've already declined, and the measured gap, rather than quietly promising what fits.  
**Sources.** High Output Management ×2 · evidence: assertion 1, first-hand 1 · situations: scope-negotiation, exec-update

> "His plan—and the obvious reality that full convergence between his tasks and his capabilities was not possible even after going the extra mile—would lay the basis for his request." — High Output Management, SOME EXAMPLES

### D8.293 Send a weekly team status email · `niche`

**Rule.** Send a weekly status email on behalf of the team and invite dissent.  
**Why it works.** Written commitments become real; dissent surfaces misalignment.  
**How.** Send weekly.  
**For a Staff Engineer.** Send a weekly initiative update to stakeholders.  
**Sources.** The Software Engineer's Guidebook ×1 · evidence: assertion 1 · situations: exec-update

> "This is why a weekly status email signed on behalf of the whole team works very well for accountability. Expect – and encourage! – team members to speak up if they feel they don’t want to sign up." — The Software Engineer's Guidebook, 5. DAY-TO-DAY PROJECT MANAGEMENT

### D8.294 Debrief to make wins repeatable · `niche`

**Rule.** After every project or lucky success, run a short structured debrief so what worked becomes deliberate practice.  
**Why it works.** Spontaneous brilliance happens often; turning the intuition behind it into an intentional practice is what sets good teams apart, and a regular look back converts each outcome into concrete improvements.  
**How.** When something goes unexpectedly well, stop and work out why. After every project or engagement, debrief with three simple questions and turn the answers into tactical changes.  
**For a Staff Engineer.** After a launch or an incident that went surprisingly smoothly, run the retro anyway and write down what made it work so the next team can copy it.  
**Sources.** YouTube: JeffersonFisher ×1; YouTube: askvinh ×1 · evidence: first-hand 2 · situations: incident-postmortem, meeting-facilitation

> "What defines them is if they identify that something great just happened and they slow down for long enough to figure out why it just" — YouTube: JeffersonFisher, -vmapZxDk8E [46:24]

### D8.295 Alert on what matters, only as much as you can handle · `niche`

**Rule.** Define healthy and unhealthy from the customer's view, measure alert precision and recall, and add only as much signal as you can manage.  
**Why it works.** Verbalizing healthy states turns vague monitoring into concrete signals. Noise and coverage trade off, and without numbers teams argue by anecdote. Noisy tests and alarms get ignored.  
**How.** Describe healthy/unhealthy states anchored to past failures. Track the share of alerts that were real and the share of outages that were alerted. Prune noisy checks.  
**Limits.** Badly configured anomaly-detection alerting can be so noisy it gets turned off.  
**For a Staff Engineer.** When on-call is drowning, bring precision/recall numbers to the team instead of anecdotes; it turns 'alerts are bad' into a prioritized cleanup.  
**Sources.** The Software Engineer's Guidebook ×2; YouTube: ALifeEngineered ×1 · evidence: assertion 1, first-hand 1, anecdote 1 · situations: incident-postmortem

> "Measure both the precision and recall of alerts to see which area you need to focus more on." — The Software Engineer's Guidebook, 4. ALERTING

### D8.296 Keep on-call humane and planned · `niche`

**Rule.** Keep rotations to at least six people, plan no project capacity for the on-call engineer, and use your Staff credibility to fix burnout.  
**Why it works.** Fewer than six people means more than one week a month on call. On-call load is unpredictable, so planning project work against it quietly expects two jobs. Burned-out engineers often do not notice or quietly leave, and Staff ICs are among the few whose voice management takes seriously.  
**How.** Merge rotations of small related teams. Treat on-call project work as best-effort. Diagnose burnout and make a concrete case to management, especially with hands-off managers.  
**Limits.** Treating on-call as zero capacity does not fit if the engineer is in practice expected to do project work.  
**For a Staff Engineer.** If your on-call engineers are quietly drained, write the data-backed case (pages per week, rotation size) to your director; it carries more weight from you than from them.  
**Sources.** The Software Engineer's Guidebook ×3 · evidence: assertion 2, first-hand 1 · situations: 1on1-manager, skip-level, team-crisis

> "As a staff+ engineer, you’re likely one of the few individual contributors whose voice is taken seriously by management. So if you observe a team or individual getting close to burnout, make a case to improve oncall dynamics." — The Software Engineer's Guidebook, 5. ONCALL

### D8.297 Look first at design, requirements and staffing when projects fail · `niche`

**Rule.** When a project goes wrong, examine design, requirements and staffing before blaming code quality.  
**Why it works.** Teams rarely fail because code was poorly written; failures trace to the wrong design, requirements or people/projects.  
**How.** In retros and rescues, start with whether the requirements and design were right and whether the right people were on it.  
**For a Staff Engineer.** Asked to rescue a failing project, a Staff engineer who examines the requirements and design before the code finds the real cause faster.  
**Sources.** YouTube: ALifeEngineered ×1 · evidence: first-hand 1 · situations: incident-postmortem, team-crisis

> "I think teams almost never fail anywhere because their code was written poorly. If if they have a code problem, it's most likely because their design was wrong, the requirements were wrong." — YouTube: ALifeEngineered, AJq-bo9tSCs [21:19]

### D8.298 Do the hard direct work on existential problems · `niche`

**Rule.** If the company faces an existential threat or your work is simply worse, drop other things and do the hard direct work instead of seeking clever escapes.  
**Why it works.** Companies must survive each round first; under threat people seek escape hatches to avoid a head-on fight, but if customers buy, just not from you, only improving the work helps.  
**How.** Name the core problem; reprioritize everything to it.  
**Limits.** If no one is buying from anyone, a pivot may be right.  
**For a Staff Engineer.** If reliability is losing customers, pause your platform-vision work and lead the reliability push.  
**Sources.** The Hard Thing About Hard Things ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 2 · situations: team-crisis

> "If something dire is happening at your company, then that’s the place to be engaged. Nothing else will matter if it doesn’t get addressed." — Staff Engineer: Leadership Beyond the Management Track, Existential issues

### D8.299 Set ambitious but achievable targets · `niche`

**Rule.** Set targets that force bigger thinking while staying achievable.  
**Why it works.** Modest goals invite tweaks; bold ones push teams to question fundamentals. Too hard demotivates; medium challenge with low consequences for trying minimizes procrastination.  
**How.** Pick a stretch target that requires a new approach but is reachable.  
**Limits.** Impossible goals demotivate.  
**For a Staff Engineer.** Target 20-minute deploys instead of shaving 10% off a half-day pipeline.  
**Tensions.** The Staff Engineer's Path pushes for bold targets; YouTube: NewelOfKnowledge warns huge targets demotivate and favours medium challenge.  
**Sources.** The Staff Engineer's Path ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 1, first-hand 1 · situations: written-proposal

> "If you set a goal of 20-minute deploys, the teams pushing toward that goal have an incentive to have bigger, braver ideas." — The Staff Engineer's Path, What needs to change?

### D8.300 Scale headcount and onboarding with care · `niche`

**Rule.** Add people to a late project only when they bring domain knowledge and the work splits cleanly; in fast-hiring orgs, improving onboarding is high leverage.  
**Why it works.** Onboarding and communication overhead eat added capacity unless newcomers already know the code; scaleups invest heavily in hiring but little in onboarding, so fixing it multiplies many joiners' productivity.  
**How.** Check deadline length, parallelizability and newcomers' context before adding people; invest in onboarding paths.  
**Limits.** Short deadlines, unparallelizable work or truly new people make adding staff counterproductive.  
**For a Staff Engineer.** When leadership offers four extra engineers for a late launch in six weeks, explain why it would slow you down and suggest they fix onboarding for next quarter instead.  
**Sources.** The Software Engineer's Guidebook ×2 · evidence: first-hand 1, assertion 1 · situations: deadline-pressure, scope-negotiation, hiring

> "To state the obvious: doubling the number of engineers won’t cut the time to completion in half." — The Software Engineer's Guidebook, When scope increases

### D8.301 When a team looks chaotic, find the avoided decision · `niche`

**Rule.** Before blaming people, process or tools for chaos, look for the decision everyone is avoiding.  
**Why it works.** Unresolved business ambiguity (unclear customer, problem, trade-off, owner, success signal) gets passed downstream and lands on engineering disguised as implementation problems.  
**How.** Name the missing decision and push it to its owner.  
**Limits.** Creative ambiguity that defines a problem space is useful.  
**For a Staff Engineer.** A team thrashing on requirements may need a PM-level decision on target customer, not better sprint process.  
**Sources.** YouTube: theseriouscto ×1 · evidence: assertion 1 · situations: team-crisis

> "If your team looks chaotic, don't start by asking which tool was going to fix it. Ask what decision everyone is avoiding." — YouTube: theseriouscto, Nq3D8cnULHo [10:04]

### D8.302 Roll out new technology a bit behind the curve · `niche`

**Rule.** Deploy new technology only at the level it can reliably handle, rather than pushing past it for a bigger promised gain.  
**Why it works.** Orgs with a move-fast culture tend to deploy past the safe point, and the outage then comes from overreach, not from the technology lacking value.  
**How.** Set rollout scope to proven reliability; resist pressure to stretch for the headline gain.  
**For a Staff Engineer.** When leadership wants the new inference stack serving all traffic this quarter, propose the tier it has proven it can handle and show why overreach is the real outage risk.  
**Sources.** YouTube: ALifeEngineered ×1 · evidence: assertion 1 · situations: design-review, deadline-pressure

> "It's literally just that people will continue to deploy it in advance of what it should really be deployed to do." — YouTube: ALifeEngineered, suZ2Gt6i8do [45:20]

### D8.303 Never compromise on total-failure defects · `niche`

**Rule.** Treat most quality trade-offs as economic decisions made by a balanced group, but never trade away defects that could cause total failure.  
**Why it works.** Ordinary defects have bounded costs you can weigh; reliability failures have consequences you cannot assess.  
**How.** Weigh ordinary defects by cost; mark catastrophic failure modes as non-negotiable.  
**For a Staff Engineer.** In a deadline negotiation, concede on polish bugs but hold the line on data-loss risks, and say explicitly which category each is in.  
**Sources.** High Output Management ×1 · evidence: assertion 1 · situations: deadline-pressure, scope-negotiation

> "Simply put, because we can never assess the consequences of an unreliable product, we can’t make compromises when it comes to reliability." — High Output Management, 2 Managing the Breakfast Factory — Assuring Quality

### D8.304 Reset a broken project by owning the blame · `niche`

**Rule.** If you set the direction, reset a failing project by publicly taking the blame and resetting goals and schedule.  
**Why it works.** Openly owning the failure brings closure, so the team stops defending a doomed plan.  
**How.** Name the failure, own it, and announce realistic new goals.  
**Limits.** It plays well only a couple of times; after that people stop trusting your plans.  
**For a Staff Engineer.** When your proposed architecture clearly won't hit the date, say so in the project sync, own it, and present a revised plan.  
**Sources.** An Elegant Puzzle ×1 · evidence: assertion 1 · situations: team-crisis, deadline-pressure, exec-update

> "If you set the original direction and have the leverage to change directions, then resetting is as simple as standing up and taking the bullet for the fiasco you’re embroiled in." — An Elegant Puzzle, 5.6.4 Resetting broken systems

## 11. Engineering process, quality and org design

_Keep process proportional to risk and designed by the people who use it, fix the systems behind recurring problems, review for what matters, manage tech debt and complexity deliberately, and diagnose teams and org structure as systems._

### D8.305 Keep process proportional to risk and size · `core`

**Rule.** Make process heavy only for rare or non-obviously risky work, keep the common path light, and add structure gradually as the group grows, neither too early nor too late.  
**Why it works.** Heavy process on frequent low-risk work drags productivity and gets sneaked around, so it stops protecting anyone. Processes are rarely followed perfectly, so their value should survive partial adoption. Communication and decision making degrade with size and each reversal must propagate to more people; structure usually arrives too late, but too much too early makes things heavy. Tight control of methods suits reliable execution but stifles innovation.  
**How.** Ask what risk a process manages and make the right way the easy way. Size structure to headcount, age and risk tolerance; introduce process when the pain appears, one coordination layer at a time; make fewer, firmer decisions as the team grows. Specify ends and means for execution, only ends and milestones for innovation.  
**Limits.** Too early makes the organization sluggish, too late and it melts down; a rigid hierarchy on a five-person team gets worked around.  
**For a Staff Engineer.** Show a new change-management step applies only to the risky 5% (schema migrations, auth changes); when your group grows from 6 to 20, introduce a lightweight RFC process and stop revising the roadmap weekly.  
**Sources.** The Manager's Path ×4; The Staff Engineer's Path ×1; An Elegant Puzzle: Systems of Engineering Management ×1; The First 90 Days ×1; The Hard Thing About Hard Things ×1 · evidence: assertion 6, anecdote 1, first-hand 1 · situations: written-proposal, cross-team-alignment

> "A complicated process should exist only for activities that you expect to be rare, or activities where the risks are not obvious to people." — The Manager's Path, ASK THE CTO: ENGINEERING PROCESS

### D8.306 Fix the structure behind recurring problems · `core`

**Rule.** When a problem, friction or error keeps recurring, identify its class and change the system that produces it (standards, tooling, constraints, automation, structure) rather than fixing instances, sending reminders or removing a scapegoat.  
**Why it works.** Recurring failures show exactly where structure no longer fits; local fixes don't scale and the conditions recreate the problem. Reminders fail because people forget, and you can't outwork bad systems. Agreed standards depersonalize critique, and removing a 'bad apple' leaves incentives intact.  
**How.** Log the pattern behind each failure and propose the systemic fix with data. Agree team standards so feedback references rules; constrain inputs so the error becomes impossible; encode what you look for in review into automated checks; define vague processes on easy-to-measure indicators.  
**Limits.** Don't overdesign structure for a small team that's working; removing someone is sometimes warranted, just not sufficient; automating review judgment, especially for AI-generated work, has no proven playbook yet.  
**For a Staff Engineer.** After the third outage from config drift, propose config validation with the incident data; if you leave the same comment on every PR, turn it into a linter rule.  
**Sources.** YouTube: theseriouscto ×3; The Manager's Path ×2; The Software Engineer's Guidebook ×2; Difficult Conversations ×1; YouTube: JeffSu ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 5, anecdote 3, first-hand 2 · situations: incident-postmortem, design-review

> "Stop fixing symptoms. Fix the cause. Fight fires. Stay in the fire. Each bug you fix, write down the pattern. Suggest the bigger fix." — YouTube: theseriouscto, EhQAi1DhR8w [00:00]

### D8.307 Process is rarely the fix · `standard`

**Rule.** Before introducing a new process, find out how the current one is failing and try the cheapest direct fix first.  
**Why it works.** With the right people any process works and with the wrong people none does; process fails unless people hold each other accountable to it. Process changes require humans to change and often just assign blame; leaders who believe in one true process blame non-compliance and fixate on easy metrics. Targeted fixes are faster.  
**How.** Diagnose the failure; check whether it's really a communication or leadership gap. Measure, find the hot spot, fix it. Prefer self-regulating or automated processes over policing people.  
**Limits.** When the org creates quality problems faster than you can fix hot spots, move on to best practices.  
**For a Staff Engineer.** Instead of mandating a new review checklist after an outage, find the two services producing most incidents and fix them directly.  
**Sources.** Crucial Conversations ×1; An Elegant Puzzle ×1; The Manager's Path ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 2, research 1, first-hand 1 · situations: incident-postmortem, team-crisis

> "If your process is failing somehow, it’s worth really digging into how it’s failing before you start looking for another process to replace it." — An Elegant Puzzle, 4.3.3 People over process

### D8.308 Prune process and toil; ask whether each step should exist · `standard`

**Rule.** Regularly map processes, start from what 'done' requires, question why each step or repetitive task exists, and remove it before you optimize or automate it.  
**Why it works.** Steps persist through tradition and teams accrete process after every mistake; making every step visible typically removes 30-50%. The cheapest step is the one you never take. Speeding up or automating an old mechanism can lock it in, and automation is code to own forever; much toil is self-inflicted.  
**How.** Map every step, set a reduction target and challenge each; design new processes from the definition of done with minimal steps; treat annoying work as a design signal and remove it if possible; run fix-it weeks tracked like bugs; frame removal to managers as throughput and morale.  
**Limits.** Teams with inexperienced engineers may need basic guardrails, ideally automated; sometimes the task really is required.  
**For a Staff Engineer.** Removing two approval steps from the deploy pipeline frees hours for every engineer weekly; move to auto-renewing certs instead of scripting the manual rotation.  
**Sources.** YouTube: ALifeEngineered ×3; High Output Management ×1; The Software Engineer's Guidebook ×1; Radical Candor ×1; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 3, assertion 3, anecdote 1 · situations: written-proposal, 1on1-manager, meeting-facilitation

> "Typically, you will find that many steps exist in your work flow for no good reason. Often they are there by tradition or because formal procedure ordains it, and nothing practical requires their inclusion." — High Output Management, 2 Managing the Breakfast Factory — Productivity

### D8.309 Introduce practices by diagnosing and piloting · `standard`

**Rule.** Start from the team's biggest real problem, pilot one practice at a time, and let the team set its own standards, instead of copying 'best practices' or mandating.  
**Why it works.** Practices are context-dependent; successful practices look like silver bullets because people credit success to their actions and failure to luck. Mandated processes get announced and ignored, and concurrent rollouts compete and cannot be attributed. A standard the team set becomes a bar they hold each other to.  
**How.** Diagnose the shipping bottleneck first. Identify the specific improvement wanted and the context the original success depended on. Pilot and evolve one practice at a time. Facilitate the team writing its own definition of done, adjusted for context.  
**Limits.** A rushed process is a failed process. A definition of done must differ for a proof of concept versus a long-lived system.  
**For a Staff Engineer.** Rather than announcing 'we're adopting trunk-based development like Google', pilot it with one team that has the worst merge pain and publish their results.  
**Sources.** The Software Engineer's Guidebook ×2; Staff Engineer: Leadership Beyond the Management Track ×1; The Manager's Path ×1 · evidence: assertion 3, first-hand 1 · situations: cross-team-alignment, written-proposal

> "Channel all your energy towards making one practice a success rather than splitting resources across a handful." — Staff Engineer: Leadership Beyond the Management Track, Best practices

### D8.310 Let the people affected design the policy or process · `standard`

**Rule.** Have the people who implement a plan, run a process or live under a policy draft it themselves, adapted to their context, and make clear they own it.  
**Why it works.** Detached planners produce plans nobody executes; people commit more to forecasts and agreements they made, and participation surfaces blind spots. Those doing the work know what must be communicated, and failures cluster at hand-offs. Diverse teams need explicit detail; some agreement beats none.  
**How.** Get delivering groups to produce their own forecasts; have people running each stage map the process end to end and examine hand-offs; get a lightweight agreement in place quickly, ideally proposed by a team member; don't copy another company's template unchanged.  
**Limits.** Trying to fix too many processes at once exceeds the organization's capacity to absorb change.  
**For a Staff Engineer.** Instead of writing the on-call policy yourself, facilitate representatives of each rotation mapping the hand-offs; they'll follow what they built.  
**Sources.** The Manager's Path ×2; High Output Management ×2; The Software Engineer's Guidebook ×1; The First 90 Days ×1; The Hard Thing About Hard Things ×1 · evidence: first-hand 3, assertion 3, anecdote 1 · situations: written-proposal, cross-team-alignment, meeting-facilitation

> "The best processes and documents reflect the team as a whole and not just your bias at the moment" — The Manager's Path, Writing a Career Ladder

### D8.311 Review for real, but aim for good · `standard`

**Rule.** Never rubber-stamp a review: engage actively and focus on the critical decisions, while pushing the author to good rather than to your personal best.  
**Why it works.** Knowing a careful review is coming lets people work independently; a rubber stamp silently removes that safety net. Unchallenged errors lead to worse outcomes and visible disinterest undermines presenters. A wrong high-level decision costs far more than any single line. Holding every design to a senior person's best stalls progress and is toxic to authors.  
**How.** Read the work, check it against a fixed set of questions, ask questions and object on the record when you disagree. Spend most effort on architecture, testing and deployment choices. Act as an ally, not a gatekeeper, and accept 'good'.  
**For a Staff Engineer.** As the senior reviewer, your silence reads as approval and your nitpicks read as vetoes; ask the two questions about the data model and rollout that matter and approve the rest.  
**Sources.** High Output Management ×1; The Staff Engineer's Path ×1; Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 2, assertion 2 · situations: design-review

> "If you want to be a good guardrail, don’t ever rubber-stamp changes." — The Staff Engineer's Path, Code, design, and change review

### D8.312 Review early, and match review depth to the stage of the work · `standard`

**Rule.** Review work, including delegated work, at its rough-draft stage, commenting on direction early and details late, so problems are rejected before more value is invested.  
**Why it works.** Work gains value as it moves through a process, so a defect caught late wastes everything invested after the point it could have been caught. Nitpicks on an early draft waste effort; big directional questions at final review come too late to act on.  
**How.** Ask for early drafts; review direction before polish; save naming and detail comments for the final pass.  
**For a Staff Engineer.** Ask to see the one-page sketch before a teammate writes a full RFC, and on a first draft comment on the approach, not the names.  
**Sources.** High Output Management ×2; The Staff Engineer's Path ×1 · evidence: assertion 2, first-hand 1 · situations: design-review, giving-feedback

> "don’t wait until your subordinates have spent time polishing them into final form before you find out that you have a basic problem with the contents." — High Output Management, Delegation as Leverage

### D8.313 Give reviews a clear objective and review in passes · `standard`

**Rule.** Give every review a clear objective, review from high level to detail, and keep changes small enough to review.  
**Why it works.** Without a goal, reviewers hunt for faults and always find a skeleton; detail comments are pointless if the approach is wrong and bury the one comment that matters. Huge changes get rubber-stamped because no one can evaluate a whole system at once.  
**How.** State what the review is for; comment on fundamentals first and stop if they fail; split large changes.  
**Limits.** Overreliance on reviews makes authors complacent about checking their own work.  
**For a Staff Engineer.** When reviewing a design that solves the wrong problem, leave one comment about the problem framing and skip the 30 naming nits.  
**Sources.** YouTube: theseriouscto ×2; The Staff Engineer's Path ×1 · evidence: anecdote 1, first-hand 1, research 1 · situations: design-review, giving-feedback

> "if your first comment is that the author is solving the wrong problem, it’s not helpful to leave a hundred technical suggestions." — The Staff Engineer's Path, Choose your battles

### D8.314 Review assumptions, scaled to risk · `standard`

**Rule.** Set the review bar by the change's risk and review its assumptions, voicing your gut unease as something to investigate.  
**Why it works.** Production failures come from broken invariants and missing rollbacks, not style; confident output is not evidence; intuition is pattern-matching worth checking; quality signals only count against a stated risk.  
**How.** Scale scrutiny to risk; examine invariants, data contracts and rollback; investigate and voice discomfort; ask 'covered against what?'.  
**Limits.** Intuition can be wrong, so investigate before acting; the answer is better-targeted tests, not fewer.  
**For a Staff Engineer.** In code review, skip bracket nits and ask about the rollback path and data contract; say 'something feels off here, let me dig' rather than staying silent.  
**Sources.** YouTube: theseriouscto ×4 · evidence: assertion 2, first-hand 1, research 1 · situations: design-review

> "Fifth, upgrade review from style policing to assumption review." — YouTube: theseriouscto, tRHi4jG_PAY [09:10]

### D8.315 Keep architecture review narrow and owned by those affected · `standard`

**Rule.** Limit formal architecture review to major changes, staff it with the people most affected, and have launch decisions signed off by someone with no stake.  
**Why it works.** Reviewing every feature design slows a common activity; most value comes from proposers preparing answers to risk questions. Boards of affected people depersonalize decisions, build buy-in and avoid demoralizing vetoes from unrelated gurus. Teams that built a feature read results favourably, so a disinterested reviewer keeps launches honest.  
**How.** Reserve review for new languages, frameworks, storage and tooling, and publish the risk questions proposers must answer. Pick reviewers by who lives with the outcome. Add an independent sign-off for launch decisions.  
**Limits.** Applying architecture review to everyday feature design puts heavy process in front of common work.  
**For a Staff Engineer.** If you are asked to set up an architecture review board, make the prep checklist the main product and rotate in reviewers from affected teams instead of a fixed panel of senior staff.  
**Sources.** The Manager's Path ×2; YouTube: ALifeEngineered ×1 · evidence: first-hand 2, assertion 1 · situations: design-review

> "The value of architecture review is in preparing for the review. Asking for review of big changes or additions to the systems forces people to think about why they want to make these changes." — The Manager's Path, Architecture Review

### D8.316 Take shortcuts deliberately and log them openly · `standard`

**Rule.** Treat expedient technical and people decisions as debt: take it on purpose, record every shortcut openly with a planned cleanup date, and judge work by whether it keeps succeeding after launch.  
**Why it works.** Shortcuts accrue interest until you pay a lump sum or go 'bankrupt'. Deliberate strategic debt can be survival; undocumented debt compounds and surfaces later as a surprise, while visible, scheduled debt reads as judgment and builds trust. Corners will be cut, so choose which on purpose.  
**How.** Distinguish strategic from reckless debt; keep a debt log with dates; write down the cuts.  
**Limits.** Zero-debt purism is also waste; sometimes the trade-off makes sense.  
**For a Staff Engineer.** Add a 'deliberate shortcuts' section to the design or launch doc listing what was cut, with a cleanup ticket for next quarter.  
**Sources.** YouTube: theseriouscto ×3; The Hard Thing About Hard Things ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 4, first-hand 1 · situations: design-review, written-proposal, deadline-pressure

> "Like technical debt, management debt is incurred when you make an expedient, short-term management decision with an expensive, long-term consequence." — The Hard Thing About Hard Things, MANAGEMENT DEBT

### D8.317 Make tech debt payback owned, planned work · `standard`

**Rule.** If you take a quick fix, own getting the proper fix done, and turn debt and legacy retirement into scheduled work with measurable goals, protected time and hard deadlines.  
**Why it works.** Debt tends never to be repaid unless someone owns it, and simple changes grow to take weeks. Without protected time maintenance never wins against features; without deadlines temporary compatibility becomes permanent; acknowledged debt without a plan paralyses teams. Repeated, consistent pushback on a fragile system makes its cost visible until the business funds the fix.  
**How.** Consider extending the timeline first; if you ship a quick fix, go back and do it properly. Negotiate protected cleanup time (fix-it weeks, a rotation, time each sprint) with measurable targets without arguing definitions. Set firm retirement milestones for legacy systems; explain a fragile system's risks and refuse additions each time.  
**Limits.** Taking on debt for a quick fix risks the proper fix never getting done (The Software Engineer's Guidebook).  
**For a Staff Engineer.** After an incident hotfix, champion the real fix in planning, get a sunset date for the legacy API onto the roadmap, and keep declining features on the brittle billing service until leadership funds the rewrite.  
**Sources.** YouTube: theseriouscto ×3; The Software Engineer's Guidebook ×1; The Staff Engineer's Path ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 2, first-hand 2, anecdote 2 · situations: incident-postmortem, scope-negotiation, saying-no

> "it was mostly a matter of explaining to them the risks of the system and sticking to what I thought was the right course of action in terms of keeping our systems running." — Staff Engineer: Leadership Beyond the Management Track, Joy Ebertz - Do you spend time advocating for technology, practice, process or architectural change?

### D8.318 Reserve ~20% for sustaining work · `standard`

**Rule.** Reserve about 20% of every planning cycle for sustaining engineering (stability, cleanup, migrations, on-call), and slow the roadmap when instability causes overwork.  
**Why it works.** Product roadmaps never include tech debt and otherwise consume all capacity; a 100% feature schedule soon slows feature delivery and starves sustaining work until it becomes a crisis. Steady cleanup provides slack for surprises.  
**How.** Make the allocation standing, not negotiated per item; slow features when instability rises.  
**Limits.** 20% is not enough for big technical projects or rewrites.  
**For a Staff Engineer.** In quarterly planning, defend a fixed 20% engineering bucket rather than pitching each cleanup task against features.  
**Sources.** The Manager's Path ×3 · evidence: first-hand 2, assertion 1 · situations: scope-negotiation, exec-update

> "Dedicate 20% of your team’s schedule to “sustaining engineering.”" — The Manager's Path, Strategies for Handling Roadmap Uncertainty

### D8.319 Match complexity to the real scale and today's problem · `standard`

**Rule.** Size a design to the team's real size, maintenance capacity, load and roadmap: design for the next order of magnitude, not infinity, and test proposals with 'is this a problem we have today or one we fear?'.  
**Why it works.** Without numbers, designs default to large-scale architecture; over-engineering for imagined scale burns tolerance for complexity before business logic, and a solution for an imaginary problem is worse than nothing. Speculative future-proofing serves ego or anxiety and burdens future readers. Extensibility pays off only if many additions are coming.  
**How.** Write team size, ops capacity and expected load into the design brief; spend a limited complexity budget only where it matters; frame scope cuts as intentional choices; rely on refactoring and tests for future change.  
**Limits.** Where reliability is the product (fintech, healthcare, telecom), upfront investment can be justified.  
**For a Staff Engineer.** Push back on a 30-microservice design for a four-person team, or sharding a service with 1,000 users, with the numbers and the 'today or feared?' question, so it isn't personal.  
**Sources.** YouTube: theseriouscto ×3; YouTube: ALifeEngineered ×2; The Software Engineer's Guidebook ×1 · evidence: first-hand 3, assertion 3 · situations: design-review, pushback-from-senior

> "World-class engineers scale for the next order of magnitude, not for infinity." — YouTube: ALifeEngineered, i8xSpSwm-90 [07:05]

### D8.320 Prefer small reversible steps over clean-slate rewrites · `standard`

**Rule.** Be skeptical of replacing a complex working system with an elegant new one; build understanding first and change it in incremental, reversible steps.  
**Why it works.** The existing system encodes hidden requirements; rewrites underestimate them by an order of magnitude and bloat (the second-system effect). Ad-hoc cleanups become a hydra and blind changes cause fix-break loops, while small verified steps never lose ground.  
**How.** Ask what hidden requirements the old system satisfies; build safety nets, map dependencies, work outside-in and keep the system shippable throughout.  
**For a Staff Engineer.** When someone proposes a rewrite in design review, ask for their inventory of edge cases the old system handles and an incremental strangler plan with a cost comparison.  
**Sources.** YouTube: theseriouscto ×3; An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: anecdote 2, first-hand 2 · situations: design-review, written-proposal

> "an excellent example of the second-system effect,[10](#part0032.html_Ch7n10) in which an attempt to replace a complex existing system with something far more elegant ends up being more challenging than anticipated." — An Elegant Puzzle: Systems of Engineering Management, 7.3 Papers I’ve found very useful

### D8.321 Design for the future stranger and the decommissioner · `standard`

**Rule.** Treat the first solution as a draft, look as long for a simpler one, and design as if a stranger will maintain it and you will have to remove it.  
**Why it works.** Team knowledge of a system peaks on day one and decays; a system only its creators understand becomes a liability. Complexity is a maintenance cost others pay. Designing for removal produces clean interfaces and loose coupling.  
**How.** After the first design, spend time on a simpler second pass. Ask whether a newcomer could understand it quickly. Design each component as if you will decommission it in ten years.  
**Limits.** Don't shrink code so far it becomes obfuscated; the goal is understandability.  
**For a Staff Engineer.** In design review, asking 'how would we delete this in five years?' exposes tight coupling faster than any checklist.  
**Sources.** The Staff Engineer's Path ×3 · evidence: assertion 3 · situations: design-review

> "When you think of a solution to the problem you’re working on, treat it as “just the first.” Spend at least the same amount of time on another solution." — The Staff Engineer's Path, Keep it simple

### D8.322 Kill zombie work and doomed projects · `standard`

**Rule.** Keep initiatives lean enough to cancel, question work that persists from inertia, and kill doomed projects early with an open retrospective.  
**Why it works.** Large programs build inertia long after they stop serving the goal, and organizations are bad at killing things. Sunk cost keeps people on wrong paths; stopping frees effort, and openly saying it failed builds psychological safety.  
**How.** Point out unread reports and zombie projects. Design programs so they can be stopped, and stop them when they stop working. When a project is doomed, end it despite sunk cost and share what was learned.  
**For a Staff Engineer.** Proposing to sunset your own pet initiative, with a short 'what we learned' write-up, earns more credibility than keeping it on life support.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1; YouTube: ALifeEngineered ×1 · evidence: first-hand 2, assertion 1 · situations: saying-no, written-proposal

> "Few things are as powerful for psychological safety as saying “That didn’t work. It’s OK. Here’s what we learned.”" — The Staff Engineer's Path, It’s not the right journey to take

### D8.323 Judge team health by flow, not effort · `standard`

**Rule.** Measure how well an organization runs by how easily people ship: release, check-in and incident frequency, and whether work flows without fights.  
**Why it works.** In well-run orgs people trust that getting work done leads somewhere; in badly run ones effort goes into politics and broken processes. Infrequent releases hide pain and scarce release slots create conflict. 'Faster' should mean same value in less time, not more hours. A team with energy finishes regardless of process; a low-energy team fails regardless of method.  
**How.** Track release, check-in and incident frequency and push for tooling that improves them. When a team is not shipping, hunt for tooling and process bottlenecks. Direct impatience at processes, not people. Assess team energy, including before joining.  
**Limits.** Overemphasis on incident prevention (weeks of manual QA, slow reviews) leaves developers idle without reducing incidents.  
**For a Staff Engineer.** When a VP asks why a team is slow, bring deploy frequency and lead-time data and the specific bottleneck, not a judgment of individuals.  
**Sources.** The Manager's Path ×3; The Hard Thing About Hard Things ×1; YouTube: ALifeEngineered ×1 · evidence: assertion 3, first-hand 1, anecdote 1 · situations: exec-update, team-crisis

> "In well-run organizations, people can focus on their work (as opposed to politics and bureaucratic procedures) and have confidence that if they get their work done, good things will happen both for the company and for them personally." — The Hard Thing About Hard Things, HOW TO EVALUATE CEOs

### D8.324 Diagnose the team's state before fixing it · `standard`

**Rule.** Diagnose whether a team is falling behind, treading water, repaying debt or innovating, and apply that state's structural fix (headcount, focus, time, slack) rather than heroics or default hiring.  
**Why it works.** Each state has a different bottleneck; teams only move up when the system changes, and tactical heroics exhaust the leader while the backlog wins. Stakeholders assume a firefighting team is slacking, and impatience during debt repayment can push a team back.  
**How.** Name the state; apply its fix; raise a stuck keep-the-lights-on cycle with management with a plan (e.g. limit WIP); while repaying debt, keep shipping something visible.  
**Limits.** These fixes are slow because the problems accumulated over months or years.  
**For a Staff Engineer.** When asked why your team ships nothing, show that it's treading water and propose cutting WIP to three projects, plus one small visible deliverable per month.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×3; The Software Engineer's Guidebook ×1 · evidence: first-hand 2, anecdote 1, assertion 1 · situations: exec-update, scope-negotiation, team-crisis

> "While I believe that hiring is a very important approach to growing organizations, I also believe that we reach for it too often." — An Elegant Puzzle: Systems of Engineering Management, 001.jpeg - Figure 2.3 Four states of a team.

### D8.325 Debug teams like systems · `standard`

**Rule.** Diagnose a struggling team with evidence, as you would a systems issue, and recognize when the problem is systemic rather than individual.  
**Why it works.** Teams are black boxes with observable inputs and outputs; problems behave like intermittent performance bugs. Obvious labels like 'skills gap' often hide process pain. Under-resourced, overworked teams produce frustrated colleagues no matter who's on them, and software mirrors how teams communicate.  
**How.** Form a hypothesis, check records, observe how people actually work before acting on someone else's diagnosis, and ask. Fix structure and relationships that produce system problems. Decide whether to stay based on the system rather than blaming yourself or individuals.  
**For a Staff Engineer.** Before agreeing that a partner team 'needs training', sit in their standups for a week; the cause may be an on-call rotation that eats their time.  
**Sources.** YouTube: ALifeEngineered ×2; The Manager's Path ×1; YouTube: theseriouscto ×1 · evidence: first-hand 4 · situations: team-crisis, cross-team-alignment, toxic-boss

> "Debugging a team deserves the same rigor you would apply to debugging a serious systems issue." — The Manager's Path, Check the Data

### D8.326 Design org structure as communication paths, after direction · `standard`

**Rule.** Settle direction first, then design structure around what must be communicated and decided, keeping accountability clear and accepting that every design has costs.  
**Why it works.** Structure and process exist to serve direction; changing them first builds the wrong boat. Every design optimizes some communication at others' expense (systems mirror communication structures), and complex designs diffuse accountability. Large organizations need a hybrid of product units and central functions, so reshuffling reporting lines just moves complexity.  
**How.** Decide what must be communicated and decided first, pick leaders last, and plan mitigations for paths you did not optimize. Keep lines of accountability simple. Choose cross-functional product teams for product iteration, engineering-centred teams where the tech must be rock-solid. Instead of expecting a reorg to remove complexity, cut needless bureaucracy and test coordination against common sense.  
**Limits.** Some situations do call for a matrix. In realignments the problem is often processes and skills, not structure. All designs are flawed, and people will rightly point out the faults.  
**For a Staff Engineer.** When leadership asks your opinion on a reorg, map which teams will stop talking daily and which interfaces will degrade (Conway's Law), and propose the mitigations, rather than arguing about who reports to whom.  
**Sources.** The First 90 Days ×2; High Output Management ×2; The Hard Thing About Hard Things ×1; The Manager's Path ×1 · evidence: assertion 4, first-hand 2 · situations: cross-team-alignment, skip-level

> "Think of the organizational design as the communications architecture for your company. If you want people to communicate, the best way to accomplish that is to make them report to the same manager." — The Hard Thing About Hard Things, ORGANIZATIONAL DESIGN

### D8.327 Reorganize only for structural problems · `standard`

**Rule.** Reorganize only to fix a real structural problem, not to route around people, process, skills or culture issues, and check people have the skills the new structure demands.  
**Why it works.** Reorgs can improve communication and focus, but aimed at the wrong root cause they defer the problem, create misalignments and cost credibility. A move to a matrix requires influence and conflict skills people may never have needed.  
**How.** Diagnose the root cause first; if reorganizing, assess and build the skills the new structure needs.  
**For a Staff Engineer.** If asked to back splitting a team because two leads clash, point out the reorg won't fix the relationship and suggest addressing it directly.  
**Sources.** The First 90 Days ×2; An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: assertion 3 · situations: exec-update, cross-team-alignment

> "There is only one worst kind of reorg: the one you do because you’re avoiding a people management issue." — An Elegant Puzzle: Systems of Engineering Management, 3.7.1 Is a reorg the right tool?

### D8.328 Give teams end-to-end ownership with shared standards · `standard`

**Rule.** Give teams closest to the work end-to-end ownership, bound by a few shared standards.  
**Why it works.** An 'ideas here, implementation there' split causes drift and communication breakdown, and a central team everyone waits on becomes a bottleneck; owners closest to the work care about quality. Shared standards keep decentralization from creating silos.  
**How.** Assign whole components, not implementation tasks, to remote or outsourced teams; define a small set of common standards.  
**Limits.** Without shared standards each team does things its own way and silos return.  
**For a Staff Engineer.** Propose that the offshore team own the notifications service end to end, with the org's API and observability standards as guardrails.  
**Sources.** YouTube: ALifeEngineered ×1; YouTube: theseriouscto ×1 · evidence: first-hand 1, assertion 1 · situations: cross-team-alignment, written-proposal

> "It’s like setting rules for the neighborhood. You can paint your house whatever color you want, but the plumbing and electricity need to follow the same codes." — YouTube: theseriouscto, tphy27fnzJ4 [02:03]

### D8.329 Watch for complexity built for promotion · `niche`

**Rule.** Watch for orgs that reward complexity, and don't add flashy complexity to make your work look hard.  
**Why it works.** Promotions reward non-trivial engineering, so a simple vendor solution looks trivial; people build in-house or bolt on sophistication, and the org carries the cost for years.  
**How.** Question custom builds justified by edge cases.  
**Limits.** Custom tooling is sometimes justified.  
**For a Staff Engineer.** In design review, ask why an off-the-shelf queue wouldn't do before approving a bespoke one.  
**Sources.** The Software Engineer's Guidebook ×1; The Staff Engineer's Path ×1 · evidence: anecdote 2 · situations: design-review, promo-case

> "there’s little to no incentive for an engineer to choose an off-the-shelf vendor solution that solves the problem." — The Software Engineer's Guidebook, Chapter 4: Promotions — 4. Promotions at Big Tech

### D8.330 Policies are constraints; batch exceptions · `niche`

**Rule.** Write policies as opinionated constraints derived from explicit goals, and don't grant one-off exceptions; collect escalations and revise at a pre-announced date.  
**Why it works.** Policies have high fixed costs; weak constraints signal an unstated competing goal. Exceptions undermine fairness, set precedent and pile into 'exception debt'.  
**How.** If the constraints don't constrain, write a nonbinding norm instead. Treat escalations as test cases for the next revision.  
**Limits.** Changing policy too often, before it has shown its effect, makes it indistinguishable from exceptions.  
**For a Staff Engineer.** If you own the API deprecation policy, log every exception request and handle them in the quarterly revision instead of approving them ad hoc.  
**Sources.** An Elegant Puzzle ×2 · evidence: first-hand 2 · situations: saying-no, written-proposal

> "Instead, collect every escalation as a test case for reconsidering your constraints." — An Elegant Puzzle, 4.1.3 Work the policy

### D8.331 Turn a repeated no into a written policy · `niche`

**Rule.** When you keep giving the same no for the same reasons, write a policy that states what it takes to get to yes.  
**Why it works.** A policy tells people the cost of yes in advance, cutting repeat debates and making the no feel less arbitrary.  
**How.** Document the criteria and point people to it.  
**Limits.** One-off cases no policy covers still need judgement.  
**For a Staff Engineer.** Instead of rejecting each request for a new database type, publish the criteria for adding one to the supported stack.  
**Sources.** The Manager's Path ×1 · evidence: assertion 1 · situations: saying-no, cross-team-alignment

> "When you start repeating yourself, you have the basis for a reasonable policy." — The Manager's Path, Create Policies

### D8.332 As gatekeeper, make asking cost something · `niche`

**Rule.** When you're made the gatekeeper for exceptions, default to no and push filtering and justification onto requesters (e.g. senior sign-off plus an expert-endorsed plan).  
**Why it works.** Many requests exist only because asking is free; making requesters spend political capital filters low-value asks and puts the justification burden on them, so only critical, pre-vetted requests reach you.  
**How.** Set rules: default no unless VP approval and a plan endorsed by the nearest expert.  
**For a Staff Engineer.** If you own approvals for exceptions to a freeze, require director sign-off rather than reviewing every request personally.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: first-hand 2 · situations: saying-no

> "First rule, by default, if you want to change during the code freeze, the answer is no unless you get your VP's approval." — YouTube: ALifeEngineered, 5s5e-CVfKDw [01:01]

### D8.333 Design review boards deliberately · `niche`

**Rule.** When creating a centralized decision group or new rule, decide its design explicitly (influence, size, membership, term) and know whose freedoms it shifts; watch for its failure modes.  
**Why it works.** Centralizing feels like a loss to people who self-authorize and empowering to others. Membership becomes a status signal, so ad hoc selection breeds resentment. Groups become domineering when abstracted from consequences, bottlenecked when overloaded, status-oriented when membership is the reward, or inert.  
**How.** Ask which freedoms to and from it shifts; choose influence, interface, size, time commitment, selection and term; give someone responsibility for iterating the format.  
**Limits.** The design must fit available people and culture; choices interact.  
**For a Staff Engineer.** Before launching an architecture review board, decide whether it advises or approves, how members rotate, and who audits whether it's becoming a bottleneck.  
**Sources.** An Elegant Puzzle ×3 · evidence: first-hand 2, assertion 1 · situations: design-review

> "They tend to be domineering, bottlenecked, status-oriented, or inert." — An Elegant Puzzle, 3.12.3 Failure modes

### D8.334 Label comments by how much they matter · `niche`

**Rule.** Mark each review comment as critical, team preference, optional suggestion or nitpick.  
**Why it works.** Less experienced people can't tell essential senior comments from taste, so they treat all as orders or miss the real danger.  
**How.** Prefix comments with their severity.  
**For a Staff Engineer.** Use severity labels in code and design reviews so juniors know what actually blocks.  
**Sources.** The Staff Engineer's Path ×1 · evidence: assertion 1 · situations: design-review, giving-feedback

> "Some things are vitally important, some are nice to have, and some are just personal preference. Annotate your advice so it’s clear." — The Staff Engineer's Path, Be clear about what matters

### D8.335 Pre-review your own work · `niche`

**Rule.** Critically review your own work before asking others, so reviews are short and you can defend your choices.  
**Why it works.** Catching obvious issues in one pass avoids review ping-pong and makes you look better; the goal is defensible, not perfect, work.  
**How.** Do a pass yourself (or with a blunt AI reviewer) before requesting review.  
**For a Staff Engineer.** Pre-review RFCs before sending them to principal engineers.  
**Sources.** YouTube: theseriouscto ×1 · evidence: first-hand 1 · situations: design-review, written-proposal

> "you can use this GPT to iterate yourself to grade code and when that code review comes it'll be a lot shorter conversation and you'll look a lot better" — YouTube: theseriouscto, OSZzsVWqQCg [04:10]

### D8.336 Automate style debates out of code review · `niche`

**Rule.** Let linters enforce formatting and state that review exists to share knowledge, so review stops being personal.  
**Why it works.** Fighting over formatting burns time and goodwill; when a machine enforces it, nobody takes it personally. Clarifying purpose depersonalises review.  
**How.** Adopt automated formatting and write down what review is for.  
**For a Staff Engineer.** Propose a shared formatter config across teams to end recurring nit wars in cross-team PRs.  
**Sources.** The Manager's Path ×1; YouTube: theseriouscto ×1 · evidence: assertion 2 · situations: design-review, conflict-with-peer

> "Allowing style to be up for discussion in code review often leads to nitpicking and criticism that can feel unproductive at best, and bullying at worst." — The Manager's Path, Code Review

### D8.337 Build cross-cutting quality in from the start · `niche`

**Rule.** Make resilience and security built-in, resourced and everyone's responsibility rather than bolted on.  
**Why it works.** Feature pressure pushes resilience aside while stakeholders still expect reliability; specialist-only concerns bolted on late leave costly gaps.  
**How.** Argue for resourcing error handling and security up front; shift culture so every role knows its part and 'not my responsibility' stops working.  
**For a Staff Engineer.** When planning a new service, get error handling and threat modelling into the estimate and acceptance criteria, not into a later hardening sprint.  
**Sources.** YouTube: theseriouscto ×2 · evidence: assertion 2 · situations: scope-negotiation, design-review

> "business stakeholders expect resilience without allocating the necessary resources creating a gap between expectations and reality" — YouTube: theseriouscto, tc7430qxV9o [00:00]

### D8.338 Do the minimum that clears the bar · `niche`

**Rule.** Define the minimum effort that meets the quality bar before starting and skip gold-plating.  
**Why it works.** Each extra piece adds complexity and delays done; efficiency lets you take on more and get labelled higher-level.  
**How.** Write down what's actually required; cut the rest.  
**Limits.** Don't cut what's actually required.  
**For a Staff Engineer.** Scope an internal tool to the two workflows teams use rather than a full admin UI.  
**Sources.** YouTube: ALifeEngineered ×2 · evidence: first-hand 2 · situations: scope-negotiation

> "Before you start anything big, figure out what work is essential to hit the target outcome. [music] Do the simplest thing that clears the quality bar and skip anything that isn't strictly required." — YouTube: ALifeEngineered, 5s5e-CVfKDw [02:01]

### D8.339 Get fundamentals right first · `niche`

**Rule.** Learn the details of what you own up front and get the easy fundamentals right before tackling complex problems.  
**Why it works.** Skipping fundamentals leads to wrong work that must be redone; deep knowledge compounds into rare expertise, and complex things get attention by default.  
**How.** Learn foundations; check basics.  
**For a Staff Engineer.** Before designing the multi-region failover, confirm backups actually restore.  
**Sources.** YouTube: ALifeEngineered ×1; YouTube: theseriouscto ×1 · evidence: first-hand 1, anecdote 1 · situations: new-role

> "But the easy things most people s the easy things most people won't get right simply because they're easy." — YouTube: theseriouscto, LcjiIdIoSUI [01:00]

### D8.340 Treat handoffs as products · `niche`

**Rule.** Make what you hand to other teams curated, documented and easy to use.  
**Why it works.** Raw handoffs push cleanup onto consumers and erode trust; outputs designed for users let other teams move without waiting on you.  
**How.** Document interfaces, ensure quality and design outputs with the consumer team in mind.  
**For a Staff Engineer.** An internal API or dataset your team publishes should have docs, guarantees and onboarding like a product.  
**Sources.** YouTube: theseriouscto ×1 · evidence: assertion 1 · situations: cross-team-alignment

> "They’re not just throwing raw data over the fence—they’re curating it." — YouTube: theseriouscto, tphy27fnzJ4 [02:03]

### D8.341 Hard questions before a new system of record · `niche`

**Rule.** Before adopting a new system of record, require written answers to hard operational questions.  
**Why it works.** Technology choices are used to postpone domain decisions, dressing ambiguity up as flexibility; written questions expose it early.  
**How.** Keep a short list of operational questions teams must answer in writing before adoption.  
**For a Staff Engineer.** Use a standing question list when a team proposes a new database, so reviews stop being opinion fights.  
**Sources.** YouTube: theseriouscto ×1 · evidence: assertion 1 · situations: design-review

> "If the team can't answer those questions, it's not ready for NoSQL. It's using a database choice to avoid domain clarity, and that's the leadership issue." — YouTube: theseriouscto, TPl45z8jdwg [11:14]

### D8.342 Don't force standards on genuinely atypical teams · `niche`

**Rule.** Balance standardization with exploration; exempt teams whose needs really differ.  
**Why it works.** A globally optimal standard can grate on teams in unusual domains and breed friction with the central team.  
**How.** Define a standard, plus an exception path for teams with atypical needs.  
**Limits.** Allowing any tool leads to uniformly unsupported tooling.  
**For a Staff Engineer.** When setting a company-wide language or framework standard, a documented exception path for the ML team avoids a needless fight.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: assertion 1 · situations: cross-team-alignment

> "There’s a fundamental tension between centralized quality teams and the teams that they support." — Staff Engineer: Leadership Beyond the Management Track, Technical quality team

### D8.343 Pair theoretical and practical engineers · `niche`

**Rule.** On big design work, pair a theory-minded engineer with a practical one so they challenge each other.  
**Why it works.** The practical one pushes back on unnecessary rewrites while the theoretical one brings research and long-term thinking; respect grows and each improves.  
**How.** Deliberately staff design efforts with both temperaments and set them to review each other.  
**For a Staff Engineer.** When staffing a redesign, pair the research-minded engineer with the one who has run the system on-call.  
**Sources.** The Software Engineer's Guidebook ×1 · evidence: first-hand 1 · situations: design-review

> "Pairing engineers with different traits can create great outcomes." — The Software Engineer's Guidebook, 9. SOFTWARE ARCHITECT TRAITS

### D8.344 Protect slack and make buffers explicit · `niche`

**Rule.** Keep teams below full utilization and, when resources are tight, lay out the trade-offs between capacity, people and buffers, keeping deliberate buffer in its cheapest, most flexible form.  
**Why it works.** As utilization approaches 100 percent, time to finish any new task approaches infinity. Capacity, people and inventory substitute for each other at different costs, and slack absorbs unpredictability but costs money.  
**How.** Plan capacity with explicit slack; write out the options and their costs and choose the cheapest combination.  
**Limits.** Too much buffer is costly; relying on others' help makes results less predictable.  
**For a Staff Engineer.** Push back on a plan that books every engineer at 100%, and show the buffer held back for incidents so it's defended as a choice rather than discovered as slippage.  
**Sources.** High Output Management ×2; An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: assertion 3 · situations: scope-negotiation, deadline-pressure

> "The expected time to complete a new task approaches infinity as a team’s utilization approaches 100 percent, and most teams have many dependencies on other teams." — An Elegant Puzzle: Systems of Engineering Management, 2.3.3 Slack

### D8.345 Add or rebalance capacity without moving people · `niche`

**Rule.** Grow capacity by hiring net-new people, and rebalance by moving scope between teams or time-boxed rotations, rather than permanently pulling engineers off other teams.  
**Why it works.** People are not fungible and moving them resets team gelling and can drop a team below its fixed costs; debates over reassigning individuals turn political even among people who trust each other. Moving scope keeps teams intact.  
**How.** Argue for new headcount instead of negotiating for named engineers; shift ownership of a component or run time-boxed rotations.  
**Limits.** Teams with very low fixed costs may follow different rules.  
**For a Staff Engineer.** When your initiative is understaffed, make the headcount case rather than lobbying to borrow specific engineers; when a team is overloaded, propose handing a service to a neighbouring team.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×2 · evidence: first-hand 1, assertion 1 · situations: scope-negotiation, cross-team-alignment

> "Shifting scope works better than moving people because it avoids re-gelling costs, and it preserves system behavior." — An Elegant Puzzle: Systems of Engineering Management, 2.3.4 Shift scope; rotate

### D8.346 Size teams at six to eight · `niche`

**Rule.** Keep teams around six to eight engineers per manager, merge tiny teams, and create new teams by splitting grown ones.  
**Why it works.** Fewer than four behave like fragile individuals; every team has fixed overhead; above eight or nine managers become reactive and social constructs break down.  
**How.** Grow to eight to ten then split; don't sponsor teams under four.  
**Limits.** Not a straitjacket; temporary larger teams are fine in transition.  
**For a Staff Engineer.** When proposing a new platform team, argue for at least four people or merging into an existing team.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×3 · evidence: first-hand 2, assertion 1 · situations: cross-team-alignment, written-proposal

> "Teams with fewer than four individuals are a sufficiently leaky abstraction that they function indistinguishably from individuals." — An Elegant Puzzle: Systems of Engineering Management, 2.1 Sizing teams

### D8.347 Design orgs a year out · `niche`

**Rule.** Design organizations from roles projected a year out, not around current key individuals.  
**Why it works.** Org change is disruptive; optimizing for today's people produces structures that break quickly.  
**How.** Use a year-out headcount view.  
**Limits.** Missing someone in the staffing plan is the cardinal sin of reorganization.  
**For a Staff Engineer.** When asked for input on a reorg, argue from future system ownership rather than current personalities.  
**Sources.** An Elegant Puzzle: Systems of Engineering Management ×1 · evidence: first-hand 1 · situations: written-proposal, cross-team-alignment

> "I’ve increasingly come to believe you should drive organizational design from the boxes and not from the key individuals." — An Elegant Puzzle: Systems of Engineering Management, 3.7.2 Project head count a year out

### D8.348 Change ownership to change architecture · `niche`

**Rule.** To change system coupling, change team ownership first.  
**Why it works.** Architecture mirrors communication structure; a restructure without an org change snaps back.  
**How.** Propose the team boundary change alongside or before the code restructure.  
**For a Staff Engineer.** If three teams must coordinate every release, advocate an ownership reorg with your director before investing in a decoupling refactor.  
**Sources.** YouTube: theseriouscto ×1 · evidence: first-hand 1 · situations: cross-team-alignment, written-proposal

> "The fix isn't restructuring the code first, it's restructuring ownership." — YouTube: theseriouscto, 6e9B7q3gvYY [06:04]

### D8.349 Create a new role only when it pays for itself · `niche`

**Rule.** Create a specialized role only when it clearly pays for itself, after trying less drastic fixes.  
**Why it works.** New roles bring fixed costs and pitfalls: class systems, single points of failure, task dumping, career harm.  
**How.** Look for lighter fixes; decide who carries ongoing cost.  
**Limits.** It can feel like progress then hurt people who switched into it.  
**For a Staff Engineer.** Before proposing a dedicated 'release engineer' role, try rotating release duty.  
**Sources.** An Elegant Puzzle ×1 · evidence: first-hand 1 · situations: written-proposal

> "As a rule of thumb, I would always create a new role if it immediately covered 20 individuals; would reluctantly create a new role if it would cover 20 individuals within two years" — An Elegant Puzzle, 6.7.4 What to do?

### D8.350 Get technical guidance across reporting lines · `niche`

**Rule.** Where your boss cannot judge your technical work, get standards and guidance from a functional expert or a peer council of counterparts, and accept its decisions.  
**Why it works.** A generalist boss cannot judge specialist quality and a remote expert cannot see daily work, so splitting the roles covers both. Peers facing the same problems can supervise each other's technical work, but only if members give up some freedom and trust the group.  
**How.** Let the local boss set priorities and the functional expert set technical standards, training and growth. Form councils of counterparts across teams for technical guidance, and go along with group decisions once you join.  
**Limits.** People dislike the ambiguity of two bosses; both dual reporting and peer councils only work with a strong culture of trust.  
**For a Staff Engineer.** A cross-team architecture or language guild is exactly this: a Staff engineer can convene it, but it only works if members, including you, honour its decisions.  
**Sources.** High Output Management ×2 · evidence: first-hand 2 · situations: cross-team-alignment

> "To make such a body work requires the *voluntary surrender of individual decision-making to the group.*" — High Output Management, Where Should Plant Security Report?

### D8.351 Reduce status markers so expertise can speak · `niche`

**Rule.** In technical work, bring people with knowledge and people with position together as equals and minimize visible status markers.  
**Why it works.** Position power and knowledge power diverge as managers' technical knowledge decays; visible hierarchy suppresses experts' input.  
**How.** Make decision forums mix seniorities and invite current-know-how holders as peers.  
**For a Staff Engineer.** Bring the engineer who actually wrote the code into the director-level decision meeting, and give them the floor.  
**Sources.** High Output Management ×2 · evidence: first-hand 2 · situations: design-review, meeting-facilitation, decision-request

> "Here a rapid divergence develops between power based on position and power based on knowledge, which occurs because the base of knowledge that constitutes the foundation of the business changes rapidly." — High Output Management, Decisions, Decisions

### D8.352 Stay out of manager-only decisions · `niche`

**Rule.** As an IC, stay out of compensation and performance decisions, and propose splitting technical topics out of those meetings.  
**Why it works.** Those decisions belong to managers; mixing topics blocks ICs from technical decisions.  
**How.** Inform when asked; request a separate forum for technical items.  
**For a Staff Engineer.** If staffing and perf are discussed in the same meeting as the tech roadmap, ask to split the roadmap into its own session.  
**Sources.** The Staff Engineer's Path ×1 · evidence: assertion 1 · situations: meeting-facilitation, calibration

> "If big technical decisions are happening in the same room as those manager conversations, you could suggest splitting the topics into separate meetings." — The Staff Engineer's Path, Asking to join in

### D8.353 Adapt engineering standards to the business moment · `niche`

**Rule.** Adapt your standards to the business situation rather than applying one ideal everywhere, and accept that priorities change.  
**Why it works.** Software serves business goals; sometimes speed matters more than elegance, and resenting change only makes you unhappy.  
**How.** Ask what the business needs now; adjust rigor.  
**Limits.** If changes don't fit your values, you may be in the wrong place.  
**For a Staff Engineer.** For a time-boxed market test, accept lighter testing and log the debt rather than blocking on full production standards.  
**Sources.** The Staff Engineer's Path ×1 · evidence: first-hand 1 · situations: design-review, deadline-pressure

> "Sometimes a faster solution is better; sometimes a more stable one is." — The Staff Engineer's Path, Adapt to the situation

## 12. Multiplying others: sponsorship, delegation and handing off

_Grow other engineers by sponsoring them into visible opportunities, delegating real ownership and hard problems, letting owners reach their own answers, and systematically making yourself unnecessary._

### D8.354 Sponsor others into visible opportunities · `core`

**Rule.** Use your standing and title to put other engineers' work and voices in front of senior audiences, recommend them for career-making opportunities, give them the spotlight, then help them succeed there.  
**Why it works.** Careers advance on visibility to decision-makers and senior people control access; advocacy and opportunities move careers more than advice. Sponsorship (getting someone into a position to show bigger impact) differs from mentorship (helping them succeed there); doing both removes the risk. Small endorsements compound, and elevating others builds goodwill and a reputation as a generous senior.  
**How.** When critical work or a visible opportunity comes up, propose specific people, say why they fit and offer to mentor them through gaps. Bring junior engineers' ideas into decision forums, credit them by name, invite them to present; lend your name to efforts they drive.  
**Limits.** Done mechanically to tick a career-ladder box, it misses the point.  
**For a Staff Engineer.** When asked to present the platform roadmap at the all-hands, propose the senior engineer who built its core and review her deck; in architecture reviews, champion a junior's proposal so it gets heard.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×7; The Staff Engineer's Path ×1; YouTube: alexanderlyon ×1 · evidence: first-hand 5, assertion 3, anecdote 1 · situations: promo-case, calibration, presenting, networking, design-review, giving-feedback

> "When critical work comes to you, your first question should become, “Who could be both successful with and grown by this work?”" — Staff Engineer: Leadership Beyond the Management Track, Sponsorship

### D8.355 Delegate real ownership and hard problems as stretch opportunities · `core`

**Rule.** Make messy problems tractable, then hand ownership of outcomes (not just tasks) to engineers for whom it's a stretch, coach them, tell them why you think they can do it, and accept good-enough results.  
**Why it works.** Juniors become seniors only by solving harder problems, and someone who'd ace a task learns nothing; being trusted by a senior builds confidence. A senior who jumps on everything becomes a single point of failure, overshadows the team and starves its growth, while growing others shows you scale through people. Your time is expensive and some work only you can do.  
**How.** Do just enough to make a problem manageable, then delegate; pick a capable person slightly beyond their comfort zone, coach, and let them own it, including visible opportunities you'd otherwise take. Don't hoard interesting work, but don't take only the boring work either.  
**Limits.** Pick someone who'll prepare; hovering defeats it.  
**For a Staff Engineer.** Scope an ambiguous cross-team migration into a clear plan, then hand it to a senior engineer as their promo-scale project and coach from behind.  
**Tensions.** YouTube: theseriouscto says match tasks to people's existing strengths and capacity, versus stretch delegation in The Staff Engineer's Path/YouTube: ALifeEngineered.  
**Sources.** The Staff Engineer's Path ×6; Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: ALifeEngineered ×1; YouTube: theseriouscto ×1; The Manager's Path ×1 · evidence: assertion 7, first-hand 2, anecdote 1 · situations: promo-case, giving-feedback, cross-team-alignment

> "the best way to show that you're operating at the senior level is to demonstrate that you're a force multiplier" — YouTube: ALifeEngineered, 2TqAC_VGRAc [03:04]

### D8.356 Set the goal and limits, then let owners reach their own answer · `core`

**Rule.** Tell people the problem, the outcome and the limits, draw out their solutions, and let the owners make the real calls and achieve the goal their own way, even when you'd do it differently.  
**Why it works.** Offered solutions trigger 'yes, but...' and you never know every detail of their situation; ideas people reach themselves get owned and acted on. Dictating details produces obedience, not ownership or judgment, and holding everyone to your exact vision caps progress around you. Ownership only develops people if they make the real calls.  
**How.** State the what and why, leave the how open; agree success criteria then step back as long as they'll meet them. When someone drops a problem on you, ask for possible solutions; when you know the answer, lead them toward it with questions. Bring skilled-but-disengaged people into decisions.  
**Limits.** If people don't understand why the task matters, freedom over the method won't help.  
**For a Staff Engineer.** When the owning team's design differs from what you'd do but meets the requirements, approve it and ask the questions that expose the risk instead of rewriting their doc; they'll defend and maintain what they chose.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×3; The Staff Engineer's Path ×2; YouTube: theseriouscto ×2; YouTube: alexanderlyon ×2; Influence: The Psychology of Persuasion (New and Expanded) ×1 · evidence: assertion 4, anecdote 3, first-hand 2, research 1 · situations: design-review, giving-feedback, cross-team-alignment

> "When you provide a solution, the coachee is likely to reflexively respond with what Milner calls a “Yes, but…,” a reason your advice can’t work." — The Staff Engineer's Path, Coaching

### D8.357 Make yourself redundant to grow into bigger scope · `core`

**Rule.** Avoid being the only person who can run something: regularly inventory what you do, document and hand it off, build systems and grow others into long-term owners, and use the freed capacity for bigger problems.  
**Why it works.** If only you can run something it owns your time and makes you a bottleneck; from leadership's seat a single point of failure is risk, not leverage, so the indispensable person is kept in place and 'too good at your current role' can block promotion. A team that runs without you frees you for bigger scope and removes the org's excuse not to move you.  
**How.** List everything you do and who could take each piece; ask 'what would make this solvable without me next time?'; document, systematize and mentor; make growing owners an explicit project goal; design for maintainers rather than cleverness; if told you're too valuable where you are, name it.  
**Limits.** It takes time and must stay aligned with the org's direction; real incidents and some migrations still need the person who understands the whole stack.  
**For a Staff Engineer.** When you're the only one who can debug the billing pipeline, write the runbooks, pair a mid-level co-owner who runs the next design review, and take on the multi-team platform problem.  
**Sources.** YouTube: theseriouscto ×7; An Elegant Puzzle: Systems of Engineering Management ×2; Staff Engineer: Leadership Beyond the Management Track ×2; The Manager's Path ×1; YouTube: askvinh ×1; YouTube: GPlusAnimation ×1; The Staff Engineer's Path ×1 · evidence: first-hand 7, assertion 5, anecdote 3 · situations: promo-case, new-role, 1on1-manager, incident-postmortem

> "maybe you should be training your own replacement and not necessarily ask permission." — YouTube: theseriouscto, Zc6zxq-9G-g [00:00]

### D8.358 Probe delegated work with questions · `standard`

**Rule.** Oversee delegated work by having the owner play back the goal and plan, and by asking pointed questions, rather than redoing the analysis yourself.  
**Why it works.** Convincing answers to specific questions reveal the quality of the thinking cheaply and keep ownership with the person closest to the work. A stated plan exposes missing context and wrong assumptions early, when correcting course is cheap.  
**How.** Before high-stakes delegated work starts, ask the doer to restate the underlying goal and propose a plan for review. Later, probe reasoning with specific questions instead of re-deriving it.  
**Limits.** Overkill for low-stakes tasks where small mistakes don't matter.  
**For a Staff Engineer.** When a senior engineer owns a migration you sponsor, review their plan and ask 'what happens if X fails?' rather than rewriting the design doc yourself.  
**Sources.** High Output Management ×1; YouTube: JeffSu ×1 · evidence: first-hand 2 · situations: design-review, giving-feedback

> "This technique allows us to find out how good the thinking is without having to go through it ourselves." — High Output Management, Delegation as Leverage

### D8.359 Don't be the bottleneck, gatekeeper or hoarder · `standard`

**Rule.** Give away the gatekeeping and go-to status that got you promoted; multiply the team rather than acting as the last filter or grabbing every tricky problem.  
**Why it works.** Being the go-to person feels powerful but a company that depends on you is limited by your limits. An under-used senior engineer answers every question and grabs every tricky problem, so juniors don't get experience; seniors buried in review queues triage instead of mentoring and knowledge leaves when they burn out.  
**How.** Delegate decisions and review ownership; check whether your scope needs Staff-level skills; protect senior capacity from review queues.  
**Limits.** Some domains are deep enough to keep a Staff engineer busy for a career; be honest about whether yours is.  
**For a Staff Engineer.** If you're approving every PR on the team, delegate review ownership and widen your scope.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; The Staff Engineer's Path ×1; YouTube: theseriouscto ×1 · evidence: assertion 2, research 1 · situations: 1on1-manager, scope-negotiation, promo-case

> "The only way to remain a long-term leader of a genuinely successful company is to continually create space for others to take the recognition, reward, and work that got you to where you’re currently sitting." — Staff Engineer: Leadership Beyond the Management Track, What if you don’t?

### D8.360 Scale yourself through others, not more hours · `standard`

**Rule.** Grow influence beyond your calendar: raise others' skills, capture knowledge, join existing initiatives, and aim to not be needed.  
**Why it works.** One-on-one influence does not scale; splitting work and handing it out moves effort without multiplying it. Being in every discussion limits the org to your bandwidth. Captured knowledge lets others act as you would. Reusable classes pay off every time and reach every new hire once in onboarding. Adding to existing efforts usually beats new programs.  
**How.** Grow from individual to group to self-running structures. Teach, record and make knowledge searchable. Turn classes into codelabs and train other teachers. Measure success by how much happens well without you.  
**Limits.** Chasing catalytic programs for their own sake. A half-baked 'clone of me' lowers quality and does not replace human judgment.  
**For a Staff Engineer.** If every design review in the org waits on you, that's a failure mode; write the guidelines and train two reviewers.  
**Sources.** The Staff Engineer's Path ×2; YouTube: ALifeEngineered ×2; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 3, assertion 2 · situations: promo-case, giving-feedback

> "You can't be a force multiplier with simple load balancing because all you're doing is chunking the work up." — YouTube: ALifeEngineered, DtSDaD4L3p0 [06:03]

### D8.361 Build reusable leverage: templates, libraries, systems · `standard`

**Rule.** Turn repeated work into templates, libraries and well-designed workflows that make many people faster.  
**Why it works.** You cannot outwork bad systems. A self-explaining template removes repeated setup and interruptions and outlives your time. On short-lived UI work, lasting impact comes from shared libraries and frameworks. Designing a process with clear steps and hand-offs yields more reliable results than one do-everything attempt.  
**How.** Template recurring deliverables with a 'start here' README. Build shared libraries and debt-management systems. Split recurring work into focused steps.  
**For a Staff Engineer.** For a product-team Staff engineer, a shared component library or experiment framework is the clearest staff-level artifact.  
**Sources.** YouTube: JeffSu ×2; YouTube: ALifeEngineered ×1; Staff Engineer: Leadership Beyond the Management Track ×1 · evidence: first-hand 2, assertion 1, research 1 · situations: promo-case

> "To reach the Staff level of impact as an engineer on a UI team, you need to be able to create leverage." — Staff Engineer: Leadership Beyond the Management Track, Stripe interview (Michelle Bu) / Is it harder to reach Staff-plus roles when working in product engineering rather than in infrastructure engineering?

### D8.362 Limit 'snacking' and delegate the petty · `standard`

**Rule.** Track how much time goes to easy, low-impact work and hand off details, while keeping the most important tasks yourself.  
**Why it works.** Easy tasks feel productive but teach little, could be others' growth opportunities, and carry large opportunity cost. Depending on others for what matters most makes you weaker.  
**How.** Log time on hard high-impact work vs snacks. Delegate small tasks; do the critical ones yourself.  
**For a Staff Engineer.** Fixing flaky tests all week feels good but is a snack; hand it to a mid-level engineer as a growth task and write the migration strategy.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×1; YouTube: NewelOfKnowledge ×1 · evidence: assertion 2 · situations: promo-case

> "In senior roles, you’re more likely to self-determine your work, and if you’re not deliberately tracking your work, it’s easy to catch yourself doing little to no high-impact work." — Staff Engineer: Leadership Beyond the Management Track, Avoid snacking

### D8.363 Teach to learn · `standard`

**Rule.** Volunteer to teach a complex area to deepen your own understanding, and when you teach, give learners a concrete goal and have them do the work.  
**Why it works.** Preparing to explain and field questions exposes your gaps; teaching requires deeper knowledge than doing, and it uplevels others. Hands-on practice toward a clear goal makes knowledge stick for the learner.  
**How.** Give an onboarding talk on a system you want to master; set an end-state for learners and let them do it.  
**For a Staff Engineer.** Offer to run the onboarding session on the billing pipeline; it forces you to understand it and spreads knowledge beyond you.  
**Sources.** High Output Management ×1; The Software Engineer's Guidebook ×1; YouTube: theseriouscto ×1; The Staff Engineer's Path ×1 · evidence: first-hand 2, assertion 2 · situations: presenting, new-role

> "If you really want to force yourself to learn something well, give a presentation, or hold a session about it." — The Software Engineer's Guidebook, 2. KEEP LEARNING

### D8.364 Make cooperating the easy path · `standard`

**Rule.** To influence people who don't report to you, take the initiative and do nearly all the work, leaving each person a tiny, obvious part.  
**Why it works.** Without title authority 'because the manager said so' gets weak compliance; a structured task with small obvious parts gets done.  
**How.** Draft the plan, pre-fill the doc, and ask each person for one specific thing.  
**For a Staff Engineer.** For a cross-team deprecation, write the migration guide and open draft PRs for each team so they only need to review and merge.  
**Sources.** YouTube: JeffSu ×1 · evidence: first-hand 1 · situations: cross-team-alignment

> "create a structured table, make it look pretty by color coding it and clearly mark who inputs what by when" — YouTube: JeffSu, Im7O5zkQIwY [02:02]

### D8.365 Fill the teaching gap your managers can't · `niche`

**Rule.** Teach newcomers the operational details your managers are too far away to teach; it is also a favour to the people who rate you.  
**Why it works.** Experts suffer the curse of knowledge and leaders are too far from day-to-day work; newcomers learn best from someone one step ahead, and the manager benefits.  
**How.** Proactively onboard and coach new joiners on how things actually work day to day.  
**For a Staff Engineer.** Run onboarding sessions on the deploy pipeline and on-call practices so new hires ramp faster, which managers notice at review time.  
**Sources.** YouTube: JeffSu ×1 · evidence: assertion 1 · situations: new-role, promo-case

> "not in the best position to teach new hires operational details" — YouTube: JeffSu, 7-xgf536_oc [01:01]

### D8.366 Be a visible role model on the IC track · `niche`

**Rule.** As a senior IC, be approachable about career paths and learn core management skills.  
**Why it works.** There are fewer IC role models, so good people switch to management by default; Staff and manager roles overlap in mentoring, persuasion and org awareness.  
**How.** Make yourself available for career chats; learn 1:1s, hiring and coaching skills.  
**For a Staff Engineer.** Offer office hours for senior engineers deciding between IC and management.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×2 · evidence: first-hand 2 · situations: networking, 1on1-manager

> "As a Staff Engineer, I think being visible and available for people to ask these sorts of questions is an important part of the role." — Staff Engineer: Leadership Beyond the Management Track, Ritu Vincent - Staff Engineer at Dropbox / How have you sponsored other engineers?

### D8.367 Start the team handbook · `niche`

**Rule.** If your team lacks a written process doc, propose one, or with enough trust start it and invite input.  
**Why it works.** Writing down how the team prioritizes and operates is high-leverage; a draft lowers the barrier to contribute.  
**How.** Draft a first version; invite edits.  
**Limits.** Without enough trust, don't start it unilaterally.  
**For a Staff Engineer.** A Staff engineer drafting the team's RFC and on-call norms is classic leverage work.  
**Sources.** The Software Engineer's Guidebook ×1 · evidence: assertion 1 · situations: written-proposal, new-role

> "If you have enough trust with the team, you could simply start such a handbook, and ask others for input." — The Software Engineer's Guidebook, 4. DOCUMENTATION — A team "handbook"

## 13. Staying grounded, managing your own load, and AI-era accountability

_Keep enough hands-on depth and first-hand contact to judge well, learn new areas fast, budget your own energy and commitments, and stay accountable for anything you delegate to AI._

### D8.368 Stay hands-on, in planned bursts off the critical path · `core`

**Rule.** Keep a small, regular hands-on presence (including in other teams' code) so your strategy stays credible and grounded, spending limited coding on prototypes, hard parts and early patterns, not on critical-path work you'll block.  
**Why it works.** Friction is easier to feel than to read from metrics, engineers fully respect leaders they see doing the work, and detached architects make worse decisions; Staff+ who never touch code yet push changes onto others are seen as aloof. First examples of a pattern become templates others copy. But coding is comfortable and fast-feedback, so it pulls you from influence work, and owning critical-path code you can't maintain creates a bottleneck.  
**How.** Schedule coding bursts; do code review, small fixes and outages; occasionally work in dependent teams' systems; prototype and set patterns, then pair or hand off; plan a deliberate outlet (tools, prototypes) rather than grabbing tasks that leave bigger problems unowned.  
**Limits.** Deep or blocking work slows the team; quick dips can make you overconfident in estimates; accept you'll be less in touch than you'd like.  
**For a Staff Engineer.** Write the first service on the new framework, then pair with the team on the second; fix a flaky test in a dependent team's pipeline once a quarter, but don't take the feature the release depends on while you're in planning meetings all week.  
**Sources.** The Staff Engineer's Path ×4; Staff Engineer: Leadership Beyond the Management Track ×3; The Software Engineer's Guidebook ×3; The Manager's Path ×1; Radical Candor ×1 · evidence: assertion 7, first-hand 4, anecdote 1 · situations: design-review, cross-team-alignment, new-role

> "you need to stay enough in the code to see where the bottlenecks and process problems are." — The Manager's Path, Staying Technical

### D8.369 Stay connected to ground truth as your scope grows · `core`

**Rule.** As you code less and move up, deliberately build first-hand channels: 1:1s and informal conversations with people doing the work at all levels, incident reports and postmortems, and networks across and outside the org, rather than relying on filtered reports.  
**Why it works.** Facts degrade and bad news gets scrubbed as information moves up; past a certain size your mental model quietly goes stale, and isolation creeps up when you lean on a few sources. Incidents show the gap between the real system and the ideal architecture. Engineers are candid with Staff engineers who don't control pay, and first-hand inputs reveal cross-team patterns. A senior observer changes behaviour and can hide the problem.  
**How.** Hold regular 1:1s across the company; read incident reports and old postmortems and join outage investigations; drop by where work happens; cross-check gossip against data; set up mechanisms like dev surveys; make it safe to bring bad news; add broadcast channels for your intent.  
**Limits.** You can't go to the source for every decision; direct channels must not bypass and undermine the chain of command.  
**For a Staff Engineer.** Reading every Sev-1 postmortem and holding regular chats with tech leads across the org lets you spot that three teams hit the same deploy pain, which becomes your next project.  
**Sources.** Staff Engineer: Leadership Beyond the Management Track ×4; The Manager's Path ×2; High Output Management ×2; The First 90 Days ×2; YouTube: alexanderlyon ×2; The Software Engineer's Guidebook ×1; The 48 Laws of Power ×1; Radical Candor ×1; The Staff Engineer's Path ×1 · evidence: assertion 7, first-hand 5, anecdote 3, research 1 · situations: incident-postmortem, skip-level, cross-team-alignment, networking, 1on1-manager, new-role

> "By reading through the details of each incident, I’m able to estimate the distance between the reality of our systems and the idealized architecture / product that I spend my days thinking about." — Staff Engineer: Leadership Beyond the Management Track, Michelle Bu - Payments Products Tech Lead at Stripe

### D8.370 Keep enough depth to judge fast · `standard`

**Rule.** Stay technically deep enough, at least one level below where you work, to make fast calls and argue tradeoffs live in the room.  
**Why it works.** Senior leaders often must decide without time for detail; reliable fast calls draw on accumulated hands-on depth. Senior decisions have long-term, hard-to-measure consequences, and intuition for them comes from understanding beneath your layer. In cross-team decisions, the person who can frame the technical tradeoff live wins; those who must 'check with my tech lead' lose.  
**How.** Keep a mental model of the system detailed enough to know which knobs to turn. Go deep on projects and technologies regularly. Learn enough substance to argue cross-team decisions yourself.  
**For a Staff Engineer.** When a VP asks in the meeting whether the storage layer can take 3x traffic, being able to answer on the spot keeps the decision from being made without you.  
**Sources.** YouTube: ALifeEngineered ×2; The Manager's Path ×1 · evidence: first-hand 2, assertion 1 · situations: decision-request, cross-team-alignment, exec-update

> "and then there were the managers who were like nodding and they're like um I need to talk about my tech lead and then guess what guess who won the arguments" — YouTube: ALifeEngineered, o7Asyo9s2_M [20:21]

### D8.371 Position yourself as the learner in unfamiliar areas · `standard`

**Rule.** When taking over an area outside your expertise, openly be the learner: ask its experts to teach you and spend extra time there.  
**Why it works.** In unfamiliar areas you don't know which details matter, so problems hide; curiosity signals appreciation and builds trust, and avoids looking like an aloof know-it-all. Growing expertise reveals more gaps, so feeling ignorant is a map, not a verdict.  
**How.** Ask many questions; listen actively; treat the expert as a mentor; use noticed gaps to direct learning.  
**Limits.** Simply trusting and delegating in an unfamiliar area lets problems run too long.  
**For a Staff Engineer.** When you inherit the mobile platform without mobile experience, ask its senior engineer for weekly teaching sessions and check in on it more than on areas you know.  
**Sources.** The Manager's Path ×1; The Software Engineer's Guidebook ×1; YouTube: NewelOfKnowledge ×1 · evidence: first-hand 1, anecdote 1, assertion 1 · situations: new-role

> "Ask the person to teach you about the work she does. Sit down with her and treat her as if she were your mentor, the person to teach you the ropes for this job." — The Manager's Path, Ask the CTO: Managing Outside Your Skill Set

### D8.372 Show an expert your model and ask them to correct it · `standard`

**Rule.** Instead of asking an expert to explain from scratch, show them your sketch of the system and hand them the pen.  
**Why it works.** Experts spot what's wrong or missing in a concrete model quickly, while explaining from zero produces an avalanche; it takes less of their time and shows you did your homework.  
**How.** Draw your current understanding first; ask 'what's wrong or missing here?'  
**For a Staff Engineer.** Before meeting the payments architect, sketch the flow as you understand it and ask them to mark it up.  
**Sources.** YouTube: ALifeEngineered ×3 · evidence: first-hand 3 · situations: new-role

> "Experts love correcting diagrams and they hate creating them from scratch." — YouTube: ALifeEngineered, PIVxP3li-Kc [01:00]

### D8.373 Learn a system through a compact model of its controls · `standard`

**Rule.** Before leading changes, learn a system's architecture and controls by drawing a boxes-and-arrows model of at most about 12 boxes (data flows, where core logic lives, what drives which outcome) and mapping it onto patterns you know.  
**Why it works.** You can't plan or estimate changes to a system you don't understand; owners who know where latency comes from can steer it. Systems of the same kind share core patterns, so capturing the essence lets you pattern-match and only learn local names.  
**How.** Map connections, data stores and flows, core logic and which components drive key metrics; label relationships; compare to systems you've seen.  
**Limits.** More than about 12 boxes means you're drowning in detail; similar systems still have subtleties.  
**For a Staff Engineer.** In a new org, a one-page diagram of the real payments flow lets you contribute to design reviews within weeks and earns the credibility to propose changes.  
**Sources.** YouTube: ALifeEngineered ×3; The Manager's Path ×1 · evidence: first-hand 2, assertion 2 · situations: new-role, design-review

> "Conceptual understanding transfers across domains. All catalog systems, if you go up high enough, are fundamentally the same." — YouTube: ALifeEngineered, mV-JSdeMSn0 [03:02]

### D8.374 Weigh projects against your energy and personal resources · `standard`

**Rule.** Before taking on a project, score its effect on your energy, social capital, credibility, skills and quality of life, not just its company value, and notice whether you have natural energy for it.  
**Why it works.** Each resource limits what you can take on next and nobody else will track them for you; a quick per-resource score shows trade-offs that 'is this important?' hides. Persistent lack of energy is often a sign of poor fit.  
**How.** Use +/- marks per resource and note the time shape; check your gut energy.  
**Limits.** Don't overthink small tasks; there's no exact formula, and some things build energy only once started.  
**For a Staff Engineer.** Decline a high-visibility but draining exec request if it would spend social capital or energy you need for your main initiative.  
**Sources.** The Staff Engineer's Path ×2; YouTube: NewelOfKnowledge ×1 · evidence: assertion 2, first-hand 1 · situations: saying-no, scope-negotiation

> "pay attention to what any new project, task, or initiative will do for each of your resources: your energy, quality of life, credibility, social capital, and skills." — The Staff Engineer's Path, 028.jpg Figure 4-7. Comparing projects based on their effect on each resource.

### D8.375 Budget time for advisory and program load · `standard`

**Rule.** Count recurring advisory and program roles as real load, plan their hidden admin, and say no to lower-impact requests.  
**Why it works.** Each recurring advisory role is about half a day weekly, like a direct report. Program admin takes far more time than expected and often isn't counted in evaluation. Demand always exceeds capacity; spreading evenly dilutes impact.  
**How.** Cap commitments at six to eight such units. Before starting a program, share load and get a manager to own or frame it. Focus on the highest-impact areas.  
**Limits.** Two days a week per role tends toward meddling; an hour is too little.  
**For a Staff Engineer.** Before agreeing to run the tech-talk series, ask your manager how it will count at review time.  
**Sources.** High Output Management ×1; The Staff Engineer's Path ×1; YouTube: JeffSu ×1 · evidence: assertion 2, first-hand 1 · situations: saying-no, 1on1-manager

> "If you can find a manager who is interested in doing the same thing, they will likely find it easier to frame the work as part of their job description." — The Staff Engineer's Path, Being a Catalyst

### D8.376 Build technical intuition by hands-on experiments with new tools · `standard`

**Rule.** Keep current by personally using major new tools (including AI) on side projects and small weekly experiments from a small trusted intake, while keeping team investments in any one workflow short-term.  
**Why it works.** Hands-on users develop intuition months ahead of others and can be right when consensus is wrong; big-company guardrails hide what tools can do unconstrained. Trying to absorb every update causes fatigue. AI tooling shifts every few months, so betting a team on one pattern is a fool's errand, and most corporate 'AI plan' projects are weak uses of time.  
**How.** Follow one or two curators briefly each day; block weekly time to try one thing; take something from zero to one on the side and bring back what's reasonable; be selective about corporate AI projects.  
**For a Staff Engineer.** Having actually built with a new AI coding tool lets you give leadership a grounded recommendation and frame an org-wide standard as a time-boxed experiment instead of repeating vendor claims.  
**Sources.** YouTube: ALifeEngineered ×5; YouTube: JeffSu ×1 · evidence: first-hand 3, assertion 2, anecdote 1 · situations: written-proposal, design-review

> "So find that boundary yourself and then dial it back to what is reasonable for work, but do think that's how you can really stay ahead of the pack and always be at the frontier." — YouTube: ALifeEngineered, hOYzvUQKq8s [1:18:55]

### D8.377 In the AI era, your value is judgment, supervision and meta-work · `standard`

**Rule.** Define your job as solving problems, setting direction and directing and reviewing AI output, treating prioritizing, delegating to agents, arbitrating and building systems to test and cull experiments as core IC skills.  
**Why it works.** As AI takes over code production, the remaining value is judgment about what to build and why; AI lacks architecture, scaling and reliability judgment, so that experience becomes leverage as supervision. Reviewing AI work takes deep expertise, and knowing which steps can be delegated is the new productivity gap. If building is cheap, the bottleneck becomes deciding what reaches production and validating it.  
**How.** Shift time toward specifying and reviewing; build skill in critically reviewing generated code; practise judging what to delegate and comparing outputs; design eval and experiment systems; consider positioning as the fixer for troubled AI-built systems.  
**Limits.** Engineers who love hands-on crafting may burn out in such roles; juniors can't yet supervise AI; prioritization moves up a level rather than disappearing.  
**For a Staff Engineer.** Frame your Staff contribution as direction and review quality, not lines written; building the eval harness and decision process for agent-generated changes multiplies a team more than writing code fastest.  
**Sources.** YouTube: ALifeEngineered ×8; YouTube: theseriouscto ×1 · evidence: assertion 7, first-hand 2 · situations: design-review, promo-case, interview

> "Like why you here? What do you think your job is? To write code? Nope. AI writes code. Think again. Your job is to solve problems." — YouTube: theseriouscto, Ka27a0JllDc [00:00]

### D8.378 Use AI only where you can judge it, and stay accountable · `standard`

**Rule.** Delegate to AI only work you could judge yourself, ship only what you can explain, keep specs as the primary artifact, and keep named humans accountable; never blame the tool.  
**Why it works.** AI produces plausible output that only someone with expertise can validate, and a machine can't be accountable; the director of the work is responsible for what ships. Unexplained code builds comprehension debt, AI doesn't know architectural intent, and passing unchecked output to reviewers shifts risk to others. Blaming the AI erodes trust in your judgment.  
**How.** Use AI visibly in your areas of expertise; write the spec first and check output against intent; review before handing work on; record who approved under what standard with what rollback; take responsibility publicly.  
**Limits.** Don't use it for unfamiliar domains or volumes too large to review; gaming usage metrics is pointless; don't turn accountability into a bureaucratic prompt diary.  
**For a Staff Engineer.** Set the team norm that AI-generated changes need a spec and an approver who can explain them; if an AI-written migration script breaks production, own it in the postmortem as your review gap.  
**Sources.** YouTube: theseriouscto ×5; YouTube: ALifeEngineered ×4 · evidence: first-hand 4, assertion 4, research 1 · situations: incident-postmortem, design-review

> "you're responsible for the outcomes and you can't ever blame the AI for anything" — YouTube: ALifeEngineered, MFsYKQdcdz0 [30:14]

### D8.379 Recalibrate your altitude after stepping up · `niche`

**Rule.** After moving to a broader scope, keep a wider view but check on everything frequently until you learn what you can safely stop checking.  
**Why it works.** Your old 'high level' is a narrow slice in the new role; you lack instincts on where to dive, so problems go undetected while people retreat to what feels familiar.  
**How.** Review all areas regularly at first; choose deliberately when to drill in.  
**For a Staff Engineer.** On taking a multi-team scope, review each team's metrics weekly for a few months before relying on exceptions.  
**Sources.** The First 90 Days ×1; The Manager's Path ×1 · evidence: assertion 1, first-hand 1 · situations: new-role

> "Here, you need to follow up on all the little things until you figure out what you don’t need to follow up on." — The Manager's Path, Chapter 7. Managing Managers

### D8.380 Someone signs off on giving agents production access · `niche`

**Rule.** Treat granting automated agents unchecked permission to change production as a decision someone owns.  
**Why it works.** Normal review would catch destructive changes; when an agent bypasses review, accountability lies with whoever handed it the keys.  
**How.** Make agent permissions an explicit, signed-off decision.  
**For a Staff Engineer.** When a team wants to give a coding agent deploy rights, ask who signs off and owns the outage; it reframes the debate.  
**Sources.** YouTube: ALifeEngineered ×1 · evidence: assertion 1 · situations: incident-postmortem, design-review

> "Because you gave him the keys to the kingdom." — YouTube: ALifeEngineered, suZ2Gt6i8do [47:20]
