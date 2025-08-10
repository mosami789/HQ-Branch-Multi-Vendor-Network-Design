# DHCP Server Setup (ISC-DHCP) - Full Guide

## Description

This file contains:

- A complete Bash script to install and configure the ISC DHCP server.
- Configuration for multiple subnets.
- Commands to validate and run the DHCP server.

---

## Full Setup Script

```bash
#!/bin/bash
set -e

# 1. Update system and install DHCP server
sudo apt update
sudo apt install -y isc-dhcp-server

# 2. Create lease database directory and file if not exists
sudo mkdir -p /var/lib/dhcp
sudo touch /var/lib/dhcp/dhcpd.leases

# 3. Configure dhcpd.conf
nano /etc/dhcp/dhcpd.conf


# 4. Edit the main DHCP server configuration file
#    - Set 'authoritative' to tell clients this is the main DHCP server for the network
#    - Define the default DNS server (172.16.10.3)
#    - Add subnet declarations with:
#        * IP range for clients
#        * Default gateway (routers)
#        * Subnet mask
#        * Lease times (default and maximum)
#    Save and exit when finished.


authoritative;

# DNS Server IP Address
option domain-name-servers 172.16.10.3;

# Subnet 172.16.20.0/29
subnet 172.16.20.0 netmask 255.255.255.248 {
  range 172.16.20.3 172.16.20.5;
  option routers 172.16.20.1;
  option subnet-mask 255.255.255.248;
  default-lease-time 600;
  max-lease-time 7200;
}

# Subnet 192.168.10.0/24
subnet 192.168.10.0 netmask 255.255.255.0 {
  range 192.168.10.4 192.168.10.50;
  option routers 192.168.10.1;
  option subnet-mask 255.255.255.0;
  default-lease-time 600;
  max-lease-time 7200;
}

# Subnet 192.168.20.0/24
subnet 192.168.20.0 netmask 255.255.255.0 {
  range 192.168.20.4 192.168.20.50;
  option routers 192.168.20.1;
  option subnet-mask 255.255.255.0;
  default-lease-time 600;
  max-lease-time 7200;
}

# Subnet 192.168.30.0/24
subnet 192.168.30.0 netmask 255.255.255.0 {
  range 192.168.30.4 192.168.30.50;
  option routers 192.168.30.1;
  option subnet-mask 255.255.255.0;
  default-lease-time 600;
  max-lease-time 7200;
}

# Subnet 192.168.40.0/24
subnet 192.168.40.0 netmask 255.255.255.0 {
  range 192.168.40.4 192.168.40.50;
  option routers 192.168.40.1;
  option subnet-mask 255.255.255.0;
  default-lease-time 600;
  max-lease-time 7200;
}

# Subnet 192.168.50.0/24
subnet 192.168.50.0 netmask 255.255.255.0 {
  range 192.168.50.4 192.168.50.50;
  option routers 192.168.50.1;
  option subnet-mask 255.255.255.0;
  default-lease-time 600;
  max-lease-time 7200;
}

# Subnet 192.168.60.0/24
subnet 192.168.60.0 netmask 255.255.255.0 {
  range 192.168.60.4 192.168.60.50;
  option routers 192.168.60.1;
  option subnet-mask 255.255.255.0;
  default-lease-time 600;
  max-lease-time 7200;
}
EOF

# 5. Run DHCP server in debug mode (foreground)
sudo dhcpd -d -cf /etc/dhcp/dhcpd.conf
```
