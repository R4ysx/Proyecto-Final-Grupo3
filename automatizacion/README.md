# Respaldo automatico
`backup.py` se ejecuta desde el servidor Syslog (172.14.35.79) con `sudo python3 backup.py`.
Entra por SSH a los 9 equipos con IP de loopback o VLAN, guarda `show running-config` en `/srv/respaldos/<equipo>_<fecha>.cfg`.
Resultado de la prueba: **Respaldados: 9, Fallidos: 0** (captura en /evidencias-pruebas).
Requisitos: `pip3 install netmiko`, linea 15 de VTY-ACCESS y SSH habilitado en cada equipo.
