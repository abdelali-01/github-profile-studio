<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/before-after-dark.svg">
  <img src="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/before-after-light.svg" width="100%" alt="Four GitHub profiles changing from before to after: Abdelali, Inés, Salma and Seun">
</picture>

# GitHub Profile Studio

**A skill for your AI agent that rebuilds your whole GitHub, not just the header.** It studies your code, asks you who you are and who you want to reach, then designs the page, shows your projects like products, and rewrites everything around them.

```bash
npx skills add abdelali-01/github-profile-studio
```

> Make my GitHub profile look premium. My username is ...

## What it changes

| | Before | After |
|---|---|---|
| **Profile page** | Greeting, badges, stats cards | A designed page: headline, links, projects, dark and light |
| **Your name** | Plain text | An animated signature drawn from your own story |
| **Projects** | A list of links | Product shots, what each one does, and your part in it |
| **Bio and links** | "Always learning!" | What you do, for whom, and what you are looking for |
| **Pinned repos** | Forks and dotfiles | Your best work, in the right order |
| **Repo descriptions and topics** | Empty | One clear line, and topics people search for |
| **Project READMEs** | "final project" | What it is and how to run it, with commands you tried |
| **Contribution graph** | Green squares | Spells your name, if you want it |

You choose which of these you want.

## Real profile: Abdelali

<a href="docs/examples.md">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/abdelali-dark.webp">
  <img src="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/abdelali-light.webp" width="100%" alt="Before and after. Abdelali: from a page of badges and a stats card to an animated name, a headline, a large AliOS product shot and two framed projects">
</picture>
</a>

