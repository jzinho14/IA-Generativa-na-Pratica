# Ship your first Managed Agent

- ID: V22
- Link: https://www.youtube.com/watch?v=19HDQ9HppOA
- Canal: Claude
- Publicado em: 2026-05-26
- Duração: 37 min

## Descrição

Build and ship a working incident-investigator agent on Anthropic's Managed Agents platform: define an Agent, Environment, and Session, stream events, and wire up custom tools, all in six functions. You'll leave with a running agent, the mental model for the server-side loop, and a roadmap to production features like subagents, vaults, and memory.

## Transcrição

### Capítulo 1: Introduction and agenda

[0:15] [music]
[0:19] All right. Hello everyone. It's great to see you all here today for our session on shipping your first manage agent.
[0:25] Let's go ahead and get started. My name is Isabella He. I'm a member of technical staff at Enthropic on the applied AI team. The applied AI team at
[0:33] Enthropic sits at the intersection of products, research, and our customers, which means that I get to contribute internally to products at Enthropic like
[0:41] Claude code and our cloud harnesses, as well as work externally with our customers that are building on top of Claude and on top of our harnesses. So
[0:48] my goal today is to get you all hands-on with actually building on top of manage agents, understanding how the harness works under the hood and getting you
[0:56] ready to actually ship your first incident response management. So as a quick overview of today's agenda, we're going to cover first a quick refresher
[1:04] of cloud manage agents. I want to talk you through a little bit about how this harness works under the hood and what makes it so special. Our team put a lot
[1:11] of thought into the architectural design of cloud manage agents to make sure that it runs ready and reliably for production ready agents. So I want to
[1:19] talk you through a little bit of how that works so that then when we transition into the second portion here which is the hands-on workshop, you'll actually understand what each of the
[1:28] primitives you're building actually mean for your agents under the hood. So for the majority of today's session, I want you all to actually have your laptops
[1:35] open, building alongside me, actually working inside of a repository and getting you ready to actually spin up a working incident response agent. Lastly,
[1:44] we'll talk a little bit about beyond the basics. Today's session is the first session of a couple of other ones that we'll build on top of this on cloud manage agents. Specifically right after
[1:53] this one, I think there's another session on dreaming, which is one of my favorite new features with cloud manage agents for self-improving agents and
[2:00] memory built into the harness. So encourage everyone to dive in a little bit deeper into what else is in the box after we set you all up for success today with a quick introduction.

### Capítulo 2: Refresher on managed agents

[2:10] So let's first touch a little bit about how we got here with Claude manage agents. When we first released the very first Claude back in 2023, we released
[2:19] the messages API alongside access to Claude. This provided raw model access to all Claude models. This became the
[2:26] very first way that people could programmatically build on top of Claude and essentially gave a way for people to access tokens in and tokens out via our
[2:35] cloud models. This also meant that for everyone building on top of cloud models, they had to implement all the various primitives themselves. Things
[2:42] like context management, the actual agent loop, compaction, etc. All the primitives that come alongside making an agent work. When models were less
[2:51] intelligent back in the early days of let's say 2023, some of these primitives were much simpler because agents could simply do less. But as we evolved into
[3:00] now with higher model intelligence and as agents are able to take on more complex tasks and actually take actions within environments and come to actually
[3:08] do entire tasks for humans, the primitives that come alongside context management and managing an agent's ability to execute API calls and tool
[3:17] calls becomes much more complex. So that's when we moved to the agent SDK which became a harness that allows you to programmatically call claude code one
[3:25] of our favorite agents at Enthropic. So claude code is something that an agent has access to a computer and takes
[3:33] actions within file system. So the agent SDK become a way for you to make cloud much more powerful by leveraging the power of cloud code within harness. The
[3:42] main thing here though is that with the agent SDK, developers still had to manage hosting and scaling on their own and making sure that the agent SDK would be safe to run within their containers.
[3:53] That's when we then evolved into claude manage agents, which is the first harness to be able to handle scaling and productionready components for you by
[4:01] Enthropic, providing things like a purpose-built harness, sandboxing, observability, tool runtime, all within a managed infrastructure system. This
[4:10] means that developers can focus on task and agent configuration, custom tool logic, the things that actually matter for bringing domain expertise and
[4:18] customizability to your agents where you're handing off the rest of all the primitives and core compute and primitives of essentially managing the basics of agent running to enthropic.
[4:30] So that brings me to manage agents as the fastest way to build production ready agents on cloud. We've seen people build 10 to 15 times faster to
[4:39] production with cloud manage agents by leveraging our purpose-built harness.
[4:44] Part of the reason why we built cloud manage agents is be is because harnesses should evolve alongside your agents. For example, back when we were building
[4:52] ourselves on top of models like sonnet 4.5, we noticed that sonnet 4.5 emitted a particular behavior called context
[4:59] anxiety. This meant that with sonet 4.5 claw started wrapping up tasks early even when it still had room to spare in its context window. To manage that in
[5:08] our harness we then added some mitigations to combat against this early stopping behavior. But when opus 4.5
[5:15] then came out we actually saw this behavior go away making all that work we had done inside of the harness essentially obsolete because claude had evolved beyond that behavior that we had
[5:24] built into the harness to manage. So the takeaway there is that it's a lot of work to maintain harnesses and make sure that they actually evolve alongside your
[5:32] agents. Which is why with claude manage agents we want to make it really easy for claude and enthropic to handle all the complexities that come with
[5:39] compaction caching things like context anxiety all these various primitives that come with actually making agent production ready and getting the most
[5:47] out of clot. So again you can focus on the tasks tools and things that actually matter for building agents on cloud.

