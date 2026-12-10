<div align="center">
<sub>

<b>English</b> • [Català](locales/ca/README.md) • [Deutsch](locales/de/README.md) • [Español](locales/es/README.md) • [Français](locales/fr/README.md) • [हिंदी](locales/hi/README.md) • [Bahasa Indonesia](locales/id/README.md) • [Italiano](locales/it/README.md) • [日本語](locales/ja/README.md)

</sub>
<sub>

[한국어](locales/ko/README.md) • [Nederlands](locales/nl/README.md) • [Polski](locales/pl/README.md) • [Português (BR)](locales/pt-BR/README.md) • [Русский](locales/ru/README.md) • [Türkçe](locales/tr/README.md) • [Tiếng Việt](locales/vi/README.md) • [简体中文](locales/zh-CN/README.md) • [繁體中文](locales/zh-TW/README.md)

</sub>
</div>

<div align="center">
  <img src="./assets/banner.png" alt="Roo+ - the agentic coding assistant you own" width="100%" />
</div>
<br/>

<p align="center">
  <a href="https://open-vsx.org/extension/xavier-arosemena/roo-plus">
    <img src="https://img.shields.io/badge/Open_VSX_Registry-007ACC?style=flat&logo=eclipse&logoColor=white" alt="Open VSX Registry">
  </a>
  <a href="https://github.com/xavier-arosemena/roo-plus/releases">
    <img src="https://img.shields.io/badge/GitHub_Releases-181717?style=flat&logo=github&logoColor=white" alt="GitHub Releases">
  </a>
  <a href="https://github.com/xavier-arosemena/roo-plus/issues">
    <img src="https://img.shields.io/badge/Report_Bug-GitHub-181717?style=flat&logo=github&logoColor=white" alt="Report Bug">
  </a>
  <a href="https://github.com/xavier-arosemena/roo-plus/blob/master/LICENSE">
    <img src="https://img.shields.io/badge/License-Apache_2.0-green.svg" alt="License">
  </a>
  <a href="https://audareestfacere.com">
    <img src="https://img.shields.io/badge/SME_Systems-AudareEstFacere.com-404040?style=flat&labelColor=11111B&logo=internetexplorer&logoColor=white" alt="SME Systems">
  </a>
</p>

<br/>

# Roo+

**The agentic coding assistant you own.**

Open-source and local-first: bring your own model, see what every task costs, and keep your code on your machine.

Roo+ is an open-source (Apache-2.0) agentic coding extension for VS Code, VSCodium and other Open VSX editors. It is free, with no account and no telemetry. You bring your own API key, or run a fully local model through Ollama, so your prompts and files go only to the provider you choose.

Why Roo+:

- Local-first privacy: no account, no telemetry, and your code stays on your machine.
- Bring your own model: 25+ providers, or a fully local model, with your own key stored locally.
- Legible AI spend: every task shows its input, output, cache and reasoning tokens and the computed cost, subtasks included.
- Open source, Apache-2.0, free.

Install:

- Open VSX: https://open-vsx.org/extension/xavier-arosemena/roo-plus
- Or download the .vsix from Releases: https://github.com/xavier-arosemena/roo-plus/releases
- In VS Code or VSCodium: open Extensions (Ctrl+Shift+X), search "Roo+", install.

Learn more, with the full FAQ: https://audareestfacere.com/en/roo-plus/

<!-- keep the existing attribution line as-is, do not move it into promo sections -->

