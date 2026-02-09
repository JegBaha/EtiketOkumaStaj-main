Proje: Etiket Okuma ve Eşleştirme Sistemi (Python)

Görselden etiket metnini OCR ile okuyan ve okunan metni ürün etiket listesiyle eşleştiren web uygulaması geliştirdim.
Base64 olarak gelen görselleri çözüp OCR çıktısını normalize ederek ürün kodlarını tespit eden bir eşleştirme mantığı yazdım.
Eşleşen etiketleri zaman damgasıyla ayrı bir CSV’ye kaydeden kayıt mekanizması kurdum.
REST API endpoint’leriyle etiket listesi, eşleşenler ve tarama sonuçlarını JSON olarak servis ettim.
Kullanılan Teknolojiler

Python, Flask (REST API ve web servisi)
EasyOCR (OCR işlemleri)
Pandas, CSV (veri okuma/yazma)
Pillow (PIL) (görsel işleme)
Base64, JSON (veri aktarımı)



<img width="371" height="695" alt="Desktop 2026-02-09 10-14-53 PM-714" src="https://github.com/user-attachments/assets/82111c88-ebec-4767-b461-5e47db0a389f" />
<img width="371" height="695" alt="Desktop 2026-02-09 10-14-51 PM-488" src="https://github.com/user-attachments/assets/6ea34a1d-fb4a-45f8-aa46-255266098fe2" />
<img width="371" height="695" alt="Desktop 2026-02-09 10-14-49 PM-482" src="https://github.com/user-attachments/assets/0cc4d290-43de-4b97-83a2-5e59e7910fc9" />
