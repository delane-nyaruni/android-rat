# Android-RAT (Meterpreter Automation Tool)

A streamlined, Python-based CLI tool designed to automate the generation, deployment, and connection management of Android Meterpreter payloads. Built for security researchers and penetration testers to test their own devices (BYOD) and lab environments.

This tool simplifies the annoying parts of Android exploitation: generating APKs, managing session storms, handling zombie connections, and setting up ADB over Wi-Fi.

## ⚠️ Disclaimer

**This tool is for educational purposes and authorized security testing only.** 
Using this tool on devices you do not own or do not have explicit permission to test is illegal. The author is not responsible for any misuse or damage caused by this program. 

---

## ✨ Features

*   **Build Mode:** Generate `.apk` payloads using `msfvenom` with a choice of `reverse_tcp` or `reverse_https`.
*   **APK Customization:** Automatically decompile, rename, swap the icon, and re-sign the APK using `apktool`, `zipalign`, and `apksigner` (no more generic "MainActivity" names).
*   **Build History:** Automatically saves metadata (IP, port, payload, APK filename) to a local JSON database. Easily rebuild or reuse past configurations.
*   **Session Management:** Automatically kills stale `msfconsole` handlers, waits for the payload, and intelligently picks the *newest* live session when the phone triggers a "session storm."
*   **Zombie Recovery:** Auto-detects when a session has died (LMK killed the app) but the socket is still half-open, allowing you to quickly re-enter when the phone reconnects.
*   **ADB Integration:** Built-in scripts to easily switch your phone from USB to Wireless ADB for persistent shell access without relying on Meterpreter.

---

## 🛠️ Prerequisites

You must have Metasploit and the Android build tools installed on your system (Parrot OS, Kali, or Debian-based distros).

```bash
sudo apt update
sudo apt install -y metasploit-framework adb apktool zipalign apksigner# android-rat
