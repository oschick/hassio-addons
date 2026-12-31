# Mosquitto (ACL)

The standard Eclipse Mosquitto image with password logins and a permissions file. The official
Home Assistant app does not enforce permissions since version 7
([issue](https://github.com/home-assistant/app-mosquitto/issues/5)).

Put two files into this app's folder under `addon_configs`, then restart the app:

- `passwords`: one line per login, made with `mosquitto_passwd -c <file> <user>`. Leave out `-c` from the
  second login on, it creates a new file.
- `acl`: the permissions, see [mosquitto.conf](https://mosquitto.org/man/mosquitto-conf-5.html), `acl_file`

A login only gets the topics listed for it in `acl`. Anything else is dropped without a log line, and a
subscription looks successful but stays empty. Home Assistant users can't log in, and the app does
not register itself with Home Assistant: enter the broker in the MQTT integration by hand.

Only one broker can use port 1883: stop any other one and turn off its start at boot.
