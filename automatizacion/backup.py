#!/usr/bin/env python3
"""Respaldo automatico de configuraciones por SSH (Netmiko). Areito Networks."""
import os, datetime
from netmiko import ConnectHandler

USER = "admin"
PASS = "cisco123"
SECRET = "cisco123"
CARPETA = "/srv/respaldos"
EQUIPOS = {
    "DSW1-HQ": "172.14.35.66",
    "DSW2-HQ": "172.14.35.67",
    "R1-HQ": "1.1.1.2",
    "R2-HQ": "1.1.1.3",
    "R-PER": "1.1.1.1",
    "R-STI": "2.2.2.1",
    "DSW1-STI": "2.2.2.2",
    "DSW2-STI": "2.2.2.3",
    "R-ROM": "3.3.3.1",
}
os.makedirs(CARPETA, exist_ok=True)
fecha = datetime.datetime.now().strftime("%Y%m%d-%H%M")
ok, fallo = [], []
for nombre, ip in EQUIPOS.items():
    try:
        con = ConnectHandler(device_type="cisco_ios", host=ip, username=USER,
                             password=PASS, secret=SECRET, timeout=20)
        con.enable()
        cfg = con.send_command("show running-config")
        con.disconnect()
        ruta = f"{CARPETA}/{nombre}_{fecha}.cfg"
        open(ruta, "w").write(cfg)
        ok.append(nombre)
        print(f"[OK]    {nombre} ({ip}) -> {ruta}")
    except Exception as e:
        fallo.append(nombre)
        print(f"[FALLO] {nombre} ({ip}): {str(e)[:80]}")
print(f"\nRespaldados: {len(ok)}  Fallidos: {len(fallo)}")
