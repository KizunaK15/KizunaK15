<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,100:1F6FEB&height=190&section=header&text=Prima%20Aji%20Setyawan&fontSize=40&fontColor=FFFFFF&fontAlignY=35&desc=Embedded%20Systems%20%7C%20Autonomous%20Robotics%20%7C%20Software%20Engineering&descAlignY=58&descSize=15&animation=fadeIn" width="100%" alt="Header Banner" />

  <a href="https://github.com/KizunaK15">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=1000&color=1F6FEB&center=true&vCenter=true&width=760&height=40&lines=Firmware+C%2FC%2B%2B+%7C+ESP32+%C2%B7+STM32;Autonomous+Robotics+%7C+ROS+2+%C2%B7+SLAM+%C2%B7+Nav2;Edge+AI+%7C+Jetson+Xavier+NX+%C2%B7+RGB-D+Vision;IoT+Telemetry+%7C+MQTT+%C2%B7+BLE+GATT" alt="Animasi teks: Embedded, Robotics, Edge AI, IoT" />
  </a>
</div>

<p align="center">
  <a href="https://portofolioprima.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-0D1117?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/primaajisetyawan"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:setyawan.ajiprima@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <img src="https://komarev.com/ghpvc/?username=KizunaK15&label=Profile%20Views&color=1F6FEB&style=for-the-badge" alt="Profile Views" />
</p>

Saya mengembangkan sistem embedded dan robotika otonom, mulai dari firmware dan integrasi ROS 2 hingga telemetri perangkat keras.
Mahasiswa D4 Teknologi Rekayasa Elektronika, Politeknik Negeri Semarang.

---

<table>
<tr>
<td width="50%" valign="top">

### 🎯 Fokus Saat Ini

* **RAMABOT V3:** Robot medis otonom berbasis NVIDIA Jetson Xavier NX dan ROS 2 Humble, dengan SLAM Toolbox, navigasi Nav2, dan *person-following* RGB-D (Intel RealSense D435).
* **Telemetri medis nirkabel:** Akuisisi data BLE GATT melalui ESP32-C3 dan M5Stack.

</td>
<td width="50%" valign="top">

### 🧪 Riset & Rekayasa

* Pemrosesan sinyal sensor *real-time* dan kontrol aktuator presisi.
* Pemantauan industri berbasis IoT dan MQTT.
* Studi komparatif penempatan LiDAR 2D (RPLIDAR A2M8) dan 4D (Unitree L1) untuk navigasi dalam ruangan.

</td>
</tr>
</table>

---

### 🧠 Arsitektur RAMABOT V3

<details open>
<summary><b>Klik untuk menutup / membuka diagram</b></summary>

```mermaid
flowchart LR
    subgraph SENS["📡 Sensor"]
        L["RPLIDAR A2M8"]
        C["Intel RealSense D435"]
        B["Perangkat medis BLE<br/>SpO₂ · suhu · tensimeter"]
    end
    subgraph EDGE["🧠 Edge — Jetson Xavier NX · ROS 2 Humble"]
        S["SLAM Toolbox"] --> N["Nav2"]
        V["Vision RGB-D<br/>person-following"] --> N
        H["Akuisisi telemetri medis"]
    end
    subgraph MCU["⚙️ Low-level"]
        M["M5Stack Core Grey (ESP32)<br/>PID · IMU · encoder"] --> D["Motor DC + BTS7960"]
    end
    G["Gateway BLE GATT<br/>ESP32-C3 · M5Stack"]
    F["Foxglove · Web Dashboard"]
    L --> S
    C --> V
    B -.-> G
    G -->|"telemetri"| H
    N -->|"/cmd_vel"| M
    N -.-> F
```

</details>

---

### 🛠️ Tumpukan Teknologi

