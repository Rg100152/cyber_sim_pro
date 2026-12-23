#!/usr/bin/env python3
import time
import sys
import os
import random

# ANSI Cyber Color Palette
G = "\033[92m"      # Neon Green
DG = "\033[32m"     # Dark Matrix Green
C = "\033[96m"      # Electric Cyan
Y = "\033[93m"      # Cyber Yellow
R = "\033[91m"      # Crimson Red
M = "\033[95m"      # Neon Magenta
W = "\033[97m"      # Pure White
B = "\033[1m"       # Bold
DIM = "\033[2m"     # Dim
RST = "\033[0m"     # Reset

BANNER = f"""{G}{B}
   ▄████▄▓██   ██▓ ▄▄▄▄   ▓█████  ██▀███      ██████ ▓█████▄▄▄█████▓
  ▒██▀ ▀█ ▒██  ██▒▓█████▄ ▓█   ▀ ▓██ ▒ ██▒  ▒██    ▒ ▓█   ▀▓  ██▒ ▓▒
  ▒▓█    ▄ ▒██ ██░▒██▒ ▄██▒███   ▓██ ░▄█ ▒  ░ ▓██▄   ▒███  ▒ ▓██░ ▒░
  ▒▓▓▄ ▄██▒░ ▐██▓░░██░█▀  ▒▓█  ▄ ▒██▀▀█▄      ▒   ██▒▒▓█  ▄░ ▓██▓ ░
  ▒ ▓███▀ ░░ ██▒▓░░▓█  ▀█▓░▒████▒░██▓ ▒██▒  ▒██████▒▒░▒████▒ ▒██▒ ░
  ░ ░▒ ▒  ░ ██▒▒▒ ░▒▓███▀▒░░ ▒░ ░░ ▒▓ ░▒▓░  ▒ ▒▓▒ ▒ ░░░ ▒░ ░ ▒ ░░
    ░  ▒  ▓██ ░▒░ ▒░▒   ░  ░ ░  ░  ░▒ ░ ▒░  ░ ░▒  ░ ░ ░ ░  ░   ░
{C}  ╔══════════════════════════════════════════════════════════════════╗
  ║   UNIVERSAL ANDROID SETTINGS & KEYBOARD FIXER [SIMULATOR v4.5]   ║
  ║        [ 100% VIRTUAL SANDBOX // ZERO REAL HARDWARE LINK ]       ║
  ╚══════════════════════════════════════════════════════════════════╝{RST}
"""