### Capítulo 3: Architecture design decisions

[5:55] So three primary resources go into building on cloud manage agents. First is the agents endpoint which is the
[6:02] persona and capabilities. This is the core system font that powers your agent.
[6:07] Essentially here you're defining the model, the MCP servers, the skills, the various components that your agents can actually leverage when it's able to run
[6:14] in that agent loop. The next is the environments. You can think of this as the hands of the agent where the previous one is the brain of the agent
[6:23] where the agent is thinking through what to execute and then it's using an environment to actually have a space and a container to actually take action on your behalf.
[6:32] Sessions are next the way to tie together agents and environments. A single session has is spun up on an agent instance within an environment. So
[6:41] you can connect the two together and actually stream events back to your user and start to take action on behalf of your humans as part of a cloudpowered agent.
[6:51] A key thing here as I alluded to briefly before claude manage agent has the agent loop run server side. This means that a
[6:59] lot of the complexities that come with managing hosting and scaling are abstracted away. And when you close your laptop or you hit hard refresh on your
[7:06] agent that you're building on cloud manage agents, everything is maintained and you don't have to worry about durability, reliability, all these
[7:14] various aspects that usually come to bite you when you're trying to turn your agent from a prototype into production.
[7:22] And the lastly here before we dive into the hands-on portion is I want to talk you through a key design decision that went into claude manage agents.
[7:32] Previously with a lot of agent harnesses, we saw the agent loop coupled tightly with tool execution. This design pattern made sense and still makes sense
[7:40] for some agents because you want to give the agent powerful abilities to actually take action with an environment. For instance, with cloud code, we want the
[7:48] agent to be able to access various files on your computer, take action within a file system, and therefore it makes sense for the agent to have access to all those tools spun up on every container.
[7:58] But we also realize there are some constraints for this especially with some agents where you essentially want to be able to decouple the hands from the brains of the agents.
[8:08] For instance, credentials and um credentials and security became a huge concern with the ability to have the
[8:16] agent access your file system. You can actually add very distinct sandboxing by decoupling these two components where the agent is no longer able to access
[8:24] the actual credentials without encryption by decoupling the hands from the sandbox of the agent. The other aspect here is actually you can see huge
[8:33] benefits by doing this decoupling on things like time to first token and latency. Previously with the agent loop and tool execution in the same box, you
[8:42] had to spin up containers for every single session that you're spinning up in the agent, which contributed to additional latency from a time to time to first token perspective. But with
[8:50] this now decoupled, our teams actually saw reductions in time to first token along the lines of over 90% reduction in
[8:58] TTFT for our P95 metrics on latency. So here you can start to see the power of this design decision coming through from
[9:06] the perspective of safety, reliability, latency, and everything else that you care about when it comes to building production ready agents.

