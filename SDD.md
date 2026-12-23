# Software Design Document (SDD)

## Document Control

- **Project Name:** Universal Android Settings & Keyboard Fixer (`cyber_sim_pro`)
- **Version:** 4.5 (100% Virtual Simulation Edition)
- **Target Environment:** Linux Terminal (Pop!_OS / Ubuntu / Debian)
- **Tech Stack:** Python 3.x Standard Library (`os`, `sys`, `time`, `random`)
- **Hardware Dependency:** None (100% Isolated Virtual Sandbox — Zero Real USB/ADB Calls)

---

## 1. Introduction & Purpose

### 1.1 Purpose

This document outlines the architecture, functional specifications, data models, data flow, and terminal UI design for Cyber-Settings Simulator v4.0. The software acts as a cyber-themed CLI sandbox that emulates USB smartphone detection, displays multi-brand device telemetry (system, secure, and global tables), and simulates an automated Android keyboard/IME repair workflow.

### 1.2 Scope

- Operates strictly in an offline, simulated environment with zero interaction with physical USB ports or real `adb` daemons.
- Supports a large multi-brand virtual database (15+ brand groups; 600+ model entries including Apple, Samsung, Nokia, OnePlus, Xiaomi/Redmi/Poco, Vivo, iQOO, Oppo, Realme, Google Pixel, Motorola, Asus, Honor, Huawei, HTC, Infinix, Tecno, LG, Lenovo, Coolpad, Gionee, Intex, Letv/LeEco, Meizu, Microsoft, Nothing) with dynamic model randomization.
- Simulates state mutation from `CORRUPTED / GLITCH DETECTED` to `OPTIMIZED & FIXED (100% HEALTHY)` within the in-memory settings dictionary.
- Provides an **Auto-Demo Loop Mode** (`--demo` / menu option `[5]`) that cycles through brands, inspects input settings, and runs the repair simulation hands-free.

---

## 2. Software Requirements Specification (SRS)

### 2.1 Functional Requirements (FR)

| Req ID | Feature | Specification |
|---|---|---|
| FR-01 | Brand Selection Grid | Render a 3-column interactive terminal grid allowing users to pick any of the 15 supported brands or trigger random selection (`[R]`). |
| FR-02 | Dynamic Telemetry Generator | Generate a realistic virtual device object containing randomized serial IDs, build numbers, Android IDs, and brand-specific OS skins/IMEs. |
| FR-03 | Animated USB Handshake | Execute a radar polling animation, hexadecimal memory dump flash, and multi-stage progress bars upon device connection. |
| FR-04 | Settings Table Viewer | Display formatted `key => value` entries across simulated `system`, `secure`, and `global` namespaces. |
| FR-05 | Keyword Grep Engine | Filter displayed settings entries in real time using case-insensitive substring matching. |
| FR-06 | Keyboard Repair Simulator | Execute a 5-stage animated repair routine that updates in-memory IME, auto-caps, spell-checker, and soft-keyboard flags. |
| FR-07 | Auto-Demo Loop Mode | Provide `--demo` CLI flag and menu option `[5]` to cycle through all brands automatically, run inspection + repair, and continue hands-free. |

### 2.2 Non-Functional Requirements (NFR)

- **NFR-01 (Zero External Libraries):** Built solely with Python's built-in modules (`random`, `time`, `os`, `sys`) for instant execution without `pip` dependencies.
- **NFR-02 (Safety & Isolation):** Guarantees zero modification to host filesystems or connected physical USB hardware.
- **NFR-03 (Visual Polish):** Uses ANSI escape sequences (Neon Green, Electric Cyan, Neon Magenta, Crimson Red) and Unicode box-drawing characters for high-contrast terminal rendering.

---

## 3. System Architecture

The application uses a **4-Component In-Memory Sandbox Architecture**:

```text
+---------------------------+      +------------------------------+
| 1. Brand/Model Database   | ---> | 2. Virtual Device Generator  |
| (ALL_BRANDS_DB)           |      | (generate_fake_device)       |
+---------------------------+      +---------------+--------------+
                                                   |
                                                   v
+---------------------------+      +------------------------------+
| 4. Command Dispatcher /   | <--> | 3. Simulation & Render Engine|
|    State Mutator          |      | (animations, card, tables,   |
| (menu loop, repair)       |      |  repair progress)            |
+---------------------------+      +------------------------------+
                 \______________________________/
                                |
                                v
                 +------------------------------+
                 | In-Memory Device State Dict  |
                 | (telemetry + settings)       |
                 +------------------------------+
```

