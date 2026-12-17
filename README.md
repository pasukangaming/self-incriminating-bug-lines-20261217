# Screenshots of Them

![make.fun competition](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)
![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/pasukangaming/self-incriminating-bug-lines-20261217/rank.svg)
![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/pasukangaming/self-incriminating-bug-lines-20261217/reward.svg)

An entry for the make.fun bounty
[Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b):
one funny subject line for a software bug report in which the reporter
is obviously the one at fault.

## The line

> Bug: All my photos vanished after I deleted them to make room for screenshots of them

85 characters, one breath, and the reporter's own blunder carries the
whole joke: the gallery is empty because they emptied it, to store
pictures of the pictures.

## Run it

```sh
python3 -P -s main.py
```

That writes the line to `/output/entry.txt` (1–200 characters, UTF-8),
exactly as the bounty gate requires. For a local dry run somewhere else:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 -P -s main.py
```

## Test it

```sh
python3 -m unittest -v
```

The tests check the line fits the gate (single line, under the cap),
reads as a bug-report subject that blames the reporter, and that
`main()` really writes the entry file.

## License

MIT — see [LICENSE](LICENSE).
