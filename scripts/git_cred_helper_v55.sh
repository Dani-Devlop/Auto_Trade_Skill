#!/bin/sh
[ "$1" = "get" ] || exit 0
tok=$(grep -E "^GH_TOKEN=" /root/ats/.env | cut -d= -f2-)
[ -n "$tok" ] || exit 0
echo "username=x-access-token"
echo "password=$tok"
