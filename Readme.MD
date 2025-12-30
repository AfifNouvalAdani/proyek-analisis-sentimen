Prototype Sistem Analisis Sentimen Ulasan Aplikasi Shopee

📊 Deskripsi Proyek
Proyek ini menganalisis sentimen ulasan pengguna aplikasi Shopee di Google Play Store menggunakan teknik Machine Learning dan Deep Learning. Dataset berisi 247.500 ulasan yang diklasifikasikan ke dalam tiga kategori: positif, negatif, dan netral.

🎓 Studi Independen
Proyek ini merupakan bagian dari Studi Independen Bersertifikat Program Asah (Led by Dicoding Academy Indonesia) pada Learning Path Machine Learning - Modul Fundamental Deep Learning.

🎯 Tujuan
- Mengklasifikasikan sentimen ulasan pengguna secara otomatis
- Membandingkan performa tiga metode: Random Forest, SVM, dan BiLSTM
- Memberikan insight tentang persepsi pengguna terhadap aplikasi Shopee

Link dataset : https://drive.google.com/file/d/1szVfrnHuPFWk-YYApEpRCCvfClkIReu9/view?usp=sharing

🛠️ Teknologi yang Digunakan
- Python 3.12.7
- Tools: Jupyter Notebook, Google Colab

📁 Struktur Proyek
├── scraping.py                                     # Script web scraping ulasan
├── colloquial-indonesian-lexicon.csv               # Kamus slang word Indonesia
├── notebook.ipynb                                  # Notebook utama analisis
├── ulasan_aplikasi.csv                             # Dataset hasil scraping
├── README.md                                       # Dokumentasi
└── requirements.txt                                # Dependencies

🔄 Pipeline Preprocessing
- Case Folding: Konversi ke huruf kecil
- Cleansing: Hapus emoji, mention, hashtag, URL
- Normalisasi Slang: Ubah kata tidak baku ke baku (4.331+ entri)
- Tokenizing: Pecah kalimat jadi token
- Stopword Removal: Hapus kata tidak penting
- Stemming: Kembalikan ke kata dasar (MPStemmer)

🤖 Model yang Digunakan
- Random Forest + TF-IDF + SMOTE + Hyperparameter tunning
- SVM + TF-IDF + SMOTE + Hyperparameter tunning
- BiLSTM (deep learning) + Word Embedding

🚀 Cara Menjalankan
1. Clone Repository
git clone https://github.com/AfifNouvalAdani/proyek-analisis-sentimen
2. Install Dependencies
pip install -r requirements.txt

👨‍💻 Author
Afif Nouval Adani
Program Studi S1 Teknik Informatika
Universitas Negeri Surabaya