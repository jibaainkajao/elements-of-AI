from transformers import pipeline
from PIL import Image
import os

def klasifikasi_hewan(sumber_gambar):
    # Memuat pipeline image classification (menggunakan model ViT default dari Hugging Face)
    print("Memuat model AI...")
    classifier = pipeline(task="image-classification")

    # Cek apakah input berupa file lokal atau URL
    if os.path.exists(sumber_gambar):
        gambar = Image.open(sumber_gambar)
    else:
        gambar = sumber_gambar  # Dianggap sebagai URL

    # Menjalankan prediksi
    print("Menganalisis gambar...")
    hasil = classifier(gambar)

    # Menampilkan 3 prediksi teratas
    print("\n--- Hasil Klasifikasi ---")
    for i, item in enumerate(hasil[:3], start=1):
        label = item["label"]
        skor = item["score"] * 100
        print(f"{i}. {label} ({skor:.2f}%)")

if __name__ == "__main__":
    # Ganti dengan path file gambarmu, misalnya: "kucing.jpg"
    contoh_gambar = "https://huggingface.co/datasets/Narsil/image_dummy/raw/main/parrots.png"
    
    klasifikasi_hewan(contoh_gambar)