**Component responsibilities:**
- **Brand/Model Database:** Static catalog of 15 brands with models, OS skins, and default IMEs.
- **Virtual Device Generator:** Produces a randomized device object (serial, build, Android ID, patch, corrupted keyboard state).
- **Simulation & Render Engine:** Handles banner/radar/hex/progress animations and formatted terminal output.
- **Command Dispatcher / State Mutator:** Routes user actions (dump/filter/repair/switch/exit) and applies repair mutations to in-memory state only.

---

## 4. Data Flow Diagrams (DFD)

### 4.1 Level 0: Context Diagram

```text
+------------------+     Menu Selections      +-------------------------+
|   Terminal User  | -----------------------> |  cyber_sim_pro v4.0     |
|   (Operator)     | <----------------------- |  (Python Virtual Engine)|
+------------------+   Animated Cyber UI      +-------------------------+
                                                          |
                                                          v
                                              +-------------------------+
                                              |  In-Memory Brand DB &   |
                                              |  Simulated State Dict   |
                                              +-------------------------+
```

### 4.2 Level 1: Internal Process Flow

```text
[User] ---> (1. Select Brand / Random) ---> [1.0 Virtual Device Generator]
                                                      |
                                         (Build Synthetic Telemetry)
                                                      v
                                            [2.0 Animation Engine]
                                         (Radar + Hex Flash + Bars)
                                                      |
                                                      v
[User] ---> (2. Control Panel Input) -----> [3.0 Command Dispatcher]
                                                      |
                    +---------------------------------+---------------------------------+
                    | (Choice 1/2: View/Grep)         | (Choice 3: Fix KB)              | (Choice 4: Switch)
                    v                                 v                                 v
        [4.0 Settings Table Renderer]     [5.0 Keyboard Repair Engine]      [Reset & Loop to 1.0]
                    |                                 |
                    +------------> [Updated Terminal Card & Output] <-------------------+
```

---

## 5. System Workflow (Execution Flowchart)

```text
  [START: Run 'python3 cyber_sim_pro.py']
                     |
                     v
  [Clear Screen & Render 3D ASCII Banner]
                     |
                     v
  +---> [Display 15-Brand Selection Grid (or 'R' for Random)]
  |                  |
  |                  v
  |     [Synthesize Fake Device Telemetry & Corrupted KB State]
  |                  |
  |                  v
  |     [Play Radar Scan -> Hex Memory Flash -> Progress Bars]
  |                  |
  |                  v
  |     [Render Boxed Device Telemetry Card]
  |                  |
  |                  v
  |     [Display Cyber Control Panel: 1. Dump | 2. Filter | 3. Fix KB | 4. Switch | 5. Demo | 0. Exit]
  |                  |
  |                  +--- '5' ---> [Auto-Demo Loop across all brands] -------------+
  |                  |
  |                  +--- '1' ---> [Print System, Secure, Global Tables] --------+
  |                  |                                                           |
  |                  +--- '2' ---> [Prompt Keyword & Filter Output] -------------+
  |                  |                                                           |
  |                  +--- '3' ---> [Run 5-Step KB Repair & Update Card State] ---+
  |                  |                                                           |
  |                  +--- '4' ---> [Clear Screen & Select New Brand] ------------+
  |                  |
  |                  +--- '0' ---> [Close Virtual Sandbox] -> [END]
```

---

## 6. User Interface Design (UI/UX Mockups)

### 6.1 Telemetry Card (After Keyboard Repair)

```text
╔══════════════════════════════════════════════════════════════════╗
║ TARGET DEVICE TELEMETRY (SIMULATED)                              ║
╠══════════════════════════════════════════════════════════════════╣
║  BRAND          : Samsung                                        ║
║  MODEL          : Galaxy S24 Ultra (SM-S928B)                    ║
║  VIRTUAL SERIAL : SA84920XK42                                    ║
║  OS VERSION     : Android 14 (One UI 6.1)                        ║
║  SECURITY PATCH : 2026-08-05                                     ║
║  KEYBOARD STATE : OPTIMIZED & FIXED (100% HEALTHY)               ║
╚══════════════════════════════════════════════════════════════════╝
```

