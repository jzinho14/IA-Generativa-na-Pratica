# Introducing Agent Plugins

- ID: V19
- Link: https://www.youtube.com/watch?v=UaeWJK_vv-Y
- Canal: OpenAI
- Publicado em: 2026-08-06
- Duração: 2 min

## Descrição

Introducing Agent Plugins, an open standard developed in collaboration with partners across the AI ecosystem.

Bundle Agent Skills and supported MCP server configurations into plugins you can use across ChatGPT, Codex, Cursor, GitHub Copilot, Kiro, and VS Code.

Get started: https://agent-plugins.org

Chapters:
00:00 Why agent packaging needs a standard
00:20 Introducing Agent Plugins
00:39 Package structure, skills, and MCP servers
01:03 Portable across products
01:19 Scope and getting started

## Transcrição

### Capítulo 1: Why agent packaging needs a standard

[0:03] Skills and MCP servers are making agents more capable, and plugins give developers a way to package those capabilities so they can be shared and reused.
[0:12] But today, every agent product expects a different manifest, folder structure, and setup process.
[0:18] That's why contributors from AWS, Cursor, GitHub, Microsoft, OpenAI, and Vercel came together to create

### Capítulo 2: Introducing Agent Plugins

[0:26] Agent Plugins, an open, vendor-neutral way to package extensions for agents.
[0:32] One format for people building plugins, and one predictable way for agent tools to find them. At its simplest, an agent plugin is just a folder,

### Capítulo 3: Package structure, skills, and MCP servers

[0:40] with a manifest called plugin.json at the root. This first release focuses on two things developers already use,
[0:48] agent skills for reusable instructions and workflows, and MCP servers, which connect agents to tools and data. You can put these resources in the
[0:56] standard locations, and the same package is much easier to support across different products.
[1:01] For plugin authors, the payoff is less platform-specific glue and one version format to build against. Agent products can support

### Capítulo 4: Portable across products

[1:09] skills, MCPs, or both, and extend the format without changing its portable core. This spec standardizes
[1:17] packaging and discovery, not marketplaces, permissions, or runtimes. Agent Plugins is open and ready to build with. Package your

### Capítulo 5: Scope and getting started

[1:25] capability, add support in your product, and go check it out yourself. Get started at agentplugins.org.