This one is live: **[see it on GitHub](https://github.com/abdelali-01)**. It was made first, and the way it was made became this skill.

**Bio before:** Full-Stack Web Developer. Passionate about scalable systems, clean architecture, and backend engineering. Currently preparing for a Software Engineer career.<br>
**Bio after:** AI & software builder. I made AliOS, the open-source workspace for freelancers.

## Three more, for very different people

*Inés, Salma and Seun are made up, and so are their products. Their pages are samples, designed with the skill's drawing tools and page rules. All pages here are redrawn from their files, they are not GitHub screenshots. Click one to see it whole.*

### Inés, a student with almost nothing on GitHub

<a href="docs/examples.md">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/ines-dark.webp">
  <img src="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/ines-light.webp" width="100%" alt="Before and after. Inés: from an empty profile to a departure board, a headline, bus-eta shown on two phones, and her next stop">
</picture>
</a>

**Pins:** none → bus-eta, algorithms-2025<br>
**bus-eta description:** empty → "Predicts how late a bus in Porto will be, from the hour and the rain. Course project, simple public version."

### Salma, a design engineer

<a href="docs/examples.md">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/salma-dark.webp">
  <img src="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/salma-light.webp" width="100%" alt="Before and after. Salma: from a greeting and a stats card to her Arabic and Latin name, a product shot of tinta and two framed projects">
</picture>
</a>

**Bio:** "UI Designer 🎨 | Freelancer" → "Design engineer. I design interfaces, write the frontend, and make open source tools for colour (tinta) and pattern (zellij-svg)."<br>
**tinta description:** "color tokens" → "Turn one hex colour into an 11-step scale of CSS variables, from the command line."

### Seun, a backend engineer looking for a senior role

<a href="docs/examples.md">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/seun-dark.webp">
  <img src="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/seun-light.webp" width="100%" alt="Before and after. Seun: from a greeting and badges to his name set on the tones of its accents, a ledger next to the code it refuses, and two framed projects">
</picture>
</a>

**Bio:** "Java Developer @ Kestrel Bank. Coffee lover. Always learning!" → "Backend engineer, ledgers and payments. Go and Postgres. Created ledgerline. Open to staff roles, remote."<br>
**Pins:** dotfiles, spring-petclinic, ledgerline, pgtail → ledgerline, pgtail

## Project READMEs too

<a href="docs/examples.md">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/project-ledgerline-dark.webp">
  <img src="https://raw.githubusercontent.com/abdelali-01/github-profile-studio/media/assets/project-ledgerline-light.webp" width="100%" alt="Before and after of the README of ledgerline: from three lines to a product shot, install, a working example and its limits">
</picture>
</a>

The old install command pointed to a package that does not exist. The skill compares the README with the code, then gives you a short list of commands to try before it writes. You can ask for this alone:

> The README of my repo ... is embarrassing. Fix it.

## How it works

You decide at every step that matters.

| | Step | You |
|---|---|---|
| 1 | **Looks** at your public profile, repos and code | |
| 2 | **Asks** what it could not find: your role, your goal, what you did in each project, what must stay private | Answer |
| 3 | **Draws** three animated signatures from three different sides of you | Pick one, ask for new ones, or say "I like them all" |
| 4 | **Builds** the whole page and shows it in dark, light and on a phone | Approve |
| 5 | **Publishes** from your private commit address, through a test branch when the repo already exists | |
| 6 | **Prepares** your bio, links, pins, repo descriptions and topics as a before and after table | Paste what you like |
| 7 | **Rewrites** the README of one or two projects, from the code and the commands you tried | Try the commands, approve |

Steps 6 and 7 are optional. So is a contribution graph that spells your name. [GitHub can redraw it every day](docs/how-it-works.md#the-daily-graph).

## Install

### Any agent, with the skills CLI

Needs [Node.js](https://nodejs.org). Works on Windows, macOS and Linux.

```bash
# choose the agent and place yourself
npx skills add abdelali-01/github-profile-studio

# Claude Code, for all your projects, no questions
npx skills add abdelali-01/github-profile-studio -g -a claude-code -y
```

### Claude Code, as a plugin

```
/plugin marketplace add abdelali-01/github-profile-studio
/plugin install github-profile-studio@github-profile-studio
```

### By hand

Copy the folder [`skills/github-profile-studio`](skills/github-profile-studio) into your agent's skills folder. For Claude Code that is `.claude/skills/` in your home folder.

### What it needs

Python 3.11 or newer, git, and Chrome or Edge for the previews. On the first run it checks for five Python packages, tells you what each is for, and asks before installing them in a folder of their own.

It was built and tested with Claude Code. It is plain Markdown and Python, so other agents that read skills can run it too, but I have not tested them.

## Questions

**Will it publish something without asking me?**<br>
It is told to stop and wait for your yes before it publishes, separately for the page and each project. Your profile settings are yours to change: it only writes the table. Your agent's own permission prompts still apply.

**Does it need my password or a token?**<br>
No. It uses the git login already on your computer. Without one, it gives you the files to upload yourself.

**Does it run my code?**<br>
No. It reads it. When a project has to be run, you run it and paste what you saw.

**What leaves my computer?**<br>
The skill reads your public GitHub pages, and pushes what you approved. Its audit asks github.com and api.github.com, and never opens the links it finds. It has no tracking. The agent you run it in, and the skills CLI, have their own rules.

**I have almost nothing on GitHub. Is it worth it?**<br>
Yes, a short honest page beats an empty one. Inés, above, starts from exactly that.

**Can I change a word in the drawing later?**<br>
Yes. The drawing sources stay in a folder on your computer. Keep it, and ask your agent to edit it.

**Are there stats cards or badges from other services?**<br>
No. Every image lives in your own repo, so nothing breaks when a service goes down. [More on how it works](docs/how-it-works.md).

## Contributing

Found a name it draws badly, or a step where it guesses instead of asking? [Open an issue](https://github.com/abdelali-01/github-profile-studio/issues). For a change to the instructions, show what the agent did before and after it.

## Licence

[MIT](LICENSE) for the code and text. The six bundled fonts are under the SIL Open Font License, with each licence next to its font. What the skill makes for you is yours.

Made by [Abdelali](https://github.com/abdelali-01).
