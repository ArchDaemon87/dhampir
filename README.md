# Dhampir

<p align="center">
  <img src="assets/daphne-promo.jpg" alt="Daphne — the Dhampir mascot" width="460" />
</p>

<p align="center">
  <strong>A friendly, plain-English local AI model finder, installer, and chat app for Omarchy — written in <a href="https://github.com/anomalyco/blood">Blood</a>.</strong><br/>
  <em>Half-vampire (written in Blood), half-human (built for everyday people to understand and use).</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/language-Blood%200.0.30-db5472?style=flat-square" alt="Written in Blood 0.0.30" />
  <img src="https://img.shields.io/badge/platform-Omarchy%20%2F%20Arch%20Linux-1e1e2e?style=flat-square" alt="Omarchy / Arch Linux" />
  <img src="https://img.shields.io/badge/UI-Gothic%20Web%20App%20%2B%20TUI%20%2B%20CLI-9e223e?style=flat-square" alt="Web UI, TUI, and CLI" />
  <img src="https://img.shields.io/badge/license-MIT-4ade80?style=flat-square" alt="MIT License" />
</p>

Local AI shouldn't feel like decoding a cipher. **Dhampir** scans your real hardware (CPU, RAM, GPU VRAM, and drive space), explains models and cryptic GGUF filenames in plain English, tells you honestly whether a model will run well on your machine *and why*, shows each model's creator and country of origin for full transparency, installs or deletes models cleanly, and gives you a private local chat workspace with customizable personalities — all from a single native binary with full parity between its **Gothic Castle Web App** and **Terminal UI (TUI)**.

<p align="center">
  <img src="docs/screenshots/web-models.jpg" alt="Dhampir Web UI — Models screen showing Installed and Ready to Install models with hardware fit badges and Daphne" width="100%" />
</p>

---

## Screenshots

### Gothic Castle Web UI (`dhampir web`)

| Chat with Gothic Speaker Headers & Chibi Daphne | Saved Chats (Shared with TUI) |
| :---: | :---: |
| ![Dhampir Web Chat](docs/screenshots/web-chat.jpg) | ![Dhampir Saved Chats](docs/screenshots/web-saved-chats.jpg) |

| Live Hugging Face Hub Search | "Will this run?" Social-Link Checker |
| :---: | :---: |
| ![Dhampir Hugging Face Hub](docs/screenshots/web-hf-hub.jpg) | ![Dhampir Will This Run](docs/screenshots/web-will-it-run.jpg) |

| Scoped Personality & `SOUL.md` (Global / Model / Chat) | Interactive Model Name Wiki & Glossary |
| :---: | :---: |
| ![Dhampir Personality and SOUL.md](docs/screenshots/web-personality.jpg) | ![Dhampir Model Name Wiki](docs/screenshots/web-wiki.jpg) |

### Terminal UI (`dhampir`)

Full feature parity in the terminal with mouse wheel, click targets, bracketed paste, and keyboard-first navigation:

<p align="center">
  <img src="docs/screenshots/tui-models.jpg" alt="Dhampir TUI — Models screen" width="100%" />
</p>

<details>
<summary><strong>More TUI screenshots (Personality, Will it run?, Hugging Face Hub, Wiki)</strong></summary>
<br/>

| TUI Scoped Personality & `SOUL.md` | TUI "Will this run?" GGUF Inspector |
| :---: | :---: |
| ![Dhampir TUI Personality](docs/screenshots/tui-personality.jpg) | ![Dhampir TUI Will This Run](docs/screenshots/tui-will-it-run.jpg) |

| TUI Live Hugging Face Hub | TUI Interactive Model Name Wiki |
| :---: | :---: |
| ![Dhampir TUI Hugging Face Hub](docs/screenshots/tui-hf-hub.jpg) | ![Dhampir TUI Wiki](docs/screenshots/tui-wiki.jpg) |

</details>

---

## Features

Both the **TUI** (`dhampir`) and the **Gothic Castle Web UI** (`dhampir web`) share the exact same local data directory (`$XDG_DATA_HOME/dhampir/`), saved chats, personality hierarchy, and hardware engine.

