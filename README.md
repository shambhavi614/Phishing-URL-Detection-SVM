# Phishing URL Detection using SVM

## Overview
This project is a **Phishing URL Detection System** that classifies URLs as **legitimate** or **phishing** using **Support Vector Machine (SVM)**. The system uses a combination of **URL, domain, and webpage content features** for accurate detection.

It also comes with a **simple Flask-based web interface** so you can check URLs in real-time.

---

## Features

### 1️⃣ URL & Domain Features
- URL length
- HTTPS presence
- IP address in URL
- Count of '-' in domain
- Number of subdomains

### 2️⃣ Webpage Content Features
- Presence of login forms (`<form>` tag)
- Presence of password fields (`<input type="password">`)
- Suspicious keywords (`login`, `verify`, `bank`, `secure`, `account`, `update`)
- Number of external links

### 3️⃣ Flask Web Interface
- Enter any URL in a browser
- Get instant result: **Legitimate ✅** or **Phishing ⚠️**
- Color-coded results for easy reading
- Mobile-friendly and modern UI/UX

---

## Technologies Used
- Python 3
- scikit-learn (SVM)
- Pandas
- Requests & BeautifulSoup (web scraping)
- tldextract (domain extraction)
- Flask (web app)
- HTML, CSS (modern UI)

---

## Installation

1. **Clone the repository**
```bash
git clone https://github.com/YourUsername/Phishing-URL-Detection-SVM.git
cd Phishing-URL-Detection-SVM