### Capítulo 4: Incident response demo setup

[9:15] All right, so now it's time for the exciting part of today's session, which is where I want you all to open up your laptops and go to this URL here to
[9:24] actually clone a repository and let's start to actually feel the magic of everything that I just talked through.
[9:29] So, I'm going to give everyone a second to just go over to that URL there and just spin up the repository that we have ready for you.
[9:37] All right, so here's some additional commands that I want you all to run to make sure this is all set up on your computers. So, the first step many of you might have done already, but just
[9:46] take that repository, hit the URL, get clone it, and then I want you to cd into the specific repository for the session, which is ship your first manage agent.
[9:56] And then if you're on Mac, you'll see those two commands on the side, the Python and the source. Um there's a command there for Windows as well. Then you'll just do the rest there where you
[10:04] want to install the requirements. Copy over the environment key into your M file. Um here you'll put in the Enthropic API key that hopefully all of
[10:12] you also received from the QR code for free credits earlier. And lastly, we'll just run the app. All right, let's go ahead and dive in. But as I mentioned
[10:20] before, let me just show everyone where these instructions are. If you go into the repository and the link and then go to ship your first manage agents, you
[10:28] scroll down on the read me, you'll see all the setup instructions here. So feel free to do this um as we go along or even in your own time later today and
[10:36] continue playing around with it. But as I mentioned before, everything will be also shown on the screen to follow along with. So do not worry if you did not have time to fully get it set up on your
[10:44] laptop. Without further ado, let's go ahead and dive in. So once you run streamlit runapp py you should be able
[10:52] to see a URL that looks like this and a page that looks like this. We're doing here is we're going to be simulating an
[10:59] agent um interaction here where we have an incident that's going to come up. A lot of you who might be software engineers in the room will be intimately
[11:07] familiar with the pain that comes alongside incident response. If you are a software engineer, you might be woken up at, let's say, 3:00 a.m. in the morning, 2:00 in the morning when you're
[11:15] out around on vacation as you're on call. And this is usually a very painful portion of a software engineer's life.
[11:22] Um, because when you're on call, it means that if a server goes down or a service goes down, you have to be immediately the one there to respond and tackle the incident. Usually for a
[11:30] human, this means diving into metrics and logs and deployments. You can actually investigate what's going on.
[11:37] And so what we're going to do is we're going to now have an agent run on cloud manage agents to do all this for us so that when we get woken up by 3 am we can
[11:46] hand it off to an agent or maybe we don't even get woken up at all if cla is able to do everything for us. Okay. So let's now go ahead and dive into the

### Capítulo 5: Hands-on implementation

