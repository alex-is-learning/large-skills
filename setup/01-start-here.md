# Start here: Claude Code, without a terminal

Claude Code is the version of Claude that can read and change files on your own computer, run things, and work through a job on its own rather than answering one question at a time. For a long time it was a command-line tool, which put it out of reach of most people who would benefit from it.

It is not any more. The Claude desktop app now includes Claude Code. You do not need to install a terminal tool, and you do not need to know what Node.js is.

## Why bother

- **It can see your actual work.** Chat can only see what you paste in. Claude Code reads the folder you point it at — the contracts, the call notes, the spreadsheet — and answers from that.
- **It finishes things.** Chat gives you a reply. Claude Code will work through twenty steps, check its own output, and come back when it is done. That is a different kind of tool, not a faster one.
- **It stops being a conversation you have to steer.** Once your standing instructions are in place, most of what you send it is one paragraph and no follow-ups.

## What you need

- A Mac (this guide is Mac-specific; Claude Code works on Windows and Linux too, but the details below differ).
- A **Pro, Max, Team or Enterprise** Claude plan. The free plan does not include Claude Code. This catches people out — you can be signed into Claude on the free plan, see the Code tab, and hit an upgrade prompt.
- The desktop app from [claude.com/download](https://claude.com/download), not the browser.

## The three tabs

Open the app. You have three surfaces, and knowing which is which saves a lot of confusion:

- **Chat** — the one you already know. Nothing on your computer can change. Good for thinking out loud.
- **Code** — Claude working on a folder on your machine. It reads files, writes files, runs commands. This is the one this kit is about.
- **Cowork** — Claude working on its own in a sandboxed virtual machine while you do something else. Useful later; ignore it for now. (It needs virtualisation support and takes up disk space, so if it complains on first open, leave it alone rather than debugging it.)

## Your first session

1. Make a folder for Claude to work in. Do not start with your whole home folder or your Desktop — pick one project, or make a new empty folder called `claude-test`.
2. In the app, go to the **Code** tab and open that folder. It will ask whether you trust the folder. Trusting a folder means Claude may read and change anything inside it, so answer this with the folder in mind, not the question.
3. Ask it something that requires actually looking:

```
Read every file in this folder and tell me, in five bullets, what
this project is and what state it is in. Do not change anything.
```

4. Then ask it to make something small, and **read the diff it shows you before accepting it.** The diff — the side-by-side of what changed — is the whole safety mechanism. Rubber-stamping diffs is the one habit that turns this from useful to dangerous.

## The habit that actually matters

The difference between people who get a lot out of this and people who get a little is not technical. It is whether you hand over a **job** or a **step**.

A step: *"Add a heading to that document."*

A job: *"Go through the six call transcripts in this folder, pull out every commitment I made, group them by client, and write me one file listing which are done and which are outstanding. Tell me what you had to guess."*

The second one takes Claude ten minutes and takes you ten seconds to write. The first one takes Claude four seconds and takes you all afternoon, one step at a time. Most people spend their first fortnight writing steps.

A job is worth writing when you can say what "done" looks like. If you can finish the sentence *"this is finished when…"*, hand it over whole.

## Check it worked

Ask Claude, in the Code tab, with a folder open:

```
What folder are you working in, and list the files you can see.
```

If it names your folder and lists real files, you are set up. If it says it cannot see any files, you are in the Chat tab.

## Next

[Standing instructions](02-standing-instructions.md) — the one file that stops you repeating yourself. Do this before anything else; it is the highest-leverage thing on the list.
