#!/bin/sh
# v55 AA5: git credential helper - answers git credential protocol from
# /root/ats/.env (chmod 600). No secrets stored in git config or this file.
[ "$1" = "get" ] || exit 0
tok=$(grep -E "^GH_TOKEN=" /root/ats/.env | cut -d= -f2-)
[ -n "$tok" ] || exit 0
echo "username=x-access-token"
echo "password=$tok"
