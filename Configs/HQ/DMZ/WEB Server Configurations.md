# Web Server Setup (Apache2) - Full Guide

## Description

This file contains:

- A complete Bash script to set hostname, install Apache2, and configure a simple website for `mosami.com`.
- Detailed explanation for each part of the configuration.

---

## 1. Full Setup Script

```bash
#!/bin/bash
set -e

# 1. Set hostname
echo "Web-Server" | sudo tee /etc/hostname
sudo hostname Web-Server

# 2. Set temporary external DNS resolvers
echo -e "nameserver 8.8.8.8\nnameserver 1.1.1.1" | sudo tee /etc/resolv.conf

# 3. Update system and install Apache2
sudo apt update
sudo apt install -y apache2

# 4. Create custom HTML page
sudo nano /var/www/html/index.html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>HQ Web Server</title>
    <style>
        body {
            background-color: white;
            margin: 0;
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            font-family: Arial, sans-serif;
        }
        .content {
            text-align: center;
        }
        h1 {
            font-size: 48px;
            margin-bottom: 20px;
        }
        p {
            font-size: 28px;
        }
        .name {
            color: #0077cc;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="content">
        <h1>Welcome to HQ Web Server</h1>
        <p>Created by <span class="name">Mohamed Sami</span></p>
    </div>
</body>
</html>

# 5. Start Apache service
sudo apache2ctl start

# 6. Verify Apache is listening on port 80
sudo ss -tuln | grep :80

# 7. Test web server locally
curl localhost
```
