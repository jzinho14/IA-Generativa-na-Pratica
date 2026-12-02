# Introducing the Agents API

- ID: V13
- Link: https://www.youtube.com/watch?v=2YHa1vhnmK0
- Canal: OpenAI
- Publicado em: 2026-09-10
- Duração: 2 min

## Descrição

The Agents API brings a hosted version of the Codex harness to your applications. See how to build an agent that investigates production incidents, connects to tools through MCP, follows a runbook, and delivers a shareable report with evidence and suggested next steps.

Learn more: https://developers.openai.com/api/docs/guides/agents-api/overview

## Transcrição

[0:00] Getting a long-running agent into production takes a lot of work, even with a capable model.
[0:04] You need to connect tools, track progress, manage context, and secure and maintain the infrastructure around it.
[0:11] Today, we're launching the Agents API to handle that infrastructure for you.
[0:15] The Agents API brings a hosted version of the Codex harness to your applications.
[0:20] OpenAI handles orchestration, sessions, and context management so that you can stay focused on building. Let's look at an example.
[0:28] Suppose we want to build an agent that helps investigate incidents in our production stack.
[0:32] It would need access to observability data and recent code changes, along with our team's instructions for how to handle an outage.
[0:40] We can connect all of our necessary tools through MCPs and give the agent our investigation runbook via a skill.
[0:47] You control the agent's execution environment and the tools it has access to.
[0:51] That includes connecting a sandbox, whether it's through OpenAI, a third-party provider, or using your own infrastructure.
[0:58] In a situation like this, we'd also be working through a ton of logs, likely more than we could fit in the model's context window.
[1:06] With programmatic tool calling, the agent can process those logs and filter the results in code, meaning fewer tokens spent passing
[1:14] around raw data and more spent on the information the agent needs.
[1:18] For the largest tasks, independent work can be delegated via multi-agent orchestration.
[1:23] In this case, we might want one sub-agent to examine recent changes, another to check telemetry, and then have the lead agent unify their findings.
[1:32] But even in a single agent session, long-running context windows still work really well with compaction.
[1:38] It gives the model a summary of all prior work completed so the agent can continue its investigation.
[1:44] Once the work is complete, the findings should be served as a report that the on-call team can review, a likely root cause, the supporting
[1:52] evidence, and suggested next steps bundled into a single shareable file. And there we have it.
[1:57] With the Agents API, we were able to drive an entire workflow without building or maintaining any of our own agent infrastructure.
[2:05] Infrastructure that will continue to get better alongside new models and new capabilities.
[2:10] We're excited to bring you an ever-improving harness behind one API. Happy building.
