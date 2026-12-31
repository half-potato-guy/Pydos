# PyDOS Dev Notes & Roadmap
**Team:** Half-Potato-Guy & Jcleo2  
**Target:** Hack Club Ship

---

## ✅ Completed
- [x] Set up GitHub repo, `.gitignore`, and MIT `LICENSE`
- [x] Create base folder structure (`utils/`, `commands/`, `games/`)
- [x] Build animated boot screen in `utils/ui.py`

---

## 🚧 In Progress
- [ ] **Core Shell (`shell.py` & `main.py`)**
  - [ ] Connect `main.py` to `start_shell()`
  - [ ] Add `COMMANDS` dictionary router
  - [ ] Test `cd`, `exit`, and Linux command fallback in iSH

---

## 📋 Up Next (Assign Tasks!)
### Core DOS Commands (`commands/`)
- [ ] `help` -- List all built-in commands and games
- [ ] `ver` -- Display PyDOS version and credits
- [ ] `cls` -- Clear terminal screen
- [ ] `dir` -- Retro DOS-style directory listing (file sizes, dates, `<DIR>` tags)
- [ ] `sysinfo` -- Show iSH system stats (uptime, Python version, memory)

### Mini-Games (`games/`)
- [ ] `guess` -- Number guessing game (quick test game)
- [ ] `snake` -- Classic terminal Snake using `curses`
- [ ] *Idea:* Blackjack, Hangman, oregon trail, tetris, minesweeper, or a mini text-adventure RPG

### Polish & Hack Club Prep
- [ ] Add ANSI colors (classic green/amber phosphor or **DOS blue/white**)
- [ ] Write a solid `README.md` with install instructions and screenshots/GIFs
- [ ] Final test on a fresh install before shipping

---

## 💡 Ideas & Bug Notes
* *Note:* Keep game files self-contained with a `play(args)` entry function so we don't get Git merge conflicts.
* *Bug tracker:* (Write any quirks or errors here)
