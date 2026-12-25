"""Pemeriksaan kapasitas TPS dan perbandingan dengan klaster KMeans."""
import numpy as np
from clustering_dpt import load_grid, allocate_tps, kmeans_baseline

MAX_DPT_PER_TPS = 400


def check(capacity=MAX_DPT_PER_TPS):
    cells, tps = allocate_tps(capacity=capacity)
    loads = tps["total_dpt"].to_numpy()
    violations = tps[tps["total_dpt"] > capacity]
    kcells, km = kmeans_baseline(cells, n_clusters=len(tps))
    km_load = kcells.groupby("klaster_kmeans")["dpt"].sum()
    summary = {"jumlah_sel": int(len(cells)), "total_dpt": int(cells["dpt"].sum()), "kapasitas_per_tps": capacity,
               "jumlah_tps": int(len(tps)), "tps_minimum_teoretis": int(np.ceil(cells["dpt"].sum() / capacity)),
               "beban_maks_tps": int(loads.max()), "beban_min_tps": int(loads.min()), "beban_rata_tps": round(float(loads.mean()), 1),
               "utilisasi_rata_pct": round(float(loads.mean() / capacity * 100), 1),
               "pelanggaran_kapasitas": int(len(violations)), "semua_memenuhi": bool(len(violations) == 0),
               "jarak_maks_ke_tps_km": round(float(tps["maks_jarak_km"].max()), 3),
               "jarak_rata_ke_tps_km": round(float(tps["maks_jarak_km"].mean()), 3),
               "perbandingan_kmeans": {"jumlah_klaster": int(len(km_load)), "beban_maks": int(km_load.max()),
                                       "klaster_melebihi_kapasitas": int((km_load > capacity).sum())}}
    return summary, cells, tps


if __name__ == "__main__":
    s, _, tps = check()
    print({k: v for k, v in s.items() if k != "perbandingan_kmeans"})
    print("KMeans tanpa batas kapasitas:", s["perbandingan_kmeans"])
