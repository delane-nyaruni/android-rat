#!/usr/bin/env python3
"""
cli.py — unified entry point.
"""

import sys, shutil
from android_rat import builder, connector

def check_dependencies():
    missing = []
    for tool in ("msfvenom", "msfconsole", "apktool", "zipalign", "apksigner", "adb"):
        if not shutil.which(tool):
            missing.append(tool)
    
    if missing:
        print("\n[!] Missing system dependencies:")
        for m in missing:
            print(f"    - {m}")
        print("\n[!] Please install them via apt before continuing.")
        print("    sudo apt install apktool zipalign apksigner metasploit-framework adb\n")
        input("[enter] to continue anyway (some features may fail)...")

def main():
    print("=" * 60)
    print("  android-shell.py — build + handler (entry point)")
    print("=" * 60)

    check_dependencies()

    # migrate legacy metadata once
    try:
        builder.migrate_legacy()
    except Exception:
        pass

    while True:
        print("\n  Main menu:")
        print("    1) BUILD    — generate APK / history / ADB setup")
        print("    2) CONNECT  — pick build, launch handler, catch session")
        print("    3) LIST BUILDS (history + APK status)")
        print("    4) SHOW network interfaces")
        print("    5) CLEANUP stale handlers")
        print("    6) ADB / USB setup  (run devices-usb.bash)")
        print("    7) ADB reconnect only  (already in TCP mode)")
        print("    8) Exit")
        print("=" * 60)
        c = input("[?] Choice [2]: ").strip() or "2"

        if c == "1":
            builder.build_mode()
        elif c == "2":
            connector.connect_mode()
        elif c == "3":
            builder.list_builds()
            input("\n[enter] to continue...")
        elif c == "4":
            builder.show_network()
            input("\n[enter] to continue...")
        elif c == "5":
            connector.kill_stale()
            port = builder.prompt_int("[?] Port to verify", 4444)
            connector.free_port(port)
            input("\n[enter] to continue...")
        elif c == "6":
            builder.adb_setup_mode()
            input("\n[enter] to continue...")
        elif c == "7":
            builder.adb_reconnect_only()
            input("\n[enter] to continue...")
        elif c == "8":
            sys.exit(0)
        else:
            print("[!] Invalid choice")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] Interrupted.")
        sys.exit(0)