# Lessons from building agents on the Claude Platform

- ID: V20
- Link: https://www.youtube.com/watch?v=8Aoq6mJeAXI
- Canal: Claude
- Publicado em: 2026-11-24
- Duração: 16 min

## Descrição

Anthropic built the infrastructure behind Claude Managed Agents three times before turning it into a platform for customers.
Jess Yan (Product Manager, Claude Managed Agents), Michael Cohen (Member of Technical Staff, Claude Managed Agents), and Lance Martin (Member of Technical Staff, Claude Platform) share what they learned during the process and offer best practices for teams building with Managed Agents. They explain how Managed Agents separates the harness from its execution environment, when to use dynamic workflows to coordinate work across many agents, and how dreaming consolidates what agents store in memory between sessions.*

Chapters
0:00 - Intro
0:20 - Why we built Claude Managed Agents
1:50 - Keeping up with models and managing cost
4:50 - Using dynamic workflows and multi-agent harnesses
8:10 - Scaling Claude Managed Agents: decoupling the brain and hands
10:30 - How customers are building with Claude Managed Agents
12:15 - How dreaming and agent memory work
Learn more about the Claude Platform: https://claude.com/platform/api
Follow ClaudeDevs on X for product updates and best practices from the Claude Platform team: https://x.com/ClaudeDevs

*Claude Managed Agents and dynamic workflows are in beta; dreaming is a research preview.

## Transcrição

### Capítulo 1: Intro

[0:00] - In the human brain, we use dreaming to consolidate the memories that we write over the course of the day with our overall knowledge.
[0:06] So the agent is proceeding through a task, writing kind of in the hot path what deems to be important, but there's also a dream process.

### Capítulo 2: Why we built Claude Managed Agents

[0:22] - We launched Claude Managed Agents in the spring of this year.
[0:26] I guess before we kind of start talking about it more, what is Claude Managed Agents?
[0:30] - Claude Managed Agents is a suite of developer APIs and interfaces that allows companies of any shape and size to build agents and deploy them at scale.
[0:40] And so this suite of APIs goes above delivering raw tokens and really delivers you agentic capabilities out of the box, but still in a very customizable interface.
[0:49] - We kind of built a version of this as a platform like three different times within Anthropic.
[0:54] It kind of started as a desire to increase our own internal productivity and have agents kind of work where we work.
[1:01] And then we decided to bring it to our apps and we built almost the exact same infrastructure again from scratch.
[1:08] And this time we kind of applied some of our lessons and we were kind of learning as we were going.
[1:13] And then we built it a third time and we realized there was a recurring pattern there and that we were clearly banging our head against the wall in doing this.
[1:21] And while that was happening, we were noticing that a lot of our external customers that we would talk to in the platform org were running into a lot
[1:28] of the same problems where they might have had access to the Messages API or to Claude Code or the Agent SDK, but they couldn't run these things at scale and they couldn't run it for hours on end.
[1:40] And we realized that we probably were best positioned in order to be able to help people bridge that gap from where they were at the time to being able to just get
[1:49] to production faster with real impressive functional agents. - What's hard about building agents?

### Capítulo 3: Keeping up with models and managing cost

