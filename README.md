# Dhampir

<p align="center">
  <img src="assets/daphne-promo.jpg" alt="Daphne — the Dhampir mascot" width="520" />
</p>

A friendly, plain-English local AI model finder, installer, and chat app for **Omarchy**, written in **[Blood](https://github.com/anomalyco/blood)**.

*Half-vampire (written in Blood), half-human (built for everyday people to understand and use).*

## Features

Both the **TUI** (`dhampir`) and the **Gothic Castle Web UI** (`dhampir web`) share full feature parity and the same local data (`$XDG_DATA_HOME/dhampir/`):

1. **Models (Installed & Ready to Install)**
   - Automatically detects CPU cores, system RAM, NVIDIA (`nvidia-smi`), AMD ROCm (`rocm-smi`), and Linux sysfs DRM VRAM, then rates every model (`GREAT FIT`, `GOOD FIT`, `TIGHT FIT`, `TOO LARGE`) with a plain-English explanation of *why*.
   - Curated catalog across **Coding**, **Research**, **Companion**, **Math**, and **General**, showing creator, **country of origin**, Hugging Face source URL, tradeoffs, and install commands.
   - Live detection of models already installed in **Ollama** (`/api/tags`) and **LM Studio / Hermes** (`~/.lmstudio/models/`).
2. **Built-in Chat with Per-Chat Personalities**
   - Auto-starts `ollama serve` in the background when needed and streams downloads with a crimson-rose **Dhampir progress bar** and percentage.
   - Choose a conversation style per chat from **20 personality presets** (Default, Helpful, Concise, Blunt, Technical, Creative, Teacher, Kawaii, Catgirl, Flirty, Tsundere, Sardonic, Lover, Pirate, Shakespeare, Surfer, Noir, Uwu, Philosopher, and Hype).
   - Full cursor editing, bracketed paste, Unicode input, and smooth scrolling (mouse wheel, `PgUp`/`PgDn`, scrollbar drag).
3. **Saved Chats (`History`)**
   - Conversations auto-save atomically to `$XDG_DATA_HOME/dhampir/chats/` with their chosen personality and can be resumed or deleted from either the TUI or the Web UI.
4. **Live Hugging Face Hub Search**
   - Search live GGUF models on Hugging Face Hub with automatic plain-English name summaries, estimated hardware fit badges, and one-step inspection.
5. **"Will this run?" Link Checker**
   - Paste any Hugging Face link (from X/Twitter, Reddit, Discord, or YouTube) to inspect real GGUF file sizes against your GPU/RAM, flag vision/draft add-ons and multi-part shards, decode every part of the name, and install standalone files directly with friendly error explanations.
6. **Personality & `SOUL.md` Editor**
   - Set your default conversation style and customize a local `SOUL.md` file (shared across TUI and Web UI) with a built-in starter template.
7. **Interactive Model Name Wiki**
   - Break down confusing model names (`gemma-4-12B-it-heretic-GGUF`, `Qwen4-35B-A3B-IQ4_XS`, `DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF`, etc.) into plain English alongside a beginner-friendly glossary.
8. **Gothic Castle Web UI & Desktop-Pet Daphne**
   - `dhampir web` opens a gothic library web app with **Chibi Daphne** watching your chat — idling with cute reactions, thinking with thought bubbles while your model responds, and sipping from a blood bag while models download.

## Keyboard

| Key | Action |
| --- | --- |
| `c` / `h` / `f` / `w` / `p` / `?` | Switch to Chat, History, HF Hub, Will it run?, Personality, or Wiki |
| `r` / `q` | Rescan hardware / quit |
| `j` / `k` or `Up` / `Down` | Move selection or scroll |
| `0`–`5` | Filter Models by category |
| `/` | Search models, HF Hub, link checker, or Wiki decoder |
| `Enter` | Install & chat, resume saved chat, inspect link, or send message |
| `Ctrl+P` / `Ctrl+Shift+P` | Cycle chat personality preset |
| `Ctrl+U` | Clear search or chat input |
| `Left` / `Right` / `Home` / `End` / `Delete` | Edit chat input at cursor |
| `PgUp` / `PgDn` / Mouse wheel | Scroll chat, details, or Wiki |
| `d` | Delete selected saved chat (History) |
| `e` / `t` / `x` | Edit `SOUL.md`, load starter template, or clear (Personality) |
| `Esc` | Back / save `SOUL.md` |

## Use

```sh
dhampir                           # Interactive 7-screen TUI
dhampir web [--port 7865] [--no-open]  # Local Gothic Castle Web App (opens standalone window on Omarchy)
dhampir scan                      # Scan hardware and show top picks
dhampir browse [category]         # Browse all models or a category
dhampir search <query>            # Multi-keyword catalog search
dhampir info <model-id>           # Plain-English card & fit explanation
dhampir install <model-id>        # Download & install (--ollama|--lmstudio|--dry-run)
dhampir run <model-id>            # Chat with an installed model
dhampir --version                 # Show version
```

Desktop launcher entries and icons for Omarchy live in [`share/`](share/).

## Requirements

- [Blood](https://github.com/anomalyco/blood) (`0.0.21`)
- Clang 16+
- Linux x86-64 or arm64 (Omarchy primary target)
- `curl` (for live Hugging Face Hub lookups)
- [Ollama](https://ollama.com) (recommended default backend) and/or [LM Studio](https://lmstudio.ai) CLI (`lms`)

## Build

```sh
bin/build      # build/dhampir
bin/test       # blood check, blood test, and build verification
```

## Desktop Launcher (One-Click Web App Icon)

To launch the Gothic Castle Web App by clicking its icon in the Omarchy app launcher (`Super + Space`) with no terminal window:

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

Clicking **Dhampir Web** starts the local server silently in the background with a system tray icon (left-click to reopen, right-click to toggle desktop notifications or quit Dhampir completely) and sends desktop notifications whenever a model replies, finishes installing, or needs your attention.

## Built with Blood

Dhampir exercises Blood's typed effects (`service`/`layer`/`provide`), `std.sys.MemFs` effect-based testing, structured concurrency (`PoolTasks`, `scope`, `fork`, `Channel`), `@derive(std.Json)`, atomic filesystem writes (`Fs.write_atomic`), pure-Blood `std.sys.Net` sockets, `pkg/tui`, and `pkg/http`.

## Mascot: Daphne

Meet **Daphne**, Dhampir's friendly half-vampire mascot:
- Promotional illustration: [`assets/daphne-promo.jpg`](assets/daphne-promo.jpg)
- Chibi sprites (idle / thinking / blood bag): [`assets/daphne-chibi-idle.png`](assets/daphne-chibi-idle.png), [`assets/daphne-chibi-thinking.png`](assets/daphne-chibi-thinking.png), [`assets/daphne-chibi-bloodbag.png`](assets/daphne-chibi-bloodbag.png)
- Gothic library backdrop: [`assets/castle-bg.jpg`](assets/castle-bg.jpg)
- App launcher icons: [`share/dhampir.png`](share/dhampir.png), [`share/dhampir-web.png`](share/dhampir-web.png)

## License

MIT.
