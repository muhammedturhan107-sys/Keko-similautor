#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v java >/dev/null 2>&1; then
  echo "Java bulunamadi. Java 21 kurun."; exit 1
fi
JAVA_MAJOR="$(java -version 2>&1 | sed -n '1s/.*version "\\([0-9]*\\).*/\\1/p')"
if [ -n "$JAVA_MAJOR" ] && [ "$JAVA_MAJOR" -lt 21 ]; then
  echo "Java 21 veya ustu gerekli. Bulunan: $JAVA_MAJOR"; exit 1
fi
if [ ! -f paper.jar ]; then
  echo "paper.jar bulunamadi. Once bash setup.sh calistirin."; exit 1
fi
exec java -Xms1G -Xmx3G -XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=200 -jar paper.jar --nogui
