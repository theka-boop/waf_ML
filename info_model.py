import joblib
m=joblib.load("random_forest_model_v6.pkl"); t=joblib.load("tfidf_vectorizer_v6.pkl")
print("Model        :",type(m).__name__); print("Jumlah pohon :",m.n_estimators)
print("Kelas        :",", ".join(m.classes_)); print("Jumlah fitur :",m.n_features_in_)
print("Vectorizer   :",type(t).__name__,"ngram",t.ngram_range,"max_features",t.max_features)
