# HQ-Branch Multi-Vendor Network Design 🚀

## 🧠 Project Overview

This project simulates a **multi-vendor enterprise network** using **Cisco** and **Fortinet** devices.  
The design connects a **Headquarter (HQ)** and a **Branch office** using **IPsec VPN**, includes **DMZ & LAN Services**, and allows secure **Remote Access VPN** connectivity.

Designed and tested in **PNETLab**, the main goal was to practice integrating Fortinet with Cisco devices in a real-world enterprise architecture.

> The ISP zone (**WE**) represents the **Service Provider**, responsible for routing public traffic and establishing IPsec VPN connectivity between HQ and Branch over the internet.

### 🖼️ Topology Diagram

![Network Design](Network%20Design.png)

---

## 🎯 Project Objectives

- Practice advanced network design with **Fortinet + Cisco**.
- Implement secure **HQ ↔ Branch** site-to-site communication.
- Configure **SSL VPN** for remote users.
- Build **DMZ**, **LAN services**, and **security best practices**.
- Use **core redundancy**, VLAN segmentation, and secure access.

---

## 🛠️ Tools & Technologies

- **Simulation Tool**: [PNETLab](https://pnetlab.com/)
- **Vendors**: Cisco IOS + Fortinet FortiGate (**v7.2.8M**)
- **Switches**: IOSv-L2 — `i86bi_linux_l2-advipservicesk9-ms.high_iron_20170202`
- **Routers (ISP)**: Cisco 3725 — `c3725-adventerprisek9-mz.124-15.T14`
- **Servers**: Ubuntu 20.04 LTS (Focal Fossa)
- **Protocols & Services**:
  - IPsec VPN (Site-to-Site)
  - SSL VPN (Remote Access)
  - DHCP, DNS, RADIUS
  - HSRP (Redundancy)
  - Security Features: DHCP Snooping, ARP Inspection, Port Security, BPDU Guard/Filter

---

## 🏢 Network Design

### 🔻 Headquarter (HQ)

| VLAN | Department        | Subnet          |
| ---- | ----------------- | --------------- |
| 10   | HR                | 192.168.10.0/24 |
| 20   | Finance           | 192.168.20.0/24 |
| 30   | Sales             | 192.168.30.0/24 |
| 40   | Customer Services | 192.168.40.0/24 |
| 50   | Management        | 192.168.50.0/24 |
| 60   | IT                | 192.168.60.0/24 |

### 🧠 Core Redundancy

- **CORE-SW-1**: Active for VLANs 10, 20, 30
- **CORE-SW-2**: Active for VLANs 40, 50, 60
  > Both configured with **HSRP** for gateway failover

### 🔐 DMZ Zone

| Service    | IP             |
| ---------- | -------------- |
| Web Server | 172.16.10.2/24 |
| DNS Server | 172.16.10.3/24 |

- Public-facing services.
- External users use this **DNS** to resolve public names.

### 🧰 LAN Services Zone

| Service       | IP             | Purpose                            |
| ------------- | -------------- | ---------------------------------- |
| DHCP Server   | 172.16.20.2/24 | IP assignment for HQ clients       |
| Internal DNS  | 172.16.20.3/24 | Internal name resolution           |
| RADIUS Server | 172.16.20.4/24 | Authentication for employees + VPN |

---

### 🏢 Branch Office

| VLAN | Department        | Subnet          |
| ---- | ----------------- | --------------- |
| 10   | HR                | 192.168.11.0/24 |
| 20   | Finance           | 192.168.21.0/24 |
| 30   | Sales             | 192.168.31.0/24 |
| 40   | Customer Services | 192.168.41.0/24 |

- **Fortinet acts as Default Gateway** and **DHCP Server** in the branch.
- DNS requests are forwarded to **HQ DNS Server** via **IPsec VPN**.

---

## 🌐 ISP Zone

The **ISP Zone (WE)** represents the **Internet Service Provider** responsible for:

- Assigning **public IPs** to HQ and Branch FortiGates.
- Routing internet traffic between both sites.
- Acting as the transit medium for the **IPsec VPN tunnel**.

> ISP routers are **Cisco 3725** running image: `c3725-adventerprisek9-mz.124-15.T14`

---

## 🔐 VPN Configuration

### 🌐 IPsec Site-to-Site VPN

| Location | Public IP  |
| -------- | ---------- |
| HQ       | 47.24.62.2 |
| Branch   | 47.24.62.6 |

- Secure tunnel established between both sites.
- **Full inter-VLAN communication** enabled between HQ and Branch.
- All branch services (DNS, RADIUS) accessed securely via tunnel.

### 💻 SSL VPN (Remote Access)

- Remote users can securely connect to HQ and access **LAN Services**.
- Example user IP: `207.42.20.2`
- Authenticated via **RADIUS** server.

---

## 🛡️ Security Features

### On Access Switches

- **DHCP Snooping**
- **Dynamic ARP Inspection**
- **Port Security**
- **BPDU Guard**
- **BPDU Filter**
- **CDP Disabled**

These measures ensure secure Layer 2 communication and protect against spoofing & STP attacks.

---

## 📁 Download Configuration Files

You can download all the configuration files used in this project from the following directory:

📂 [`/configs`](./configs)

Each subfolder contains configuration files for a specific part of the network:

- `HQ/` → Core switches, LAN services, DMZ, FortiGate
- `Branch/` → FortiGate, VLANs, DHCP setup
- `ISP/` → Cisco 3725 routers (c3725-adventerprisek9-mz.124-15.T14)

> All files are well-organized and ready to be reused or modified in other labs.

---

## 🔮 Future Enhancements

- Add **Monitoring System** (Zabbix / SNMP).
- Implement **Active Directory** in LAN Services.
- Add **Load Balancer** for web services in DMZ.
- Introduce **Internet failover** in HQ.

---

## 📚 Author

[**Mohamed Sami Elhamzawy**](https://www.linkedin.com/in/mosami74)

CCNA | CCNP SCOR | Fortinet NSE | Network Security Enthusiast
