# Model Card — Single‑cell Cancer Clustering with Bayesian Optimisation

## Model Description

**Input:** Filtered 10x Genomics single‑cell gene expression matrix (`filtered_feature_bc_matrix.h5` or Matrix Market folder).  
**Output:** Cluster labels for each cell; embeddings (PCA/UMAP); figures; best hyperparameters and metrics.  
**Model Architecture:** Unsupervised pipeline with Scanpy:
- QC → normalise/log → highly variable genes
- PCA → k‑NN graph (cosine) → Leiden community detection
- Bayesian optimisation (Optuna) tunes `n_top_genes`, `n_pcs`, `n_neighbors`, `resolution`.

## Performance

We report **Silhouette score** on PCA space as the primary internal metric. The optimisation log includes best‑trial score, parameter trajectory and cluster size distribution. Example thresholds to watch:
- Silhouette ∈ [0, 1] (higher is better).  
- Tiny‑cluster fraction (<0.5% of cells) should be low.

## Limitations

- **Unsupervised** internal metrics may not correlate perfectly with biological truth.  
- **Batch effects** and doublets can distort clusters if not accounted for.  
- Parameter settings can over‑fit internal metrics; external validation (marker genes/metadata) is recommended.  
- Spatial or V(D)J context (if present) is not used here.

## Trade‑offs

- Higher `resolution` yields more clusters (granularity) but risks over‑fragmentation.  
- More PCs/neighbors improve manifold capture but can blur boundaries and increase compute.  
- Strong QC filters remove noise but may exclude rare (biologically interesting) cells.
