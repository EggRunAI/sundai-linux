# hacks

Projects go here. This computer is an egg: nothing in it can touch the machine
it runs on, so install, break and delete as you like.

## What is installed

| For | Use |
|---|---|
| Editing | VS Code (`code .` opens the folder you are in) |
| AI | `claude` (Claude Code) and `codex` (Codex CLI), plus the Claude and ChatGPT apps on the dock |
| Source | `git`, `gh` (run `gh auth login` once) |
| Python | `python3`, `uv` (`uv init`, `uv add`, `uv run`), `python3 -m venv` |
| JavaScript | Node 22 with `npm` and `pnpm` |
| Services | `docker run`, `docker compose up` (no sudo) |
| Data and text | `sqlite3`, `jq`, `rg` |
| Anything else | `sudo apt install <package>` (the password is `sundai`) |

## Start one

```
cd ~/hacks
mkdir my-hack && cd my-hack
git init
code .
```

## Before you throw the egg away

Push your work: `gh repo create --source . --push`. A fresh egg starts from
this page again, with none of your files.