### 1. Hardware-Aware Onboarding, Model Discovery & Management
- **First-launch Hardware & Readiness Check:** On startup, Dhampir scans your CPU, RAM, GPU VRAM, drive space, and installed packages — flagging missing runtimes or CPU-only Ollama installs on discrete GPUs with a single copy-pasteable `sudo pacman -S ...` fix command and live **Re-check Setup** button.
- **Automatic GPU acceleration wiring:** Automatically detects `ROCm`, `CUDA`, and `Vulkan` Ollama backends, shows the active accelerator in the header, and exports `HSA_OVERRIDE_GFX_VERSION=10.3.0` on AMD RDNA 2 (`gfx1031`/`gfx1032`) or `OLLAMA_VULKAN=1` for `ollama-vulkan` when starting `ollama serve`.
- **Automatic hardware & storage scan:** Detects CPU cores, system RAM, NVIDIA (`nvidia-smi`), AMD ROCm (`rocm-smi`), Linux sysfs DRM VRAM, unified memory architectures, and available drive space (`df -Pk`).
- **Honest fit tiers in plain English:** Every model is rated `GREAT FIT`, `GOOD FIT`, `TIGHT FIT`, or `TOO LARGE` with a clear explanation of whether it runs **Full GPU**, **GPU + CPU split**, or **CPU only**.
- **Full transparency:** Curated catalog across **Coding**, **Research**, **Companion**, **Math**, and **General** showing creator, **country of origin**, Hugging Face source URL, strengths, tradeoffs, and exact CLI commands.
- **Unified local model detection:** Finds models installed via **Ollama** (both live `/api/tags` and on-disk manifests in `~/.ollama/models/manifests/` even when `ollama serve` isn't running) as well as **LM Studio / Hermes** (`~/.lmstudio/models/` and `~/.cache/lm-studio/models/`), automatically surfacing custom non-catalog local models under **Installed**.
- **Safe model removal:** Delete installed Ollama or LM Studio models directly from the **Models** screen with an explicit permanent-delete confirmation dialog and live drive-space refresh.

### 2. Built-In Private Chat, Attachments, Context Slider & Auto-Saved History
- **Seamless local runtime:** Automatically starts `ollama serve` in the background when needed and streams model pulls with a crimson-rose progress bar and percentage.
- **Image & document attachments (Web UI & TUI):** Automatically detects multimodal vision models via Ollama `/api/show` (`Vision + Docs` vs `Documents`). Attach or drag-and-drop images (`PNG`, `JPG`, `WebP`, `GIF`, `BMP`), paste screenshots (`Ctrl+V`), or attach documents (`PDF` via `pdftotext`, `DOCX`/`ODT`/`RTF`, Markdown, CSV, JSON, logs, and source code) in Web UI or TUI (`Ctrl+A` / `Ctrl+F`).
- **Hardware-safe Context Memory slider (`Context: 4K` / `Ctrl+K`):** Explains context-limit errors in plain English (what happened, why, and whether your hardware can safely go higher), provides a color-coded **Green (Full GPU) → Yellow (Tight VRAM) → Red (RAM Spillover)** slider with a hard safety cap so you can't freeze your PC, and offers 1-click **Apply & Retry**.
- **Rich chat formatting & session controls:** Roleplay `*action*` italic styling, GitHub-style dark code blocks with syntax highlighting and one-click Copy, inline per-chat `SOUL.md` editor (`Ctrl+O`), custom chat naming & renaming (`Ctrl+N` / `r`), per-chat style switcher, and auto-saving shared history (`$XDG_DATA_HOME/dhampir/chats/`).

### 3. 3-Level Personality & `SOUL.md` Engine
- **20 built-in conversation presets:** `Default`, `Helpful`, `Concise`, `Blunt`, `Technical`, `Creative`, `Teacher`, `Kawaii`, `Catgirl`, `Flirty`, `Tsundere`, `Sardonic`, `Lover`, `Pirate`, `Shakespeare`, `Surfer`, `Noir`, `Uwu`, `Philosopher`, and `Hype`.
- **Granular scope hierarchy (**Global → Per-Model → Per-Chat**):**
  1. **Global Default** — applies across all models unless overridden.
  2. **Per-Model Default** — customize the preset and `SOUL.md` for any installed model; every new chat with that model inherits it automatically.
  3. **Per-Chat Override** — override both the preset and `SOUL.md` for a single saved conversation, or click **Reset to Default** anytime to inherit cleanly again.

### 4. Live Hugging Face Hub, "Will this run?", & Model Name Wiki
- **Live Hugging Face Hub search:** Browse and search thousands of community GGUF models with automatic plain-English summaries and estimated hardware fit badges.
- **"Will this run?" social-link checker:** Paste any Hugging Face link (from X/Twitter, Reddit, Discord, or YouTube) to inspect real GGUF file sizes against your GPU/RAM, clearly separate **Main Model Downloads (Pick One)** from **Optional Add-ons & Extras** (vision `mmproj`, LoRA adapters, `MTP`/`dflash` draft helpers, and multi-part shards), label every compression format (`Q4_K_M`, `Q8_0`, etc.) in plain English, and install standalone files directly.
- **Interactive Model Name Wiki:** Paste any cryptic name (`gemma-4-12B-it-heretic-GGUF`, `Qwen4-35B-A3B-IQ4_XS`, `DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF`) to break every part into plain English alongside a beginner glossary.

### 5. Desktop-Pet Daphne & Native Omarchy Integration
- **Desktop-Pet Daphne:** Chibi Daphne lives in the corner of the Web UI looking toward your chat — idling with subtle animations, pondering with thought bubbles while models reply, and sipping from a blood bag while models download.
- **One-click standalone web app:** Launching **Dhampir Web** from the Omarchy launcher opens a dedicated frameless web app window via `omarchy-launch-webapp` with single-instance `/api/health` detection (re-clicking focuses/reopens without spawning duplicate servers).
- **Native system tray & desktop notifications:** A lightweight freedesktop `StatusNotifierItem` + `DBusMenu` tray icon keeps Daphne in your top bar while Dhampir Web runs — left-click to reopen, right-click to open Web/TUI, toggle desktop notifications, or **Quit Dhampir** (which closes both the web app window and background server cleanly). Clickable notifications alert you when a model finishes replying, completes a download, or needs attention.

---

## Under the Hood: Architecture & Engineering

Dhampir was built to put the **[Blood](https://github.com/anomalyco/blood)** programming language through a real-world desktop application workload (**~95.5% Blood** across 12,700+ lines of `.blood` source, alongside an optional PyGObject tray helper):

- **Single native binary, zero JS runtime bloat:** One compiled Blood executable (~1.5 MB) drives the CLI, full-screen TUI (`pkg/tui`), and local HTTP server (`pkg/http`) with instant startup and tiny memory overhead.
- **Typed Algebraic Effects (`service` / `layer` / `provide`):** Every external capability — hardware probing (`HardwareProbe`), filesystem (`std.sys.Fs`), sockets (`std.sys.Net`), subprocesses (`std.sys.Process`), environment (`std.sys.Env`), and clock (`std.sys.Clock`) — is declared explicitly in function signatures via `needs { ... }`. The test suite swaps real OS layers for deterministic mock layers (`FakeLaptop8GB`, `std.sys.MemFs`) to run all 35 unit tests completely offline without touching disk.
- **Structured Concurrency (`scope`, `fork`, `Channel`, `WakeChannel`):** The TUI isolates blocking work (Ollama inference, Hugging Face API fetches, scoped persona disk I/O) on a dedicated background worker inside a lexical `scope`. Results arrive over typed channels and wake the terminal event loop via `terminal.WakeChannel`, keeping input, scrolling, and rendering responsive.
- **Pure-Blood HTTP/1.1 & Streaming NDJSON Client:** Ollama chat and pull progress communicate directly over `std.sys.Net` TCP sockets with custom HTTP header splitting, chunked transfer decoding, streaming NDJSON progress parsing, and full UTF-16 surrogate-pair JSON unescaping.
- **Atomic Persistence & Deterministic Scoped Keys:** Chat sessions and `SOUL.md` files are written via `std.sys.Fs.write_atomic` (temp-file + rename) to prevent partial writes. Per-model persona directories use a filesystem-safe slug combined with a 64-bit FNV-1a hash (`persona_model_key`) so arbitrary Hugging Face/Ollama IDs containing `/`, `:`, or `.` never collide or traverse paths.
- **Defense-in-Depth Local Web Security:** The web server binds strictly to `127.0.0.1`, enforces `Origin` allowlisting and `Content-Type: application/json` CSRF checks on every `POST` route, validates all session IDs and LM Studio relative paths before any filesystem operation, and gates destructive actions behind explicit confirmation dialogs.

### Source Layout

| File | Responsibility |
| --- | --- |
| [`main.blood`](main.blood) | CLI entrypoint, subcommand routing (`scan`, `browse`, `search`, `info`, `install`, `run`, `web`), and top-level effect wiring |
| [`hardware.blood`](hardware.blood) | `HardwareProbe` effect, CPU/RAM/GPU VRAM/unified-memory & `df -Pk` drive-space detection |
| [`attachments.blood`](attachments.blood) | Image base64 persistence/rehydration, PDF/DOCX/ODT/RTF/text extraction, and desktop file picker helpers |
| [`catalog.blood`](catalog.blood) | Curated model catalog with creator/origin transparency and dynamic synthesis of non-catalog local models |
| [`matcher.blood`](matcher.blood) | Plain-English hardware fit scoring (`GreatFit` → `TooLarge`) and sorting engine |
| [`installer.blood`](installer.blood) | Pure-Blood Ollama socket client, on-disk Ollama manifest & LM Studio GGUF scanner, streaming downloads, safe model deletion |
| [`hf.blood`](hf.blood) | Live Hugging Face Hub search, repo inspection, GGUF/shard/vision/draft parser, and Model Name Wiki decoder |
| [`persona.blood`](persona.blood) | 20 conversation presets, 3-level **Global → Model → Chat** persona & `SOUL.md` persistence, and system prompt builder |
| [`sessions.blood`](sessions.blood) | Atomic JSON chat history storage, newest-first sorting, and session validation |
| [`notify.blood`](notify.blood) | Omarchy (`omarchy-notification-send`) / `notify-send` desktop notification dispatch and toggle preference |
| [`tui.blood`](tui.blood) | 7-screen interactive TUI (`pkg/tui`) with structured-concurrency worker loop |
| [`web.blood`](web.blood) | Local `pkg/http` server, CSRF protection, scoped persona/chat/install/delete APIs, single-instance launcher & tray spawning |
| [`web_html.blood`](web_html.blood) | Self-contained Gothic Castle Web UI, Chibi Daphne desktop-pet animation state machine, and interactive Wiki |
| [`share/dhampir-tray.py`](share/dhampir-tray.py) | Native PyGObject `StatusNotifierItem` + `DBusMenu` tray icon with clean full-app quit |
| [`tests.blood`](tests.blood) | 26 effect-isolated unit tests covering hardware fit, HF parsing, HTTP/JSON, manifests, deletion, notifications, and scoped personas |

---

## Keyboard Shortcuts (TUI)

| Key | Action |
| --- | --- |
| `c` / `h` / `f` / `w` / `p` / `?` | Switch to Chat, History, HF Hub, Will it run?, Personality, or Wiki |
| `r` / `q` | Rescan hardware (Models) or Reset override (Personality) / Quit |
| `j` / `k` or `Up` / `Down` | Move selection or scroll |
| `0`–`5` | Filter Models by category (`All`, `Coding`, `Research`, `Companion`, `Math`, `General`) |
| `/` | Search models, HF Hub, link checker, or Wiki decoder |
| `Enter` | Install & chat, resume saved chat, inspect link, apply style, or send message |
| `s` | Open Hardware & Readiness Check (Models) |
| `x` | Delete selected installed model (Models) or clear `SOUL.md` (Personality) |
| `d` | Delete selected saved chat with confirmation (History) |
| `m` / `c` / `r` | Cycle Target Model, cycle Saved Chat, or Reset override to default (Personality) |
| `e` / `t` | Edit `SOUL.md` or load starter template (Personality) |
| `Ctrl+P` / `Ctrl+Shift+P` | Cycle active chat personality preset (Chat) |
| `Ctrl+U` | Clear search or chat input |
| `Left` / `Right` / `Home` / `End` / `Delete` | Edit chat input at cursor |
| `PgUp` / `PgDn` / Mouse wheel | Scroll chat, details, history, HF Hub, or Wiki |
| `Esc` | Back / cancel confirmation / save `SOUL.md` |

---

## CLI Usage

```sh
dhampir                                # Interactive 7-screen TUI
dhampir web [--port 7865] [--no-open]  # Local Gothic Castle Web App (opens standalone window on Omarchy)
dhampir scan                           # Scan hardware & drive space and show top picks
dhampir browse [category]              # Browse all models or a category
dhampir search <query>                 # Multi-keyword catalog search
dhampir info <model-id>                # Plain-English card & fit explanation
dhampir install <model-id>             # Download & install (--ollama | --lmstudio | --dry-run)
dhampir run <model-id>                 # Chat with an installed model in the terminal
dhampir --version                      # Show version
```

---

## Install on Arch Linux / Omarchy (Recommended)

Pre-built Arch Linux packages (`.pkg.tar.zst`) are automatically built and tested on Arch Linux for every release on the **[GitHub Releases](https://github.com/ArchDaemon87/dhampir/releases)** page — no Blood compiler or manual file copying needed:

```sh
curl -fLO https://github.com/ArchDaemon87/dhampir/releases/download/v0.1.1/dhampir-0.1.1-1-x86_64.pkg.tar.zst
sudo pacman -U ./dhampir-0.1.1-1-x86_64.pkg.tar.zst
```

Installing the package automatically sets up everything needed for an optimal out-of-the-box experience:
- **Native binary & assets:** `/usr/bin/dhampir`, `/usr/share/dhampir/assets/`, and `/usr/share/dhampir/dhampir-tray.py`
- **Desktop integration:** App launcher entries (**Dhampir** and **Dhampir Web** in `Super + Space`), Daphne icons, and native system tray support
- **Core runtime dependencies:** `ollama`, `curl`, `python-gobject`, `libnotify`, and `hicolor-icon-theme`
- **Automatic GPU acceleration guidance:** On install, `pacman` detects your GPU vendor and prints the exact one-line command if you haven't installed GPU acceleration yet:
  - **AMD Radeon:** `sudo pacman -S ollama-rocm` *(or `ollama-vulkan` for older/integrated AMD GPUs)*
  - **NVIDIA:** `sudo pacman -S ollama-cuda`
  - **Intel Arc / Vulkan:** `sudo pacman -S ollama-vulkan`

*(If you previously installed Dhampir manually into `~/.local/bin/dhampir` or `~/.local/share/applications/dhampir*.desktop`, remove those local copies so the system package isn't shadowed.)*

---

## Build from Source

### Requirements

- [Blood](https://github.com/anomalyco/blood) (`0.0.30`)
- Clang 16+
- Linux x86-64 or arm64 (Omarchy primary target)
- `curl` (for live Hugging Face Hub lookups)
- Python 3 + `python-gobject` (optional, for the native system tray icon)
- [Ollama](https://ollama.com) (recommended default backend) and/or [LM Studio](https://lmstudio.ai) CLI (`lms`)

### Build & Test

```sh
bin/build      # Compiles native binary -> build/dhampir
bin/test       # Runs blood check, blood test (35 tests), and build verification
```

### Manual Local Desktop Launcher Setup

If building from source instead of installing the Arch package:

```sh
install -Dm755 build/dhampir ~/.local/bin/dhampir
mkdir -p ~/.local/share/dhampir/assets
cp assets/* ~/.local/share/dhampir/assets/
install -Dm755 share/dhampir-tray.py ~/.local/share/dhampir/dhampir-tray.py
install -Dm644 share/dhampir.png ~/.local/share/icons/hicolor/512x512/apps/dhampir.png
install -Dm644 share/dhampir-web.png ~/.local/share/icons/hicolor/512x512/apps/dhampir-web.png
install -Dm644 share/dhampir-tray.png ~/.local/share/icons/hicolor/256x256/apps/dhampir-tray.png
install -Dm644 share/dhampir.desktop ~/.local/share/applications/dhampir.desktop
install -Dm644 share/dhampir-web.desktop ~/.local/share/applications/dhampir-web.desktop
update-desktop-database ~/.local/share/applications
```

Clicking **Dhampir Web** starts the local server silently with Daphne's tray icon in your bar. Right-click the tray icon to toggle desktop notifications, launch the TUI, or **Quit Dhampir** completely (closing both the web app window and background server).

---

## Mascot: Daphne

Meet **Daphne**, Dhampir's friendly half-vampire mascot:
- Promotional illustration: [`assets/daphne-promo.jpg`](assets/daphne-promo.jpg)
- Chibi sprites (idle / thinking / blood bag): [`assets/daphne-chibi-idle.png`](assets/daphne-chibi-idle.png), [`assets/daphne-chibi-thinking.png`](assets/daphne-chibi-thinking.png), [`assets/daphne-chibi-bloodbag.png`](assets/daphne-chibi-bloodbag.png)
- Gothic library backdrop: [`assets/castle-bg.jpg`](assets/castle-bg.jpg)
- App & tray icons: [`share/dhampir.png`](share/dhampir.png), [`share/dhampir-web.png`](share/dhampir-web.png), [`share/dhampir-tray.png`](share/dhampir-tray.png)

## Contributors & Credits

- **Vince ([@ArchDaemon87](https://github.com/ArchDaemon87))** — Creator, product vision, UX design, testing, and direction
- **Google Antigravity / Gemini** — AI development, architecture, testing, and Daphne mascot artwork collaboration

## License

[MIT](LICENSE).
