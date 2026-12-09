# Servidores Linux (Ubuntu MATE 20.04) - VLAN 80, 172.14.35.64/27, gateway 172.14.35.65
| Servidor | IP | Servicio |
|---|---|---|
| DNS | 172.14.35.74 | bind9 (areito.com.do, reenvio a Internet) |
| DHCP | 172.14.35.75 | isc-dhcp-server (VLAN 10 a 60 por relay) |
| WEB | 172.14.35.76 | nginx HTTP/HTTPS (NAT estatico 138.0.0.3) |
| CORREO | 172.14.35.77 | postfix + dovecot |
| NFS-RADIUS | 172.14.35.78 | FreeRADIUS + NFS |
| Syslog/MON | 172.14.35.79 | rsyslog, chrony, snmpd, tftpd-hpa |

Las claves son de laboratorio (cisco123). Los paquetes se instalaron con un enlace temporal a Internet que se retiro al terminar.
