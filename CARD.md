# Sundai Linux

The computer for a Sundai Club hack, sealed inside an egg: one Linux desktop, the same
for everyone at the table, with the tools a one-day AI build reaches for already installed.
Open it, sign in to your own accounts, and build. Debian 13 underneath, so everything
built for Linux runs.

## What's inside

- VS Code (Microsoft's own build), on the dock
- Claude Desktop and Claude Code, from Anthropic's apt repositories
- ChatGPT with Codex (OpenAI's Linux preview) and the Codex CLI
- git and GitHub's `gh`
- Python 3 with `uv`, `venv` and `pip`; Node 22 with `npm` and `pnpm`
- Docker with `compose` and `buildx`, running, no sudo needed
- SQLite, jq, ripgrep, tmux, a C toolchain
- Google Chrome, and Firefox with WebGPU on the GPU
- GNOME 48 on Wayland: Files, Console, Settings, Text Editor, Document Viewer,
  Image Viewer, Calculator, Archive Manager
- A `hacks` folder in your home for projects, and a Welcome window that says where things are
- Dark style by default with a light style one click away; a Sundai wallpaper for each
- Signs you in as `sundai` (password `sundai`) with sudo
- **No credentials baked in** beyond that local desktop account: every app and tool
  signs in with your own account

## Resources

| | |
|---|---|
| Class | M |
| CPUs | 4 |
| RAM | 8G |
| Disk | 32G |
| GPU | virgl, 2G |
| Display | 1280x800 at 2x |
| Network | restricted |
| Licence | EggRun EULA |

## First run

Double-click the icon. From a terminal: `egg run sundai/sundai-linux`.
The desktop appears with the Welcome window; press Let's go and it will not
return. Chrome shows Google's terms on its first launch.

## Sites

sundai.club · eggrun.ai
