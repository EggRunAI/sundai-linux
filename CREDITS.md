# Credits

Sundai Linux is a recipe on top of other people's work. Thank you to all of them.

## Sundai

- **Sundai Club**, an initiative of **Sundai Foundation** (https://www.sundai.club,
  https://sundai.foundation): the community this computer is made for. The Sundai name, the
  mark (the sundae and its ring of tiles) and the SUNDAI wordmark are Sundai Foundation's.
  The files in `brand/` are from Sundai's brand kit (https://sundai.foundation/brandbook) and
  are used as published; the icon, the Welcome logo and the wallpapers place them on a
  page (`art/render.py`) without redrawing them. They are not covered by this repository's
  licence.

## Sandbox Linux

- **Sandbox Linux** (https://github.com/sandboxlinux/sandbox), GPL-3.0: the desktop this is
  made from. The recipe, the Welcome window, the GNOME defaults and the Firefox-on-Mesa
  build are Sandbox's, renamed and extended; its history is this repository's history.

## The system

- **Debian** and its maintainers: the base system, the kernel, apt. https://www.debian.org
- **GNOME** and the GNOME Foundation: GNOME Shell 48, Mutter, GDM, Files, Console, Settings,
  Text Editor and the libadwaita apps. https://www.gnome.org
- **Dash to Dock** by Michele Gaio (micxgx) and contributors, GPL-2.0: the floating dock.
  https://micheleg.github.io/dash-to-dock/
- **AppIndicator support** (ubuntu-appindicators) by Marco Trevisan and contributors, GPL-2.0.
- **NetworkManager**, **PipeWire**, **Mesa** (virgl, Vulkan): the plumbing that makes a
  desktop in an egg work.

## Look

- **Papirus icon theme** by the Papirus Development Team, GPL-3.0. https://github.com/PapirusDevelopmentTeam/papirus-icon-theme
- **Inter** by Rasmus Andersson, SIL Open Font License. https://rsms.me/inter/
- **Noto** fonts by Google, SIL Open Font License.
- **Terminus** console font (used by the console eggs in the same family), SIL Open Font License.
- **Garuda Linux**: the layout of the GNOME edition, a floating dock under a clean top bar with
  a Welcome window on first login, is what Sandbox set out to match. No Garuda files are used.
  https://garudalinux.org
- The lines under the logo on the wallpapers are set in Menlo, an Apple system font; only the
  rendered images ship here. The wallpapers are Sundai's logo over the logo's own colours.

## Apps and tools that install at build time (not redistributed here)

- **Visual Studio Code** by Microsoft. Downloaded from code.visualstudio.com during the
  build, under Microsoft's terms.
- **uv** by Astral, MIT or Apache-2.0. **pnpm**, MIT. **Docker** (Debian's `docker.io`,
  Apache-2.0), **git**, **GitHub CLI**, **SQLite**, **jq**, **ripgrep**, **tmux**: Debian's packages.

- **Google Chrome** by Google. Downloaded from dl.google.com during the build, under Google's
  terms, which Chrome shows on first launch.
- **Claude Desktop** and **Claude Code** by Anthropic. Installed from Anthropic's apt
  repositories under Anthropic's terms.
- **ChatGPT** with **Codex**, and the **Codex CLI**, by OpenAI. Installed from OpenAI's
  package and npm under OpenAI's terms.
- **Node.js** from NodeSource, MIT.

## Trademarks

Sundai, Debian, GNOME, Google Chrome, Visual Studio Code, Docker, GitHub, Claude, Anthropic,
ChatGPT, Codex and OpenAI are trademarks of
their respective owners. The Claude and OpenAI marks appear inside the `claude-cli` and
`codex-cli` launcher icons only to identify which terminal starts which tool; they are not
covered by this repository's licence and remain their owners' property.

## EggRun

Sundai Linux is built, packaged and delivered with **EggRun** (https://eggrun.ai) by Camouflage
Networks Inc.: the egg format, the Yolk hypervisor, the hub and the desktop app.
