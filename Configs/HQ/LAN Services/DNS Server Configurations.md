# DNS Server Setup (Bind9) - Full Guide

## Description

This file contains:

- A complete Bash script to set hostname, install Bind9, and configure a DNS zone for `mosami.com`.
- Detailed explanation for each part of the configuration.

---

## 1. Full Setup Script

```bash
#!/bin/bash
set -e

# 1. Set hostname
echo "DNS-Server" | sudo tee /etc/hostname
sudo hostname DNS-Server

# 2. Set temporary external DNS resolvers
echo -e "nameserver 8.8.8.8\nnameserver 1.1.1.1" | sudo tee /etc/resolv.conf

# 3. Update system and install Bind9 + DNS utilities
sudo apt update
sudo apt install -y bind9 dnsutils

# 4. Create zones directory if not exists
sudo mkdir -p /etc/bind/zones

# 5. Configure named.conf.options
sudo nano /etc/bind/named.conf.options
options {
    directory "/var/cache/bind";

    forwarders {
        8.8.8.8;
        1.1.1.1;
    };

    allow-query { any; };
    recursion yes;

    dnssec-validation no;

    auth-nxdomain no;
    listen-on { any; };
};

# 6. Configure named.conf.local
sudo nano /etc/bind/named.conf.local
zone "mosami.com" {
    type master;
    file "/etc/bind/zones/db.mosami.com";
};

# 7. Create zone file
sudo mkdir -p /etc/bind/zones
sudo nano /etc/bind/zones/db.mosami.com
$TTL    604800
@       IN      SOA     ns1.mosami.com. admin.mosami.com. (
                        3         ; Serial
                        604800    ; Refresh
                        86400     ; Retry
                        2419200   ; Expire
                        604800 )  ; Negative Cache TTL
;
@       IN      NS      ns1.mosami.com.
ns1     IN      A       172.16.10.3
@       IN      A       172.16.10.2
www     IN      A       172.16.10.2

# 8. Validate configuration
sudo named-checkconf
sudo named-checkzone mosami.com /etc/bind/zones/db.mosami.com

# 9. Start named with IPv4 only
sudo named -4 -c /etc/bind/named.conf -u bind

# 10. Set local resolver after service is running
echo -e "nameserver 127.0.0.1" | sudo tee /etc/resolv.conf
```
