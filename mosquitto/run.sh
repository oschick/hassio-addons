#!/bin/sh
# Mosquitto drops root and wants both files private, so it gets its own copies.
set -e
for f in acl passwords; do
  [ -s "/config/$f" ] || { echo "Missing or empty: $f in this app's config folder"; exit 1; }
done
mkdir -p /run/mosquitto
cp /config/acl /config/passwords /run/mosquitto/
chmod 700 /run/mosquitto
chmod 600 /run/mosquitto/*
chown -R mosquitto:mosquitto /run/mosquitto /data
exec mosquitto -c /etc/mosquitto.conf
