# Project READMEs

A visitor's next click after the profile. Do at most two in one session, after the profile is done. Each is its own branch and its own approval.

1. **Clone it, read it, run it.** Read the code and each command before you run it. Ask the person first if one installs system software, needs a key or password, sends data somewhere or deletes files. Otherwise follow the current README as a stranger would. Note every command that fails, every feature that is missing, the real package name, version and licence.
2. **Ask** what the code cannot tell: who uses it, what is unfinished, why it exists.
3. **Write** in this order, and skip what does not apply:
   - Name, and one line on what it does and for whom.
   - An image or real output that proves it, in the profile's visual world but quieter.
   - The shortest path to a first result: install, one command, what they will see.
   - What it does, short. What it does not do yet, honestly.
   - More usage, configuration, development. Long parts go in `docs/` or `<details>`.
   - Contributing, licence, who made it.
4. **Keep** badges for things that are checked automatically (tests, version, licence), existing useful docs, and other people's credits.
5. **Test every command** in the new README from a fresh clone, and paste the output you really got. If something could not be run, tell the person which.

Package pages such as npm and PyPI show the README of the last release and need full image addresses. Tell the person if that matters.

Change the README and its images only. If you find a bug, report it and leave the code alone.

Run `check.py` on the repo, preview it with `preview.py page`, and get a yes. If others contribute to the repo, open a pull request instead of pushing to its default branch.
