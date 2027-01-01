<div align="center">
  <img src="assets/header.svg" width="100%" alt="Prima Aji Setyawan — Embedded Systems, Autonomous Robotics, Software Engineering" />
</div>

<p align="center">
  <a href="https://portofolioprima.vercel.app/"><img src="assets/btn-portfolio.svg" height="36" alt="Portofolio" /></a>
  <a href="https://www.linkedin.com/in/primaajisetyawan"><img src="assets/btn-linkedin.svg" height="36" alt="LinkedIn" /></a>
  <a href="mailto:setyawan.ajiprima@gmail.com"><img src="assets/btn-email.svg" height="36" alt="Email" /></a>
</p>

<p align="center"><i>“Setiap mesin patuh pada arsiteknya.”</i></p>

Saya mengembangkan **sistem embedded, robotika otonom, dan komputasi *edge*** — mulai dari firmware mikrokontroler, kendali PID dual-loop, hingga integrasi **ROS 2 Humble / Nav2** pada **NVIDIA Jetson Xavier NX**.  
Mahasiswa D4 Teknologi Rekayasa Elektronika, Politeknik Negeri Semarang · Peraih **Silver Medal IIIEX 2025**.

<div align="center"><img src="assets/divider.svg" width="100%" alt="" /></div>

## 🩸 Arc Saat Ini

<table>
<tr>
<td width="50%" valign="top">

### 🎯 Fokus Utama · RAMABOT V3

* **Navigasi Otonom Dual-LiDAR (2D vs. 4D):** Evaluasi komparatif **RPLIDAR A2M8 (2D AMCL + Navfn)** melawan **Unitree L1 (4D C++ ICP 3D `pcl_3d_localizer` + SmacPlanner2D)** pada **NVIDIA Jetson Xavier NX (`MODE_15W_6CORE`)** & ROS 2 Humble.
* **Penghindaran Rintangan Dinamis & Web HUD:** Optimasi `DWB` 12 Hz + sinkronisasi 1:1 `velocity_smoother` + proyeksi 3D `ObstacleLayer` dengan **Web Dashboard HTTPS `:8080`** & akuisisi otomatis `CSV/rosbag2`.

</td>
<td width="50%" valign="top">

### 🧪 Laboratorium · Riset & Rekayasa

* **Studi Ablasi & Statistika Inferensial:** Validasi *Shapiro-Wilk*, *Welch's t-test*, *Mann-Whitney U*, dan *Cohen's d* pada 70+ *run* lapangan & 127 `rosbag2` (menuju manuskrip **JRM — Scopus**).
* **Embedded & Kendali Presisi:** ESP32/M5Stack PID dual-loop + fusi IMU MPU6886, driver motor BTS7960 24V, dan telemetri IoT/MQTT/BLE GATT.

</td>
</tr>
</table>

<div align="center"><img src="assets/divider.svg" width="100%" alt="" /></div>

## 🧠 Markas Komando · Arsitektur Dual-LiDAR RAMABOT V3

<details open>
<summary><b>Klik untuk menutup / membuka diagram arsitektur produksi (komit <code>04a8388</code>)</b></summary>

```mermaid
%%{init: {"theme": "base", "themeVariables": {"darkMode": true, "background": "#0A0508", "primaryColor": "#1A0710", "primaryTextColor": "#F4E9EC", "primaryBorderColor": "#FF2D55", "lineColor": "#A78BFA", "secondaryColor": "#12080C", "tertiaryColor": "#12080C", "clusterBkg": "#12080C", "clusterBorder": "#7C3AED", "edgeLabelBackground": "#0A0508", "fontFamily": "ui-monospace, Menlo, Consolas, monospace"}}}%%
flowchart LR
    subgraph SENS["📡 Dual-LiDAR & Filter"]
        L2["RPLIDAR A2M8 (2D)"] --> BF["scan_body_filter.py<br/>Body Crop + Gravity Tilt + ZUPT"]
        L4["Unitree L1 (4D + IMU)"] --> BF
    end
    subgraph EDGE["🧠 Edge — Jetson Xavier NX (15W 6-Core) · ROS 2 Humble"]
        BF --> LOC2["Mode 2D: AMCL<br/>6000 particles · Navfn A*"]
        BF --> LOC4["Mode 4D: pcl_3d_localizer<br/>C++ ICP 3D · SmacPlanner2D"]
        LOC2 --> NAV["Nav2 Controller<br/>DWB 12 Hz + Synced velocity_smoother<br/>3D Projected ObstacleLayer"]
        LOC4 --> NAV
    end
    subgraph MCU["⚙️ Low-Level Real-Time"]
        M["M5Stack Core Grey (ESP32)<br/>PID Dual-Loop · MPU6886 · Encoder"] --> D["Motor DC PG-45 + BTS7960 24V"]
    end
    UI["HTTPS Dashboard :8080<br/>Foxglove · Experiment Logger"]
    NAV -->|"/cmd_vel"| M
    M -->|"/odom (115200 bps)"| EDGE
    EDGE -.-> UI
```

