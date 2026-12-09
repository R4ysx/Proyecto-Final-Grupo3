# Configuraciones de red - Areíto Networks

Un archivo .txt por equipo. Se pegan completos en la consola (modo enable). Incluyen `write memory`.

## Orden de aplicacion
1. R-ISP, R-PER (borde HQ), R1-HQ, R2-HQ
2. DSW1-HQ, DSW2-HQ, luego ASW-A1..A6, SW-DC1, SW-DC2
3. R-STI, DSW1-STI, DSW2-STI, ASW-S1..S3
4. R-ROM, SW1-ROM, SW2-ROM
5. Servidores Linux (DNS, DHCP, RADIUS, etc.) - pendiente

Nota: `crypto key generate rsa modulus 2048` puede pedir confirmacion; responder y continuar.

## Cambios respecto a las configuraciones de Kevin
- HSRP v2 con preempt y balanceo por VLAN en SVIs de los DSW (HQ y Santiago); antes era router-on-a-stick sin balanceo.
- R1-HQ/R2-HQ pasan a ser nucleo L3 punto a punto con OSPF (ya no tienen subinterfaces de VLAN).
- OSPF multiarea (0/1/2), MD5, passive-interface default, default-information originate, resumenes por area.
- GRE sobre IPsec R-PER <-> R-STI / R-ROM; PAT en cada borde y NAT estatico del web (138.0.0.3).
- DHCP relay en HQ y Santiago hacia el servidor DHCP; DHCP local en R-ROM (ver nota abajo).
- SSHv2, AAA RADIUS con respaldo local, ACLs (VTY, USUARIOS-IN, SERVIDORES-IN, INTERNET-IN), port-security, DHCP snooping, DAI, QoS (DSCP EF + LLQ), NTP/Syslog/SNMP/TFTP.
- Raices STP alineadas con el HSRP activo; puertos sin uso en VLAN 666 y apagados; VLAN nativa 999.

## Puntos a probar / suposiciones
- **IOL L2 con `ip routing`**: probar primero en DSW1-HQ. Si la imagen no soporta SVI/HSRP, avisar: el plan B es el diseno de Kevin con `standby version 2` y prioridades por VLAN.
- Comandos que algunas imagenes IOL no aceptan (`hash sha256`, `ip arp inspection`, `lldp run`): si da error, comentar la linea y documentarlo (el PDF lo permite).
- Contrasenas, claves RADIUS/OSPF/VPN y el dominio `areito.com.do` son valores de laboratorio; cambiar si el grupo decide otros.
- Direcciones de servidores (VLAN 80): DNS .74, DHCP .75, WEB .76, CORREO .77, RADIUS/NFS .78, MONITOREO .79 (172.14.35.64/27).
- Interfaces: tomadas del plan de cableado acordado; verificar contra el canvas de PNETLab antes de pegar.
- Segmentos punto a punto (/30) y loopbacks son propuestas dentro de 172.14.36.0/27, 172.14.79.64/29 y 172.14.254.0/29; reflejarlos en el documento VLSM.
