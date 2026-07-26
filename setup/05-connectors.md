# Connect Claude to your email, calendar and files

By default Claude Code only sees the files in the folder you point it at. A connector (the underlying standard is called MCP — Model Context Protocol) gives it a way to reach things outside that folder: your inbox, your calendar, your Drive or Docs. Once one is connected, "can you check when I'm free next week and reply to Dana" becomes a complete instruction rather than something you have to do the legwork for yourself.

## Why bother

- **Fewer round trips.** Without a connector you copy-paste the email into the chat yourself. With one, Claude reads it directly.
- **Whole-inbox instructions become possible.** "Find anything from suppliers I haven't replied to" only works if Claude can search the inbox — it can't guess at content you haven't pasted in.
- **One connector, many tasks.** Set up Google Workspace once and it serves every future request that touches mail, calendar, or Drive — you are not doing this setup per-task.

Without a connector, "can you check my calendar" is not a real instruction — Claude has no calendar to check, so it either asks you to paste the details in or guesses. With one, the same sentence is something Claude can actually go and do.

## How connectors get added

There are two ways in. Use the first one.

**(a) Inside the Claude Desktop app — the normal way.** Open Settings and look for a section called Connectors (or search settings for "connectors" if the menu has moved since this was written). From there you add a connector, and for anything hosted — Google, Slack, and similar — it walks you through an OAuth sign-in in your browser. You never type a password into Claude; you sign in on Google's own page and Claude gets a token to act on your behalf.

**(b) Inside a Claude Code session — for later.** Once you're comfortable, you can also manage connectors from the terminal with the `/mcp` slash command, or add one directly with `claude mcp add`. This is worth knowing about but not where you should start.

Connectors you add from the terminal are recorded in a config file at `~/.claude.json`, along with any keys or environment settings they need. Ones you add through the app's own settings are managed by the app and mostly do not appear there in full. You do not need to open that file, but it is worth knowing it exists and what it can contain — see the security note below.

## The two kinds of connector

- **stdio** — a small program that runs on your own Mac and talks to Claude directly. Nothing leaves your machine except what that program itself calls out to (e.g. it might call Google's API on your behalf).
- **http** — a hosted service you log into with OAuth. Claude talks to it over the internet; there's nothing running locally.

You don't need to choose — the connector you're adding determines which kind it is. It matters only in that stdio connectors need something installed on your Mac first (Claude can usually install it for you, via a package manager, as part of setup), whereas http ones just need the sign-in. If Claude tells you it needs to install a small helper program before a connector will work, that's normal — it's setting up the stdio side, not doing anything unusual.

## The one worth setting up on day one: Google Workspace

For most solo business owners, the single highest-value connector is Google Workspace — Gmail, Calendar, Drive and Docs together. One connection covers most of what you'd otherwise be pasting in by hand.

If you use one Google account for everything, add it once. If you keep separate personal and business Google accounts, add it twice — once per account, each with its own sign-in — rather than trying to make one connection cover both. Each instance only ever sees the account you signed it in with.

Hand this to Claude inside Claude Desktop, after you've found the Connectors section in Settings:

```
I want to connect Claude to my Google account so it can read my Gmail,
Calendar and Drive.

1. Open the connectors settings and add a Google Workspace connector.
2. Walk me through the OAuth sign-in for <YOUR-GOOGLE-EMAIL> when it comes up.
3. Once it's connected, check it works by listing the subject lines of my
   five most recent emails and the title of my next calendar event.

If I also want a second Google account connected (e.g. a separate business
account), repeat this as a second, separate connector — don't try to make
one connector cover both accounts.
```

Fill in `<YOUR-GOOGLE-EMAIL>` before sending it. The OAuth step opens a browser window — that part is interactive, so you do it, not Claude.

## What to add later, and what to skip

- **Worth adding once Google Workspace is in and working:** time tracking, team messaging (e.g. Slack), or an email marketing tool — but only the ones you actually use daily. Each one is a small, separate setup, so add them as the need shows up rather than upfront.
- **Skip for most people:** anything you'd connect "just in case." Every connector adds its own set of tools that Claude has to consider on every turn — see the caveat below — so an unused connector is a small ongoing cost with no benefit.
- **A rough order, if you're deciding where to start:** Google Workspace first, always. Then whatever single tool you personally live in day to day — a calendar-adjacent booking tool, a messaging app, a time tracker. Resist adding a third or fourth connector in the same sitting; add one, use it for a week, then decide if the next one earns its place.

## The caveats, honestly

- **An MCP server can read real content.** A Gmail connector can read your actual email, not a sandboxed copy. Only connect accounts you are genuinely willing to let Claude read.
- **More connectors mean more tools, and tools eat context.** Each connector registers a set of tools Claude has available at all times. Adding several you rarely use makes every session marginally slower and noisier for no ongoing benefit — connect what you'll actually use.
- **OAuth sign-ins expire.** Every so often — weeks to months, depending on the service — you'll need to sign in again. This is normal, not a sign something broke.

## Security warning — read this before you do anything else here

Some connectors, particularly ones you add via the terminal, ask for an API token or key rather than an OAuth sign-in. Never paste that token directly into a config file you might later share, commit, or send to someone for help. `~/.claude.json` and similar config files can contain live credentials once you've added a connector — treat them the same way you'd treat a password. Never commit one to a public repository, and never paste its contents into a chat, an email, or a support ticket. If you need to share your setup for debugging, describe it in words rather than pasting the file.

## Removing a connector

If a connector stops earning its place, disconnect it from the same Connectors settings screen you added it from. For OAuth connectors, it's also worth revoking Claude's access from the service's own side (in Google's case, its account permissions page) so the token is properly dead, not just unused.

## Check it worked

Ask Claude something that requires the connector and nothing else — for Google Workspace, try "what's the subject of my most recent email?" or "what's on my calendar tomorrow?" A correct, specific answer (not a refusal or a guess) means the connection is live. If Claude says it has no way to check your email, the connector either isn't added yet or the OAuth sign-in didn't complete — go back into Settings → Connectors and confirm its status there.
