from google_play_scraper import app, reviews, Sort, reviews_all
import pandas as pd
import numpy as np

# ===== Scraping Data (Minimal 3000 sampel) =====
def scrape_google_play_reviews(app_id='com.gojek.app'):
    """
    Fungsi untuk melakukan scraping ulasan dari Google Play Store
    """
    print("Melakukan scraping ulasan...")
    scrapreview = reviews_all(
        app_id,
        sleep_milliseconds=0,
        lang='id',
        country='id',
        sort=Sort.NEWEST
    )

    app_reviews_df = pd.DataFrame(scrapreview)
    print(f"Jumlah data hasil scraping: {len(app_reviews_df)}")
    
    # Simpan data mentah ke CSV
    app_reviews_df.to_csv('ulasan_aplikasi.csv', index=False)
    print(f"Data shape: {app_reviews_df.shape}")
    print("Data berhasil disimpan sebagai 'ulasan_aplikasi.csv'")
    
    return app_reviews_df

if __name__ == "__main__":
    # Jalankan scraping
    df = scrape_google_play_reviews()
    print("\nPreview data:")
    print(df.head())