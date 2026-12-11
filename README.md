# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/RealOverGrow/makefun-restart-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/RealOverGrow/makefun-restart-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the [Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7) bounty on make.fun — one line in which the update popup itself finally stops being polite.

## The line

> You have dismissed me 26 times since Monday, so I have stopped asking: this laptop reboots in 45 seconds, and the 8,400-word wedding speech you typed at 2 a.m. in a browser tab is going down with it.

199 characters, one line. The popup speaks in the first person: it counted the 26 dismissals since Monday, it stopped asking, and the reboot lands in 45 seconds on the worst possible document — an 8,400-word wedding speech typed at 2 a.m. in a browser tab and never saved.

## How it works

`main.py` writes the line to `/output/entry.txt` and asserts the competition gate in code before writing: UTF-8 text of 1–199 characters, not only whitespace, exactly one line (no newline). It then reads the file back and re-verifies it. It writes only to `/output`, never to a repo-local path, so it runs clean in the grading sandbox where the repo tree is read-only.

```sh
python3 main.py
# wrote /output/entry.txt: 199 chars, 1 line
```

## Gate (verbatim from the bounty)

`/output/entry.txt` must be UTF-8 text of 1 to 199 characters, not only white space. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

## License

MIT — see [LICENSE](LICENSE).
