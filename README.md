# SPK Praktikum 2 - Metode SAW (Tahap Dasar)

Project ini dibuat berdasarkan modul praktikum "Matriks Keputusan dan Normalisasi Data (Metode SAW - Tahap Dasar)".

## Struktur Folder

```
spk-praktikum2-flask/
├─ app.py
├─ requirements.txt
├─ data/
│  ├─ kriteria.csv
│  └─ alternatif.csv
├─ templates/
│  └─ index.html
├─ analysis/
│  ├─ matriks_keputusan_asli.csv
│  ├─ matriks_normalisasi_asli.csv
│  ├─ matriks_normalisasi_c3_jadi_cost.csv
│  ├─ alternatif_dengan_mahasiswa_f.csv
│  └─ matriks_normalisasi_dengan_mahasiswa_f.csv
├─ outputs/
│  └─ screenshot_hasil_aplikasi.png
└─ docs/
   ├─ Laporan_Analisis_Praktikum_2_SAW.docx
   └─ Laporan_Analisis_Praktikum_2_SAW.pdf
```

## Cara Menjalankan

1. Buka terminal pada folder project.
2. Buat virtual environment.
3. Install dependensi.
4. Jalankan Flask.

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Setelah itu buka browser ke:

```text
http://127.0.0.1:5000
```

## Isi File CSV

### kriteria.csv
- `kode`: kode kriteria
- `nama`: nama kriteria
- `tipe`: jenis kriteria (`benefit` atau `cost`)
- `bobot_awal`: bobot awal dari praktikum 1

### alternatif.csv
- `nama`: nama alternatif
- `C1` sampai `C4`: nilai setiap alternatif pada tiap kriteria

## Catatan

- Project ini fokus pada penyusunan matriks keputusan dan normalisasi data.
- Tahap pembobotan dan perangkingan akhir belum dilakukan karena modul memang dibatasi sampai normalisasi.
# pratikum2_flask_saw
