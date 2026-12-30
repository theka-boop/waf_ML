# Hasil evaluasi (disalin dari skripsi, subbab 4.2.3)

Angka di bawah disalin dari skripsi. Kalau skrip training dijalankan ulang, output-nya tersimpan sebagai `output_*.txt` di folder ini.

| Metrik | TF-IDF + Random Forest | Doc2Vec + SVM |
|---|---|---|
| Accuracy | 99,70% | 98,59% |
| F1-score (weighted avg) | 1,00 | 0,99 |
| Jumlah data uji | 13.830 | 13.857 |
| Salah klasifikasi | 43 (0,31%) | 196 (1,41%) |

Model final: **TF-IDF + Random Forest**.

## Confusion matrix TF-IDF + Random Forest (Tabel 4.23)

| Aktual \ Prediksi | Normal | SQLi | Traversal | XSS |
|---|---|---|---|---|
| Normal | 6.315 | 3 | 0 | 1 |
| SQL Injection | 14 | 2.250 | 0 | 0 |
| Directory Traversal | 18 | 0 | 1.852 | 0 |
| XSS | 6 | 1 | 0 | 3.393 |

## Confusion matrix Doc2Vec + SVM (Tabel 4.25)

| Aktual \ Prediksi | Normal | SQLi | Traversal | XSS |
|---|---|---|---|---|
| Normal | 6.210 | 32 | 7 | 69 |
| SQL Injection | 25 | 2.230 | 0 | 6 |
| Directory Traversal | 20 | 0 | 1.856 | 0 |
| XSS | 37 | 0 | 0 | 3.365 |
