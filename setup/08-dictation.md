# Dictation

Hold a key, talk, let go, and the words appear in whatever you were typing into. It runs on your own machine, it costs nothing, and it is the single biggest change to how much you get out of Claude — because the limit on handing over a whole job is usually how much you can be bothered to type.

## Why bother

- **You brief better out loud.** A typed instruction is short because typing is work. A spoken one has the context, the caveats and the "don't touch this bit" in it — which is exactly what turns a two-minute reply into ten minutes of finished work.
- **It works everywhere, not only in Claude.** Same key, same behaviour, in email, in documents, in a chat window.
- **It is genuinely free and genuinely local.** The speech recognition runs on your Mac. Nothing is uploaded, there is no account, and there is no monthly fee.

## Install it

**Verdict: use [Handy](https://handy.computer).** Open source (MIT), free, notarised by Apple, Apple Silicon only. It runs the same speech model as the paid apps, so you are not trading accuracy for the price.

```
brew install --cask handy
```

That command needs Homebrew, which is the standard way to install software on a Mac from the command line. If you do not have it, do not go and set it up by hand — hand the whole thing to Claude:

```
Install the Handy dictation app on my Mac. Check whether Homebrew is
installed first and install it if not, explaining what you are doing.
Then run: brew install --cask handy
Tell me which macOS permissions I will need to grant, and where.
```

Launch it once from Applications. It downloads a speech model on first run and lives in the menu bar.

You will be asked for three macOS permissions. All three are genuinely required and it will not work without them:

- **Microphone** — to hear you.
- **Accessibility** — to type the result into whatever app you are in.
- **Input Monitoring** — to notice the hotkey while you are in another app.

Grant them at System Settings → Privacy & Security. If dictation produces nothing, one of those three is off; that is nearly always the cause.

## The settings worth changing

Most defaults are fine. Four are worth a look:

- **The model.** Pick **Parakeet v2** (English) or **v3** (multilingual). These are the fast, accurate ones, and they are what the paid apps are running underneath. Whisper large-v3-turbo is the alternative if you dictate in several languages, but there is a reason not to make it your default: on a long unbroken dictation — two minutes or more of thinking out loud — Whisper can fall into a repetition loop and produce the same phrase over and over for the rest of the transcript. Parakeet does not do this. If long rambling briefs are the point of installing this, use Parakeet.
- **Custom words.** Add the names, jargon and product names it keeps getting wrong — but add them carefully, because this setting is not what it looks like. In a paid app like Superwhisper the vocabulary list is a *hint to the speech model*: a word you never say costs you nothing. In Handy it is a fuzzy find-and-replace run over the finished transcript, and it matches on how a word *sounds*, not just how it is spelt. So a short entry quietly eats ordinary English. Adding `Huw` rewrote *how* as *Huw* 833 times across one real 287,000-word transcript archive. `metta` ate *me to*. `BMAD` ate *be made*. Two rules keep it useful: **only add words of about six letters or more with no common-English soundalike**, and **turn the matching threshold down** (0.12 rather than the 0.18 default) — then check a week of your own transcripts before trusting it. A short name you say constantly may simply not be addable; that is the honest answer, not a setting you have not found yet.
- **Push-to-talk** is on by default: hold the key while speaking. Leave it. The alternative — press to start, press to stop — leaves the microphone open when you forget.
- **Post-processing** (off by default) sends the raw transcript through a language model to clean it up: punctuation, removing "um", formatting as an email. If you want this, **Apple Intelligence** is the option to choose — it runs on-device and needs no account or key. The other options work but send your dictation to a paid API, which is how a "free" setup quietly becomes a metered one.

## What you are not paying for

The paid dictation apps run the same open speech models — the same Parakeet, the same Whisper. You are paying for the wrapper: the settings screen, the per-app profiles, the vocabulary UI. That is a real product and worth money to some people. It is worth knowing that the accuracy is not the part you are buying.

The genuine cost trap in this category is not the subscription. It is the post-processing feature quietly making calls to a paid API on every single dictation. Watch that in whichever app you use.

## Check it worked

Open a plain text document. Hold the hotkey, say a sentence with a proper noun in it — a client's name, your company — and let go. The sentence should appear where the cursor is, within about a second.

Then say a longer one, thirty seconds or so, and read it back. What you are checking is not whether it got every word: it is whether you would rather have spoken that than typed it. If yes, this stays. If the transcript needs so much repair that typing was faster, add the words it got wrong to Custom words and try again before giving up.

## The habit

Once it is reliable, the thing to change is not your typing. It is the length of your instructions to Claude. Ramble at it: the outcome you want, what "done" looks like, what it should decide for itself, what it must not touch, and when to come back to you. Five sentences spoken is thirty seconds and gets a far better result than five words typed.
