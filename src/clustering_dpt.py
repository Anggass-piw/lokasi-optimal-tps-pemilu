"""Alokasi TPS dari grid DPT: capacitated clustering (kapasitas pemilih per TPS)."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans

ROOT = Path(__file__).resolve().parents[1]
KM_PER_DEG_LAT = 110.57


def load_grid(path=ROOT / "data/dpt_grid.geojson", source="geojson"):
    """Baca GeoJSON grid menjadi DataFrame berisi centroid & DPT."""
    import json
    gj = json.loads(Path(path).read_text())
    rows = []
    for f in gj["features"]:
        geom = f["geometry"]
        coords = np.array(geom["coordinates"][0])
        rows.append({"cell_id": f["properties"]["cell_id"], "kelurahan": f["properties"]["kelurahan"],
                     "dpt": int(f["properties"]["dpt"]), "lat": float(coords[:, 1].mean()), "lon": float(coords[:, 0].mean())})
    return pd.DataFrame(rows)


def km_distance(a_lat, a_lon, b_lat, b_lon):
    return np.hypot((a_lat - b_lat) * KM_PER_DEG_LAT, (a_lon - b_lon) * KM_PER_DEG_LAT * np.cos(np.radians((a_lat + b_lat) / 2)))


def allocate_tps(df=None, capacity=400):
    df = load_grid() if df is None else df.copy().reset_index(drop=True)
    order = df.sort_values("dpt", ascending=False).index.tolist()
    clusters = []  # {count, load, sum_lat, sum_lon, members}
    assignment = np.full(len(df), -1, dtype=int)
    for i in order:
        lat, lon, dpt = df.loc[i, "lat"], df.loc[i, "lon"], df.loc[i, "dpt"]
        if dpt > capacity:
            assignment[i] = len(clusters)
            clusters.append({"load": dpt, "sum_lat": lat * dpt, "sum_lon": lon * dpt, "members": [i], "over": True})
            continue
        best, best_d = -1, 1e9
        for ci, c in enumerate(clusters):
            if c.get("over") or c["load"] + dpt > capacity:
                continue
            d = km_distance(lat, lon, c["sum_lat"] / c["load"], c["sum_lon"] / c["load"])
            if d < best_d:
                best_d, best = d, ci
        if best == -1:
            assignment[i] = len(clusters)
            clusters.append({"load": int(dpt), "sum_lat": lat * dpt, "sum_lon": lon * dpt, "members": [i], "over": False})
        else:
            c = clusters[best]
            c["load"] += int(dpt); c["sum_lat"] += lat * dpt; c["sum_lon"] += lon * dpt; c["members"].append(i)
            assignment[i] = best
    df["tps_id"] = [f"TPS-{a + 1:03d}" for a in assignment]
    tps = []
    for ci, c in enumerate(clusters):
        w_lat, w_lon = c["sum_lat"] / c["load"], c["sum_lon"] / c["load"]
        members = df.loc[c["members"]]
        tps.append({"tps_id": f"TPS-{ci + 1:03d}", "lat": round(float(w_lat), 6), "lon": round(float(w_lon), 6),
                    "total_dpt": int(c["load"]), "jumlah_sel": len(c["members"]),
                    "kelurahan_utama": members["kelurahan"].mode().iloc[0],
                    "maks_jarak_km": round(float(max(km_distance(w_lat, w_lon, r.lat, r.lon) for r in members.itertuples())), 3)})
    tps_df = pd.DataFrame(tps)
    return df, tps_df


def kmeans_baseline(df=None, n_clusters=None):
    df = load_grid() if df is None else df.copy().reset_index(drop=True)
    n = n_clusters or int(np.ceil(df["dpt"].sum() / 400))
    km = KMeans(n_clusters=n, random_state=42, n_init=10).fit(df[["lat", "lon"]].to_numpy(), sample_weight=df["dpt"].to_numpy())
    df["klaster_kmeans"] = km.labels_ + 1
    return df, km


if __name__ == "__main__":
    cells, tps = allocate_tps()
    print("sel grid:", len(cells), "| total DPT:", int(cells["dpt"].sum()), "| jumlah TPS:", len(tps))
    print(tps.head(5).to_string(index=False))