# Massive Fake Database of All Major Phone Companies & Models
ALL_BRANDS_DB = {
    "Apple": {
        "models": [
            "iPhone 5", "iPhone 5s", "iPhone SE", "iPhone 6", "iPhone 6s", "iPhone 6 Plus", "iPhone 6s Plus",
            "iPhone 7", "iPhone 8", "iPhone 7 Plus", "iPhone 8 Plus", "iPhone X", "iPhone Xs", "iPhone XR", "iPhone XS Max",
            "iPhone 11", "iPhone 11 Pro", "iPhone 11 Pro Max", "iPhone 12", "iPhone 12 Pro", "iPhone 12 Mini", "iPhone 12 Pro Max",
            "iPhone 6 (Logo Cut)", "iPhone 6s (Logo Cut)", "iPhone 6 Plus (Logo Cut)", "iPhone 6s Plus (Logo Cut)",
            "iPhone 7 (Logo Cut)", "iPhone 8 (Logo Cut)", "iPhone 7 Plus (Logo Cut)", "iPhone 8 Plus (Logo Cut)",
            "iPhone X (Logo Cut)", "iPhone Xs (Logo Cut)", "iPhone Xs Max (Logo Cut)", "iPhone XR (Logo Cut)"
        ],
        "os": "iOS 17 (Simulated)",
        "ime": "com.apple.keyboard/.DefaultIME"
    },
    "Samsung": {
        "models": [
            "Galaxy S24 Ultra (SM-S928B)", "Galaxy A55 5G (SM-A556E)", "Galaxy M34 5G (SM-M346B)", "Galaxy Z Fold 6 (SM-F956B)",
            "Galaxy A10", "Galaxy A10s", "Galaxy A20", "Galaxy A20s", "Galaxy A21s", "Galaxy A30", "Galaxy A30s", "Galaxy A12",
            "Galaxy A31", "Galaxy A32", "Galaxy A40", "Galaxy A50", "Galaxy A50s", "Galaxy A51", "Galaxy A70", "Galaxy A70s",
            "Galaxy A71", "Galaxy A80", "Galaxy M02", "Galaxy M02s", "Galaxy M10", "Galaxy M10s", "Galaxy M11", "Galaxy M12",
            "Galaxy M20", "Galaxy M21", "Galaxy M30", "Galaxy M30s", "Galaxy M31", "Galaxy M31s", "Galaxy M40", "Galaxy M51",
            "Galaxy F41", "Galaxy F62", "Galaxy Note 8", "Galaxy Note 9", "Galaxy Note 10", "Galaxy Note 10 Lite", "Galaxy Note 10 Pro",
            "Galaxy Note 20", "Galaxy S4", "Galaxy S5", "Galaxy S6", "Galaxy S6 Edge", "Galaxy S6 Edge Plus", "Galaxy S7", "Galaxy S7 Edge",
            "Galaxy S8", "Galaxy S8 Plus", "Galaxy S9", "Galaxy S9 Plus", "Galaxy S10", "Galaxy S10 Plus", "Galaxy S10E", "Galaxy S10 Lite",
            "Galaxy S20", "Galaxy S20 Plus", "Galaxy S20 Ultra", "Galaxy S20 FE", "Galaxy A2 Core", "Galaxy A3 2015", "Galaxy A3 2016",
            "Galaxy A3 2017", "Galaxy A5 2015", "Galaxy A5 2016", "Galaxy A5 2017", "Galaxy A6", "Galaxy A6 Plus", "Galaxy A7 2015",
            "Galaxy A7 2016", "Galaxy A7 2017", "Galaxy A7 2018", "Galaxy A8 2015", "Galaxy A8 Plus", "Galaxy A8 Star", "Galaxy A9 2018",
            "Galaxy A9 Pro", "Galaxy C7 Pro", "Galaxy C9 Pro", "Galaxy E5", "Galaxy E7", "Galaxy Grand 2", "Galaxy Grand Max", "Galaxy Grand Prime",
            "Galaxy J2 2015", "Galaxy J2 2016", "Galaxy J2 2017", "Galaxy J2 2018", "Galaxy J2 Core", "Galaxy J2 Pro", "Galaxy J3 2015",
            "Galaxy J3 2016", "Galaxy J3 2017", "Galaxy J3 Pro", "Galaxy J4", "Galaxy J4 Plus", "Galaxy J5 2015", "Galaxy J5 2016",
            "Galaxy J5 Prime", "Galaxy J5 Pro", "Galaxy J6", "Galaxy J6 Plus", "Galaxy J7 2015", "Galaxy J7 2016", "Galaxy J7 Duo",
            "Galaxy J7 Max", "Galaxy J7 Nxt", "Galaxy J7 Plus", "Galaxy J7 Prime", "Galaxy J7 Prime 2", "Galaxy J7 Pro", "Galaxy J8",
            "Galaxy On5", "Galaxy On5 Pro", "Galaxy On6", "Galaxy On7", "Galaxy On7 2016", "Galaxy On7 Pro", "Galaxy On8", "Galaxy On8 2018",
            "Galaxy On Max", "Galaxy On Nxt"
        ],
        "os": "Android 14 (One UI 6.1)",
        "ime": "com.samsung.android.honeyboard/.service.HoneyBoardService"
    },
    "OnePlus": {
        "models": [
            "OnePlus 12 5G (CPH2573)", "OnePlus Nord CE 4 (CPH2613)", "OnePlus 11R 5G (CPH2487)", "OnePlus Open (CPH2551)",
            "OnePlus 2", "OnePlus 3", "OnePlus 3T", "OnePlus 5", "OnePlus 5T", "OnePlus 6", "OnePlus 6T",
            "OnePlus 7", "OnePlus 7 Pro", "OnePlus 7T", "OnePlus 7T Pro", "OnePlus X", "OnePlus 8", "OnePlus 8 Pro", "OnePlus Nord"
        ],
        "os": "Android 14 (OxygenOS 14.1)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Xiaomi / Redmi / Poco": {
        "models": [
            "Xiaomi 14 Ultra (24030PN60G)", "Xiaomi 13 Pro (2210132G)", "Xiaomi Pad 6 (23043RP34I)", "Mi 4", "Mi 4i", "Mi 5",
            "Mi A1", "Mi A2", "Mi A3", "Mi Max", "Mi Max 2", "Mi Mix 2", "Poco F1", "Poco X2", "Poco X3", "Poco M2", "Poco M2 Pro",
            "Redmi 1S", "Redmi 3S", "Redmi 3S Prime", "Redmi 4", "Redmi 4A", "Redmi 5", "Redmi 5A", "Redmi 6", "Redmi 6 Pro",
            "Redmi 6A", "Redmi 7", "Redmi 7A", "Redmi 8", "Redmi 8A", "Redmi Go", "Redmi K20", "Redmi K20 Pro", "Redmi K30",
            "Redmi Note 3", "Redmi Note 4", "Redmi Note 4G / Note Prime", "Redmi Note 5", "Redmi Note 5 Pro", "Redmi Note 6 Pro",
            "Redmi Note 7", "Redmi Note 7 Pro", "Redmi Note 7s", "Redmi Note 8", "Redmi Note 8 Pro", "Redmi Note 8T", "Redmi Note 9",
            "Redmi Note 9 Pro / Note 9 Pro Max", "Redmi 9 Prime", "Redmi 9i / Redmi 9A", "Redmi 9 / Redmi 9C", "Redmi 9 Power",
            "Mi 10i", "Mi 10T", "Redmi Y1", "Redmi Y1 Lite", "Redmi Y2", "Redmi Y3", "Redmi 12 5G (23076RN4BI)", "Redmi Note 13 Pro+ 5G (23090RA98I)"
        ],
        "os": "Android 14 (MIUI/HyperOS)",
        "ime": "com.miui.inputmethod/.InputService"
    },
    "Vivo": {
        "models": [
            "Vivo X100 Pro (V2309)", "Vivo V30 Pro 5G (V2319)", "Vivo T3 5G (V2334)", "Vivo Nex", "Vivo Nex A", "Vivo S1 / Z1x",
            "Vivo V1", "Vivo V1 Max", "Vivo V3", "Vivo V3 Max", "Vivo V5", "Vivo V5 Plus", "Vivo V5s", "Vivo V7", "Vivo V7 Plus",
            "Vivo V9", "Vivo V9 Pro", "Vivo V9 Youth", "Vivo V11", "Vivo V11 Pro", "Vivo V15", "Vivo V15 Pro", "Vivo V17", "Vivo V17 Pro",
            "Vivo V19", "Vivo V20", "Vivo V20 SE", "Vivo V20 Pro", "Vivo X21", "Vivo X5 Pro", "Vivo Y12 / Y15 / Y17 / U10", "Vivo Y21L",
            "Vivo Y51L", "Vivo Y53", "Vivo Y55", "Vivo Y55L", "Vivo Y55s", "Vivo Y66", "Vivo Y69", "Vivo Y71", "Vivo Y81", "Vivo Y81i",
            "Vivo Y83", "Vivo Y83 Pro", "Vivo Y90 / Y91i", "Vivo Y91 / Y93 / Y95", "Vivo Y97", "Vivo Z1 Pro / Z1", "Vivo Y19 / U20 / U3",
            "Vivo Y12s", "Vivo X50 Pro", "Vivo X50", "Vivo S1 Pro", "Vivo Y20s", "Vivo Y20a", "Vivo Y20 2021", "Vivo Y20i", "Vivo Y20 G",
            "Vivo Y51 / Y31 / Y51A", "Vivo Y20", "Vivo Y30 / Y50"
        ],
        "os": "Android 14 (Funtouch OS 14)",
        "ime": "com.vivo.ai.ime/.VivoImeService"
    },
    "iQOO": {
        "models": ["iQOO 12 5G (I2301)", "iQOO Neo 9 Pro (I2304)", "iQOO Z9 5G (I2302)"],
        "os": "Android 14 (Funtouch OS 14)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Oppo": {
        "models": [
            "OPPO Find X7 Ultra (PHY110)", "OPPO Reno 11 Pro 5G (CPH2607)", "OPPO F25 Pro 5G (CPH2603)",
            "Oppo A1K", "Oppo A37", "Oppo A3s", "Oppo A5", "Oppo A5 (2020)", "Oppo A5s", "Oppo A57", "Oppo A7", "Oppo A71", "Oppo A77",
            "Oppo A83", "Oppo A9", "Oppo A9 (2020)", "Oppo F1", "Oppo F1 Plus", "Oppo F11", "Oppo F11 Pro", "Oppo F1S", "Oppo F3", "Oppo F3 Plus",
            "Oppo F5", "Oppo F5 Youth", "Oppo F7", "Oppo F7 Youth", "Oppo F9", "Oppo F9 Pro", "Oppo F15", "Oppo F17", "Oppo F17 Pro", "Oppo Find X",
            "Oppo K1", "Oppo K3", "Oppo Neo 7", "Oppo R17", "Oppo R17 Pro", "Oppo R7 Lite", "Oppo Reno", "Oppo Reno 2", "Oppo Reno 2F", "Oppo Reno 2Z",
            "Oppo Reno 10X Zoom", "Oppo Reno 3 Pro", "Oppo Reno 4 Pro", "Oppo Reno 5 Pro 5G", "Oppo A31", "Oppo A12", "Oppo A92", "Oppo A52", "Oppo A53", "Oppo A15 / A15s"
        ],
        "os": "Android 14 (ColorOS 14.0)",
        "ime": "com.coloros.inputmethod/.ColorIme"
    },
    "Realme": {
        "models": [
            "Realme GT 6 (RMX3851)", "Realme 12 Pro+ 5G (RMX3840)", "Realme Narzo 70 Pro (RMX3868)",
            "Realme 1", "Realme 2", "Realme 2 Pro", "Realme 3", "Realme 3i", "Realme 3 Pro", "Realme 5 / 5s / 5i / Narzo 10",
            "Realme 6 / 6i", "Realme 6 Pro", "Realme 7", "Realme 7 Pro", "Realme 7i", "Realme 8", "Realme C1", "Realme C2", "Realme C3",
            "Realme C11", "Realme C12", "Realme C15", "Realme C17", "Realme X", "Realme X2 Pro", "Realme XT", "Realme X50 Pro", "Realme X3",
            "Realme X7", "Realme X7 Pro", "Realme Narzo 20 Pro", "Realme Narzo 30 Pro", "Realme U1"
        ],
        "os": "Android 14 (Realme UI 5.0)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Nokia": {
        "models": [
            "Nokia 2", "Nokia 2.1", "Nokia 3", "Nokia 3.1", "Nokia 3.2", "Nokia 3.1 Plus", "Nokia 3310 (2017)", "Nokia 4.2",
            "Nokia 5", "Nokia 5.1", "Nokia 5.1 Plus", "Nokia 6", "Nokia 6 2018", "Nokia 6.1", "Nokia 6.1 Plus", "Nokia 7 Plus",
            "Nokia 7.1", "Nokia 7.2", "Nokia 8", "Nokia 8 Sirocco", "Nokia 8.1", "Nokia 9 PureView"
        ],
        "os": "Android 11 (Android One - Simulated)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Google Pixel": {
        "models": [
            "Pixel 9 Pro XL (GZC4K)", "Pixel 8a (G8HHN)", "Pixel 7 Pro (GP4BC)", "Pixel", "Pixel 2", "Pixel 3", "Pixel 3 XL",
            "Pixel 3a", "Pixel 3a XL", "Pixel 4", "Pixel 4 XL", "Pixel XL", "Pixel XL 2"
        ],
        "os": "Android 15 (Stock Pixel UI)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Motorola": {
        "models": [
            "Moto Edge 50 Ultra (XT2401-1)", "Moto G85 5G (XT2427-3)", "Moto Razr 50 Ultra (XT2451-3)",
            "Moto C", "Moto C Plus", "Moto E2", "Moto E3", "Moto E3 Power", "Moto E4", "Moto E4 Plus", "Moto E5", "Moto E5 Plus",
            "Moto G", "Moto G2", "Moto G3", "Moto G4", "Moto G4 Play", "Moto G4 Plus", "Moto G5", "Moto G5 Plus", "Moto G5S", "Moto G5S Plus",
            "Moto G6", "Moto G6 Play", "Moto G6 Plus", "Moto G7", "Moto M", "Moto One Power", "Moto One Vision", "Moto X Force", "Moto X Play 32 GB",
            "Moto X Style", "Moto X4", "Moto Z", "Moto Z Force", "Moto Z Play", "Moto Z2 Play"
        ],
        "os": "Android 14 (Hello UI)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Asus": {
        "models": [
            "Zenfone 3S Max", "Zenfone 4 Selfie Pro", "Zenfone 5 Lite", "Zenfone 5Z", "Zenfone 6", "Zenfone 6Z",
            "Zenfone Lite L1", "Zenfone Max M1", "Zenfone Max M2", "Zenfone Max Pro M1", "Zenfone Max Pro M2",
            "ROG Phone 8 Pro (AI2401)", "Zenfone 11 Ultra (AI2401_H)"
        ],
        "os": "Android 14 (ZenUI/ROG UI)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Honor": {
        "models": [
            "Honor 10", "Honor 10 Lite", "Honor 20", "Honor 20 Pro", "Honor 20i", "Honor 4C", "Honor 4X", "Honor 5A", "Honor 6", "Honor 6X",
            "Honor 7", "Honor 7A", "Honor 7C", "Honor 7S", "Honor 7X", "Honor 8", "Honor 8 Pro", "Honor 8A", "Honor 8C", "Honor 8X", "Honor 9 Lite",
            "Honor 9i", "Honor 9N", "Honor 9X Pro (Y9s)", "Honor Enjoy 5", "Honor Holly 2 Plus", "Honor Magic 2", "Honor Mate 20 Pro", "Honor Nova 3i",
            "Honor P10", "Honor P10 Plus", "Honor P20 Lite", "Honor P20 Pro", "Honor P30 Lite", "Honor P30 Pro", "Honor P8", "Honor Play",
            "Honor View 10", "Honor View 20", "Honor Y9 2019"
        ],
        "os": "Android 10 (Magic UI - Simulated)",
        "ime": "com.huawei.ime/.ImeService"
    },
    "Huawei": {
        "models": ["Huawei Y9s / 9X Pro"],
        "os": "Android 10 (EMUI - Simulated)",
        "ime": "com.huawei.ime/.ImeService"
    },
    "HTC": {
        "models": [
            "HTC 10 Pro", "HTC 728", "HTC 816", "HTC 820", "HTC 820 G Plus", "HTC 825", "HTC 826", "HTC 828", "HTC 830",
            "HTC Bolt", "HTC M10", "HTC M9 Plus", "HTC One A9", "HTC U Ultra", "HTC U11"
        ],
        "os": "Android 8.0 (Sense UI - Simulated)",
        "ime": "com.htc.sense.ime/.HTCIME"
    },
    "Infinix": {
        "models": ["Infinix GT 20 Pro (X6871)", "Infinix Note 40 Pro+ (X6851B)", "Infinix Zero 30 5G (X6731)", "Infinix Note 5"],
        "os": "Android 14 (XOS 14)",
        "ime": "com.transsion.inputmethod/.XosIme"
    },
    "Tecno": {
        "models": ["Tecno Camon 30 Premier (CL9)", "Tecno Pova 6 Pro 5G (LI9)", "Tecno Phantom V Fold (AD10)"],
        "os": "Android 14 (HiOS 14)",
        "ime": "com.transsion.inputmethod/.HiIme"
    },
    "LG": {
        "models": ["LG G3", "LG G3 Beat", "LG G5", "LG G6", "LG G7 Plus ThinQ", "LG K10 2017", "LG K8", "LG Nexus 5", "LG Nexus 5X", "LG Q6", "LG Q6 Plus", "LG Q7", "LG X Power"],
        "os": "Android 10 (LG UX - Simulated)",
        "ime": "com.lge.ime/.LgeImeImpl"
    },
    "Lenovo": {
        "models": [
            "Lenovo A6000", "Lenovo A6000 Plus", "Lenovo A6010", "Lenovo A6010 Plus", "Lenovo A6600", "Lenovo K3 Note", "Lenovo K4 Note",
            "Lenovo K5 Note", "Lenovo K6 Note", "Lenovo K6 Power", "Lenovo K8", "Lenovo K8 Note", "Lenovo K8 Plus", "Lenovo P1", "Lenovo P1 Max",
            "Lenovo Phab 2", "Lenovo Phab 2 Plus", "Lenovo Vibe K5", "Lenovo Vibe K5 Plus", "Lenovo Vibe P2", "Lenovo Vibe X3",
            "Lenovo Z2 Pro", "Lenovo Zuk Z2", "Lenovo Zuk Z2 Plus", "Lenovo Zuk Z1"
        ],
        "os": "Android 9 (ZUI - Simulated)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Coolpad": {
        "models": ["Coolpad Cool 1", "Coolpad Max", "Coolpad Mega 2.5D", "Coolpad Note 5"],
        "os": "Android 7.1 (Cool UI - Simulated)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Gionee": {
        "models": ["Gionee A1", "Gionee A1 Lite", "Gionee Elife S7", "Gionee F103", "Gionee F103 Pro", "Gionee M5", "Gionee M5 Lite", "Gionee M5 Plus", "Gionee S6", "Gionee S6 Pro", "Gionee S6S"],
        "os": "Android 7.0 (Amigo OS - Simulated)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Intex": {
        "models": ["Intex Aqua Power Plus"],
        "os": "Android 6.0 (Simulated)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Letv / LeEco": {
        "models": ["Letv 1S", "Letv 2 Max", "Letv 2S"],
        "os": "Android 6.0 (EUI - Simulated)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    },
    "Meizu": {
        "models": ["Meizu M3 Note"],
        "os": "Android 7.0 (Flyme - Simulated)",
        "ime": "com.meizu.flyme.input/.ImeService"
    },
    "Microsoft": {
        "models": ["Microsoft Lumia 540"],
        "os": "Windows Phone 8.1 (Simulated)",
        "ime": "com.microsoft.keyboard/.ImeService"
    },
    "Nothing": {
        "models": ["Nothing Phone (2a) Plus (A142P)", "Nothing Phone (2) (A065)", "CMF Phone 1 (A015)"],
        "os": "Android 14 (Nothing OS 2.6)",
        "ime": "com.google.android.inputmethod.latin/.LatinIME"
    }
}


def generate_fake_device(brand_name):
    info = ALL_BRANDS_DB[brand_name]
    model = random.choice(info["models"])
    serial = f"{brand_name[:2].upper()}{random.randint(10000, 99999)}X{random.choice(['A', 'B', 'Z', 'K'])}{random.randint(10, 99)}"

    return {
        "brand": brand_name,
        "model": model,
        "serial": serial,
        "os": info["os"],
        "patch": f"2026-{random.randint(1, 12):02d}-05",
        "build": f"UP1A.{random.randint(240101, 261201)}.00{random.randint(1, 9)}",
        "keyboard_status": "CORRUPTED / GLITCH DETECTED",
        "settings": {
            "system": {
                "screen_brightness": str(random.randint(90, 220)),
                "screen_brightness_mode": str(random.choice([0, 1])),
                "screen_off_timeout": str(random.choice([30000, 60000, 120000, 300000])),
                "volume_ring": str(random.randint(8, 15)),
                "volume_music": str(random.randint(5, 15)),
                "volume_alarm": str(random.randint(6, 15)),
                "volume_notification": str(random.randint(3, 10)),
                "font_scale": random.choice(["0.85", "1.0", "1.1", "1.15"]),
                "haptic_feedback_enabled": "1",
                "vibrate_when_ringing": str(random.choice([0, 1])),
                "dtmf_tone": "1",
                "sound_effects_enabled": "1",
                "auto_caps": "0",
                "auto_replace": "0",
                "auto_punctuate": "0",
                "show_password": "1",
                "pointer_speed": "0",
                "touch_sensitivity": "0",
                "keyboard_vibration_intensity": "0",
                "time_12_24": random.choice(["12", "24"]),
                "date_format": random.choice(["dd-MM-yyyy", "MM-dd-yyyy", "yyyy-MM-dd"])
            },
            "secure": {
                "default_input_method": info["ime"],
                "enabled_input_methods": f"{info['ime']}:null_broken_ime",
                "show_ime_with_hard_keyboard": "0",
                "spell_checker_enabled": "0",
                "autofill_service": "com.google.android.gms/.autofill.service.AutofillService",
                "backup_enabled": "1",
                "lockscreen_sounds_enabled": "1",
                "double_tap_to_wake": str(random.choice([0, 1])),
                "location_mode": str(random.choice([0, 3])),
                "install_non_market_apps": "0",
                "bluetooth_name": f"{brand_name} {model.split('(')[0].strip()}",
                "android_id": f"{random.getrandbits(48):012x}"
            },
            "global": {
                "adb_enabled": "1",
                "airplane_mode_on": "0",
                "wifi_on": "1",
                "bluetooth_on": str(random.choice([0, 1])),
                "mobile_data": "1",
                "data_roaming": "0",
                "auto_time": "1",
                "auto_time_zone": "1",
                "development_settings_enabled": "1",
                "stay_on_while_plugged_in": "0",
                "window_animation_scale": random.choice(["0.5", "1.0", "1.0"]),
                "transition_animation_scale": random.choice(["0.5", "1.0", "1.0"]),
                "animator_duration_scale": random.choice(["0.5", "1.0", "1.0"]),
                "low_power": "0",
                "charging_sounds_enabled": "1"
            }
        }
    }


def matrix_hex_flash(lines=6):
    chars = "0123456789ABCDEF"
    for _ in range(lines):
        row = " ".join("".join(random.choice(chars) for _ in range(4)) for _ in range(10))
        print(f"  {DG}{DIM}0x{random.randint(1000, 9999)}: {row}{RST}")
        time.sleep(0.05)


def animate_progress(label, duration=0.9):
    width = 28
    for i in range(width + 1):
        pct = int((i / width) * 100)
        filled = "▰" * i
        empty = "▱" * (width - i)
        sys.stdout.write(f"\r{C}  ├─ {label:<30} {G}{filled}{DG}{empty} {Y}{pct:3d}%{RST}")
        sys.stdout.flush()
        time.sleep(duration / width)
    print()


def connect_simulation(brand_name):
    os.system("clear")
    print(BANNER)
    radar = ["( •   )", "(  •  )", "(   • )", "(    •)", "(   • )", "(  •  )"]
    for i in range(14):
        sys.stdout.write(f"\r{C}{radar[i % len(radar)]} SCANNING VIRTUAL USB BUS FOR TARGET DEVICE...{RST}")
        sys.stdout.flush()
        time.sleep(0.07)

    print(f"\r{Y}[!] VIRTUAL USB DEVICE DETECTED -> BYPASSING RSA LOCK...          {RST}")
    time.sleep(0.4)
    matrix_hex_flash(5)
    print()
    animate_progress("Injecting Virtual ADB Daemon", 0.7)
    animate_progress("Reading System Partitions", 0.7)
    print(f"\n{G}{B}[✔] CONNECTION ESTABLISHED // SANDBOX READY!{RST}\n")


def show_device_card(dev):
    kb_color = R if "CORRUPTED" in dev["keyboard_status"] else G
    print(f"{DG}╔{'═' * 66}╗{RST}")
    print(f"{DG}║{RST} {C}{B}TARGET DEVICE TELEMETRY (SIMULATED){RST}{' ' * 30}{DG}║{RST}")
    print(f"{DG}╠{'═' * 66}╣{RST}")
    print(f"{DG}║{RST}  {G}BRAND          :{RST} {W}{B}{dev['brand']:<46}{RST}{DG}║{RST}")
    print(f"{DG}║{RST}  {G}MODEL          :{RST} {W}{B}{dev['model']:<46}{RST}{DG}║{RST}")
    print(f"{DG}║{RST}  {G}VIRTUAL SERIAL :{RST} {C}{dev['serial']:<46}{RST}{DG}║{RST}")
    print(f"{DG}║{RST}  {G}OS VERSION     :{RST} {Y}{dev['os']:<46}{RST}{DG}║{RST}")
    print(f"{DG}║{RST}  {G}SECURITY PATCH :{RST} {G}{dev['patch']:<46}{RST}{DG}║{RST}")
    print(f"{DG}║{RST}  {G}KEYBOARD STATE :{RST} {kb_color}{B}{dev['keyboard_status']:<46}{RST}{DG}║{RST}")
    print(f"{DG}╚{'═' * 66}╝{RST}")


def dump_settings(dev, keyword=""):
    count = 0
    for ns, kv in dev["settings"].items():
        print(f"\n{C}{B}[+] NAMESPACE: [{ns.upper()}]{RST}")
        for k, v in kv.items():
            if keyword and keyword.lower() not in k.lower() and keyword.lower() not in v.lower():
                continue
            print(f"  {DG}├─{RST} {G}{k:<34}{RST} {C}=>{RST} {Y}{v}{RST}")
            count += 1
    print(f"\n{G}[✔] TOTAL FAKE ENTRIES DISPLAYED: {B}{count}{RST}")


def repair_keyboard(dev):
    print(f"\n{M}{B}[⚡] EXECUTING UNIVERSAL ANDROID KEYBOARD REPAIR ENGINE...{RST}")
    print(f"{DG}{'─' * 68}{RST}")
    matrix_hex_flash(4)
    print()

    tasks = [
        ("Flushing Corrupt IME Cache", 0.6),
        ("Resetting Gboard / System Keyboard", 0.7),
        ("Fixing Touch Latency & Pop-up Flag", 0.6),
        ("Enabling Auto-Caps & Spell Checker", 0.6),
        ("Syncing Secure Input Table", 0.5)
    ]
    for t, d in tasks:
        animate_progress(t, d)

    clean_ime = "com.google.android.inputmethod.latin/com.android.inputmethod.latin.LatinIME"
    dev["keyboard_status"] = "OPTIMIZED & FIXED (100% HEALTHY)"
    dev["settings"]["secure"]["default_input_method"] = clean_ime
    dev["settings"]["secure"]["enabled_input_methods"] = clean_ime
    dev["settings"]["secure"]["show_ime_with_hard_keyboard"] = "1"
    dev["settings"]["secure"]["spell_checker_enabled"] = "1"
    dev["settings"]["system"]["auto_caps"] = "1"
    dev["settings"]["system"]["auto_replace"] = "1"
    dev["settings"]["system"]["auto_punctuate"] = "1"
    dev["settings"]["system"]["keyboard_vibration_intensity"] = "2"
    dev["settings"]["system"]["touch_sensitivity"] = "1"
    dev["settings"]["system"]["pointer_speed"] = "1"

    print(f"\n{G}{B}[✔] KEYBOARD SUCCESSFULLY REPAIRED ON {dev['model']}!{RST}")
    print(f"  {C}├─ Virtual Patch 1 :{RST} {W}ime set {clean_ime}{RST}")
    print(f"  {C}├─ Virtual Patch 2 :{RST} {W}settings put secure show_ime_with_hard_keyboard 1{RST}")
    print(f"  {C}└─ Result          :{RST} {G}Typing Lag, Missing Pop-up & Keyboard Crash Fixed!{RST}")
    print(f"{DG}{'─' * 68}{RST}")


def choose_brand_menu():
    brands = list(ALL_BRANDS_DB.keys())
    print(f"\n{C}{B}SELECT SMARTPHONE BRAND TO SIMULATE USB CONNECTION:{RST}")
    print(f"{DG}{'─' * 68}{RST}")
    for i in range(0, len(brands), 3):
        row_str = ""
        for j in range(3):
            if i + j < len(brands):
                idx = i + j + 1
                b_name = brands[i + j]
                row_str += f"  {G}[{idx:2d}]{RST} {W}{b_name:<15}{RST}"
        print(row_str)
    print(f"{DG}{'─' * 68}{RST}")
    print(f"  {Y}[ R]{RST} {W}Connect Random Phone Brand & Model{RST}")
    sel = input(f"\n{G}fake-usb@simulator:~# {RST}").strip().upper()
    if sel == "R" or sel == "":
        return random.choice(brands)
    if sel.isdigit() and 1 <= int(sel) <= len(brands):
        return brands[int(sel) - 1]
    return random.choice(brands)


def run_auto_demo(pause=1.2):
    """Hands-free demo: cycle through all brands, inspect, repair, then continue."""
    brands = list(ALL_BRANDS_DB.keys())
    print(f"\n{M}{B}[AUTO-DEMO] Cycling through {len(brands)} brands... Press Ctrl+C to stop.{RST}")
    time.sleep(1)
    for brand in brands:
        device = generate_fake_device(brand)
        connect_simulation(brand)
        show_device_card(device)
        print(f"\n{C}{B}[AUTO-DEMO] Inspecting input/keyboard-related settings...{RST}")
        dump_settings(device, "input")
        time.sleep(pause)
        repair_keyboard(device)
        show_device_card(device)
        print(f"\n{Y}[AUTO-DEMO] Next brand in {pause:.1f}s...{RST}")
        time.sleep(pause)
    print(f"\n{G}{B}[✔] AUTO-DEMO COMPLETE — all brands cycled.{RST}")


def main():
    try:
        if "--demo" in sys.argv:
            os.system("clear")
            print(BANNER)
            run_auto_demo()
            return

        os.system("clear")
        print(BANNER)
        brand = choose_brand_menu()
        device = generate_fake_device(brand)
        connect_simulation(brand)
        show_device_card(device)

        while True:
            print(f"\n{C}{B}CYBER CONTROL PANEL [{device['brand']}]:{RST}")
            print(f"  {G}[1]{RST} View All Simulated Settings (System / Secure / Global)")
            print(f"  {G}[2]{RST} Filter Settings by Keyword (e.g., input, ime, wifi, brightness)")
            print(f"  {M}[3]{RST} Fix Keyboard Settings (Universal Android IME Repair)")
            print(f"  {Y}[4]{RST} Switch Smartphone Brand / Model")
            print(f"  {C}[5]{RST} Auto-Demo Loop (cycle all brands)")
            print(f"  {R}[0]{RST} Exit Simulator")
            choice = input(f"\n{G}root@cyber-sim:~# {RST}").strip()

            if choice == "1":
                dump_settings(device)
            elif choice == "2":
                kw = input(f"{C}Enter keyword to grep: {RST}").strip()
                dump_settings(device, kw)
            elif choice == "3":
                repair_keyboard(device)
                show_device_card(device)
            elif choice == "4":
                os.system("clear")
                print(BANNER)
                brand = choose_brand_menu()
                device = generate_fake_device(brand)
                connect_simulation(brand)
                show_device_card(device)
            elif choice == "5":
                run_auto_demo()
                os.system("clear")
                print(BANNER)
                brand = choose_brand_menu()
                device = generate_fake_device(brand)
                connect_simulation(brand)
                show_device_card(device)
            elif choice == "0":
                print(f"\n{R}[!] CLOSING VIRTUAL SANDBOX... GOODBYE.{RST}")
                break
            else:
                print(f"{R}[!] INVALID OPTION{RST}")
    except KeyboardInterrupt:
        print(f"\n{R}[!] SESSION ABORTED.{RST}")
        sys.exit(0)


if __name__ == "__main__":
    main()
