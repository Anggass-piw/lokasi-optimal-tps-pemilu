# lokasi-optimal-tps-pemilu

Penempatan lokasi TPS pemilu dari grid DPT: capacitated clustering berkapasitas pemilih per TPS, pemeriksaan kapasitas (dan pembanding KMeans), peta sebaran, serta ekspor GeoJSON TPS terpilih.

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
