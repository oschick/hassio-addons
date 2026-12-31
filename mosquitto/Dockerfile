# 2.1.4-alpine
FROM eclipse-mosquitto@sha256:fa12172a051310efe5bcb7a6a11b77bd5faacb82cbacd7742aa758bf024fd8e4

COPY mosquitto.conf /etc/mosquitto.conf
COPY run.sh /run.sh
ENTRYPOINT ["/bin/sh", "/run.sh"]
CMD []
