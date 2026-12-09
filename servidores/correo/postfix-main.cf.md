# Postfix y Dovecot (CORREO 172.14.35.77)
```
postconf -e "myhostname = mail.areito.com.do"
postconf -e "mydomain = areito.com.do"
postconf -e "myorigin = $mydomain"
postconf -e "inet_interfaces = all"
postconf -e "inet_protocols = ipv4"
postconf -e "mydestination = $myhostname, $mydomain, localhost"
postconf -e "mynetworks = 127.0.0.0/8, 172.14.0.0/16"
postconf -e "home_mailbox = Maildir/"
```
Dovecot: `mail_location = maildir:~/Maildir`, `disable_plaintext_auth = no`, `auth_mechanisms = plain login`.
Cuentas: raysa, admin, soporte (clave de laboratorio).
