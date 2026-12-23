<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="The words YOUR NAME redrawn in four completely different ways">
</picture>

# GitHub Profile Studio

**A skill that gives your GitHub profile a signature nobody else could have.** It looks at what you really build, asks you a few sharp questions, and draws three animated ideas from your own story. You pick one, and it builds the page around it.

```bash
npx skills add abdelali-01/github-profile-studio
```

Then tell your agent:

> Make my GitHub profile look premium. My username is ...

[Examples](#what-comes-out) · [How it works](#how-it-works) · [Install](#install) · [Questions](#questions) · [All ideas, drawn](docs/examples.md) · [Under the hood](docs/how-it-works.md)

## What comes out

No templates and no style menu. The idea and the name are the same drawing, so it only works for one person.

### Abdelali, AI and software builder

<a href="https://github.com/abdelali-01">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/abdelali-dark.svg">
  <img src="assets/abdelali-light.svg" width="100%" alt="Abdelali, with a branch line running through the letters: AliOS, Showroom213 and Nutio">
</picture>
</a>

Products grow out of his name as branches of one Git line. This is a real, live profile, and the one this skill grew out of: it was made first, and the way it was made became the skill. [See the whole page](https://github.com/abdelali-01).

### Seun, backend engineer

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/seun-tone-dark.svg">
  <img src="assets/seun-tone-light.svg" width="100%" alt="Seun Adébáyọ̀, each syllable set on the high, middle or low line its accent writes">
</picture>

In Yoruba, accents are pitch. Each syllable rises or falls to the line its accent writes, and the same three lines become debit, zero and credit further down the page.

### Inés, student looking for an internship

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ines-bus-dark.svg">
  <img src="assets/ines-bus-light.svg" width="100%" alt="Inés Duarte as the windows of an orange bendy bus, the accent riding on the roof">
</picture>

Her best project predicts how late a bus will be, and she loves buses. So her name is one, and the next stop is the internship.

### Salma, design engineer

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/salma-kashida-dark.svg">
  <img src="assets/salma-kashida-light.svg" width="100%" alt="Salma El Idrissi in Arabic, with the joins between letters stretched wide enough to carry the Latin name">
</picture>

Arabic fills a line by stretching the join between two letters. Her Arabic name stretches until it can carry the Latin one.

*Seun, Inés and Salma are made-up people, used to test the skill from the first question to the last commit. [See all nine ideas they were offered, and their finished pages](docs/examples.md).*

## How it works

You decide at every step that matters.

| | Step | You |
|---|---|---|
| 1 | **Looks** at your public profile, repos and code | |
| 2 | **Asks** what it could not find: your role, your goal, what you did in each project, what must stay private | Answer |
| 3 | **Draws** three animated signatures from three different sides of you | Pick one, ask for new ones, or say "I like them all" |
| 4 | **Builds** the whole page and shows it in dark, light and on a phone | Approve |
| 5 | **Publishes** from your private commit address, through a test branch when the repo already exists | |
| 6 | **Prepares** your bio, links, pins, repo descriptions and topics as a before and after table | Approve |
| 7 | **Rewrites** the README of one or two projects, after running the code | Approve |

Steps 6 and 7 are optional. So is a contribution graph that spells your name and updates itself every day.

### Profile or project READMEs? Both

- **Your profile:** "Make my GitHub look good. I'm ..."
- **One project only:** "The README of my repo ... is embarrassing. Fix it." It skips the signatures, runs the project the way a stranger would, and writes only what is true. Your code is not touched.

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

Python 3.10 or newer, and git. On the first run it checks for five Python packages and a browser for previews, tells you what each is for, and asks before installing anything.

It was built and tested with Claude Code. It is plain Markdown and Python, so other agents that read skills can run it too, but I have not tested them.

## Questions

**Will it publish something without asking me?**<br>
It is told to stop and wait for your yes at every step above, separately for the page, the settings and each project. Your agent's own permission prompts still apply.

**Does it need my password or a token?**<br>
No. It uses the git login already on your computer. Without one, it gives you the files to upload yourself.

**What leaves my computer?**<br>
The skill reads your public GitHub pages, and pushes what you approved. It has no tracking. The agent you run it in, and the skills CLI, have their own rules.

**I have almost nothing on GitHub. Is it worth it?**<br>
Yes, a short honest page beats an empty one. Inés had two projects and a tutorial.

**Can I change a word in the drawing later?**<br>
Yes. The drawing sources stay in a folder on your computer. Keep it, and ask your agent to edit it.

**Are there stats cards or badges from other services?**<br>
No. Every image lives in your own repo, so nothing breaks when a service goes down.

## Contributing

Found a name it draws badly, or a step where it guesses instead of asking? [Open an issue](https://github.com/abdelali-01/github-profile-studio/issues). For a change to the instructions, show what the agent did before and after it.

## Licence

[MIT](LICENSE) for the code and text. The six bundled fonts are under the SIL Open Font License, with each licence next to its font. What the skill makes for you is yours.

Made by [Abdelali](https://github.com/abdelali-01).
