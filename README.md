# lokasi-optimal-tps-pemilu

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Tata%20Kelola%20%26%20Sosial-06B6D4?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Penempatan lokasi TPS pemilu dari grid DPT: capacitated clustering berkapasitas pemilih per TPS, pemeriksaan kapasitas (dan pembanding KMeans), peta sebaran, serta ekspor GeoJSON TPS terpilih.

![Preview lokasi-optimal-tps-pemilu](assets/preview.png)

## Struktur Proyek

```
lokasi-optimal-tps-pemilu/
├── .gitignore
├── requirements.txt
├── data/
│   ├── dpt_grid.geojson
├── src/
│   ├── capacity_check.py
│   ├── clustering_dpt.py
│   ├── map_output.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/clustering_dpt.py
python src/capacity_check.py
python src/map_output.py
```

Peta di `peta_tps.png`; lokasi TPS di `tps_terpilih.geojson`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
