import re
import pandas as pd
import tldextract
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report
import requests
from bs4 import BeautifulSoup

# ---------------- Content Feature Extraction ----------------
def extract_content_features(url):
    """
    Extracts content-based features from the webpage:
    1. Presence of <form>
    2. Presence of password field
    3. Suspicious keywords count
    4. Number of external links
    """
    features = [0, 0, 0, 0]
    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")

        # 1. Login form
        features[0] = 1 if soup.find("form") else 0

        # 2. Password field
        features[1] = 1 if soup.find("input", {"type": "password"}) else 0

        # 3. Suspicious keywords
        keywords = ["login", "verify", "bank", "secure", "account", "update"]
        text = soup.get_text().lower()
        features[2] = sum(1 for k in keywords if k in text)

        # 4. External links
        links = soup.find_all("a", href=True)
        features[3] = len([l for l in links if "http" in l["href"]])

    except:
        # If request fails, keep features as 0
        pass

    return features

# ---------------- URL & Domain Feature Extraction ----------------
def extract_url_features(url):
    """
    Extracts URL and domain based features:
    1. URL length
    2. HTTPS usage
    3. Presence of IP address
    4. Count of '-' in domain
    5. Number of subdomains
    """
    features = []

    # 1. URL length
    features.append(len(url))

    # 2. HTTPS
    features.append(1 if url.startswith("https") else 0)

    # 3. IP address in URL
    ip_pattern = r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b'
    features.append(1 if re.search(ip_pattern, url) else 0)

    # 4. Count of '-' in domain
    domain = tldextract.extract(url).domain
    features.append(domain.count('-'))

    # 5. Number of subdomains
    subdomain = tldextract.extract(url).subdomain
    features.append(len(subdomain.split('.')) if subdomain else 0)

    return features

# ---------------- Combined Feature Extraction ----------------
def extract_features(url):
    """
    Combines URL/domain features with content-based features
    """
    url_features = extract_url_features(url)
    content_features = extract_content_features(url)
    return url_features + content_features

# ---------------- Load Dataset ----------------
data = pd.read_csv("data/urls.csv")  # Your CSV with 'url' and 'label' columns

# Extract features for all URLs
X = list(data['url'].apply(lambda x: extract_features(x)))
y = data['label']

# ---------------- Train-Test Split ----------------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ---------------- Feature Scaling ----------------
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# ---------------- Train SVM Model ----------------
svm_model = SVC(kernel='linear', probability=True)
svm_model.fit(X_train, y_train)

# ---------------- Evaluate Model ----------------
y_pred = svm_model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))

# ---------------- Predict New URLs ----------------
def predict_url(url):
    features = extract_features(url)
    features_scaled = scaler.transform([features])
    prediction = svm_model.predict(features_scaled)[0]
    return "Phishing ⚠️" if prediction == 1 else "Legitimate ✅"

# ---------------- Test Examples ----------------
test_urls = [
    "http://192.168.1.1/login",
    "https://www.google.com",
    "http://malicious-site.com"
]

for url in test_urls:
    print(f"{url} --> {predict_url(url)}")
