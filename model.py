# model.py
import re, requests, tldextract
import pandas as pd
from bs4 import BeautifulSoup
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

def extract_features(url):
    features = []

    # ---------------- URL & Domain Features ----------------
    # 1. URL length
    features.append(len(url))

    # 2. HTTPS - higher weight for safe URLs
    features.append(2 if url.startswith("https") else 0)

    # 3. IP address in URL
    ip_pattern = r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b'
    features.append(1 if re.search(ip_pattern, url) else 0)

    # 4. Count of '-' in domain
    domain = tldextract.extract(url).domain
    features.append(domain.count('-'))

    # 5. Number of subdomains
    subdomain = tldextract.extract(url).subdomain
    features.append(len(subdomain.split('.')) if subdomain else 0)

    # ---------------- Content Features ----------------
    content_features = [0, 0, 0, 0]  # login form, password, keywords, external links

    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")

        # 1. Login form
        content_features[0] = 1 if soup.find("form") else 0

        # 2. Password field
        content_features[1] = 1 if soup.find("input", {"type": "password"}) else 0

        # 3. Suspicious keywords - only flag if more than 2
        keywords = ["login", "verify", "bank", "secure", "account", "update"]
        text = soup.get_text().lower()
        content_features[2] = 1 if sum(1 for k in keywords if k in text) > 2 else 0

        # 4. External links count
        links = soup.find_all("a", href=True)
        content_features[3] = len([l for l in links if "http" in l["href"]])

    except:
        pass  # keep content features as 0 if request fails

    # Combine URL + content features
    features.extend(content_features)

    return features