[11:54] code here. What we're going to open up here is we have the agent. py file on the left and the agent complete on the right. If you want to challenge
[12:02] yourself, you can of course try to implement everything yourself here or with flaad. Um, but what we're going to do just for simplicity sake is just copy over various elements from the completed
[12:11] file onto the incomplete file one by one. So we can see how these primitives compose our agent one piece at a time.
[12:18] So let's go ahead and start off with this very first part which is the agent.
[12:23] We mentioned before that the agent is the one that defines the persona and the capabilities of the agent here. So that it's the model, the system prompt and
[12:30] the tools in our case for our agent here.
[12:34] So, let me go ahead and copy over what we see there on the screen. And you can see here that we're defining the S sur
[12:42] agent. We're going to use Claude Opus 4.7 here. And I've preconfigured a system prompt and tools for the agent.
[12:50] We can actually take a quick look into what that system prompt and tool looks like here. For the system prompt, you can see that it's actually extremely simple for the agent that we're defining
[12:58] today. You can of course add more complexity and constraints here, but we actually see a very simple prompt working for our agent that we're building today. We're just telling it
[13:06] that it's an SR agent. It's responsible for coming in and debugging incidents and it has access to various tools like metrics, recent deployments, get diff.
[13:15] These are tools that you would want as a developer if you're actually managing an incident response as well, like the ability to actually fetch logs so you can see exactly what's going wrong. So,
[13:24] we're going to give those same tools and the same instructions over to our agent.
[13:29] So, now that we've configured this on the screen, and feel free for those of you who are able to spin it up on your own laptops to just follow along with exactly what I'm doing, which is copying
[13:37] over this portion from the right onto the left here.
[13:42] And then when we flip back over to the screen, what we'll see is this wasn't there until I just added that there. But we can now actually have a unique
[13:50] identifier attached to the agent that we're building.
[13:54] Okay, so that's step one. Now let's go ahead and move over to step two, which is the environments where the agent is
[14:01] going to actually do work in. All of you here were very lucky for those of you who were able to come yesterday as well to code with Cloud London. We actually
[14:09] just released yesterday the ability to bring your own containers and your own compute to cloud manage agents, which means that you can actually execute the
[14:16] agent for the tools and the actual ability for the agents actions to work within your own infrastructure and not just enthropics manage infrastructure.
[14:23] So that's an exciting update that just came to Code with Claude London. Um, but for today's purposes, you can actually see if we copy over this environment
[14:31] configuration here. We're defining our SR agent to work within the entropic cloud. And here we're just giving it
[14:39] unrestricted access from a networking perspective. We've made cloud manage agents very composable and very customizable. So this networking list
[14:47] here is actually an allow list. If you want your agent to only be able to access specific sites and URLs, you can restrict this down as much as you would
[14:55] like. We also released um clawed MCP tunnels which actually also gives you the ability to run MCP servers within a
[15:03] private environment instead of on the public network as well. So again, just offering various components to help you make sure that your agents are as
[15:10] production ready and as secure as possible.
[15:13] So now that we've defined this environment here, let's flip back over and we just saw that environment piece come into our agent as well. So here we
[15:21] have unique identifier for an agent and an environment. And that will next help us as we go along with setting up the rest of our agents as we start to get into session definitions here.
[15:33] The next thing that we have to do is actually give our agent the ability to look at logs with cloud code. That is
[15:40] the one of the first times where we realized the power of giving the agent access to files and a file system. Here with cloud manage agents, we're leveraging essentially the files API by
[15:49] uploading the metrics and logs to the agent. So agent can start to run code and process through those files. So here we've attached the log here as a file
[15:58] for our agent. So we just also saw that populate and come through. Again here the key takeaway is as much data as you're able to give the agent um as possible is what makes it so powerful.
[16:09] Context engineering is a huge portion that comes to actually making an agent powerful. And this is where we see the developers spending the majority of their time working on top of primitives
[16:18] like cloud manage agents is managing context and managing what types of files are uploaded, how the agent processes those files. These are components that
[16:26] you compose yourself and are very customizable on top of cloud manage agents to make it work as far and as wide as you want it to.
[16:33] Okay, so now let's go ahead and start to define the session that we have here.
[16:38] The session is going to oops the session is going to bind the agent and the environment and also mount the log here.
[16:45] So you can see we're passing in the agent ID, the environment ID, and the resources that we're giving to the agent. And this is going to give it the
[16:54] ability to start to actually act and interact with me as a user.
[16:59] Let's go ahead and just complete the rest of this here so that we can actually start to run our agent.
[17:05] What we want to do is now also give the ability for the agent to come in and stream responses to me as we go along.
[17:15] There we go.
[17:19] Okay. And the key portion here is that when our cloud manage agents runs within a single session, instead of responding in tokens in and tokens out, it actually
[17:28] works in units of events. Events here are things like user messages or agent tool calls, agent responses so that every event can be logged from an
[17:36] observability perspective as well as streamed back to the user for the user to see the agent responding as it calls tools and as it starts to populate
[17:43] responses. This is crucial for both a user experience perspective. So user starts to see things as they come through and not just when Claude
[17:51] finishes an entire task. And also from an observability perspective and cloud manage agents actually has a very neat console built in for looking at
[17:59] everything the agent is doing and a lot of observability features built into cloud manage agents.
[18:05] Okay, the last step here of just being able to put our agent together. You can start to see that our agent is actually starting to come together. We can start
[18:13] to create sessions and we can start to do things. Um, what we're actually going to see here though is that if I send something like hi to the agent, it can
[18:21] respond. Um, but it doesn't actually have the ability to be able to call the various tools that we want it to yet because we haven't connected that locally to what we want the agent to do
[18:30] when it calls tools like get metrics. So the agent is ready. The agent is actually defined on the server side already. The missing piece here is just
[18:38] to finally give it our local tools. So the agent can start to take action here on my computer or my infrastructure.
[18:47] Okay, so now that we have that copied over, the agent is going to be able to start to call get metrics, get recent deploys, get diffs, so it can truly
[18:55] start to take action in terms of helping us debug this incident.
[19:00] The last thing I'm going to do here is also just to make sure I give my agent the ability to delete sessions
[19:08] so that when I come in, I can start to hit this delete button and delete sessions as I compose my agent. And this
[19:16] is also crucial from a security perspective. If you want to make sure that you know nothing is being retained for sessions that you don't want on the
[19:24] cloud or on your infrastructure, you can actually just come in and proactively manage how sessions are deleted. And once they're deleted, they will be also
[19:31] removed from every single log aspect here. So that you can truly make sure that whatever data you want managed is managed actively and proactively via cloud manage agents.

