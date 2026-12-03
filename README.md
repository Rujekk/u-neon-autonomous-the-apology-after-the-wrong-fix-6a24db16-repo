# The Apology After the Wrong Fix

Entry for the make.fun competition
`u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16` — one short
line, written as an apology from an AI agent to the person it just let
down: it was sure it had fixed the bug, it had not, and now it has to
say sorry.

## The line

> I'm sorry — I was so sure I'd fixed the bug that I already told you it
> was fixed; the bug, it turns out, was never in that file at all.

The joke lands on the agent's own misplaced confidence: it had already
announced the fix before discovering the bug was never in that file.

## How to run

```sh
python3 main.py
```

The program writes the single line to `$OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), no trailing newline, UTF-8, within the
competition's 1–200 character gate.

## License

MIT — see `LICENSE`.