[1:56] When I think about this, I think about in my past life, I spent a lot of time building agent harnesses before coming here and it's hard to keep your harness up to date with the model.
[2:06] And you kind of end up learning that a bunch of primitives for building agents are very, very useful to keep your harnesses up to date with the model.
[2:15] - Yeah. Well, an agent is just like a while loop, right? It's just that's it. At the core. That's it and you're done.
[2:19] No, but as models are getting more and more intelligent, we kind of realized that these primitives kind of fall out of these models getting smarter.
[2:29] So Claude very quickly became really, really good at using a terminal and calling bash commands and editing files.
[2:37] So we knew we had to give the model some access to a file system and a computer where you can actually execute those commands. That's kind of where the sandbox came from.
[2:46] Then we realized that having these repeatable procedures as skills is also something that's very, very useful.
[2:53] So we knew we had to roll that into Claude Managed Agents as well.
[2:56] And I think that pattern kind of kept repeating itself over and over again.
[2:59] And then around that we kept building more of the infrastructure that would make this work at scale.
[3:03] So sure, you can have a sandbox, but you have to make sure it's very secure.
[3:06] And if you're going to connect to MCP servers, you need to make sure that those credentials never leak anywhere.
[3:11] And that's kind of where a lot of these primitives rolled out.
[3:14] We wanted to have a lot of this come naturally from where we see the models going.
[3:19] - Yeah. I think that the models, as they advance faster and faster, we have put the burden on the developer historically to keep up with that innovation and to continually invest to stay on the frontier.
[3:31] And I think that if we want AI deployments to succeed at scale, we actually need to make that process of staying on the frontier a lot easier for people.
[3:40] And it shouldn't be something that requires a lot of maintenance cost.
[3:44] It should be something that we abstract away because we know what gets the best out of Claude and we're able to build that very quickly. - Also making sure agents are cost efficient.
[3:53] A major aspect of that is prompt caching and other things.
[3:56] And so those things we can build into Managed Agents and ensure that they're well optimized.
[3:59] And what are some of the primary cost considerations and how does Managed Agents kind of address them?
[4:04] - Yeah, I think that cost is definitely one of the biggest talking points and concerns of anyone from a prosumer to an enterprise today.
[4:11] We see a lot of users starting with a highest class model for a sophisticated task and then that's fine for development.
[4:18] And as they scale, they realize that they need to more strategically delegate across maybe a variety of models.
[4:23] And maybe that means multi-agent orchestration where the most sort of capable model serves as a coordinator or a delegator for a roster of more baseline models.
[4:35] As we move into more and more sort of long-running asynchronous work, it becomes increasingly important for us to support budgeting
[4:43] and cost optimization as built-in primitives within Managed Agents. And really that's where we see this heading.
[4:49] - I actually think subagent delegation is really interesting.

### Capítulo 4: Using dynamic workflows and multi-agent harnesses

[4:53] In particular, Flows, I think is really interesting along these lines.
[4:56] So basically giving the agent ability to reflect on a task and then kind of spawn a workflow with the right size models for sub-tasks.
[5:04] Tell us about how Flows supports that.
[5:06] - Something that we are, I think everybody's kind of starting to realize is that task completion rates just improve if you have multiple agents that can kind of coordinate and work together.
[5:16] And I think the first version of this that we kind of launched with Claude Managed Agents was relatively straightforward in that a single coordinator could just
[5:24] effectively send messages back and forth to other agents that were long-lived and can do their own kind of trajectories of work.
[5:30] And that was nice and dandy, but the communication between them was relatively straightforward and basic.
[5:36] But really what a lot of people want at scale is workflows or multi-agent harnesses that can be a lot more complex.
[5:43] So you can have branching logic between them.
[5:45] You might want to put some agents on a for loop within those agents.
[5:51] You might want to do some sort of parallelization where a bunch of agents go seek out a bunch of information and then you kind of reduce that back to a single output.
[5:59] What we realize is that we shouldn't try to dictate a specific way of doing these things.
[6:04] And really the easiest way to do that is by letting Claude just kind of stitch together this multi-agent harness at runtime.
[6:11] So just giving it the ability to kind of write the code that's necessary in order to stitch these different agents and their results from one to the other.
[6:18] And we've seen amazing results with this on a lot of our frontier tasks, especially the ones that require a lot of long-horizon thinking and task completion.
[6:27] We hope that eventually we can also try to bring that back to the user a little bit more directly and give them the ability to define these workflows and pass them to us so that we can run it for them.
[6:39] And that'll be very, very exciting because then they can hill climb on specific harnesses that they want these models to kind of be operating as.
[6:50] - I think that historically we viewed outcome optimization, the idea that Claude should iterate on a known idea of what good looks like as kind of
[6:58] separate from multi-agent orchestration and task decomposition.
[7:03] And I think that Flows really brings these two together in a very natural way.
[7:07] You shouldn't be thinking about how to construct your team as separate from the pattern through which Claude gets from good to better to best.
[7:16] These are really two of the same concepts that we initially separated and I think aggregating them together actually gives us a lot of power.
[7:24] - Something that we were talking about the other day actually that ties into this and to cost management as well is this notion
[7:31] of letting Claude decide which model its subagents are going to be. I know you've been working a lot on this. Can you tell us a little bit more about this?
[7:39] - I think in general, allowing models to basically define their own harness at runtime based upon the shape of the task is really powerful general paradigm.
[7:45] We already have outcomes in Managed Agents and that basically gives the affordance like I can run in a loop until an outcome's satisfied.
[7:53] Typically we think of outcomes tuning things like maybe prompts or maybe some small part of the task, but more broadly an outcome can also tune the prompt or the harness itself.
[8:04] So Flows makes basically the harness an affordance that Claude can tune and modify in a loop in order to satisfy an objective.