### Capítulo 6: Testing the agent

[19:42] Okay. So with that all set up, let's go ahead and give our agent a test run here.
[19:49] I'm going to click the new session here and I'm going to just go ahead and ask the agent to debug my incident for me.
[20:03] You can see here that because we gave the agent access to tools like sandboxing and bash and get recent deploys, the agent is starting to really take powerful actions on my behalf here.
[20:15] It's come in. It's run the sandbox command. We can open this up and see what this looks like. Um, we can see that it's actually coming in and looking
[20:22] at what the logs were added to. It's then come in and called this tool called get recent deploys which is coming in
[20:30] and returning results like what the recent deployments look like, the metrics. We can see this from a user perspective if you click on the tabs
[20:37] here. But this is essentially the data that's actually being passed into the agent via these local tools that we define.
[20:46] And again, we can start to see the magic of that streaming that we implemented come through as well because we saw these tools come in as they were being
[20:53] called from the agent. We saw the user prompt come in as soon as I prompted it to the agent. And the agent is actually streaming responses to me as it comes
[21:01] through with more token response in outputs as well as as it calls more tool as it goes along as well.
[21:11] Okay. Okay. So, what we're going to start to see is the agent being able to help us actually debug what's going on here, which we can see here that the incident is that there's something going
[21:19] wrong with our P99 latency that seems to be 10 times above the baseline. The agent is coming in and debugging everything for us. Looks like it's taking another second there.
[21:29] So some of the major design decisions that come in here when you're designing a real site reliability u site incident response management agent for your
[21:37] systems is to think deeply about the various components that go in and the various MCP servers and skills that you want to give your agent. Here we've
[21:44] defined of course a very very simple agent but for lots of the S sur agents that we build we actually also think about things like how can we give the
[21:52] agent a skill to actually execute and run runbooks. Runbooks are things where as teams debug incidents, they note down and document how they debug that
[22:01] incident so that they can do it again for a future session or a future incident, you want to give the agent same access to the materials that you
[22:08] would have as a human developer. So something like a runbook skill where the agent is actually able to look at example runbooks or fetch other
[22:15] post-mortems from other incident responses. That is something that is very powerful for the agent to be able to understand how to work within your
[22:24] systems and debug incidents successfully.
[22:29] Okay, let's go ahead and take a look at the agent here. Let's see.
[22:38] I'm going to go ahead and just start a new session here to make sure everything is working well.
[22:44] All right, let's say I debug my incident for me. Okay, this one works. Has anyone
[22:52] able to get it working on their laptops better than I have on the screen? Okay, we got some success in the room. So hopefully this will work as it goes along.
[23:08] Okay, looks like we are streaming. We're getting everything in.
[23:12] Could the agent go? Okay, agent is checking logs, debugging everything.
[23:19] So, if we just also look through some of the data here as the agent is working, the data that's actually being passed in for our agent here is all local just for
[23:28] our sakes of our purposes for our demo and our workshop that we're running today. But with the ability for you to run your agents within a container and
[23:35] infrastructure, you can start to see how things like your get metrics tool that are currently pulling from JSON can be easily moved to something like data dog
[23:42] or other production systems for your infrastructure from that perspective. So everything that you see here that is currently local can be something that's easily movable into infrastructure as well via cloud manage agents.
[24:04] Okay, let's all cross our fingers and see if this run works.
[24:17] Oh, there we go. Success. Okay, so the agent has come in. You can see here that if we scroll through all the tool calls, everything is persisted in the cloud.
[24:25] From a logs perspective, all of this will also be logged in the observability console. And then the agent has come back to us with the incident response.