### 6.2 Keyboard Repair Animation Output

```text
[⚡] EXECUTING UNIVERSAL ANDROID KEYBOARD REPAIR ENGINE...
────────────────────────────────────────────────────────────────────
  0x4821: 9A4F 11C0 E82B 77D1 004F 88A2 3C19 F02E 5B7A 19D4
  0x7390: 2E1B 6F4A C902 44E1 8D3C 109F A72B 55E0 31C8 9F04

  ├─ Flushing Corrupt IME Cache       ▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰ 100%
  ├─ Resetting Gboard / System Keyboa ▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰ 100%
  ├─ Fixing Touch Latency & Pop-up Fl ▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰ 100%
  ├─ Enabling Auto-Caps & Spell Check ▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰ 100%
  ├─ Syncing Secure Input Table       ▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰ 100%

[✔] KEYBOARD SUCCESSFULLY REPAIRED ON Galaxy S24 Ultra (SM-S928B)!
  ├─ Virtual Patch 1 : ime set com.google.android.inputmethod.latin/.LatinIME
  ├─ Virtual Patch 2 : settings put secure show_ime_with_hard_keyboard 1
  └─ Result          : Typing Lag, Missing Pop-up & Keyboard Crash Fixed!
────────────────────────────────────────────────────────────────────
```

---

## 7. Data Dictionary (Simulated State Schema)

### 7.1 Repair-Mutated Keys

| Key Path | Data Type | Initial (Glitched) Value | Repaired State Value |
|---|---|---|---|
| `keyboard_status` | String | `"CORRUPTED / GLITCH DETECTED"` | `"OPTIMIZED & FIXED (100% HEALTHY)"` |
| `secure.default_input_method` | String | Brand OEM IME (e.g., `HoneyBoardService`) | `com.google.android.inputmethod.latin/.LatinIME` |
| `secure.enabled_input_methods` | String | `"<OEM_IME>:null_broken_ime"` | `com.google.android.inputmethod.latin/.LatinIME` |
| `secure.show_ime_with_hard_keyboard` | String | `"0"` | `"1"` |
| `secure.spell_checker_enabled` | String | `"0"` | `"1"` |
| `system.auto_caps` | String | `"0"` | `"1"` |
| `system.auto_replace` | String | `"0"` | `"1"` |
| `system.auto_punctuate` | String | `"0"` | `"1"` |
| `system.keyboard_vibration_intensity` | String | `"0"` | `"2"` |
| `system.touch_sensitivity` | String | `"0"` | `"1"` |
| `system.pointer_speed` | String | `"0"` | `"1"` |

### 7.2 Additional Simulated Settings (Sample)

| Namespace | Example Keys |
|---|---|
| `system` | `screen_brightness`, `screen_brightness_mode`, `screen_off_timeout`, `volume_ring/music/alarm/notification`, `font_scale`, `haptic_feedback_enabled`, `vibrate_when_ringing`, `dtmf_tone`, `sound_effects_enabled`, `show_password`, `time_12_24`, `date_format` |
| `secure` | `autofill_service`, `backup_enabled`, `lockscreen_sounds_enabled`, `double_tap_to_wake`, `location_mode`, `install_non_market_apps`, `bluetooth_name`, `android_id` |
| `global` | `adb_enabled`, `airplane_mode_on`, `wifi_on`, `bluetooth_on`, `mobile_data`, `data_roaming`, `auto_time`, `auto_time_zone`, `development_settings_enabled`, `stay_on_while_plugged_in`, `window/transition/animator_duration_scale`, `low_power`, `charging_sounds_enabled` |

---

## 8. Error Handling & Operational Boundaries

- **Input Sanitization:** Invalid menu entries print `[!] INVALID OPTION` in red without breaking the main `while` loop; invalid brand selections automatically fall back to a random brand from `ALL_BRANDS_DB`.
- **Clean Exit (SIGINT):** Pressing `Ctrl+C` traps `KeyboardInterrupt` and prints `[!] SESSION ABORTED.` before exiting cleanly (`sys.exit(0)`).
- **Simulation Disclaimer:** All serial numbers, build IDs, Android IDs, and settings tables are procedurally generated for visual demonstration and training purposes only.
