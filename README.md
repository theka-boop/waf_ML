# waf_ML

Layanan machine learning untuk Web Application Firewall (WAF) pada aplikasi PHP native Warung Bu Imas. Bagian dari skripsi "Penerapan Metode NLP Embedding dan Klasifikasi untuk Firewall Cerdas pada Aplikasi Web Berbasis PHP Native", Albertus Agustus Waduma, Teknik Informatika UNIKOM, 2026.

Mengklasifikasikan payload request menjadi `normal`, `sqli`, `xss`, atau `traversal`.

## Isi

- `random_forest_model_v6.pkl`, `tfidf_vectorizer_v6.pkl`: model final hasil training
- `app.py`: API Flask, endpoint `POST /predict`
- `train_random_forest.py`: training TF-IDF + Random Forest (model final)
- `train_svm.py`: training Doc2Vec + SVM (pembanding)
- `evaluasi.py`: menyimpan accuracy, classification report, dan confusion matrix
- `uji_api.sh`, `info_model.py`: uji cepat API dan info model
- `hasil_evaluasi/`: hasil evaluasi
- `screenshots/`: tampilan aplikasi dan dashboard

## Menjalankan API

Model hasil training sudah ada di repo, jadi API bisa langsung dijalankan:

```bash
pip install -r requirements.txt
python app.py
```

```bash
curl -X POST http://localhost:5000/predict -H "Content-Type: application/json" -d "{\"payload\": \"<script>alert(1)</script>\"}"
```

## Training ulang (opsional)

Perintah ini menimpa file `.pkl` di atas dan menyimpan hasil evaluasi ke `hasil_evaluasi/`.

```bash
python train_random_forest.py dataset_preprocessing_v6.csv
```

Untuk SVM: `pip install gensim`, lalu `PYTHONHASHSEED=42 python train_svm.py dataset_preprocessing_v6.csv`.

## Hasil

| Model | Accuracy di skripsi |
|---|---|
| TF-IDF + Random Forest (final) | 99,70% |
| Doc2Vec + SVM | 98,59% |

Detail: `hasil_evaluasi/HASIL_EVALUASI.md`.

## Tampilan

**Uji API dengan model final**

![Uji API](screenshots/api_1_uji_payload.png)

**Info model**

![Info model](screenshots/api_2_info_model.png)

**Halaman login**

![Halaman login](screenshots/warung_1_login.png)

**Grafik serangan**

![Grafik serangan](screenshots/warung_2_grafik_serangan.png)

**Log serangan**

![Log serangan](screenshots/warung_3_log_serangan.png)

## Dataset

Dataset tidak disertakan di repo. Sumbernya: Kaggle XSS Dataset, Kaggle SQL Injection Dataset, PayloadsAllTheThings, CSIC 2010 HTTP Dataset, dan hasil pemindaian OWASP ZAP. CSV untuk training wajib punya kolom `payload` dan `label`.

## Status demo

Demo online sudah tidak aktif. API sebelumnya di-deploy di Railway.

## Repo terkait

Aplikasi web yang memakai layanan ini: [warung](https://github.com/theka-boop/warung).

## Kredit

Skripsi dan modul WAF: Albertus Agustus Waduma. Aplikasi web Warung Bu Imas: Muhammad Raffi.