</details>

<details>
<summary><b>📊 Klik untuk melihat ringkasan Benchmark Riset RAMABOT V3 (2D vs. 4D & Ablasi S5)</b></summary>

<br/>

| Dimensi Evaluasi | Mode 2D (`RPLIDAR A2M8`) | Mode 4D (`Unitree L1` Teroptimasi) | Bukti Statistik (`α = 0.05`) |
| :--- | :---: | :---: | :--- |
| **Success Rate (S1–S5)** | **100%** (35/35) | **100%** (35/35) | Keandalan penuh di koridor multi-ruangan |
| **Waktu Tempuh Koridor (S2 / S4)** | `76.03 s` / `65.35 s` | **`57.32 s` (−24.6%)** / **`48.72 s` (−25.4%)** | Welch *t-test* `p = 0.0041` / `p = 0.0091` (`**`) |
| **Akurasi Koridor Panjang (S4)** | `0.148 ± 0.050 m` | **`0.079 ± 0.019 m` (−46.8%)** | Welch *t-test* `p = 0.0325`, Cohen's `d = -1.84` (`*`) |
| **Ablasi Rintangan Dinamis (S5)** | *4D Pra-Opt:* `2.414 m/s³` | ***4D Pasca-Opt:* `1.621 m/s³` (−32.8% Jerk)** | Welch *t-test* `p = 0.0021`, Cohen's `d = -2.99` (`**`) |
| **CPU Localizer (Jetson 15W)** | `34.30 ± 4.01%` (AMCL) | **`33.52 ± 4.17%` (C++ ICP 3D)** | Paritas komputasi (`p = 0.2990`, ns) |
| **Daya & Suhu SoC (`NAV`, N=60)** | `7.44 W` · `47.0 °C` | **`7.50 W` (+0.7%) · `45.2 °C`** | Stabil tanpa *thermal throttling* (`GR3D = 0%`) |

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
| **RAMABOT V3 — Dual-LiDAR 2D vs. 4D** | Navigasi otonom indoor: perbandingan RPLIDAR A2M8 vs. Unitree L1, C++ ICP 3D, studi ablasi S5 (−32.8% jerk), & benchmark edge Jetson Xavier NX | ROS 2 · Nav2 · C++ PCL · Jetson · ESP32 | [Dual-LiDAR Nav](https://github.com/KizunaK15/Ramabot_V3_Dual_LiDAR_Nav/tree/jetson-4d-optimized) · [Nav2](https://github.com/KizunaK15/Ramabot_V3_Implementation_Nav2) · [Detail](https://portofolioprima.vercel.app/projects/ramabot-v3-dual-lidar) |
| **PRIME SmartHand Gloves** | Sarung tangan rehabilitasi pasca-stroke berbasis IoT (*real-time* web sync + notifikasi WhatsApp API) — **Silver Medal IIIEX 2025** | ESP32-S3 · LVGL · Firebase · REST API | [Portofolio](https://portofolioprima.vercel.app/projects/post-stroke-smart-hand) |
| **Revitalisasi Aktuator Linear ED-4270M** | Kontrol posisi servo AC Mitsubishi MR-J2S-10A berbasis ESP32 dengan peredam getaran *Zero Vibration Derivative* (ZVD) | ESP32 · Servo AC · ZVD | [Portofolio](https://portofolioprima.vercel.app/projects/ac-servo-mrj2s) |
| **Industrial OEE Monitoring System** | Pemantauan efektivitas mesin produksi secara *real-time* di lantai pabrik | ESP32 · Orange Pi · MQTT · Node-RED · SQLite | [Portofolio](https://portofolioprima.vercel.app/) |
| **DailyInThisEconomy (v0.2.0)** | Pelacak keuangan Android *offline-first* dengan OCR struk/QRIS, enkripsi autentikasi lokal (PIN/biometrik), CRUD akun fleksibel Bank/E-Wallet, & sinkronisasi CSV GitHub | React Native · Expo · TypeScript · SQLite | [GitHub](https://github.com/KizunaK15/ExpoGoFinanceTracker) |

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

Terbuka untuk diskusi, riset, dan kolaborasi di bidang **embedded systems, robotika otonom (ROS 2), dan edge AI**.

<a href="https://portofolioprima.vercel.app/"><img src="assets/btn-portfolio.svg" height="36" alt="Portofolio" /></a>
<a href="https://www.linkedin.com/in/primaajisetyawan"><img src="assets/btn-linkedin.svg" height="36" alt="LinkedIn" /></a>
<a href="mailto:setyawan.ajiprima@gmail.com"><img src="assets/btn-email.svg" height="36" alt="Email" /></a>

<img src="assets/footer.svg" width="100%" alt="Sampai jumpa di arc berikutnya" />

</div>