| Domain | Teknologi & Perangkat |
| :--- | :--- |
| **Robotics & Edge AI** | ![ROS 2](https://img.shields.io/badge/ROS%202-22314E?style=flat-square&logo=ros&logoColor=white) ![Nav2](https://img.shields.io/badge/Nav2-0A66C2?style=flat-square) ![SLAM](https://img.shields.io/badge/SLAM%20Toolbox-1F6FEB?style=flat-square) ![NVIDIA Jetson](https://img.shields.io/badge/NVIDIA%20Jetson-76B900?style=flat-square&logo=nvidia&logoColor=white) ![RealSense](https://img.shields.io/badge/RealSense%20D435-0071C5?style=flat-square&logo=intel&logoColor=white) ![Gazebo](https://img.shields.io/badge/Gazebo-FF6600?style=flat-square) ![Linux](https://img.shields.io/badge/Ubuntu%20Linux-E95420?style=flat-square&logo=ubuntu&logoColor=white) |
| **Embedded & Firmware** | ![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black) ![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white) ![ESP32](https://img.shields.io/badge/ESP32%20%2F%20ESP--IDF-E7352C?style=flat-square&logo=espressif&logoColor=white) ![STM32](https://img.shields.io/badge/STM32-03234B?style=flat-square&logo=stmicroelectronics&logoColor=white) ![Arduino](https://img.shields.io/badge/Arduino-00979D?style=flat-square&logo=arduino&logoColor=white) ![FreeRTOS](https://img.shields.io/badge/FreeRTOS-5A9E3A?style=flat-square) |
| **Software, IoT & Cloud** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white) ![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white) ![MQTT](https://img.shields.io/badge/MQTT-660066?style=flat-square&logo=mqtt&logoColor=white) ![Node-RED](https://img.shields.io/badge/Node--RED-8F0000?style=flat-square&logo=nodered&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) |

---

### 🚀 Proyek Pilihan

| Proyek | Ringkasan | Teknologi | Tautan |
| :--- | :--- | :--- | :--- |
| **RAMABOT V3** | Robot medis otonom: navigasi SLAM + Nav2, *person-following* RGB-D, dan telemetri medis BLE | ROS 2 · Jetson · ESP32 · Nav2 | [Repo utama](https://github.com/KizunaK15/Ramabot_V3) · [Nav2](https://github.com/KizunaK15/Ramabot_V3_Implementation_Nav2) · [Vision](https://github.com/KizunaK15/Ramabot_V3_Implementation_Vision) |
| **Revitalisasi Aktuator Linear ED-4270M** | Kontrol servo AC Mitsubishi MR-J2S-10A berbasis ESP32 dengan peredam getaran *Zero Vibration Derivative* (ZVD) | ESP32 · Servo AC · ZVD | [Portofolio](https://portofolioprima.vercel.app/) |
| **Industrial OEE Monitoring System** | Pemantauan mesin produksi secara *real-time* | ESP32 · Orange Pi · Mosquitto MQTT · Node-RED · SQLite | [Portofolio](https://portofolioprima.vercel.app/) |
| **PRIME SmartHand Gloves** | Sarung tangan rehabilitasi pasca-stroke berbasis IoT untuk memantau gerak jari secara *real-time* | ESP32-S3 · LVGL | [Portofolio](https://portofolioprima.vercel.app/) |

---

### 📊 Aktivitas GitHub

<p align="center">
  <a href="https://github.com/KizunaK15?tab=repositories">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=KizunaK15&show_icons=true&hide_border=true&theme=transparent&title_color=58A6FF&icon_color=58A6FF&text_color=C9D1D9">
      <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api?username=KizunaK15&show_icons=true&hide_border=true&theme=transparent&title_color=0969DA&icon_color=0969DA&text_color=24292F">
      <img height="165" alt="Statistik GitHub" src="https://github-readme-stats.vercel.app/api?username=KizunaK15&show_icons=true&hide_border=true&theme=transparent&title_color=58A6FF&icon_color=58A6FF&text_color=C9D1D9">
    </picture>
  </a>
  <a href="https://github.com/KizunaK15?tab=repositories">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=KizunaK15&layout=compact&langs_count=6&hide_border=true&theme=transparent&title_color=58A6FF&text_color=C9D1D9">
      <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=KizunaK15&layout=compact&langs_count=6&hide_border=true&theme=transparent&title_color=0969DA&text_color=24292F">
      <img height="165" alt="Bahasa Pemrograman Utama" src="https://github-readme-stats.vercel.app/api/top-langs/?username=KizunaK15&layout=compact&langs_count=6&hide_border=true&theme=transparent&title_color=58A6FF&text_color=C9D1D9">
    </picture>
  </a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=KizunaK15&theme=github-dark-blue&hide_border=true">
    <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com?user=KizunaK15&theme=default&hide_border=true">
    <img alt="Streak Kontribusi GitHub" src="https://streak-stats.demolab.com?user=KizunaK15&theme=github-dark-blue&hide_border=true">
  </picture>
</p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/KizunaK15/KizunaK15/output/github-contribution-grid-snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/KizunaK15/KizunaK15/output/github-contribution-grid-snake.svg">
    <img alt="Animasi Kontribusi GitHub" src="https://raw.githubusercontent.com/KizunaK15/KizunaK15/output/github-contribution-grid-snake-dark.svg">
  </picture>
</div>

---

<div align="center">

### 🤝 Mari Terhubung

Terbuka untuk diskusi dan kolaborasi di bidang embedded, robotika, dan IoT.

[![Portfolio](https://img.shields.io/badge/Portfolio-0D1117?style=flat-square&logo=vercel&logoColor=white)](https://portofolioprima.vercel.app/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/primaajisetyawan)
[![Email](https://img.shields.io/badge/Email-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:setyawan.ajiprima@gmail.com)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,100:1F6FEB&height=100&section=footer" width="100%" alt="Footer" />

</div>
