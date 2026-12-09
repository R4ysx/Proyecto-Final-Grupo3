<p align="center">
  <img src="assets/banner-areito.svg" alt="Areíto Networks - Red Empresarial Multisede" width="100%" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/ITLA-TI--203%20-06b6d4?style=for-the-badge" alt="ITLA TI-203" />
  <img src="https://img.shields.io/badge/OSPFv2-Multi%C3%A1rea-7c3aed?style=for-the-badge" alt="OSPF Multiárea" />
  <img src="https://img.shields.io/badge/VPN-GRE%20sobre%20IPsec-0284c7?style=for-the-badge" alt="GRE sobre IPsec" />
  <img src="https://img.shields.io/badge/Redundancia-HSRP%20%2B%20LACP-16a34a?style=for-the-badge" alt="HSRP y LACP" />
  <img src="https://img.shields.io/badge/Seguridad-ACLs%20%7C%20DAI%20%7C%20RADIUS-dc2626?style=for-the-badge" alt="Seguridad" />
</p>

<p align="center">
  <strong>Profesor:</strong> Onel Luis Pelegrino &nbsp;|&nbsp;
  <strong>Materia:</strong> Conmutación y enrutamiento &nbsp;|&nbsp;
  <strong>Crecimiento Proyectado:</strong> +40% a 5 años
</p>

---

## 🏢 Areíto Networks

**Areíto Networks** (`areito.com.do`) es una empresa integradora de redes que diseña, implementa y opera infraestructura multisede para múltiples clientes, y provee los equipos (switches, routers y servidores). Su eslogan es **"Tu voz, conectada"**. El nombre viene del *areíto*, la ceremonia taína de canto y baile donde la comunidad se reunía a comunicarse.


---

## 👥 Integrantes del Equipo y Roles

| Nombre Completo | Matrícula | Rol Scrum | Dominio Técnico / Responsabilidad |
| :--- | :---: | :--- | :--- |
| **Raysa Lisbeth Pinales Angelina** | `2025-0794` | Scrum Master e Integración | Coordinación Scrum, tablero/burndown, integración, bitácora de fallas, informe APA 7 y cotización con ITBIS |
| **Kevin Bryan Estevez Feliz** | `2023-0843` | Arquitectura y Capa 2 | Plan VLSM (+40%), diagramas de red, VLANs, troncales 802.1Q, EtherChannel LACP, Rapid PVST+ y HSRP |
| **Daniel Dilone Sanchez** | `2024-1648` | Enrutamiento y WAN | OSPF multiárea, router ISP (`8.8.8.8/32`), NAT/PAT, NAT estática y túneles GRE sobre IPsec |
| **Elianny Adames Reyes** | `2025-0771` | Seguridad de Red | SSHv2, AAA/RADIUS, banners, port-security, DHCP snooping, DAI, BPDU/Root Guard, VLAN 999/666 y ACLs |
| **Isael Starlyn Salobo Guerrero** | `2025-2238` | Servidores y Voz (QoS) | Servidores (DNS, DHCP, web, correo, NFS/RADIUS), QoS para voz del call center y virtualización del centro de datos |
| **Thaziel Brea Ramirez** | `2025-2192` | Operación y Automatización | NTP, Syslog, SNMP, respaldos TFTP y script de automatización (Python / Ansible) |

### 🤝 Parejas de Respaldo y Defensa
* **Kevin Bryan Estevez Feliz ↔ Daniel Dilone Sanchez** (Capa 2 / Capa 3, OSPF, NAT y VPN)
* **Elianny Adames Reyes ↔ Isael Starlyn Salobo Guerrero** (Seguridad, ACLs, Servidores y QoS)
* **Raysa Lisbeth Pinales Angelina ↔ Thaziel Brea Ramirez** (Integración, documentación, operación y automatización)

---

## 🗺️ Resumen por Sede y Áreas OSPF

* **Red privada asignada:** `172.14.10.0/16` *(HQ inicia en `172.14.10.0`; `172.14.0.0` a `172.14.9.255` libres)*
* **Red pública asignada:** `138.0.0.0/27`
* **VLANs especiales:** VLAN `999` (Nativa, sin IP) y VLAN `666` (Estacionamiento, sin IP)

| Sede / Elemento | Bloque Resumen | Área OSPF | Rol / Observaciones |
| :--- | :---: | :---: | :--- |
| **HQ Santo Domingo** | `172.14.0.0/18` | Área `0` | Núcleo colapsado, HSRP, servidores y borde con `R_PER` |
| **Santiago** | `172.14.64.0/20` | Área `1` | Resumido en `R-STI`; HSRP y DHCP local |
| **La Romana** | `172.14.80.0/23` | Área `2` | Resumido en `R-ROM`; router-on-a-stick y DHCP local |
| **Túneles GRE sobre IPsec** | `172.14.254.0/29` | Área `0` | `Tunnel0` (`R_PER - R-STI`) y `Tunnel1` (`R_PER - R-ROM`) |
| **Público (Borde ISP)** | `138.0.0.0/27` | Fuera de OSPF | Enlaces a ISP, PAT y NAT estática del servidor web (`138.0.0.3`) |



---

## 📁 Estructura del Repositorio

* 📂 **`/assets`**: Banner animado (`banner-areito.svg`).
* 📂 **`/topologia`**: Archivo de simulación y diagramas de Capa 2 y Capa 3.
* 📂 **`/configuraciones`**: `running-config` de cada router, switch multicapa y switch de acceso.
* 📂 **`/documentacion`**: Identidad de la empresa, informe APA 7, plan VLSM y cotización con ITBIS.
* 📂 **`/evidencias-scrum`**: Tablero, backlogs, burndown, actas de ceremonias y coevaluación.
* 📂 **`/evidencias-pruebas`**: Capturas de `show`, `ping` y `traceroute` de extremo a extremo.
* 📂 **`/automatizacion`**: Script de automatización y salida de ejecución.