### Capítulo 5: Scaling Claude Managed Agents: decoupling the brain and hands

[8:13] - One of the things that's been most exciting about Claude Managed Agents has been the fact that we kind of invested a lot of time upfront on the core architecture.
[8:20] A lot of people talk about it as the brains and the hands split because our primitives are not so directly coupled and stitched together.
[8:28] We can decide tomorrow to have a session that doesn't ever have sandboxes or doesn't ever use MCPs or skills or any of these other primitives,
[8:35] but can use the entire other menu of options that we have.
[8:39] And I think that investments in things like the brains hand split where the harness itself is kind of running as the brains of the operation,
[8:47] but it can delegate work to a sandbox, to other MCP servers, kind of allowed for that to happen a little bit more naturally and also allowed our team to move a lot faster on shipping a lot of these features.
[8:57] - You've written a lot about how our first version was just shipping Claude into a container and every single bit was in that container.
[9:06] Can you tell me about the sort of fragility of that infrastructure and what led us to revisit it?
[9:11] - Yes. So our first approach was to just be very, very simple: put the harness inside of a sandbox and let Claude kind of run crazy in there.
[9:21] We realized very, very quickly how just not reliable and slow this would be. These containers are really not intended to be long-lived.
[9:30] They are meant to be a little bit more ephemeral and we were kind of forcing them into this world where they had to operate for hours on end uninterrupted.
[9:37] If we didn't checkpoint and store to our databases any of the previous state, the entire session is kind of dead and that is just not viable for us.
[9:47] We needed to offer a platform that people can depend on and can actually grow at scale with.
[9:53] So we went back to the drawing board and we kind of realized and wanted to internalize a lot of, there's this engineering concept of treating your infrastructure as cattle, not pets.
[10:05] You shouldn't be so precious about every single instance of your infrastructure or every single component, but if for whatever reason it decided to crash or
[10:13] after some time of being idle, it just isn't running anymore, all we have to do is just restore a new instance of that sandbox from the checkpoints that we had.
[10:21] And that is a relatively cheap operation.
[10:22] That allowed us to completely decouple Claude being able to continue doing work, maybe reach out to the internet and use any of the other primitives that we kind of give it without having to be so bound by this sandbox.

### Capítulo 6: How customers are building with Claude Managed Agents

[10:34] - So I recently did an interview with a few customers and they mentioned the reason why they really like Managed Agents is because it provides primitives that let you get
[10:43] to time to market or ship something very, very quickly and it lets you experiment very quickly. So these are very general primitives.
[10:50] So like for example, one customer talked about using sandboxing to basically host code for their customers, basically using the code sandbox to separate the code and isolate it for app analytics.
[11:02] Another customer's using Managed Agents for memory and another was using it for outcomes.
[11:06] So what stories have you heard from customers that are particularly interesting?
[11:10] - I think one of my favorite stories was about this startup in the legal space who just gave Managed Agents access
[11:17] to all their employees, whether it was developers or non-developers, sort of business functions across the organization,
[11:24] and that the primitives were obvious enough and simple enough that even non-developers sort of became builders very, very quickly.
[11:33] And so once they kind of got the hang of Claude Code, once they got the hang of some of the developer sort of niceties that we had granted on this platform,
[11:41] employees all over the company were spawning their own agents.
[11:43] So everyone suddenly had a chief of staff, their own bespoke and personalized agent that was customized to
[11:51] their own needs and their own processes and workflows in a matter of hours.
[11:56] It told me that companies that are struggling to get employees to adopt AI
[12:05] for productivity at scale are potentially not deploying the right interfaces to those employees.
[12:12] Agents need to meet you where you are, and also the platform needs to educate you in as simple and as relatable a way as possible.

