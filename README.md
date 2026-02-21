#app.py is main block of code to exicute
[AI_Hospital_Resource_Management_README.md](https://github.com/user-attachments/files/25456222/AI_Hospital_Resource_Management_README.md)
# 🏥 AI-Powered Hospital Resource Management System

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-green)
![OpenAI](https://img.shields.io/badge/AI-OpenAI-orange)
![Database](https://img.shields.io/badge/Database-SQLite-lightgrey)
![Status](https://img.shields.io/badge/Project-Hackathon%20Ready-brightgreen)

------------------------------------------------------------------------

## 🚀 Overview

An AI-powered hospital monitoring and early warning system designed to
prevent critical shortages of medical resources during emergencies or
pandemics.

This system combines:

-   📊 Real-time dashboard monitoring\
-   🤖 AI-based patient triage\
-   📉 Dynamic resource allocation\
-   📧 Automated email alerts

------------------------------------------------------------------------

## 🎯 Problem Statement

Hospitals often experience sudden shortages of:

-   ICU Beds\
-   General Beds\
-   Oxygen Cylinders\
-   Ventilators\
-   Essential Medicines

These shortages are typically identified only after impacting patient
care.

Our system provides:

Proactive monitoring + AI-assisted allocation + Early warning alerts.

------------------------------------------------------------------------

## 🧠 Core Features

### 1️⃣ Real-Time Dashboard

-   Displays total vs available resources
-   Percentage-based health indicator
-   Status Levels:
    -   🟢 NORMAL (\> 40%)
    -   🟠 WARNING (\< 40%)
    -   🔴 CRITICAL (\< 20%)
-   Search functionality for resources and medicines

------------------------------------------------------------------------

### 2️⃣ AI-Based Patient Triage

Patients fill a form with: - Age - Symptoms - Severity

The system uses OpenAI GPT-4o-mini to:

-   Analyze the case
-   Select required resources dynamically
-   Return structured JSON
-   Automatically reduce hospital availability

Example AI Output:

``` json
{
  "resources_needed": ["ICU Beds", "Oxygen Cylinders"]
}
```

No hardcoded logic --- fully AI-driven.

------------------------------------------------------------------------

### 3️⃣ Dynamic Resource Allocation

-   AI selects which resources are needed
-   System updates database dynamically
-   Prevents negative values
-   Automatically recalculates availability percentage

------------------------------------------------------------------------

### 4️⃣ Automated Email Alerts

If any resource drops below 20%:

-   Email alert is triggered
-   Duplicate alerts are prevented
-   Admin gets notified instantly

------------------------------------------------------------------------

## 🏗️ System Architecture

Patient Form\
↓\
OpenAI Analysis\
↓\
JSON Resource Selection\
↓\
Database Update\
↓\
Dashboard Monitoring\
↓\
Email Alert (If Critical)

Hybrid Model: - Rule-Based Monitoring - AI-Based Allocation

------------------------------------------------------------------------

## 🛠️ Tech Stack

Backend: Flask\
Database: SQLite\
AI Engine: OpenAI GPT-4o-mini\
Frontend: HTML + CSS\
Icons: Font Awesome\
Email Service: SMTP (Gmail)

------------------------------------------------------------------------

## ⚙️ Installation Guide

1.  Install Dependencies:

pip install flask openai

2.  Add your OpenAI API key in app.py:

client = OpenAI(api_key="YOUR_OPENAI_API_KEY")

3.  Add Gmail App Password in email function.

4.  Run:

python app.py

Open: http://127.0.0.1:5000

------------------------------------------------------------------------

## 🏆 Hackathon Pitch Summary

Our system integrates AI-powered patient triage with real-time hospital
resource monitoring.\
When a patient is assessed, the AI dynamically determines required
resources and updates availability instantly.\
The dashboard continuously monitors stock levels and sends automated
alerts when shortages become critical.\
This ensures proactive planning instead of reactive crisis management.

------------------------------------------------------------------------

## 👨‍💻 Author

Dasari Sathwik\
B.Tech ECE -- CMR Institute of Technology

------------------------------------------------------------------------

Educational & Hackathon Use Only
