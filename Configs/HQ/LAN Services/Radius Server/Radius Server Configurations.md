# RADIUS Server Setup (FreeRADIUS + SSH + Flask Web Management)

## Description

This file contains:

- A complete Bash script to set hostname, install FreeRADIUS, configure a test user, and add a FortiGate client.
- Detailed explanation for each part of the configuration.
- Enable SSH access for remote administration.

---

## Full Setup Script

```bash
#!/bin/bash
set -e

# 1. Set hostname
echo "RADIUS-Server" | sudo tee /etc/hostname
sudo hostname RADIUS-Server

# 2. Set temporary external DNS resolvers
echo -e "nameserver 8.8.8.8\nnameserver 1.1.1.1" | sudo tee /etc/resolv.conf

# 3. Update system and install FreeRADIUS + utilities
sudo apt update
sudo apt install -y freeradius freeradius-utils

# 4. Configure test user
sudo nano /etc/freeradius/3.0/users

mosami Cleartext-Password := "mosami"

# 5. Configure FortiGate client
sudo nano /etc/freeradius/3.0/clients.conf
client fortigate {
    ipaddr = 172.16.20.1
    secret = mosami321
}

# 6. Start FreeRADIUS in debug mode (foreground)
sudo freeradius -X

# 7. Start FreeRADIUS in debug mode (background)
sudo freeradius -X &

# 8. Start FreeRADIUS in normal foreground mode
freeradius -f

# 9. Start FreeRADIUS in background without output
freeradius -X > /dev/null 2>&1 &

# 10. (Optional) Run with web management interface + Nginx
cd /root/radius-web
sudo freeradius -X & python3 app.py
```

## Enable SSH Access

```bash
# 1. Update system and install OpenSSH Server
sudo apt update
sudo apt install -y openssh-server

# 2. Set root password for SSH login
sudo passwd

# 3. Start SSH service
sudo /usr/sbin/sshd

# 4. Verify SSH is listening on port 22
sudo ss -tuln | grep :22
```

## Web Management Interface Setup

````bash
## Web Management Interface Setup

```bash
# 1. Update package lists and install dependencies
sudo apt update
sudo apt install -y python3 python3-pip

# 2. Install Flask
pip3 install flask

# 3. Create the project directory structure
mkdir -p /root/radius-web/templates
cd /root/radius-web
````

All required web interface files are already prepared and located in a separate folder.

📂 [`/radius-web`](./radius-web)

Each subfolder contains configuration files for a specific part of the network:

- `app.py` → Flask application script
- `templates/` → All HTML pages for the web interface
  - `index.html` → Main dashboard page
  - `login.html` → Login page

### Running the Web Interface

To start the Flask web server, run:

```bash
python3 app.py
```
