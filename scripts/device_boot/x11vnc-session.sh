#!/bin/sh
# v62 RB1 x11vnc wrapper (repo-owned durable version of v58 FA1): bounded wait
# (<=120s) for X socket AND slim.auth before exec x11vnc. Flags unchanged from
# the deployed v58 configuration. NO order path, NO daemon kill.
set -u
i=0
while [ $i -lt 120 ]; do
  if [ -S /tmp/.X11-unix/X0 ] && [ -f /var/run/slim.auth ]; then
    break
  fi
  sleep 1
  i=$((i + 1))
done
exec /usr/bin/x11vnc -xkb -noxrecord -noxfixes -noxdamage -display :0 -repeat \
  -nopw -wait 5 -permitfiletransfer -tightfilexfer -auth /var/run/slim.auth
