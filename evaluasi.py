"""Cetak dan simpan hasil evaluasi supaya angka akurasi punya bukti."""
import os

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def simpan_evaluasi(nama, y_test, y_pred):
    labels = sorted(set(y_test) | set(y_pred))
    isi = "\n".join([
        f"Model     : {nama}",
        f"Data uji  : {len(y_test)}",
        f"Accuracy  : {accuracy_score(y_test, y_pred) * 100:.2f}%",
        "",
        classification_report(y_test, y_pred, digits=4),
        f"Confusion matrix (baris = aktual, kolom = prediksi), urutan: {labels}",
        str(confusion_matrix(y_test, y_pred, labels=labels)),
        "",
    ])
    print(isi)
    os.makedirs("hasil_evaluasi", exist_ok=True)
    with open(f"hasil_evaluasi/output_{nama}.txt", "w", encoding="utf-8") as f:
        f.write(isi)
