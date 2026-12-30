"""Doc2Vec + SVM RBF (model pembanding). Sumber: subbab 4.1.6.2 dan 4.1.7.2 skripsi.

Pakai: PYTHONHASHSEED=42 python train_svm.py dataset_preprocessing_v6.csv
"""
import re
import sys
import urllib.parse

import joblib
import numpy as np
import pandas as pd
from gensim.models.doc2vec import Doc2Vec, TaggedDocument
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

from evaluasi import simpan_evaluasi


def preprocess_text(text):
    text = urllib.parse.unquote(str(text).lower())
    text = text.encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", text).strip()


def waf_tokenizer(text):
    return re.findall(r"[a-zA-Z0-9]+|[^a-zA-Z0-9\s]", str(text).lower())


def get_vectors(model, corpus):
    return np.array([model.infer_vector(waf_tokenizer(t), epochs=50) for t in corpus])


df = pd.read_csv(sys.argv[1])
df["clean_text"] = df["payload"].apply(preprocess_text)
df = df[df["clean_text"].str.len() >= 3]
df = df.drop_duplicates(subset=["clean_text", "label"])
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

X_train, X_test, y_train, y_test = train_test_split(
    df["clean_text"], df["label"], test_size=0.2, stratify=df["label"], random_state=42
)
train_tagged = [
    TaggedDocument(words=waf_tokenizer(t), tags=[str(i)]) for i, t in enumerate(X_train)
]

doc2vec_model = Doc2Vec(
    vector_size=100, window=5, min_count=2, workers=1, seed=42, epochs=30,
    dm=0, negative=5, hs=0, alpha=0.025, min_alpha=0.001,
)
doc2vec_model.build_vocab(train_tagged)
doc2vec_model.train(
    train_tagged, total_examples=doc2vec_model.corpus_count, epochs=doc2vec_model.epochs
)

svm_model = SVC(kernel="rbf", C=1.0, gamma="scale", class_weight="balanced", random_state=42)
svm_model.fit(get_vectors(doc2vec_model, X_train), y_train)

simpan_evaluasi("doc2vec_svm", y_test, svm_model.predict(get_vectors(doc2vec_model, X_test)))
doc2vec_model.save("doc2vec_waf_rbf33.model")
joblib.dump(svm_model, "svm_waf_rbf33.pkl")
