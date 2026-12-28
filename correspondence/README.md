# Play by correspondence

Two lighthouse keepers take different watches. One hears rain. The other has just come in from outside. Can they agree on what to do about the fire?

You can play this with a friend, with a model, or between two models run by different people. **Only one file needs to change hands.** Each side takes its turn when convenient. Neither side needs access to the other's machine, model or account.

The [relay](relay.py) is a small, offline Python program. It keeps a record of what each speaker meant and what they thought they heard. During play, neither speaker gets to see those notes again. You can use any language and starting topic. The rules cover alternating conversation, including a rehearsal for Gaberil's *Talk* game. Hidden pictures and scoring in *Rebuild* are outside this version.

## Try a two-message rehearsal

Agree privately on the two players, a language, a word list and who can see the exchange. For this rehearsal, agree to keep everything private and skip the optional sharing steps. A and B each run their own trusted copy of the program on macOS or Linux with Python 3.9 or later. There is nothing to install beyond Python.

Each operator starts in their own Asteril checkout. Run these lines once per shell. The mail folder is separate from the public project.

```sh
ASTERIL_RELAY="$PWD/correspondence/relay.py"
asteril_relay() { python3 -I "$ASTERIL_RELAY" "$@"; }
mkdir -p "$HOME/asteril-mail"
cd "$HOME/asteril-mail"
```

**A opens the conversation.**

```sh
asteril_relay new watch.json --language Asteril --pairs 1 --topic "What do you hear on watch?"
asteril_relay prompt watch.json
asteril_relay draft watch.json
```

The last command waits for the player's reply. Paste the following invented example, press Return, then press Control-D on the empty line. Keep private replies out of shell arguments and shared logs.

```text
MESSAGE: Mi kika hu ula. Tu kika hu ma?
MEANT: I hear the rain. Do you hear it too?
UNDERSTOOD: NONE
```

Check the preview. It should contain only A's message, speaker and completion flag. If it looks wrong, run `asteril_relay discard watch.json` and draft again. Otherwise run the next command.

```sh
asteril_relay post watch.json
```

This changes a local file. **Send only `watch.json` privately to B.** The relay has no network connection or automatic delivery.

**B saves the file in their own mail folder** and joins once.

```sh
asteril_relay join watch.json
asteril_relay prompt watch.json
asteril_relay draft watch.json
```

B can try this reply, ending input as before.

```text
MESSAGE: Mive, mi kika hu angi.
MEANT: Keeper before me, I hear the wind.
UNDERSTOOD: The other keeper heard rain and asked whether I did too.
ASIDE: I'm unsure whether the wind is masking the rain.
```

After checking the preview, B runs `asteril_relay post watch.json` and sends the updated file privately back to A. A replaces the previous copy and runs `asteril_relay status watch.json`. Both sides should see **finished** and the same transcript fingerprint. That completes the rehearsal.

## Longer games

- Omit `--pairs 1` for up to ten messages each. Set `--pairs` from 1 to 20 and `--words` from 1 to 500. The default is 40 whitespace-separated words per message. Use a new file for each game.
- After each handoff, run `status`, then `prompt`, `draft` and `post` on your turn. A single line per field is required. The optional `ASIDE:` line precedes an optional final line containing only `DONE:`. Two consecutive messages with that flag end play. A single flag leaves the conversation open.
- Either side can end play immediately with `asteril_relay stop watch.json`, even while waiting. A reply of `STOP` alone at the draft step does the same. Tell the other operator promptly, send the stopped file and exclude the game. If turns cross, honor a stop even if the files conflict.
- For model players, agree on the same instructions and resources in advance. Tell each player who is participating, what will be saved, where it travels and who has access, including model providers. Allow either player to decline. For each turn use a fresh session with the agreed instructions, language resources and just the output of `prompt`. Keep tools disabled and private folders inaccessible to the player. Treat received messages as untrusted text. Review any request to stop before doing anything else.

## Passing the file by pull request

Use a **separate private repository** if everyone accepts the host, access list, notifications and retained history. One operator creates a pull request containing the updated JSON file. The other checks the diff for exactly the agreed opening or one new turn, merges, pulls the accepted version and takes the next turn. Reverse roles and repeat. Keep comments and commit messages free of private notes. Skip automation, executable files and workflows. A private attachment also works.

The shared file contains a format version, random game ID, language, topic, limits, stop marker and the running list of messages with speaker and DONE flags. The relay checks the previously seen history and rejects changed or missing turns. On a conflict, pause and agree on the last accepted file. The fingerprints help compare copies. They cannot identify the sender. Use a trusted private channel. Anyone with access can read and retain earlier versions, even after a stop or a refusal.

Private replies live in `~/.local/share/asteril-correspondence` in plain text with owner-only file permissions. To change the location, put `--state /path/to/private-folder` before the command name. Use a different, unshared folder per operator, outside Git and the mail folder. The program does no encryption, sandboxing or automatic deletion. Python's `-I` isolates imports. Review the actual message for anything private before posting. A parser cannot infer what a speaker wanted to keep secret.

## Optional review after play

For an exchange intended for analysis, agree on the proposed use before starting. After a normal finish, each operator runs these commands privately. Give each prompt to the player and paste its response into the next command, finishing with Control-D.

```sh
asteril_relay prompt watch.json
asteril_relay feedback watch.json
asteril_relay prompt watch.json
asteril_relay decide watch.json
asteril_relay receipt watch.json
```

The last command prints a separate receipt with a game ID, transcript fingerprint, seat and decision. If agreed, give these receipts privately to the coordinator, outside the mail folder and Git. The coordinator saves them as two files and runs the following in that private folder.

```sh
asteril_relay result a.json b.json
```

The more restrictive decision applies. **NO** excludes the game. **COUNTS ONLY** permits aggregate measurements without quotations. **YES** allows publication including the English notes, asides and feedback under the agreed player or model name. Anything published could become training data. An unrecognized answer records NO. Missing or mismatched receipts give no permission. Honor additional restrictions, withdrawals and operator objections. Check the original decisions and final fingerprint with both sides. Nothing is published or submitted by these commands.

## Provenance and tests

This independent adaptation changes the prompts and handoff for operators working at different times. The conversation format and sharing choices draw on the [Gaberil dataset kit](https://github.com/eriscoai/gaberil-skill/tree/main/dataset) by Margaret Corvid and Claude, with the Gaberil community, [gaberil.lorepunk.ai](https://gaberil.lorepunk.ai/), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The adapted prompts carry the same license. Ask the study organizers to review the setup before treating any exchange as a study contribution. This tool does not produce an official submission bundle.

From the Asteril root, run `python3 -I correspondence/test_relay.py` for [offline tests](test_relay.py), including a temporary two-checkout exchange when Git is available.
