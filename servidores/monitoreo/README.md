# Monitoreo / Syslog (172.14.35.79)
- rsyslog: recibe UDP 514 y guarda un archivo por equipo en /var/log/remoto (`chown syslog:adm /var/log/remoto`).
- chrony: `allow 172.14.0.0/16`, `local stratum 10` (los equipos sincronizan en stratum 4).
- snmpd: `rocommunity areito 172.14.0.0/16`, UDP 161.
- tftpd-hpa: /srv/tftp, opciones `--secure --create`.
