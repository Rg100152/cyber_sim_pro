<p align="center">
  <img src="assets/banner.svg" alt="Cyber-Settings Simulator Banner" width="100%">
</p>

<p align="center">
  <img src="assets/logo.svg" alt="Cyber-Settings Simulator Logo" width="160">
</p>

<h1 align="center">Cyber-Settings Simulator (cyber_sim_pro)</h1>
<p align="center"><strong>Universal Android Settings & Keyboard Fixer</strong> — a cyber-themed, 100% virtual Android settings/keyboard repair simulator for Linux terminals.</p>

<p align="center">
  <img alt="Python 3.8+" src="https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white">
  <img alt="Linux Pop!_OS" src="https://img.shields.io/badge/Linux-Pop!__OS%20%7C%20Ubuntu-48B9C7?logo=linux&logoColor=white">
  <img alt="Zero Dependencies" src="https://img.shields.io/badge/Dependencies-Zero-success">
  <img alt="License MIT" src="https://img.shields.io/badge/License-MIT-blue">
</p>

---

## ⚠️ Virtual Sandbox Disclaimer

This project is a **100% simulated tool**. It runs in an isolated virtual sandbox and makes **zero** calls to real physical USB ports, real `adb` daemons, or host system files. All device models, serial numbers, build IDs, Android IDs, and settings values are procedurally generated for UI showcase, learning, and demonstration purposes only.

## 📸 Screenshot Preview

> Add your real terminal screenshots to these paths for the best GitHub preview.

| Main UI / Telemetry | Keyboard Repair Simulation |
|---|---|
| ![Main Screenshot](assets/screenshot_main.png) | ![Repair Screenshot](assets/screenshot_repair.png) |

## ✨ Features

- **15+ brand virtual device database** with randomized models/skins (Apple, Samsung, Nokia, OnePlus, Xiaomi/Redmi/Poco, Vivo, iQOO, Oppo, Realme, Google Pixel, Motorola, Asus, Honor, Huawei, HTC, Infinix, Tecno, LG, Lenovo, Coolpad, Gionee, Intex, Letv/LeEco, Meizu, Microsoft, Nothing).
- **Cyber terminal UI**: ASCII banner, radar USB polling animation, hex memory-dump flash, and progress bars.
- **Universal Android keyboard/IME repair simulation**: mutates in-memory `system`/`secure` input flags from corrupted to fixed state.
- **Namespace inspector + grep**: browse/filter simulated `system`, `secure`, and `global` settings.
- **Auto-demo mode**: `--demo` cycles through brands automatically for hands-free presentation.
- **Zero dependencies**: Python standard library only.

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/Rg100152/cyber_sim_pro.git

# 2. Navigate into the project directory
cd cyber_sim_pro

# 3. Make the script executable
chmod +x cyber_sim_pro.py

# 4. Run in Interactive Mode
python3 cyber_sim_pro.py

# 5. Run hands-free Auto-Demo Mode
python3 cyber_sim_pro.py --demo
```

## 🧭 Control Panel

| Key | Operation | Description |
|---:|---|---|
| `1` | Dump All Settings | Displays all `system`, `secure`, and `global` key-value pairs. |
| `2` | Filter / Grep | Searches settings dynamically by keyword (e.g., `input`, `ime`, `wifi`). |
| `3` | Fix Keyboard Settings | Runs the 5-stage animated IME repair routine and updates device state. |
| `4` | Switch Brand | Opens the brand selection grid to load a new virtual smartphone. |
| `5` | Auto-Demo Loop | Cycles through all brands automatically (inspect + repair). |
| `0` | Exit | Cleanly terminates the virtual sandbox session. |

## 📄 Software Design Document

See the full design/spec here: [**SDD.md**](SDD.md)

## 📂 Project Structure

```text
cyber_sim_pro/
├── assets/
│   ├── banner.svg
│   ├── logo.svg
│   ├── screenshot_main.png      # add real screenshot
│   └── screenshot_repair.png    # add real screenshot
├── cyber_sim_pro.py             # main simulator (v4.5, includes --demo)
├── SDD.md                       # Software Design Document
├── LICENSE                      # MIT License
└── README.md
```

## 📜 License

Licensed under the [MIT License](LICENSE) © 2026 Raj Gautam.