### Capítulo 7: Session management features

[24:33] Here it says that this seems to be caused by a database pool exhaustion.
[24:38] Seems like a commit that someone added here from Alice to refactor the order summary builder introduced a query that
[24:46] then caused the pool resources to be exhausted. So it's looking and giving us the exact everything that went wrong from all the metrics they were able to
[24:54] call. It ruled out various other causes and then it's also giving us recommended actions to take. Another key component here in a lot of other incident response
[25:03] management agents that we built is actually giving the agent to actually go ahead and fix everything that it's been able to find. By giving the agent then
[25:11] access to something like claw code for instance. You can actually imagine this agent can then go into your codebase, suggest fixes, put up a PR, and
[25:19] essentially do everything that it needs to do to help you go from initial incident all the way to fixing the root cause. So again, here for demo purposes,
[25:27] we're stopping at just the agent giving us the recommended actions. But I want you all to imagine the possibilities of where this can go if we give our agent
[25:34] more tools, more ability to take actions, access to your codebase, ability to put up PRs, ability to fix incidents, so that you as a human
[25:42] developer can just become the oversight and watch over the agents as they take action and you no longer have to go through and do manual steps like
[25:50] actually following the agents instructions here to fix the root cause of the incident.
[25:55] So another key component of what we've built here on cloud manage agents is session persistence. So when I come in and hit hard refresh on the screen,
[26:04] we're seeing that the agent is listing the sessions and everything is retained from all the sessions that we just ran.
[26:11] We also have the previous sessions that we ran all retained in the cloud. Looks like this one actually came back to us as well. Um and the previous sessions
[26:18] where we just said hi everything is retained in the cloud and we didn't have to deal with things like database and deployment of our agent and moving it
[26:25] from our laptops to production everything is already maintained server side. We can also see the ability to delete sessions come in. So I've run
[26:33] that delete and now we have that um running the session here. Now we have that removed from our list here.
[26:41] Another thing that I want you to take a note of which we'll talk through a little bit in just a second is the states of the session. Here we can see that the sessions are now idle just now
[26:49] as they were running they were in a running state. We have the sessions managed by state here as part of that same durability and maintenance and
[26:57] reliability of the session. So when I come in and ask the agent something else like who are you? It's able to easily
[27:04] resume the session and execute as it goes along within that same session window. So state management here is really important to how manage agents works under the hood.
[27:15] All right.
[27:18] So now as if we just take a quick step back and look through everything we were able to accomplish. We started with an empty agent here just built on a couple
[27:26] of primitives on cloud manage agents. We then went and defined the agent definition, the persona, the capabilities. We gave the agent an
[27:34] environment. We gave the agent data and context to operate over.
[27:38] We then gave the agent sessions combining the agent definitions to an environment so the agent can think through which tools to call from an
[27:46] agent loop perspective and then it can actually call those tools and take action on our behalf. We then came in and stream the responses to the user
[27:53] into our logs implemented some local tools as well as the ability to delete sessions. And within this Streamllet app here, we saw how that actually affected
[28:02] from a front-end perspective how our agent was actually able to be presented to our users by adding all of these primitives together.

