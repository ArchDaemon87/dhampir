# Dhampir

<p align="center">
  <img src="assets/daphne-promo.jpg" alt="Daphne — the Dhampir mascot" width="520" />
</p>

A friendly, plain-English local AI model finder, installer, and chat app for **Omarchy**, written in **[Blood](https://github.com/anomalyco/blood)**.

*Half-vampire (written in Blood), half-human (built for everyday people to understand and use).*

## Features

- **Hardware scanning & plain-English fit ratings** — Automatically checks CPU cores, system RAM, NVIDIA (`nvidia-smi`), AMD ROCm (`rocm-smi`), and Linux sysfs DRM VRAM, then explains *why* each model fits (`GREAT FIT`, `GOOD FIT`, `TIGHT FIT`, `TOO LARGE`).
- **Curated transparent catalog** — Models grouped into **Coding**, **Research**, **Companion**, **Math**, and **General**, each showing plain-English summaries, best uses, tradeoffs, **creator**, **country of origin**, and **Hugging Face source URL**.
- **Two-segment browser** — Separates your **Installed** models (detected live via Ollama) from models **Ready to install**.
- **Managed Ollama lifecycle** — Auto-starts `ollama serve` in the background when needed and streams downloads with a crimson-rose **Dhampir progress bar** and exact percentage. Also supports LM Studio (`lms`).
- **Built-in multi-threaded chat window** — Download, install, and chat without dropping back to a raw terminal. Includes cursor editing (`Left`/`Right`/`Home`/`End`/`Delete`), mouse-wheel & `PgUp`/`PgDn`/scrollbar-drag scrolling, and a live `Pondering...` indicator.
- **Persistent chat history (`History`)** — Conversations auto-save to `$XDG_DATA_HOME/dhampir/chats/` so you can browse, resume, or delete past chats anytime (ideal for companion models).
- **CLI & TUI** — Run `dhampir` for the full interactive TUI, or use subcommands (`scan`, `browse`, `search`, `info`, `install`, `run`, `help`).

## Requirements

- [Blood](https://github.com/anomalyco/blood) (`0.0.21+`)
- Clang 16+
- Linux x86-64 or arm64 (Omarchy primary target)
- [Ollama](https://ollama.com) (recommended default backend) and/or [LM Studio](https://lmstudio.ai) CLI (`lms`)

## Build & Run

```bash
blood pkg fetch
blood check
blood test
blood build dhampir.main -o ./dhampir
./dhampir
```

## TUI Controls

- **Browse:** `j`/`k` or Arrows to move · `0`–`5` category filter · `/` search · `Enter` install & chat (or chat now if installed) · `c` chat · `h` history · `r` rescan · `q` quit
- **Chat:** `Enter` send · `Left`/`Right`/`Home`/`End` move cursor · `Backspace`/`Delete` edit · Mouse wheel / `PgUp`/`PgDn` / drag scrollbar to scroll · `Esc` back
- **History:** `j`/`k` or Arrows to move · `Enter` resume · `d` delete · `Esc` back

## Roadmap

- Live Hugging Face Hub search & catalog sync
- Local web UI (`pkg/http`)
- Anime dhampir mascot & Omarchy desktop launcher entry
- Packaging for additional Linux distributions

## Built with Blood

Dhampir exercises Blood's typed effects (`service`/`layer`/`provide`), `std.sys.MemFs` effect-based testing, structured concurrency (`PoolTasks`, `scope`, `fork`, `Channel`), `@derive(std.Json)`, pure-Blood `std.sys.Net` sockets, and `pkg/tui`.

## Mascot: Daphne

Meet **Daphne**, Dhampir's friendly half-vampire mascot:
- Promotional illustration: [`assets/daphne-promo.jpg`](assets/daphne-promo.jpg)
- Chibi illustration (ASCII-friendly): [`assets/daphne-chibi.jpg`](assets/daphne-chibi.jpg)
- Terminal ASCII art: [`assets/daphne-ascii.txt`](assets/daphne-ascii.txt)
- App icon (512×512 PNG & JPEG): [`assets/dhampir.png`](assets/dhampir.png) / [`assets/daphne-icon.jpg`](assets/daphne-icon.jpg)
- Transparent cutout icon (1024×1024 & 512×512 PNG): [`assets/dhampir-icon-transparent.png`](assets/dhampir-icon-transparent.png) / [`assets/dhampir-icon-transparent-512.png`](assets/dhampir-icon-transparent-512.png)
- Web UI icon (gothic stained-glass arch, 512×512 transparent PNG & JPEG): [`assets/dhampir-web-icon-512.png`](assets/dhampir-web-icon-512.png) / [`assets/dhampir-web-icon.jpg`](assets/dhampir-web-icon.jpg)
