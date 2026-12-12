#!/usr/bin/env bash
# devices-usb.bash — one-time USB -> Wi-Fi ADB switchover
# Usage:  ./devices-usb.bash [PHONE_IP] [PORT]
# Defaults: 192.168.43.152  and  5555
set -e

PHONE_IP="${1:-192.168.43.152}"
PORT="${2:-5555}"

if ! command -v adb >/dev/null 2>&1; then
  echo "[-] adb not installed. Run: sudo apt install adb" >&2
  exit 1
fi

echo "=== Step 1: current USB devices ==="
adb devices

echo ""
echo "=== Step 2: enable TCP mode on port ${PORT} ==="
adb tcpip "${PORT}"
sleep 2

echo ""
echo "=== Step 3: UNPLUG the USB cable now ==="
read -r -p "Press Enter when the cable is unplugged... "

echo ""
echo "=== Step 4: connecting over Wi-Fi to ${PHONE_IP}:${PORT} ==="
adb connect "${PHONE_IP}:${PORT}"

echo ""
echo "=== Step 5: final device list ==="
adb devices