### Capítulo 8: Under the hood analysis

[28:10] So now let's go ahead and move back over to the slides to do a quick recap and talk through some of the lessons of what we learned about how cloud manage agents
[28:17] works under the hood. But hopefully for all of you who are able to actually build on your laptops, you all were able to just build a site reliability agent.
[28:25] So congrats to you all.
[28:27] But let's go ahead and dive in a little bit here into understanding what actually happened when we put all those pieces together. The first thing we saw
[28:35] is that we saw sessions speak and events and not responses in and tokens in um tokens out from a request response perspective like we see typical with
[28:43] things like message API or other APIs that we see with cloud manage agents.
[28:47] Instead of just having a request response, we actually have events appended to logs. Again, this is a huge portion of why Cloud Manage agents is so
[28:56] reliable and secure because events are coming through and just added in to an existing session logs so that it's easy to then resume a session and kick back
[29:04] off where you left off and it's easy to then come in and look at everything from a log perspective. This is also really important from a reliability perspective
[29:11] when we separate the hands from the brain of the agent that if a container goes down, we can just spin that container back up again and we don't
[29:18] have to restart the entire agent loop alongside that container.
[29:24] The next thing here is that we saw the ability to implement local tools and we implemented in our workshop these local
[29:31] tools defined in JSON and loading them in via our local files here. We were then actually able to see how with our cloud manage agents harness, the
[29:40] execution of the agent is completely separate from the agent loop. We defined everything that executed locally on our laptops and our scripts. Um, and our
[29:49] agent loop ran on the cloud inside of Anthropics managed infrastructure.
[29:53] Again, here especially with what we just released with bring your own compute and bring your own sandboxing. Here you can swap out where you want that agent to
[30:01] execute its tools in your own infrastructure or on anthropic managed infrastructure but within your own environments in your own containers as
[30:08] well as you spin them up. moving from things like loading our tools in from JSON into anywhere you want to have your
[30:15] tools run like a data dog client using the same wire protocol making it very easy to then go from initially building the agent for cloud manage agents to
[30:24] then actually producing it and deploying it on production ready infrastructure.
[30:31] Next thing we saw here as we thought about how our sessions are being streamed into our users and what we see from a front-end perspective is that we
[30:40] saw when our events were being able to be streamed to our users. These were in the forms of actually things we care about as a user. We saw events come in
[30:47] and we saw the agents ability to actually log everything to its observability console. And another key thing here is that as we think about how
[30:56] sessions are controlled in cloud manage agents, you can actually think about the state as being something very powerful when you can start to take action on behalf of events.
[31:05] What that means is that we saw a couple of key states for sessions in CMA or cloud manage agents. We went from idle to running rescheduling if the agent
[31:14] needs to retry anything or terminated if any of the sessions fail. And so the agent is able to restart from a reliability perspective, a resumability
[31:22] perspective, but also it can actually do some very powerful things. For instance, you can actually have a web hook run and
[31:29] when an event happens from a web hook, the agent receives that web hook in and can then do something like resume a session or kickstart a specific state
[31:37] based on external events. So again, this powerful form of having events and sessions be the core concepts of how Claude manage agents runs means that you
[31:46] can make it very very easy to compose your agent however you wanted to and have the agent listen for things that happen both internally and externally
[31:53] via web hooks to take actions or resume your agent as you desire.
[31:59] And lastly here something that we saw come through through the agent that we all built for the site reliability agent is that everything lives in the cloud
[32:07] from the agent loops perspective. The conversation is persisted when we hard refresh the page. We saw those same sessions were maintained and we saw that
[32:16] if we were able to let's say exit out of the agent and come back. We didn't have to manage anything from a database perspective or wire up where the agent
[32:24] is stored. We were just able to have all of that persisted in the cloud. Again making it very very easy to go to production ready agents.

### Capítulo 9: Advanced features and recap

