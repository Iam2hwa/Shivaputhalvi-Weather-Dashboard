<div align="center">

# 🛰️ Shivaputhalvi Weather Monitoring Dashboard

### 🌦️ Real-Time Telemetry • 📡 GPS Tracking • 🧭 IMU Monitoring • 📊 Flask Dashboard

<img src="https://img.shields.io/badge/Arduino-Nano-blue?style=for-the-badge">
<img src="https://img.shields.io/badge/Flask-Dashboard-green?style=for-the-badge">
<img src="https://img.shields.io/badge/MPU6050-IMU-orange?style=for-the-badge">
<img src="https://img.shields.io/badge/BMP280-Weather-red?style=for-the-badge">
<img src="https://img.shields.io/badge/NEO6M-GPS-purple?style=for-the-badge">

</div>

---

# 🚀 Project Overview

```text
┌──────────────────────────────────────────┐
│  SHIVAPUTHALVI WEATHER MONITORING SYSTEM │
└──────────────────────────────────────────┘

A Real-Time Telemetry Dashboard developed using
Arduino Nano, MPU6050, BMP280 and NEO-6M GPS.

The project continuously measures weather,
orientation and location data and visualizes it
through a Flask-based local web dashboard.
```

---

# 🌟 Key Features

```text
✅ Real-Time Weather Monitoring

✅ Temperature Measurement

✅ Pressure Monitoring

✅ Altitude Estimation

✅ MPU6050 Motion Tracking

✅ Roll & Pitch Calculation

✅ GPS Coordinate Tracking

✅ Live Telemetry Streaming

✅ Web-Based Dashboard

✅ Local Hosting Support

✅ Future 3D Satellite Integration
```

---

# 🛰️ System Architecture

```text
         ┌───────────────┐
         │   BMP280      │
         └──────┬────────┘
                │

         ┌──────▼────────┐
         │  Arduino Nano │
         └──────┬────────┘

                │

         ┌──────▼────────┐
         │   MPU6050     │
         └──────┬────────┘

                │

         ┌──────▼────────┐
         │   NEO-6M GPS  │
         └──────┬────────┘

                │
          Serial Port

                │

         ┌──────▼────────┐
         │  Python Flask │
         └──────┬────────┘

                │

         ┌──────▼────────┐
         │ Web Dashboard │
         └───────────────┘
```

---

# 📊 Sensors Monitored

## 🌡️ BMP280

```text
Temperature
Pressure
Altitude
```

## 🧭 MPU6050

```text
Acceleration X
Acceleration Y
Acceleration Z

Gyroscope X
Gyroscope Y
Gyroscope Z

Roll
Pitch
```

## 📍 GPS

```text
Latitude
Longitude
Speed
Satellites
GPS Altitude
```

---

# 🔧 Hardware Used

| Component | Description |
|------------|------------|
| 🟦 Arduino Nano | Main Controller |
| 🧭 MPU6050 | IMU Sensor |
| 🌡️ BMP280 | Weather Sensor |
| 📡 NEO-6M GPS | Position Tracking |
| 🔌 Breadboard | Prototyping |
| 🔗 Jumper Wires | Connections |

---

# 📂 Project Structure

```text
Shivaputhalvi-Weather-Monitoring-Dashboard
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates
│   └── index.html
│
├── static
│   ├── css
│   └── js
│
├── arduino
│   └── WeatherMonitoring.ino
│
└── assets
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/USERNAME/Shivaputhalvi-Weather-Monitoring-Dashboard.git
```

## 2️⃣ Install Dependencies

```bash
pip install flask pyserial
```

## 3️⃣ Run Dashboard

```bash
python app.py
```

## 4️⃣ Open Browser

```text
http://127.0.0.1:5000
```

---

# 🔌 Wiring Diagram

## MPU6050

```text
MPU6050       Arduino Nano

VCC      -->      5V
GND      -->      GND
SDA      -->      A4
SCL      -->      A5
```

## BMP280

```text
BMP280        Arduino Nano

VCC      -->      3.3V
GND      -->      GND
SDA      -->      A4
SCL      -->      A5
```

## GPS

```text
NEO6M         Arduino Nano

TX       -->      D4
RX       -->      D3
VCC      -->      5V
GND      -->      GND
```

---

# 📈 Dashboard Capabilities

```text
┌────────────────────────────────┐
│ Live Sensor Monitoring         │
├────────────────────────────────┤
│ Temperature                    │
│ Pressure                       │
│ Altitude                       │
│ Roll                           │
│ Pitch                          │
│ GPS Tracking                   │
└────────────────────────────────┘
```

---

# 🔮 Future Enhancements

```text
🛰️ 3D Satellite Visualization

📊 Advanced Telemetry Graphs

🌍 Interactive GPS Map

☁️ Cloud Monitoring

📱 Mobile Dashboard

📡 Ground Station Interface

💾 Data Logging
```

---

# 👨‍💻 Developer

### Nilani

🎓 B.Tech Electronics & Communication Engineering

⚡ Embedded Systems

📡 IoT Development

🛰️ Telemetry & CubeSat Projects

🤖 Robotics Enthusiast

---

<div align="center">

## ⭐ Star This Repository If You Like It ⭐

🚀 Built with Arduino • Flask • Python • IoT 🚀

</div>