Roo+ is a **fork of [Zoo Code](https://github.com/Zoo-Code-Org/Zoo-Code)** (originally forked from [Roo Code](https://github.com/RooVeterinaryInc/roo-cline) / [Cline](https://github.com/cline/cline)).

<br/>

---

## How the agent works

- **Autonomous coding agent:** carries a task end to end instead of autocompleting a line.
- **Multi-file editing:** one request changes many files atomically.
- **Context management:** controls what the model sees so answers stay relevant.
- **Specialized modes:** a preset role, instructions and tool permissions so the agent approaches the task correctly.
- **Customizable settings and per-mode MCP allowlists:** tailor behaviour and tool access to the workflow.

Example modes: Architect · Fullstack Developer Master · Cybersecurity Expert.

<br/>

---

## Research

- "Does a mode line's wording, or its position, decide what an agent picks?" (GitHub Discussions research report)
- "The day our ruler wobbled" (GitHub Discussions research report)
- Zenodo preprint DOI [10.5281/zenodo.25003582](https://doi.org/10.5281/zenodo.25003582)
- Zenodo dataset DOI [10.5281/zenodo.24932883](https://doi.org/10.5281/zenodo.24932883)

<br/>

---

## 🚀 Quick Start

### Install from Open VSX

[Open VSX](https://open-vsx.org/extension/xavier-arosemena/roo-plus) is the registry used by **VSCodium**, **Cursor**, **Gitpod**, **Theia** and most VS Code forks, and extensions installed from it update automatically.

1. Open **VSCodium**, **Cursor**, or another editor that uses the Open VSX registry
2. Go to **Extensions** (`Ctrl+Shift+X` / `Cmd+Shift+X`)
3. Search for **"Roo+"**
4. Click **Install**

Roo+ is no longer distributed through the VS Code Marketplace; install it from Open VSX or a GitHub release.

Or install directly from the command line:

```bash
# Via the Open VSX CLI
ovsx install xavier-arosemena/roo-plus

# Via a GitHub release (download roo-plus-<version>.vsix from the releases page first)
code --install-extension roo-plus-<version>.vsix
```

#### Install the Pre-Release Version

Want to test the newest build before it ships as stable? Use the **"Install Pre-Release Version"** dropdown on the Roo+ page on Open VSX. Pre-release builds are generated from every push to `master`, so you always run the latest code — great for validating fixes and new features ahead of a stable release.

### Install from a GitHub release (VSIX)

Download the latest `roo-plus-<version>.vsix` from [GitHub Releases](https://github.com/xavier-arosemena/roo-plus/releases), then install it:

```bash
code --install-extension roo-plus-<version>.vsix
```

#### Build the VSIX from source

> **Prerequisite:** Node.js 22+ (`^22.22.2`, see [`.nvmrc`](.nvmrc)) and `pnpm`. Building the extension from source requires the Node.js v22 LTS toolchain (see the [Node.js v22 ADR](docs/adr/adr-nodejs-v22.md)).

```bash
# Clone the repo
git clone https://github.com/xavier-arosemena/roo-plus.git
cd roo-plus

# Initialize submodules (includes the custom modes library)
git submodule update --init --recursive

# Install dependencies
pnpm install

# Sync custom modes into .roomodes
pnpm run sync:custom-modes

# Build the VSIX
pnpm vsix

# The VSIX will be at: bin/roo-plus-<version>.vsix
```

<br/>

---

## 📦 Third-Party Binaries: Bundled and Downloaded

Roo+ runs two external executables. One **ships inside the VSIX**; the other is **downloaded at first use**:

- **DCG** (`destructive_command_guard`) — blocks destructive shell commands. **Bundled**: the unmodified upstream release archives for all five supported platforms ship in `bin/dcg/` inside the VSIX, so DCG is never downloaded. It is opt-in (`roo-plus.destructiveCommandGuardEnabled`, off by default), and enabling it shows a **consent prompt** naming the component, pinned version and upstream source before anything runs. The archive and the extracted executable are both **verified by pinned SHA-256**, so a tampered VSIX is refused.
- **Semble** — code search for the codebase index. Built from the upstream [`MinishLab/semble`](https://github.com/MinishLab/semble); the prebuilt release assets Roo+ installs are published under `Audare-est-Facere/sembleexec`, pinned to `v0.5.2`. It is **downloaded at first use** from those GitHub release assets, only after an **explicit consent** prompt that names the version, source and SHA-256; every archive is checksum-verified before it runs. Moving to a "detect an existing installation, never acquire" model is planned, not shipped.

Declining either prompt disables that one feature rather than silently changing the behaviour of the other. No download is attempted in an untrusted workspace.

Full attribution — every bundled binary, the DCG licence text (MIT with the OpenAI/Anthropic rider), and the complete generated list of bundled JavaScript dependencies by licence — is in [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md). Provenance records, pinned versions and per-platform checksums: [`docs/SEMBLE-RELEASE-GOVERNANCE.md`](docs/SEMBLE-RELEASE-GOVERNANCE.md) and [`docs/DCG-RELEASE-GOVERNANCE.md`](docs/DCG-RELEASE-GOVERNANCE.md).

<br/>

---

## 🏗️ Project Structure

> 📐 **Architecture**: how the system actually fits together — containers, components, the
> agent loop, the host/webview protocol, the trust and privacy model, and the known debt:
> [`docs/architecture.md`](docs/architecture.md). Decisions and their rationale live in
> [`docs/adr/`](docs/adr/ADR-INDEX.md).

```
roo-plus/
├── .roomodes                # custom modes (auto-generated)
├── custom-modes/            # Git submodule: custom modes library
│   ├── custom_modes.d/      # Canonical mode YAML files by category
│   ├── manifest.json        # Curation manifest
│   └── README-ROO-PLUS.md   # Submodule documentation
├── scripts/
│   └── sync-custom-modes.mjs # Custom modes conversion script
├── src/                     # Extension source
│   ├── api/                 # API provider integrations
│   ├── core/                # Core logic (task, config, webview)
│   ├── services/            # Services (MCP, terminal, auth, etc.)
│   ├── i18n/                # Internationalization
│   └── integrations/        # Editor integrations
├── webview-ui/              # React-based WebView UI
├── packages/                # Shared packages (types, core, IPC, etc.)
│   └── types/               # Message schema registries (webview-messages/, extension-messages/) — single source of truth for the typed message protocol
└── apps/                    # Applications (CLI, VS Code shim, e2e)
```

<br/>

---

## 🔄 Staying Updated

### From Zoo Code Upstream

Since Roo+ is a fork of Zoo Code, you can pull the latest security updates and features from upstream:

```bash
git fetch upstream
git merge upstream/main
```

### From Custom Modes Upstream

The curated custom modes pre-loaded with Roo+ are sourced from the [**Custom-Modes-Roo-Code**](https://github.com/jtgsystems/Custom-Modes-Roo-Code) repository by [**jtgsystems**](https://github.com/jtgsystems). A huge thank you to the original author for curating and maintaining this comprehensive agent library — this project would not exist without that foundation.

> **📌 Attribution**: [`github.com/jtgsystems/Custom-Modes-Roo-Code`](https://github.com/jtgsystems/Custom-Modes-Roo-Code)

The library is independently versioned via git submodule:

```bash
# Pull latest agents and regenerate .roomodes
pnpm run custom-modes:update

# Or manually:
cd custom-modes && git checkout main && git pull origin main && cd ..
pnpm run sync:custom-modes
```

<br/>

---

## 🗺️ Roadmap

Roo+ is stable and shipped. From here we're building, in order, the capabilities developers keep asking for — **cost control, a calmer approval experience, and knowledge that survives across sessions**:

- 🟢 **Now** — cost-aware coding (spending visibility, simple budgets, honest numbers) and smarter mode discovery & onboarding
- 🔵 **Next** — a safer "trust middle" with non-blocking approvals, and GitHub-first workflow integrations
- 🟣 **Later** — more efficiency, smarter workflows, and team collaboration

See the full **[Roadmap](ROADMAP.md)** for details and the principles behind each item.

<br/>

---

## ☕ Merch

Insulated mugs, coffee tumblers, and vanity plates — printed on demand, shipped worldwide, captioned for people who have reviewed an agent's pull request.

**[Browse the shop](https://roo-plus.printify.me/)** · shipping and returns are covered in the [pinned discussion](https://github.com/xavier-arosemena/roo-plus/discussions).

A portion of every purchase goes back into this repository. The extension itself is unchanged by it.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

- 🐛 **Report a bug**: [Open an issue](https://github.com/xavier-arosemena/roo-plus/issues/new/choose)
- 💡 **Suggest a feature**: [Open a discussion](https://github.com/xavier-arosemena/roo-plus/discussions)
- 🔀 **Submit a PR**: Fork the repo and create a pull request
- 🎯 **Add a custom mode agent**: Improve the agent library at [`custom-modes/`](custom-modes/) and submit a PR upstream

<br/>

---

## 📜 License

This project is licensed under the **Apache 2.0 License** — see the [LICENSE](LICENSE) file for details.

<br/>

---

<p align="center">
  <sub>Built with ❤️ by <a href="https://github.com/xavier-arosemena">Xavier Arosemena</a> (<a href="https://github.com/Audare-est-Facere">Audare est Facere</a>)</sub>
  <br/>
  <sub><a href="https://audareestfacere.com">Find the right solution for your SME</a></sub>
  <br/>
  <sub>Roo+ is not affiliated with Zoo Code, Roo Code, or Cline.</sub>
</p>
