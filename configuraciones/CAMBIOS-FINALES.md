# Ajustes aplicados despues de las configuraciones base

Se hicieron durante las pruebas con los servidores. Si se reconstruye la red, aplicarlos tras el archivo base de cada equipo.

## R-ISP (salida a Internet real por Cloud0)
```
interface Ethernet0/3
 description HACIA INTERNET REAL
 ip address dhcp
 ip nat outside
interface range Ethernet0/0 - 2
 ip nat inside
access-list 10 permit 138.0.0.0 0.0.0.15
ip nat inside source list 10 interface Ethernet0/3 overload
```

## DSW1-HQ y DSW2-HQ (ACL de servidores)
```
ip access-list extended SERVIDORES-IN
 no deny ip any any log
 permit tcp 172.14.35.64 0.0.0.31 any eq 53
 permit tcp 172.14.35.64 0.0.0.31 any eq 80
 permit tcp 172.14.35.64 0.0.0.31 any eq 443
 permit tcp 172.14.35.64 0.0.0.31 any eq 25
 permit tcp host 172.14.35.79 any eq 22
 deny ip any any log
```

## Todos los equipos (SSH desde el servidor de monitoreo para el respaldo)
```
ip access-list standard VTY-ACCESS
 15 permit host 172.14.35.79
```

## R-PER (SSH no estaba habilitado)
```
ip domain-name areito.com.do
crypto key generate rsa modulus 2048
ip ssh version 2
```

## DSW1-HQ (syslog)
```
logging host 172.14.35.79
logging trap informational
```
