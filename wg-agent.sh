#!/usr/bin/env bash
# LEAKED BY SIKIMZO

# ── تنظیمات ──
PANEL_URL="https://YOUR-PANEL.railway.app"   # آدرس پنل
AGENT_TOKEN="PASTE_AGENT_TOKEN_HERE"         # توکن از تنظیمات پنل
WG_INTERFACE="wg0"                           # نام اینترفیس وایرگارد
INTERVAL=60                                  # چند ثانیه یک‌بار گزارش شود

# ── اجرا ──
if [ -z "$AGENT_TOKEN" ] || [ "$AGENT_TOKEN" = "PASTE_AGENT_TOKEN_HERE" ]; then
  echo "❌ AGENT_TOKEN را در اسکریپت تنظیم کن."
  exit 1
fi

echo "wg-agent: شروع گزارش مصرف از $WG_INTERFACE به $PANEL_URL (هر ${INTERVAL}s)"

while true; do
  # خروجی wg show: <publickey>  <rx>  <tx>  (هر خط یک همتا)
  DATA=$(wg show "$WG_INTERFACE" transfer 2>/dev/null | awk '{printf "[\"%s\",%s,%s],", $1, $2, $3}')
  if [ -z "$DATA" ]; then
    echo "⚠️  خروجی خالی از wg show — بررسی کن اینترفیس $WG_INTERFACE هست."
    sleep "$INTERVAL"
    continue
  fi
  DATA="[${DATA%,}]"
  PAYLOAD="{\"token\":\"$AGENT_TOKEN\",\"data\":$DATA}"
  if command -v curl >/dev/null 2>&1; then
    RES=$(curl -s -m 15 -X POST "$PANEL_URL/api/agent/usage" -H "Content-Type: application/json" -d "$PAYLOAD")
  else
    RES=$(wget -q -O - --post-data "$PAYLOAD" --header "Content-Type: application/json" "$PANEL_URL/api/agent/usage")
  fi
  echo "$(date '+%H:%M:%S') → $RES"
  sleep "$INTERVAL"
done
