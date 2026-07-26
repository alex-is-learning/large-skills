# Set up text expansion with Espanso

Text expansion means typing a short code and having it turn into something longer, anywhere on your Mac — an email, a doc, a chat window, a form field. Espanso is a free, open-source expander that runs quietly in the background. The obvious use is your email address or a signature. The less obvious use, and the reason it belongs in a Claude Code setup guide, is that a trigger can type out a whole reusable instruction to Claude, so you stop retyping the same brief every time.

## Why bother

- **You stop retyping the same things.** Your email address, a closing line, today's date — small, constant, not worth thinking about.
- **You stop retyping the same *instructions* to Claude.** If you find yourself writing "write me a handover doc covering X, Y, Z" every few days, that's a trigger, not a habit.
- **It works everywhere, not just in Claude Code.** Espanso types into whatever field has focus — Slack, a browser form, Terminal, Pages — so it's not tied to any one app.

## Install it

```
brew install --cask espanso
espanso service register
espanso start
espanso status
```

Those commands need Homebrew, the standard way of installing software on a Mac from the command line. If you have not got it, hand the whole job to Claude rather than setting it up yourself:

```
Install Espanso on my Mac. Check whether Homebrew is installed first
and install it if not, explaining what you are doing. Then run the
install, register the service, and start it. Tell me which macOS
permission I will need to grant and where.
```

`espanso status` should report that the service is running. If `status` says it isn't, run `espanso start` again — it's usually just a timing thing right after registering the service.

The first time espanso tries to type something, macOS will ask for **Accessibility** permission. Grant it — espanso's whole job is typing on your behalf, so this is expected, not a red flag. If you miss the prompt or deny it by accident, go to **System Settings → Privacy & Security → Accessibility** and switch Espanso on there.

## Edit your triggers

Your triggers live in a YAML file. Find it with:

```
espanso path
```

Open it directly with:

```
espanso edit
```

That opens `~/Library/Application Support/espanso/match/base.yml` in your default text editor. If the file already has triggers in it, add the ones below underneath the existing `matches:` list rather than overwriting — otherwise you will lose whatever was there. On a fresh install the file contains only a sample or two and can be replaced outright.

Save and close. Espanso picks up changes automatically, no restart needed.

## A starter set

Eight triggers: your email address, today's date, an arrow and a couple of status marks, a signature, and two that type out full instructions to Claude rather than a snippet. Fill in your own email and name before saving.

```yaml
matches:
  - trigger: ":date"
    replace: "{{mydate}}"
    vars:
      - name: mydate
        type: date
        params:
          format: "%A %d %B %Y"

  - trigger: ":email"
    replace: "you@example.com"

  - trigger: ":arrow"
    replace: "→"

  - trigger: ":yes"
    replace: "✅"

  - trigger: ":no"
    replace: "❌"

  - trigger: ":sig"
    replace: |
      Best,
      Your Name

  - trigger: ":handover"
    replace: |
      Write me a handover document for this project. Cover: what it is and
      why it exists, current state, decisions already made (and why),
      what's left to do, where the code and data live, and anything a
      fresh person would need to pick this up cold. Assume the reader
      knows nothing about this conversation.

  - trigger: ":brief"
    replace: |
      I want a structured brief before you do anything. Set out: the goal,
      what "done" looks like, what you're assuming, what you're
      deliberately not doing, and any decision you need from me before you
      start. Then stop and wait for me to confirm before building.
```

The last two are the point. Type `:handover` into a Claude Code session and it fills the whole instruction in — no retyping, no forgetting a clause you usually include.

A rule worth keeping: start every trigger with a character you never type at the start of a real word. `:` is the espanso convention for exactly this reason — words don't normally begin with a colon, so `:date` never fires by accident halfway through something else.

## When it's not worth it

Text expansion earns its keep on things you type several times a week. If you set up a trigger for something you use once a month, you'll forget it exists, type the phrase out in full anyway, and get nothing back for the setup time. A trigger that's easy to forget is worse than no trigger — it's one more thing you half-remember and then doubt. Keep the list short, and only promote something to a trigger once you've caught yourself typing it out longhand a few times.

## Check it worked

Open any text field — Notes, a Slack message box, this Claude Code session — and type `:date` followed by a space. It should expand to today's date. Try `:handover` too; it should expand into the full multi-line instruction, not just the trigger text sitting there unchanged.
