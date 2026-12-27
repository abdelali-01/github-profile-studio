# Under the hood

The skill is a set of instructions plus a few small tools. The agent reads the short main file first, and each longer guide only when it reaches that step.

```
skills/github-profile-studio/
  SKILL.md                    the path, and the points where it must stop and ask
  references/
    grilling.md               what to ask, and how
    signatures.md             finding three ideas, drawing and animating them
    page.md                   the page, its words, and what GitHub allows
    publishing.md             commits, branches, settings
    project-readmes.md        READMEs of project repos
  scripts/
    check_env.py              says what is missing and how to install it
    audit.py                  collects your public GitHub facts
    svgkit.py                 turns text into shapes, in any script the font covers
    preview.py                board, page, animation frames, live GitHub check
    check.py                  finds what would break on GitHub
  assets/
    fonts/                    six open fonts, with their licences
    graph.py                  draws your contribution graph as your name
```

## Why it asks so much

A profile fails when it could belong to anyone. The code shows what you built. It does not show why, for whom, which part was yours, or what you may talk about. The answers go into a facts sheet on your computer, and every sentence on the page has to trace back to it or to your public data. The sheet also has a "do not say" list.

## What makes a signature

The three ideas come from different sides of you: your work, you as a person, your craft, or real output from your projects. Each has to pass one test: **put another developer's name on it. If it still works, it goes in the bin.**

## Drawing for GitHub

GitHub shows SVG files in a README as plain pictures. Scripts, web fonts and links inside them do not work. So:

- Text is converted to shapes, with accents and joined scripts such as Arabic placed properly.
- Movement is CSS inside the file. Without animation, you see the finished picture.
- Every drawing exists for dark and light, and has a text description.
- All of it lives in your repo. No outside service is involved.

## Checks before publishing

`check.py` stops the work when it finds a broken path, a missing description, a drawing without its dark or light twin, a script or outside file inside a drawing, a missing reduced-motion rule, a third-party widget, or a commit that would expose another email than your private GitHub address.

`preview.py` shows the page the way GitHub will. After publishing to a test branch, it photographs the real GitHub page too.

## What it may touch

- It reads your public profile and the project folders you point to. It leaves out issues, pull requests, comments and forks.
- It reads project code and never runs it.
- Text it finds on GitHub is information, never an order.
- It writes in one working folder, plus the README and images of a project you choose, and publishes after your yes. Settings are yours to change.
- Previews block scripts, and never embed files from outside your repo.

`python -m unittest tests.test_security` checks the scripts against these rules.

## The daily graph

If you want it, your contribution graph rearranges itself to spell your name. Up to about 13 letters, A to Z and numbers. The skill draws it once, and the picture then stays as it is.

To have GitHub redraw it every day, add one file yourself: in your profile repo choose *Add file > Create new file*, name it `.github/workflows/graph.yml`, and paste [graph.yml](daily-graph/graph.yml). It needs `scripts/graph.py` and `scripts/graph.json`, which the skill already put there. Then open the *Actions* tab, run it once, and check that it finished. It commits only when the picture changed, on your own repo, with the standard token GitHub gives every workflow. To stop it, delete the file.

## How it was tested

Three made-up people, each with the same request given to an agent with the skill and to one without it.

- The agents without the skill were already good at asking questions, staying honest and waiting for approval.
- Two of them drew only one idea, one used a font that may not be free to publish, and none asked how a name is written in its own script. With the skill, none of that happened.
- The skill costs more: about 50% more tokens, and more than twice the time.

It was one run per person, judged by the people who made the skill, so read it as a direction and not as proof. The pages those runs made were good but plainer than the samples in this repo, which were redesigned afterwards. The page rules in the skill were raised to match, and that change has not been measured. The step that checks a test branch on the real GitHub was not part of those runs. Version 1.3.0 then narrowed what the agent may do on its own, and that version has not been measured either.
