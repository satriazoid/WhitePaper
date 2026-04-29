#  White Paper Generator System v2.0

Sistem pembuat dokumen White Paper otomatis berbasis web (Localhost) yang dirancang untuk efisiensi penulisan teknis. Sistem ini secara cerdas membersihkan teks hasil salinan dari AI atau internet, menghapus sitasi mentah, dan mengekspornya langsung ke format Microsoft Word (.docx) secara offline.

## Fitur Unggulan

* **Dynamic Sub-Sections**: Anda dapat menambah atau menghapus bab secara dinamis melalui antarmuka web, memungkinkan fleksibilitas penuh dalam struktur dokumen.
* **Smart Cleansing Engine**: 
    1.  [cite_start]Otomatis menghapus sitasi mentah seperti `[cite: 1]` atau `[cite: 1, 2, 3]` menggunakan regex kustom.
    2.  Membersihkan tag sumber dari dokumen lama seperti ``.
    3.  Menghilangkan karakter khusus seperti *backslash* (`\`) dan format *markdown* AI (`*`, `#`, `_`) agar teks siap cetak di Word.
* **Word Export (.docx)**: Mengonversi draf digital langsung menjadi file dokumen Microsoft Word yang dapat diedit lebih lanjut.
* **Minimalist UI**: Desain antarmuka putih bersih dengan teks hitam tegas, fokus pada produktivitas dan kejelasan.
* **Integrated Glossary**: Slot khusus untuk mendefinisikan istilah teknis (seperti WaaS, VBS, atau TPM) yang akan muncul secara otomatis di halaman akhir dokumen.

## Prasyarat Sistem

Proyek ini dijalankan pada lingkungan **Windows 10** menggunakan Python. Library yang dibutuhkan:

```bash
pip install flask python-docx
```

Struktur folder
```
WhitePaper/
├── main_web.py          # Entry point aplikasi Flask & Logika Word
├── utils/
│   ├── __init__.py      # Marker package Python
│   └── cleaner.py       # Logika regex cleansing (Sitasi & Source)
└── output/              # (Opsional) Tempat penyimpanan hasil
```

menjalankan di terminal cmd/powershell
```bash 
python main_web.py
```

Akses Localhost:
```bash
http://127.0.0.1:5000
```