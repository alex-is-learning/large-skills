# Back your vault with a private GitHub repo

Your vault is every note you have written. If a sync tool misbehaves, a file gets overwritten, or your laptop dies, you want more than a hope that Dropbox caught it. Git gives you a full history of every change, and GitHub gives you an off-site copy. This guide sets that up in one sitting, with your own Claude Code session doing the work.

You do not need to know git to do this. You are going to hand the steps to Claude and check the result.

## Why bother

- **Every change is tracked.** Delete a note by accident, or let Claude rewrite something badly — you can always get the old version back.
- **It is restorable.** The whole vault lives on GitHub as well as on your machine. Lose the laptop, clone the repo, you are back.
- **Claude can read the history.** When Claude is working in your vault, git gives it (and you) an audit trail of what changed, when, and in which session — useful when you want to know "did I write this, or did an agent?"

Keep the repo **private**. Notes are personal; there is no reason to make them public.

## The fast path

Open Claude Code in your vault folder and paste the block below. Fill in the two placeholders first: your GitHub username, and the path to your vault.

```
Set up git version control for my Obsidian-style vault. Do this:

1. Check whether `git` and the `gh` (GitHub CLI) command-line tools are
   installed. If either is missing, install it with Homebrew
   (`brew install git gh`).

2. Check whether I'm already logged into GitHub via `gh auth status`. If
   not, tell me to run `gh auth login` myself in the terminal (this step
   is interactive — it opens a browser to authenticate — so don't try to
   do it for me) and wait until I confirm it's done.

3. Run `git init` inside my vault folder at <PATH-TO-YOUR-VAULT>.

4. Create a sensible `.gitignore` for an Obsidian-style vault, including
   at least:
   - `.obsidian/workspace*`
   - `.DS_Store`
   - `.trash/`

5. Stage everything and make an initial commit with a plain message like
   "Initial commit".

6. Create the GitHub repo and push, using:
   gh repo create <YOUR-GITHUB-USERNAME>/vault --private --source . --push

Talk me through each step as you go, and stop if anything looks like it
will overwrite or delete existing notes.
```

Replace `<PATH-TO-YOUR-VAULT>` and `<YOUR-GITHUB-USERNAME>` before sending. Claude will do the rest, pausing at the `gh auth login` step for you — that one has to be interactive because it opens a browser for you to sign in.

If you already have a GitHub account and are already logged in via `gh`, steps 1–2 will just confirm that and move on.

## The habit: commit and push automatically

A one-off backup is not enough — you want this to happen every time you use Claude in the vault, without having to ask. Add this line to your global `CLAUDE.md` (the instructions file Claude reads at the start of every session — see the companion guide, `claude-md-starter.md`, if you do not have one yet):

```
At the end of any work session that changed files in a repo, commit and push without being asked. Backup is the point — don't leave work sitting uncommitted.
```

With that in place, Claude will quietly commit and push your vault changes at the end of each session, so the GitHub copy never drifts far behind your real one.

## Check it worked

Go to `github.com/<YOUR-GITHUB-USERNAME>/vault` in a browser. You should see your files listed, and the repo should be marked **Private** just under the repo name at the top of the page.