### Capítulo 7: How dreaming and agent memory work

[12:20] - I know you're constantly hacking together quick little prototypes with Claude Managed Agents. What has been a couple that you've been enjoying?
[12:27] - Yeah. I've been doing a lot with memory and kind of an anecdote I liked on memory and why memory's hard and why memory is very well designed to Managed Agents is evolving.
[12:35] So the philosopher Kierkegaard said, "Life can only be understood backwards, but it must be lived forwards." And so this is kind of the core encapsulation what's hard about memory.
[12:45] So the agent is proceeding through a task, it's writing kind of in the hot path what deems to be important to memory as it goes.
[12:51] They are not necessarily deconflicted relative to prior memories it's written, they're written greedily for that task at hand.
[12:58] In the human brain, we use dreaming to consolidate the memories that we write over the course of the day with our overall knowledge.
[13:04] So what's really interesting, what I really like about Managed Agents is it has an encoding step where you can write memory using our file store
[13:11] but there's also a dreaming process that runs independently offline that allows those memories to be reconsolidated, deconflicted.
[13:19] And this I found for a bunch of experiments along these lines is a very important architecture for memory because if you only have an encoding step you end up with a memory store
[13:28] that's extremely incoherent because it's basically Claude writing memories greedily independently across lots of different tasks without ever some kind of consolidation step.
[13:37] And so this combination of encoding at runtime and consolidation via dreaming, which Dream API supports, is I think very interesting.
[13:46] - It's kind of like when you see a file that Claude edited a couple of times, you always see the intermediate edits that it's making and you can kind of tell where everything's changed.
[13:53] So this kind of helps with what, consolidating that?
[13:56] - It does. And so I've run a lot of different evaluations showing this.
[13:59] I'll give a fun example. So I've been doing a lot of long-horizon gameplay using Claude Managed Agents in Pokémon.
[14:04] So basically I have this classic example from Claude Plays Pokémon where Claude writes an incorrect memory about the location of a particular thing.
[14:13] Okay? This is without dreaming.
[14:15] Claude hits this point in the game and always gets, maybe falls into a trap. And so this erroneous memory can get locked in.
[14:23] So you have basically an incorrect memory that persists.
[14:25] With dreaming, it can actually look at the past session logs and this incorrect memory and fix it.
[14:30] So I've shown very consistently that when you have dreaming enabled, this particular incorrect memory gets fixed and Claude proceeds in the game.
[14:37] So it's almost like if you look at game progress, with this incorrect memory, it always falls off.
[14:42] But with dreaming enabled, the memory's resolved and gameplay proceeds much, much more basically past that particular trap point.
[14:51] So it's a good example of just from trivial gameplay, incorrect memories can get locked and fixed.
[14:56] This dreaming step allows you to basically find and correct those errors.
[14:59] And in particular, it does this because it's looking at prior session logs in conjunction with the memory store.
[15:06] So it can look at here's what actually happened and here's what it wrote to memory and it can fix things. Got it.
[15:11] - Memory and dreaming is one of my favorite examples of where I feel like we built our platform in a very future-proofed way, right?
[15:17] Because I think when we first launched memory, we were still experimenting with its performance at scale, still running the evals.
[15:24] I don't think we maybe had as deep of an understanding or as much clarity on these kind of pitfalls that you're mentioning, but we did know that versioning
[15:33] and a proper audit trail was incredibly important for general performance management of memory.
[15:39] And then so when we launched dreaming, we already had this platform that very clearly understood the idea that memory evolves over time.
[15:47] And so it became very natural to slot in dreaming, which is just a triggered evolution rather than a natural
[15:55] one into this platform that sort of already supported the idea that change was going to be persistent across memory.
[16:05] - Yeah. It's a good point because in my gameplay, the dreaming process is triggered kind of on schedule after some number of rounds of gameplay.
[16:12] It just runs in a cron, it runs offline, Claude's playing, and then this dreaming process is just kind of running and fixing the memory store as it goes. - Yeah. - Well, thanks.
[16:20] Great to talk to you guys about all this. - Yeah, this was fun. I had fun.
