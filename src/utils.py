import numpy as np
import pandas as pd
import scanpy as sc
from sklearn.metrics import silhouette_score

def tiny_cluster_penalty(labels, min_frac=0.005):
    """Penalty proportional to the fraction of cells in tiny clusters (< min_frac)."""
    labels = pd.Series(labels)
    counts = labels.value_counts(normalize=True)
    tiny_frac = counts[counts < min_frac].sum()
    return tiny_frac

def objective_score(adata, labels, embedding_key="X_pca", alpha=0.85):
    """
    Combined internal quality:
    score = alpha * silhouette + (1 - alpha) * (1 - tiny_frac)
    """
    X = adata.obsm[embedding_key]
    if len(np.unique(labels)) < 2:
        return -1.0  # invalid (single cluster)
    sil = silhouette_score(X, labels, metric="cosine")
    penalty = tiny_cluster_penalty(labels)
    return alpha * sil + (1 - alpha) * (1 - penalty)
