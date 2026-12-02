# Sundai Linux

![Sundai Linux: Linux for Sunday hacks](wallpaper-dark.jpg)

The computer for a [Sundai Club](https://www.sundai.club) hack: one Linux desktop, the same
for everyone at the table, with the tools a one-day AI build reaches for already installed.
Debian 13 underneath, GNOME 48 on top, VS Code, Claude and Codex on the dock, and git,
Python, Node and Docker in the terminal.

Sundai Linux is delivered as an **egg**: a complete computer as a file that installs like an
app and starts from a warm snapshot, run with [EggRun](https://eggrun.ai). Get it from the
EggRun hub as `egg/sundai-linux`, or build it yourself from this repository. Nothing inside it
can touch the machine it runs on, so a hack can install, break and delete freely, and a fresh
copy is one download away.

It is made from [Sandbox Linux](https://github.com/sandboxlinux/sandbox): the same desktop,
with Sundai's look and a hack kit on top. This repository keeps Sandbox's history, and
Sandbox is its `upstream` remote.

## Screenshots

![Welcome](screenshots/01-welcome.png)
![Dark desktop](screenshots/02-desktop-dark.png)
![Light desktop](screenshots/03-desktop-light.png)
![VS Code on the hacks folder's note](screenshots/04-vscode.png)
![The kit in Console](screenshots/05-terminal.png)

## Status

Builds and runs on macOS (Apple Silicon), Linux x86_64 and Linux ARM. On macOS: the `Eggfile` passed end to end on 2026-12-01, the
desktop comes up from a warm snapshot, and the kit was checked inside the running egg (Docker
pulls and runs a container without sudo, `uv` creates and runs a project, VS Code opens from
the dock). Published on the EggRun hub as `egg/sundai-linux`, tag `2026.12.01`, for macOS on
Apple Silicon, Linux x86_64 and Linux ARM: https://eggrun.ai/egg/sundai-linux. The Linux
builds passed the same build, warm snapshot and first-run rehearsal on their own hosts.

## What is inside

- VS Code (Microsoft's build)
- Claude Desktop and Claude Code from Anthropic's apt repositories
- ChatGPT with Codex (OpenAI's Linux preview) and the Codex CLI
- git and GitHub's `gh`
- Python 3 with `uv`, `venv` and `pip`; Node 22 with `npm` and `pnpm`
- Docker with `compose` and `buildx`, running, usable without sudo
- SQLite, jq, ripgrep, tmux, a C toolchain
- Google Chrome, and Firefox (Mozilla's current build) with WebGPU on the GPU
- GNOME 48 on Wayland: Files, Console, Settings, Text Editor, Document Viewer, Image Viewer,
  Calculator, Archive Manager; Dash to Dock for the dock
- `~/hacks` for projects, with a note on what is installed
- Dark style by default, light style one click away, a Sundai wallpaper for each
- A Welcome window on first login that says where things are
- One local account, `sundai` / `sundai`, with sudo. Nothing else is baked in; every app
  and tool signs in with your own account on first use

## Build it

With [EggRun](https://eggrun.ai) installed:

```
egg build --egg sundai-linux .
egg run sundai-linux
```

[GUIDE.md](GUIDE.md) walks through it step by step: installing Egg Run, building, opening the
egg, checking the kit, and changing the recipe for your own hack.

The `Eggfile` is the whole recipe. It starts from the `egg/debian-13` base, installs the
packages, copies the files in this repository into place, and finishes by trimming the disk so
the published egg ships only live blocks. Its first line says whether a build of it has passed.

## Change it for your hack

Fork it and edit the `Eggfile`: one `RUN` per thing you add, each with a check that can fail.
The hack kit is one block, marked `The hack kit`. Bake in no credentials: a key inside an
egg cannot be taken back.

To take a later Sandbox change (a newer Mesa pin, a desktop fix):

```
git fetch upstream
git merge upstream/main
```

## Layout

| Path | What |
|---|---|
| `Eggfile` | the recipe |
| `sundai.gschema.override` | GNOME defaults: dock, dark style, the orange accent, wallpapers, favourites |
| `gdm/daemon.conf` | autologin |
| `welcome/` | the Welcome window (Python + GTK) and its launchers |
| `CARD.md`, `GUIDE.md` | the egg's card and its build guide, as the hub shows them |
| `hacks-README.md` | the note in `~/hacks` |
| `ai/` | launchers and icons for Claude CLI and Codex CLI, the EggRun mark |
| `mesa-egg.sh`, `firefox-mesa-egg` | Firefox's Mesa build and its wrapper, as in Sandbox |
| `brand/` | Sundai's logo files, as published in Sundai's brand kit |
| `art/render.py` | renders the icon, the Welcome logo and the wallpapers from `brand/` |
| `logo.png`, `menu-sundai.png` | the egg's icon: the Sundai mark on a tile |
| `wordmark-dark.png`, `wordmark-light.png` | the Sundai logo for the Welcome window, one per colour scheme |
| `wallpaper-dark.jpg`, `wallpaper-light.jpg` | the two wallpapers, 2560x1600 |
| `social-preview.png` | the repository's card on GitHub, 1280x640 |
| `screenshots/` | what ships on the hub card |

## Credits

Sundai Linux stands on other people's work. See [CREDITS.md](CREDITS.md).

## Licence

The recipe, the Welcome app and the configuration are © Camouflage Networks Inc. and released
under the GNU General Public License v3.0, see [LICENSE](LICENSE). The Sundai name and logo
belong to Sundai Foundation and are not covered by that licence. Other third-party names and
marks referenced here belong to their owners; see CREDITS.md for the carve-outs.
