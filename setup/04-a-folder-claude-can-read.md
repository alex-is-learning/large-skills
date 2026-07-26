# A folder Claude can read

This is the step that changes what Claude can answer.

Everything else on the tier 1 list makes Claude easier to talk to. This one gives it something to talk about: your actual contracts, call notes, invoices, decisions, half-finished thinking. Once that exists, "what did we agree with that client about pricing?" becomes a question with an answer instead of a search through your inbox.

## Why bother

- **It ends the paste-in tax.** No more hunting for the document, copying the relevant bit, and pasting it into a chat window before you can ask anything.
- **It survives the conversation.** Chats end. A folder does not. Six months of decisions in files is worth more than six months of chat history, because the files can be read by every future session.
- **It works across sessions.** This is what makes it possible to have several jobs running at once without holding it all in your head — each one reads what it needs from disk.

## What it is, concretely

A folder of plain text files. Markdown (`.md`) is the usual choice because it is readable by anything and will still open in thirty years. Organise it in whatever way matches how you think — by client, by project, by month, it does not much matter.

If you already use Obsidian, that vault is exactly this and you are done. If you use Notion or Google Docs, those work too, but they need a connector ([tier 2](05-connectors.md)) rather than being read directly, and the experience is worse — slower, and Claude cannot see everything at once. A local folder is the better substrate if you have a choice.

**Do not build it by hand.** A knowledge base you have to maintain manually dies within a month. The ones that survive run on exhaust: transcripts that file themselves, notes written as a side effect of work that was happening anyway. Start with what you already have — export your notes app, drop your call transcripts in — and let it accrue.

## Set it up

1. Make the folder, or point at an existing one.
2. **Back it up with git** before you let Claude write to it. Twenty minutes, and it means every change is reversible and you can always see what an agent changed versus what you wrote. The recipe is in this repo: **[`../guides/vault-git-setup.md`](../guides/vault-git-setup.md)**. Do this first, not later.
3. Write a short `CLAUDE.md` **inside the folder** describing what is in it and where new things should go. Something like:

```
This folder is my working knowledge base.

- clients/     one folder per client: contracts, call notes, invoices
- projects/    one folder per active project
- decisions/   dated notes about things I decided and why
- inbox/       unsorted; anything here needs filing

When you write a note, file it in the right folder at the time you
create it. Never leave it in inbox/ and never make a new top-level
folder without telling me.
```

That last paragraph does more work than it looks like it does. Without it, files get dumped wherever, and within a fortnight the folder is a landfill that nothing can find anything in.

## The habit

Add a line to your global standing instructions:

```
When a piece of work produces something worth keeping — a decision,
research, a new document — file it into my knowledge base in the same
session, without being asked, and tell me the path where you put it.
```

That is what turns the folder from a thing you feed into a thing that fills itself.

## Check it worked

Put three files in the folder that contain something only you would know. Start a session there and ask:

```
Read everything in this folder and answer: what am I currently
working on, and what is the oldest unresolved thing in here?
```

If it answers from your actual contents rather than in generalities, this is working.

## Next

That is tier 1. Use it for two to four weeks before adding anything. If you find yourself reaching for it daily, go on to [connectors](05-connectors.md). If you do not, adding more tools will not fix that — go back to [which track you are on](00-which-track.md).
