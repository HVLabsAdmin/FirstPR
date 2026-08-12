# first-pr-practice

![Tests](https://github.com/HVLabsAdmin/FirstPR/actions/workflows/tests.yml/badge.svg)

A tiny greeting utility, used as a sandbox for practicing the GitHub pull
request workflow.

## Usage

```bash
python3 greet.py World
# Hello, World!

python3 greet.py
# Hello, there!
```

## API

`greet(name: str) -> str` — returns a friendly greeting for `name`, or a
generic greeting if `name` is empty.
