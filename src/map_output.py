"""Peta lokasi TPS hasil optimasi dan sebaran DPT per sel grid."""
from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np
from capacity_check import check

ROOT = Path(__file__).resolve().parents[1]


def make_map(out_png=ROOT / "peta_tps.png", out_geojson=ROOT / "tps_terpilih.geojson"):
    s, cells, tps = check()
    gj = json.loads((ROOT / "data/dpt_grid.geojson").read_text())
    fig, ax = plt.subplots(figsize=(10, 9))
    cmap = plt.get_cmap("tab20")
    cluster_ids = sorted(cells["tps_id"].unique())
    color_of = {t: cmap(i % 20) for i, t in enumerate(cluster_ids)}
    for f in gj["features"]:
        ring = np.array(f["geometry"]["coordinates"][0])
        cid = f["properties"]["cell_id"]
        t = cells.loc[cells["cell_id"] == cid, "tps_id"].iloc[0]
        ax.fill(ring[:, 0], ring[:, 1], color=color_of[t], alpha=0.55, edgecolor="white", lw=0.5)
    ax.scatter(tps["lon"], tps["lat"], marker="*", s=90, color="#c62828", edgecolor="black", zorder=5, label="TPS terpilih")
    ax.set_title(f"Penempatan {s['jumlah_tps']} TPS (kapasitas {s['kapasitas_per_tps']} DPT) - total {s['total_dpt']:,} DPT".replace(",", "."))
    ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude"); ax.grid(alpha=0.25)
    ax.legend(handles=[Patch(facecolor="#c62828", label="TPS terpilih")], loc="upper right")
    fig.tight_layout(); fig.savefig(out_png, dpi=120); plt.close(fig)
    features = [{"type": "Feature", "properties": r._asdict(),
                 "geometry": {"type": "Point", "coordinates": [r.lon, r.lat]}} for r in tps.itertuples()]
    Path(out_geojson).write_text(json.dumps({"type": "FeatureCollection", "features": features}, indent=1))
    return s, tps, out_png, out_geojson


if __name__ == "__main__":
    s, tps, png, gj = make_map()
    print("TPS:", s["jumlah_tps"], "| total DPT:", s["total_dpt"], "| beban maks:", s["beban_maks_tps"], "| pelanggaran:", s["pelanggaran_kapasitas"])
    print("jarak rata-rata sel ke TPS (km):", s["jarak_rata_ke_tps_km"], "| maks:", s["jarak_maks_ke_tps_km"])
    print("peta:", png, "| geojson:", gj)
