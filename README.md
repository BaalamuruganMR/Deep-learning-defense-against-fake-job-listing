# Deep-learning-defense-against-fake-job-listing
Guardian Shield is a deep learning model using NLP and LE-LSTM with entity embeddings to detect fake job postings. It employs semantic analysis, attention mechanisms, and adaptive learning to identify and prevent fraudulent listings on online platforms.
# 💼 Fake Job Detection and Recruitment Management System

This project is a **Flask-based web application** designed to manage **job postings, applicants, and fake job detection**.  
It integrates **data analytics**, **Flask web framework**, and **MySQL database** to build a system that helps identify potentially fake job listings while providing basic recruitment and administration tools.

---

## 🧠 Project Overview

The system provides modules for:
- **Admin:** Approves HR/company registrations and manages job listings.
- **Job Provider (HR):** Posts new vacancies, manages listings, and provides job descriptions.
- **Job Seeker:** Registers, logs in, and views or applies to jobs.
- **Fake Job Detection:** Automatically flags suspicious job listings using keyword-based screening and dataset analysis.

The app uses Flask as the web server, MySQL for database management, and Pandas for data analysis on stored CSV datasets.

---

## 🚀 Features

- 🔐 Multi-role login system (Admin, Job Provider, Job Seeker)
- 🧾 Job posting & management with automated fake job detection
- 📊 Dataset visualization using Pandas
- 🧮 Salary validation and basic filtering rules
- 🗃️ MySQL-based persistent storage
- 🌐 Web interface built with HTML templates (Flask `render_template`)
- ⚠️ Automatic blocking of fake or suspicious jobs containing words like  
  *“investment”*, *“urgent hiring”*, or *“without interview”*

---

## 🧩 Technologies Used

| Category | Tools / Libraries |
|-----------|------------------|
| **Framework** | Flask |
| **Backend** | Python 3 |
| **Database** | MySQL |
| **Data Analysis** | Pandas, NumPy |
| **Frontend** | HTML, CSS (via Jinja templates) |
| **Other Utilities** | OpenCV, Pillow (PIL), imagehash, aspose.words |
