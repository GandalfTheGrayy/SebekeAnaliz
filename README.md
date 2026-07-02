# ŞebekeAnaliz — Güç Tüketimi ve Sıcaklık Analitiği Dashboard

[![Python Version](https://img.shields.io/badge/Python-v3.10+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-red.svg)](https://streamlit.io/)
[![Matplotlib](https://img.shields.io/badge/Visualization-Matplotlib-orange.svg)](https://matplotlib.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

3 farklı bölgenin (Zone 1, Zone 2, Zone 3) zaman serili elektrik güç tüketimlerini ve hava sıcaklık verilerini işleyerek bölgesel tüketim payları, saatlik ortalama talepler ve sıcaklık-tüketim korelasyonları üreten **Streamlit tabanlı şebeke analitiği uygulamasıdır**.

A data visualization and power grid analytics dashboard built with **Python**, **Streamlit**, and **Matplotlib**. It processes multi-zone electricity power consumption metrics against ambient temperatures to generate correlation scatter plots, hourly load demand breakdowns, and regional density pie-charts.

---

## 📋 İçindekiler / Table of Contents
- [Özellikler / Features](#-ozellikler--features)
- [Kullanılan Teknolojiler / Tech Stack](#-kullanilan-teknolojiler--tech-stack)
- [Görsel Grafikler / Scientific Plots](#-gorsel-grafikler--scientific-plots)
- [Proje Yapısı / Project Structure](#-proje-yapisi--project-structure)
- [Kurulum ve Çalıştırma / Getting Started](#-kurulum-ve-calistirma--getting-started)

---

## 🌟 Özellikler / Features

### 🇹🇷 Türkçe
* **Etkileşimli Bölge & Tarih Filtreleme:** Yan menü üzerinden Zone 1-3 bölgelerini ve veritabanındaki benzersiz tarihleri seçerek anlık veri sorgulama.
* **Sıcaklık ve Tüketim Dağılımı:** Güç tüketimi ile sıcaklık arasındaki korelasyonu gösteren etkileşimli scatter (dağılım) grafiği.
* **Saatlik Talep Analitiği:** Enerji tüketiminin gün içinde hangi saatlerde zirve yaptığını (peak hours) gösteren saatlik ortalama tüketim bar grafiği.
* **Bölgesel Günlük Tüketim Payları:** Seçilen tarihte Zone 1, Zone 2 ve Zone 3 bölgelerinin toplam enerji tüketim oranlarını gösteren pasta grafiği.
* **Detaylı Rapor Belgeleri:** Proje isterleri ve elektrik tüketim analizinin sonuçlarını içeren kapsamlı [rapor.docx](file:///rapor.docx) ve [rapor.pdf](file:///rapor.pdf) çıktıları.

### 🇬🇧 English
* **Interactive Zones & Date Slicers:** Sidebar selectors to query metrics for Zone 1-3 across unique dates dynamically.
* **Temperature vs. Load Scatter:** Analyzes the relationship between weather temperatures and electricity grid loads.
* **Hourly Demand Profiling:** Bar charts summarizing hourly mean consumption to pinpoint daily grid peak hours.
* **Regional Shares Pie-Chart:** Computes and displays the daily power consumption percentages share across the 3 zones.
* **Technical Documentation:** Pre-compiled project briefs outlining data science calculations inside [rapor.docx](file:///rapor.docx) and [rapor.pdf](file:///rapor.pdf).

---

## 🛠️ Kullanılan Teknolojiler / Tech Stack

* **Language:** Python (v3.10+)
* **Data Manipulation:** Pandas
* **Data Visualization:** Matplotlib, Streamlit chart elements
* **Web UI Dashboard:** Streamlit Framework

---

## 📊 Görsel Grafikler / Scientific Plots
Dashboard panelinde anlık olarak şu grafikler çizilir ve güncellenir:
1. **Tüketim ve Sıcaklık Dağılımı:** Güç yükü ve sıcaklık ilişkisi scatter şeması.
2. **Saatlik Ortalama Tüketim:** Günlük 24 saatlik periyotta ortalama yük çubuğu.
3. **Tüketim Dağılım Frekansı:** Enerji tüketim yoğunluğu histogramı.
4. **Bölgesel Günlük Tüketim Dağılımı:** 3 bölgenin yüzde paylaşım pasta grafiği.

---

## 🏗️ Proje Yapısı / Project Structure

```
elektrik_veri_analiz/
├── .gitignore                  # Excludes Python local caches
├── README.md                   # Premium bilingual project documentation
├── power consumption.csv       # 4.2MB time-series electrical grid dataset
├── main.py                     # Primary Streamlit dashboard app code
│
├── rapor.docx                  # Written analysis report document
└── rapor.pdf                   # PDF converted analysis report document
```

---

## 🚀 Kurulum ve Çalıştırma / Getting Started

### Prerequisites / Gereksinimler
* Python 3.10 or higher
* pip (Python Package Installer)

### Step 1: Install Libraries / Kütüphaneleri Yükleyin
Install Python libraries via pip:
```bash
pip install streamlit pandas matplotlib
```

### Step 2: Run Application / Web Panelini Çalıştırın
Launch the local Streamlit host:
```bash
streamlit run main.py
```
*Arayüz otomatik olarak tarayıcınızda `http://localhost:8501` adresinde açılacaktır.*

---
Developed by **[GandalfTheGrayy](https://github.com/GandalfTheGrayy)**. Licensed under MIT.
