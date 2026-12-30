"""TF-IDF + Random Forest (model final). Sumber: subbab 4.1.6.1 dan 4.1.7.1 skripsi.

Pakai: python train_random_forest.py dataset_preprocessing_v6.csv
CSV wajib punya kolom payload dan label.
"""
import html
import re
import sys
import urllib.parse

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split

from evaluasi import simpan_evaluasi


def preprocess_text(text):
    if not isinstance(text, str):
        text = str(text)
    text = urllib.parse.unquote(text)
    text = html.unescape(text)
    text = re.sub(r"/\*.*?\*/", " ", text)
    text = re.sub(r"([<>=\'\"/().%;#])", r" \1 ", text)
    text = text.lower()
    text = text.encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", text).strip()


df = pd.read_csv(sys.argv[1])
df["label"] = df["label"].str.lower().str.strip()
df["clean_text"] = df["payload"].apply(preprocess_text)
df = df.dropna(subset=["clean_text"])
df = df[df["clean_text"] != ""]
df = df.drop_duplicates(subset=["clean_text", "label"])

X_train, X_test, y_train, y_test = train_test_split(
    df["clean_text"], df["label"], test_size=0.2, stratify=df["label"], random_state=42
)

vectorizer = TfidfVectorizer(
    ngram_range=(1, 3),
    max_features=20000,
    min_df=2,
    max_df=0.95,
    token_pattern=r"(?u)\b\w+\b|[<>/=\'\".%\-(){};:+*]+",
)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

model = RandomForestClassifier(
    n_estimators=300, random_state=42, class_weight="balanced", n_jobs=-1
)
model.fit(X_train_tfidf, y_train)

simpan_evaluasi("random_forest", y_test, model.predict(X_test_tfidf))
joblib.dump(vectorizer, "tfidf_vectorizer_v6.pkl")
joblib.dump(model, "random_forest_model_v6.pkl")
