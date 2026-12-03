<div align="center">
  <img src="assets/header.svg" width="100%" alt="Prima Aji Setyawan — Embedded Systems, Autonomous Robotics, Software Engineering" />
</div>

<p align="center">
  <a href="https://portofolioprima.vercel.app/"><img src="assets/btn-portfolio.svg" height="36" alt="Portofolio" /></a>
  <a href="https://www.linkedin.com/in/primaajisetyawan"><img src="assets/btn-linkedin.svg" height="36" alt="LinkedIn" /></a>
  <a href="mailto:setyawan.ajiprima@gmail.com"><img src="assets/btn-email.svg" height="36" alt="Email" /></a>
</p>

<p align="center"><i>“Setiap mesin patuh pada arsiteknya.”</i></p>

Saya mengembangkan sistem embedded dan robotika otonom, mulai dari firmware dan integrasi ROS 2 hingga telemetri perangkat keras.
Mahasiswa D4 Teknologi Rekayasa Elektronika, Politeknik Negeri Semarang.

<div align="center"><img src="assets/divider.svg" width="100%" alt="" /></div>

## 🩸 Arc Saat Ini

<table>
<tr>
<td width="50%" valign="top">

### 🎯 Fokus Saat Ini

* **RAMABOT V3:** Robot medis otonom berbasis NVIDIA Jetson Xavier NX dan ROS 2 Humble, dengan SLAM Toolbox, navigasi Nav2, dan *person-following* RGB-D (Intel RealSense D435).
* **Telemetri medis nirkabel:** Akuisisi data BLE GATT melalui ESP32-C3 dan M5Stack.

</td>
<td width="50%" valign="top">

### 🧪 Laboratorium · Riset & Rekayasa

* Pemrosesan sinyal sensor *real-time* dan kontrol aktuator presisi.
* Pemantauan industri berbasis IoT dan MQTT.
* Studi komparatif penempatan LiDAR 2D (RPLIDAR A2M8) dan 4D (Unitree L1) untuk navigasi dalam ruangan.

</td>
</tr>
</table>

<div align="center"><img src="assets/divider.svg" width="100%" alt="" /></div>

## 🧠 Markas Komando · Arsitektur RAMABOT V3

<details open>
<summary><b>Klik untuk menutup / membuka diagram</b></summary>

```mermaid
%%{init: {"theme": "base", "themeVariables": {"darkMode": true, "background": "#0A0508", "primaryColor": "#1A0710", "primaryTextColor": "#F4E9EC", "primaryBorderColor": "#FF2D55", "lineColor": "#A78BFA", "secondaryColor": "#12080C", "tertiaryColor": "#12080C", "clusterBkg": "#12080C", "clusterBorder": "#7C3AED", "edgeLabelBackground": "#0A0508", "fontFamily": "ui-monospace, Menlo, Consolas, monospace"}}}%%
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

<div align="center"><img src="assets/divider.svg" width="100%" alt="" /></div>

## ⚔️ Arsenal · Tumpukan Teknologi

<div align="center">
  <img src="assets/stack.svg" width="100%" alt="Robotika dan Edge AI: ROS 2, Nav2, SLAM Toolbox, NVIDIA Jetson, RealSense D435, Gazebo, Ubuntu. Embedded: C, C++, ESP32, STM32, Arduino, FreeRTOS. Software dan IoT: Python, JavaScript, TypeScript, Next.js, MQTT, Node-RED, Docker, Git, LaTeX." />
</div>

<div align="center"><img src="assets/divider.svg" width="100%" alt="" /></div>

## 🗡️ Kampanye · Proyek Pilihan

| Proyek | Ringkasan | Teknologi | Tautan |
| :--- | :--- | :--- | :--- |
| **RAMABOT V3** | Robot medis otonom: navigasi SLAM + Nav2, *person-following* RGB-D, dan telemetri medis BLE | ROS 2 · Jetson · ESP32 · Nav2 | [Repo utama](https://github.com/KizunaK15/Ramabot_V3) · [Nav2](https://github.com/KizunaK15/Ramabot_V3_Implementation_Nav2) · [Vision](https://github.com/KizunaK15/Ramabot_V3_Implementation_Vision) |
| **Revitalisasi Aktuator Linear ED-4270M** | Kontrol servo AC Mitsubishi MR-J2S-10A berbasis ESP32 dengan peredam getaran *Zero Vibration Derivative* (ZVD) | ESP32 · Servo AC · ZVD | [Portofolio](https://portofolioprima.vercel.app/) |
| **Industrial OEE Monitoring System** | Pemantauan mesin produksi secara *real-time* | ESP32 · Orange Pi · Mosquitto MQTT · Node-RED · SQLite | [Portofolio](https://portofolioprima.vercel.app/) |
| **PRIME SmartHand Gloves** | Sarung tangan rehabilitasi pasca-stroke berbasis IoT untuk memantau gerak jari secara *real-time* | ESP32-S3 · LVGL | [Portofolio](https://portofolioprima.vercel.app/) |

<div align="center"><img src="assets/divider.svg" width="100%" alt="" /></div>

## 📜 Rekam Jejak · Aktivitas GitHub

<p align="center">
  <img src="assets/stats.svg" width="49%" alt="Villain Dossier: statistik GitHub" />
  <img src="assets/langs.svg" width="49%" alt="Arsenal: bahasa pemrograman utama" />
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=KizunaK15&hide_border=true&background=12080C&ring=FF2D55&fire=FF2D55&currStreakNum=F4E9EC&sideNums=F4E9EC&currStreakLabel=FF2D55&sideLabels=A1929A&dates=A1929A" height="170" alt="Streak kontribusi GitHub" />
</p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/KizunaK15/KizunaK15/output/github-contribution-grid-snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/KizunaK15/KizunaK15/output/github-contribution-grid-snake.svg">
    <img alt="Animasi kontribusi GitHub" src="https://raw.githubusercontent.com/KizunaK15/KizunaK15/output/github-contribution-grid-snake-dark.svg">
  </picture>
</div>

<div align="center"><img src="assets/divider.svg" width="100%" alt="" /></div>

<div align="center">

## 🤝 Tawaran Aliansi · Mari Terhubung

Terbuka untuk diskusi dan kolaborasi di bidang embedded, robotika, dan IoT.

<a href="https://portofolioprima.vercel.app/"><img src="assets/btn-portfolio.svg" height="36" alt="Portofolio" /></a>
<a href="https://www.linkedin.com/in/primaajisetyawan"><img src="assets/btn-linkedin.svg" height="36" alt="LinkedIn" /></a>
<a href="mailto:setyawan.ajiprima@gmail.com"><img src="assets/btn-email.svg" height="36" alt="Email" /></a>

<img src="assets/footer.svg" width="100%" alt="Sampai jumpa di arc berikutnya" />

</div>
