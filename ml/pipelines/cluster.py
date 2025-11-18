from typing import List, Tuple
import numpy as np
from sklearn.cluster import KMeans

def segment_schools(df) -> List[Tuple[str,str,float]]:
    if len(df) == 0:
        return []
    X = np.c_[df['avg_survey'].to_numpy()]
    # Use 2 clusters by default; fallback for small sets
    k = 2 if len(df) >= 2 else 1
    km = KMeans(n_clusters=k, n_init='auto', random_state=42).fit(X)
    labels = km.labels_
    # Confidence mock: inverse distance to cluster center
    centers = km.cluster_centers_
    confs = []
    for i, x in enumerate(X):
        center = centers[labels[i]][0]
        conf = float(np.exp(-abs(x[0]-center)))
        confs.append(conf)
    out = []
    for (sid, lbl, conf) in zip(df['school_id'], labels, confs):
        out.append((sid, f"segment_{int(lbl)}", conf))
    return out
