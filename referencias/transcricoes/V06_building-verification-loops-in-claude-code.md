# Building verification loops in Claude Code

- ID: V06
- Link: https://www.youtube.com/watch?v=mQZB0l-rhxE
- Canal: Claude
- Publicado em: 2026-09-25
- Duração: 3 min

## Descrição

Claude Code already runs your tests, type checks, and linters. This video shows how to give it more ways to verify its own work, so it gets further on its own and needs fewer rounds of back and forth.

Learn more:
https://code.claude.com/docs/en/skills#run-and-verify-your-app

https://code.claude.com/docs/en/best-practices#give-claude-a-way-to-verify-its-work

Chapters
0:00 Hand off your manual checks
1:01 Codify your checks
1:49 The verification loop

## Transcrição

### Capítulo 1: Hand off your manual checks

[0:00] For every prompt you send, Claude Code runs a loop. It gathers context, takes action, verifies its work, and responds.
[0:08] Today, part of that verify step is you in the browser, clicking around, watching the console, then telling Claude what to fix.
[0:17] But that part doesn't always have to be you. Claude is already good at checking its work against what's in your codebase.
[0:24] It runs your tests, type checks, and linters, and fixes what they catch. But passing all of those doesn't prove the change does what you meant.
[0:33] What proves it is the check you do by hand afterwards. On a web app, you might open the page, click around and watch the console.
[0:42] On a back end, you might call an endpoint and read the response. On a mobile app, you tap through the screens in a simulator.
[0:49] If you codify those steps in your project, Claude can run them itself using tools like a browser, the terminal, and an iOS simulator.
[0:58] When something's wrong, it can fix it and run them again.

### Capítulo 2: Codify your checks

[1:01] A good place to start is the verify skill that comes with Claude Code. The first time you use it, it runs your app and checks your change in the app itself.
[1:10] Then it saves the steps that worked as a skill in your project.
[1:15] Now, you should treat the generated skill as a starting point and extend what Claude checks.
[1:20] For example, on a web app, one thing that I always look for is layout shift, where parts of the page jump as content loads.
[1:28] You can codify that as a performance trace through Google Chrome's DevTools MCP, which measures layout shift as one of the Core Web Vitals.
[1:37] In this skill, you can say when Claude should run it, what to do when a check fails, and what proves each check passed.
[1:44] The more measurable a check is, the easier it is for Claude to tell whether it's passed or not. Let's try the verify skill we just created.

### Capítulo 3: The verification loop

[1:53] I will ask Claude to add a Like button to a page I've been working on, which also has some layout shift I haven't yet fixed. Claude will make the edit, and because it's a UI change, it will run the skill on its own.
[2:06] It starts the dev server, opens the page, clicks the Like button, and takes a screenshot to prove that it works.
[2:14] Then it runs the performance trace, which finds layout shift. Claude fixes it and runs the checks again, and this time they pass.
[2:23] What I get back is a working Like button, a page that no longer jumps on load, and the screenshots and scores to prove it.
[2:30] Claude runs that verification loop itself without me having to point anything out.
[2:35] Alright, hopefully that gives you the idea. The more Claude can verify its own work, the further it gets on its own.
[2:43] The result is better, and it takes fewer rounds of back and forth to get there.
[2:47] So whenever you catch yourself checking something by hand and telling Claude what to fix, ask whether there's something Claude can measure its work against.
[2:56] That could be a performance budget, an accessibility checklist, or your design system's rules. Then codify it, so that the next time it's part of Claude's verification loop.