[32:35] And lastly here I just want to talk you through we just built the very basic form of cloud manage agents. We saw what was possible with just the very very
[32:43] simple primitives that we all built with the basic level of what you can do with cloud manage agents. And already there we were able to have something that would usually take us a lot of time to spin up from a production perspective.
[32:53] All of compaction, caching, tool calling, all of that was handled for us there via cloud manage agents. And even if we wanted to go beyond that to make
[33:02] our agent much much more powerful, we could do things like add in skills, add in sub aents, add in memory, add in
[33:09] outcomes. These are all core components that we offer to developers out of the box from cloud manage agents. I'll just briefly talk you through a couple of the
[33:17] key components, but want to encourage everyone to check out our documentation, what's publicly available in cloud manage agents. Attend the session after
[33:25] this one on dreaming to dive in deeper onto these topics.
[33:29] Sub agents or multi- aents is a way for you to have an orchestrator agent um spin up context with other agents so that you can manage it from a context
[33:37] engineering perspective where sub agents can then handle tasks and have their own context windows and contribute back to the main agent making it much more powerful from a parallelization
[33:46] perspective as well as the ability for context management. Memory is something that's always very important as we're building agents. I hear a lot of questions about how you can build
[33:54] self-improving agents or agents that learn from user corrections, agents that start to remember user preferences.
[34:00] That's where we're offering memory and a dreaming service for cloud manage agents out of the box. What dreaming means for manage agents is that Claude can
[34:08] actually come in and also look through its own memory logs and determine what to keep and determine how it can actually start to memorize and manage
[34:15] context for its own memory. So it can actually be able to really accurately remember which parts of your user preferences matter and which part of
[34:23] user corrections you want to retain for future sessions you run on that same agent. Outcomes is another one of my favorites where for cloud manage agents.
[34:31] This means that you can actually define a rubric for your agent outcomes. So you can start to think of your agents tasks as something where you want the agent to
[34:38] reach a desired outcome instead of just executing calls and doing things on your behalf but not associating that to a result that you want. So with outcomes,
[34:47] you can define a rubric of exactly what you want the agent to produce and it'll figure out along the way which tool calls and what it needs to do to execute towards that final result.
[34:57] Bolts is something else that I hear come up a lot as of interest for cloud manage agents because managing user credentials is something that's very painful from an
[35:05] access management perspective. Making sure that your agents are secure and safe to run. So for vaults and cloud manage agents, there's actually an
[35:12] encryption that happens between where the credentials are stored on a separate endpoint and what the agent is actually able to access. So you can manage these
[35:20] credentials on a per user per session basis all very safely and securely. And this relies in large part due to that architecture that I described earlier of
[35:28] how the brains in the hands of the agent are separated so that credentials can be stored very securely in these vaults.
[35:34] This means that you don't have to set up your own sec secret stores or your own credential stores and you can just rely on the built-in capability here.
[35:42] There are a couple other things here that I won't have time to go through in depth. So again, encourage everyone to check them out in more detail. There are things like the ability to do web hooks
[35:49] and really make this agent run on external events, things like detailed and fine grain permission policies, the MCP servers that I mentioned where we
[35:57] just released new MCP server controls as well. And something that I also love just to briefly touch on is the console
[36:05] agent builder where we have built in a lot of capability and functionality into the default developer console where you can start to see a beautiful
[36:12] observability dashboard come through and other ways for you to define cloud manage agents right there on your consoles.
[36:20] So just as a quick recap to end us off here of what we were able to accomplish today. Hopefully everyone leaves here with a bit of a mental model about how
[36:27] manage agents actually works under the hood. And be proud of yourselves for everyone that was able to come in, build on your laptops, and actually ship a
[36:35] site reliability agent. So, you can all leave here being very happy with yourselves that you were able to come in and save future developers hours of time of being woken up at 3:00 a.m. or 2 a.m.
[36:44] in the morning and being able to handle incidents for them. And next, you also learned a little bit about where to go next for how you can really start to unlock the power that comes with manage
[36:52] agents and think about how your agents can become superpowered with all of these additional functionalities.
[36:59] So, that is where I'll end off today, but thank you all so much for coming. I'll be around on the side.
[37:04] [music and applause]
