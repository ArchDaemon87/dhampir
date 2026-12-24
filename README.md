# Dhampir

<p align="center">
  <img src="assets/daphne-promo.jpg" alt="Daphne — the Dhampir mascot" width="520" />
</p>

A friendly, plain-English local AI model finder, installer, and chat app for **Omarchy**, written in **[Blood](https://github.com/anomalyco/blood)**.

*Half-vampire (written in Blood), half-human (built for everyday people to understand and use).*

## Features

Both the **TUI** (`dhampir`) and the **Gothic Castle Web UI** (`dhampir web`) share full feature parity and the exact same local data (`$XDG_DATA_HOME/dhampir/`):

1. **Models (Installed & Ready to Install)**
   - Automatically detects CPU cores, system RAM, NVIDIA (`nvidia-smi`), AMD ROCm (`rocm-smi`), and Linux sysfs DRM VRAM, then rates every model (`GREAT FIT`, `GOOD FIT`, `TIGHT FIT`, `TOO LARGE`) with a plain-English explanation of *why*.
   - Curated catalog across **Coding**, **Research**, **Companion**, **Math**, and **General**, showing creator, **country of origin**, Hugging Face source URL, tradeoffs, and install commands.
   - Live detection of models already installed in **Ollama** (`/api/tags`) and **LM Studio / Hermes** (`~/.lmstudio/models/`).
2. **Built-in Chat with Per-Chat Personalities**
   - Auto-starts `ollama serve` in the background when needed and streams downloads with a crimson-rose **Dhampir progress bar** and percentage.
   - Choose a conversation style per chat from **20 personality presets** (including Default, Helpful, Concise, Blunt, Technical, Creative, Teacher, Kawaii, Catgirl, Flirty, Tsundere, Sardonic, Lover, Pirate, Shakespeare, Surfer, Noir, Uwu, Philosopher, and Hype).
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

## Requirements

- [Blood](https://github.com/anomalyco/blood) (`0.0.21+`)
- Clang 16+
- Linux x86-64 or arm64 (Omarchy primary target)
- `curl` (for live Hugging Face Hub lookups)
- [Ollama](https://ollama.com) (recommended default backend) and/or [LM Studio](https://lmstudio.ai) CLI (`lms`)

## Build & Run

```bash
blood pkg fetch
blood check
blood test
blood build dhampir.main -o ./dhampir

# Launch the interactive TUI
./dhampir

# Launch the local Gothic Castle Web UI (default port 7865)
./dhampir web
./dhampir web --port 8080
```

## CLI Subcommands

- `dhampir` / `dhampir tui` — Launch the 7-screen interactive TUI
- `dhampir web [--port PORT]` — Launch the local web UI and open your browser
- `dhampir scan` — Scan hardware and show top model picks
- `dhampir browse [category]` (alias: `list`) — Browse all models or filter by `coding`, `research`, `companion`, `math`, `general`
- `dhampir search <query>` — Multi-keyword search across names, goals, creators, and countries
- `dhampir info <model-id>` (alias: `show`) — Plain-English card & fit explanation
- `dhampir install <model-id> [--ollama|--lmstudio] [--dry-run]` — Download & install a model
- `dhampir run <model-id> [--ollama|--lmstudio]` (alias: `chat`) — Start chatting with a model
- `dhampir --version` / `dhampir help` — Version and help text

## TUI Controls

- **Top navigation:** Click any tab or press `c` (Chat), `h` (History), `f` (HF Hub), `w` (Will it run?), `p` (Personality), `?` (Wiki), `r` (Rescan), `q` (Quit)
- **Models:** `j`/`k` or Arrows to move · `0`–`5` category filter · `/` search (`Ctrl+U` clear) · `Enter` install & chat (or chat now) · Mouse wheel scrolls list or detail pane
- **Chat:** `Enter` send · `Ctrl+P` / `Ctrl+Shift+P` cycle chat personality · `Ctrl+U` clear · `Left`/`Right`/`Home`/`End`/`Delete` edit · Bracketed paste · Mouse wheel / `PgUp`/`PgDn` / drag scrollbar
- **History:** `j`/`k` move · `Enter` resume · `d` delete · `Esc` back
- **HF Hub & Will it run?:** `/` search or paste link · `j`/`k` move · `Enter` inspect / install standalone GGUF
- **Personality:** `j`/`k` move · `Enter` set default style · `e` edit `SOUL.md` (`Esc` saves) · `t` starter template · `x` clear
- **Wiki:** `/` decode any model name · `1`–`4` examples · `j`/`k` or wheel scroll

## Built with Blood

Dhampir exercises Blood's typed effects (`service`/`layer`/`provide`), `std.sys.MemFs` effect-based testing, structured concurrency (`PoolTasks`, `scope`, `fork`, `Channel`), `@derive(std.Json)`, atomic filesystem writes (`Fs.write_atomic`), pure-Blood `std.sys.Net` sockets, `pkg/tui`, and `pkg/http`.

## Mascot: Daphne

Meet **Daphne**, Dhampir's friendly half-vampire mascot:
- Promotional illustration: [`assets/daphne-promo.jpg`](assets/daphne-promo.jpg)
- Chibi sprites (idle / thinking / blood bag): [`assets/daphne-chibi-idle.png`](assets/daphne-chibi-idle.png), [`assets/daphne-chibi-thinking.png`](assets/daphne-chibi-thinking.png), [`assets/daphne-chibi-bloodbag.png`](assets/daphne-chibi-bloodbag.png)
- Gothic library backdrop: [`assets/castle-bg.jpg`](assets/castle-bg.jpg)
- TUI & transparent app icons: [`assets/dhampir.png`](assets/dhampir.png), [`assets/dhampir-icon-transparent-512.png`](assets/dhampir-icon-transparent-512.png)
- Web UI icon (gothic stained-glass arch): [`assets/dhampir-web-icon-512.png`](assets/dhampir-web-icon-512.png)
