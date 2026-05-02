# 🚀 Lead Data Pipeline Automation (Python)

## 📌 Overview

This project is a Python-based automation script designed to collect, clean, and organize lead data into a structured format. It simulates real-world lead generation workflows by fetching data from a public API, processing it, and storing it in an Excel file for further use.

The project demonstrates practical skills in **data collection, preprocessing, and automation**, which are essential for data analytics and machine learning pipelines.

---

## ⚙️ Features

* 🔍 **Automated Data Collection**
  Fetches 30+ lead entries using a public API (`randomuser.me`)

* 🧹 **Data Cleaning & Preprocessing**

  * Removes duplicate entries
  * Handles missing email values
  * Standardizes name formatting

* 📧 **Email Generation (Bonus Feature)**
  Generates emails using the format:
  `firstname.lastname@company.com` when missing

* 📊 **Lead Scoring System (Bonus Feature)**
  Assigns a score (1–10) based on location priority

* 📁 **Excel Export**
  Automatically saves cleaned data into an `.xlsx` file

---

## 🛠️ Tech Stack

* Python
* pandas
* requests

---

## 📂 Project Structure

```
├── assignment.py                # Main script
├── cleaned_leads.xlsx     # Output file (generated)
└── README.md              # Project documentation
```

---

## ▶️ How to Run

1. Install dependencies:

```
pip install pandas requests
```

2. Run the script:

```
python main.py
```

3. Output:

* An Excel file named `cleaned_leads.xlsx` will be generated.

---

## 📊 Sample Output

| Name     | Email                                               | LinkedIn                     | Location                | Lead Score |
| -------- | --------------------------------------------------- | ---------------------------- | ----------------------- | ---------- |
| John Doe | [john.doe@company.com](mailto:john.doe@company.com) | linkedin.com/in/john-doe-123 | New York, United States | 9          |

---

## 🧠 Key Learnings

* Building automated data pipelines using Python
* Handling missing and inconsistent data
* Applying basic data transformation and enrichment
* Structuring data for analytics and business use

---

## 🚀 Future Improvements

* Integration with Google Sheets API
* Real-world company/LinkedIn scraping
* Email validation using APIs
* Scheduling automation (cron jobs / task scheduler)

---

## 💼 Use Case

This project can be used in:

* Lead generation systems
* Sales and marketing automation
* Data preprocessing for analytics/ML workflows

---

## ✨ Author

**Ananya Paliwal**
B.Tech IT 

---
