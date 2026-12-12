# Android-RAT (Meterpreter Automation Tool)
A streamlined, Python-based CLI tool designed to automate the generation, deployment, and connection management of Android Meterpreter payloads. Built for security researchers and penetration testers.

This tool simplifies the decoupled parts of Android exploitation: generating APKs, managing session storms, handling zombie connections, and setting up ADB over Wi-Fi.

## Disclaimer

**This tool is for educational purposes and authorized security testing only.** 
Using this tool on devices you do not own or do not have explicit permission to test is illegal. The author is not responsible for any misuse or damage caused by this program. 

---

## Features

*   **Build Mode:** Generate `.apk` payloads using `msfvenom` with a choice of `reverse_tcp` or `reverse_https`.
*   **APK Customization:** Automatically decompile, rename, swap the icon, and re-sign the APK using `apktool`, `zipalign`, and `apksigner` (no more generic "MainActivity" names).
*   **Build History:** Automatically saves metadata (IP, port, payload, APK filename) to a local JSON database. Easily rebuild or reuse past configurations.
*   **Session Management:** Automatically kills stale `msfconsole` handlers, waits for the payload, and intelligently picks the *newest* live session when the phone triggers a "session storm."
*   **Zombie Recovery:** Auto-detects when a session has died (LMK killed the app) but the socket is still half-open, allowing you to quickly re-enter when the phone reconnects.
*   **ADB Integration:** Built-in scripts to easily switch your phone from USB to Wireless ADB for persistent shell access without relying on Meterpreter.

---

## Prerequisites

You must have Metasploit and the Android build tools installed on your system (Parrot OS, Kali, or Debian-based distros).

---

## Installation

Copy and paste this entire block into your terminal. It will install all system dependencies, configure `pipx`, install the tool globally from your GitHub repository, and launch it.

```bash
sudo apt update
sudo apt install -y metasploit-framework adb apktool zipalign apksigner pipx
pipx ensurepath
source ~/.bashrc
```

##  Install Android-RAT from your GitHub repository
```bash
pipx install git+https://github.com/delane-nyaruni/android-rat.git
```

##  Launch the tool
From the console input the tool name to launch the tool
```bash
android-rat
```

## Upgrading
To get the latest tool upgrade
```bash
pipx install --force git+https://github.com/delane-nyaruni/android-rat.git
```

## Known Issues
Low-RAM Phones, Session Storms, HTTPS vs TCP.

## Credits
Delane Nyaruni

## License
MIT