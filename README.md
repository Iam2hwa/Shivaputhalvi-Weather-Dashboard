<div align="center">

# 🛰️ SHIVAPUTHALVI WEATHER MONITORING DASHBOARD

### Real-Time CubeSat Telemetry & Environmental Monitoring System

<p align="center">
<img src="https://readme-typing-svg.herokuapp.com/?font=Orbitron&size=24&duration=2500&color=00FFFF&center=true&vCenter=true&width=1000&lines=CubeSat+Inspired+Telemetry+Platform;Real-Time+Environmental+Monitoring;ESP32+%7C+LoRa+%7C+GPS+%7C+IoT;Space+Technology+for+Future+Missions">
</p>

<img src="https://img.shields.io/badge/ESP32-IoT-red?style=for-the-badge&logo=espressif">
<img src="https://img.shields.io/badge/LoRa-SX1278-blue?style=for-the-badge">
<img src="https://img.shields.io/badge/GPS-Tracking-success?style=for-the-badge">
<img src="https://img.shields.io/badge/Telemetry-Live-orange?style=for-the-badge">
<img src="https://img.shields.io/badge/Status-Prototype-success?style=for-the-badge">

</div>

---

# 🌍 Mission Overview

Shivaputhalvi Weather Monitoring Dashboard is a CubeSat-inspired telemetry platform developed to collect, transmit, and visualize environmental and system health data in real time.

The project integrates multiple sensors, wireless communication technologies, and data visualization tools into a unified mission-control-style dashboard capable of monitoring atmospheric conditions, satellite orientation, power consumption, and geographic position.

Inspired by modern aerospace telemetry systems, the platform demonstrates practical applications of IoT, embedded systems, and space technologies.

---

# 🚀 Core Objectives

✅ Environmental Monitoring

✅ Telemetry Data Collection

✅ Real-Time Dashboard Visualization

✅ CubeSat Subsystem Simulation

✅ Long-Range LoRa Communication

✅ GPS-Based Tracking

✅ Power Health Monitoring

✅ Satellite Orientation Monitoring

---

# 🛰️ Flight System Architecture

```mermaid
flowchart LR

A[BMP280]
B[MPU6050]
C[INA219]
D[GPS NEO-6M]

A --> E[ESP32 Payload Controller]
B --> E
C --> E
D --> E

E --> F[SX1278 LoRa TX]

F --> G[SX1278 LoRa RX]

G --> H[Ground Station]

H --> I[Weather Dashboard]

I --> J[Graphs]
I --> K[Live Telemetry]
I --> L[Location Tracking]
I --> M[Mission Analytics]
```

---

# ⚙️ Payload Components

| Module | Function |
|----------|----------|
| ESP-WROOM-32 | Main Flight Controller |
| BMP280 | Temperature & Pressure Monitoring |
| MPU6050 | Orientation & Motion Sensing |
| INA219 | Voltage & Current Monitoring |
| NEO-6M GPS | Geolocation Tracking |
| SX1278 LoRa | Long Range Communication |
| LEDs | Payload Status Indicators |

---

# 📡 Telemetry Parameters

```text
Temperature
Pressure
Altitude
Acceleration X
Acceleration Y
Acceleration Z
Gyroscope X
Gyroscope Y
Gyroscope Z
Voltage
Current
Power
Latitude
Longitude
Speed
Signal Strength
Mission Time
```

---

# 🧠 System Workflow

```text
Sensor Acquisition
         ↓

Data Processing
         ↓

Telemetry Packaging
         ↓

LoRa Transmission
         ↓

Ground Station Reception
         ↓

Dashboard Visualization
         ↓

Mission Monitoring
```

---

# 📊 Dashboard Features

### 🌡 Environmental Monitoring

- Temperature Tracking
- Atmospheric Pressure Analysis
- Altitude Estimation

### 🔋 Power Monitoring

- Battery Voltage
- Current Consumption
- Power Analytics

### 📍 Position Tracking

- GPS Coordinates
- Live Mapping
- Location Monitoring

### 🛰 Orientation Analysis

- Accelerometer Monitoring
- Gyroscope Tracking
- Movement Visualization

---

# 💻 Technology Stack

## Hardware

```text
ESP-WROOM-32
BMP280
MPU6050
INA219
GPS NEO-6M
SX1278 LoRa
LED Indicators
```

## Software

```text
Arduino IDE
Embedded C++
HTML
CSS
JavaScript
IoT Dashboard
LoRa Libraries
Sensor Libraries
```

---

# 🏗 Repository Structure

```text
Shivaputhalvi-Weather-Monitoring-Dashboard

├── transmitter
│   └── payload.ino
│
├── receiver
│   └── ground_station.ino
│
├── dashboard
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── images
│   ├── dashboard.png
│   ├── payload.png
│   └── architecture.png
│
├── docs
│   ├── Project Report.pdf
│   └── Circuit Diagram.pdf
│
└── README.md
```

---

# 📈 Dashboard Capabilities

```text
Real-Time Telemetry      ████████████████████ 100%

GPS Monitoring           ████████████████████ 100%

Sensor Integration       ████████████████████ 100%

LoRa Communication       ████████████████████ 100%

Data Visualization       ████████████████████ 100%
```

---

# 🌌 Future Development

- 3D Satellite Visualization
- Cloud Telemetry Storage
- Satellite Health Prediction
- AI-Based Weather Analytics
- Mobile Application Integration
- Multi-Payload Communication
- CubeSat Ground Station Expansion

---

# 📸 Mission Gallery

## Ground Station Dashboard

```text
Insert Dashboard Screenshot
```

## CubeSat Payload

```text
Insert Hardware Image
```

## System Architecture

```text
Insert Architecture Diagram
```

---

# 👨‍🚀 Mission Developer

## Nilani Sivachandran

Electronics & Communication Engineering

Embedded Systems • IoT • CubeSat Technology • Space Systems • Robotics

---

<div align="center">

# 🌎 FROM SENSOR TO SPACE

### Building Next-Generation Telemetry Systems

⭐ If you like this project, Star the Repository ⭐

🛰️ 🚀 🌍

</div>
