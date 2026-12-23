# Publishing

## Before the first commit

Commits are public forever, author email included. Set the private address in the clone **before** committing:

```
git config --local user.name "Their Name"
git config --local user.email COMMIT_EMAIL      # printed by audit.py
```

`check.py --email COMMIT_EMAIL` confirms it, and also looks at commits that are not pushed yet. If a wrong email was already committed locally, amend it before pushing.

If the repo `LOGIN/LOGIN` does not exist, creating it is a new public thing on their account: get a yes. It must be public and have exactly their login as its name.

**The old README stays readable in the repo's history.** If it held something they now want gone (a work email, an employer under NDA, a phone number), tell them. Rewriting public history is their decision, never a side effect.

## Try it on a branch

The local preview is close to GitHub, not equal to it. So:

1. Commit on a branch such as `new-profile` and push it. Test access first with `git push --dry-run`.
2. `python scripts/preview.py live https://github.com/LOGIN/LOGIN/blob/new-profile/README.md --out work/live` and look at all three pictures.
3. Fix what differs, then merge to the **default branch from the audit** (it may be `master`), push, and delete the branch.
4. Run `live` again on `https://github.com/LOGIN`. Images can stay cached for a few minutes.

A brand-new repo has no branch to compare with: push to the default branch, check right away and fix forward. If the remote is not on github.com, skip the `live` checks and say they were not done.

**No push access from here?** Ask them to sign in to git (`gh auth login` or their credential manager). If they prefer, they can drag the contents of `repo/` into "Add file > Upload files" on GitHub. Never ask for a password or token in the chat.

**Workflow files** need a login with the `workflow` permission. If the push is refused for that reason, push the rest first, then let them paste the file on GitHub.

After adding the live graph, open the first run in the Actions tab and check that it succeeded and the image changed.

## Settings

Write `work/settings.md` as a before/after table and get a yes for each group:

- **Profile:** name, bio (160 characters at most, says the same as the page), website, social links, company, location. Leave pronouns and public email alone unless they bring them up.
- **Pins:** up to six, best first. Drop forks, tutorials and old experiments. Prefer three good ones.
- **Featured repos:** a one-line description that says what it does, 3 to 6 topics, the website link.

Apply them with whatever the session has: the person's signed-in browser, or `gh repo edit OWNER/REPO --description ... --homepage ... --add-topic ...` for repos. Otherwise give them the table to paste, with where each field is: *Settings > Public profile*, *Customize your pins* on the profile, and the gear next to *About* on a repo. Read the public profile again afterwards to confirm.

Never delete, archive or make a repo private. If one should go, say so and let them do it.
