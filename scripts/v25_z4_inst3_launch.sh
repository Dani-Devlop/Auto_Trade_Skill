#!/bin/sh
sh /root/launch_mt5_inst3.sh
sleep 5
free -m | head -2 | tail -1
ps -eo pid,args | grep terminal64 | grep -v grep
