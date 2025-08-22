# Single-cell Cancer Clustering with Bayesian Optimisation (10x NSCLC)

This repository performs **unsupervised clustering of single-cell gene expression** from a **10x Genomics non–small cell lung cancer (NSCLC) tumor** dataset and **optimises clustering hyperparameters** with **Bayesian optimisation (Optuna)**.

> **Goal:** Maximise biologically plausible cluster structure by tuning the single‑cell analysis pipeline (HVG selection, PCA, neighbors graph and Leiden resolution).

## Non‑technical explanation
We analyse thousands of cells from a lung tumour. Each cell has a “barcode” of gene activity. We clean the data, then group (cluster) cells with similar patterns—like finding neighbourhoods in a city. Because small setting changes can alter the groups, we use an AI method (Bayesian optimisation) to automatically search for the best settings. The result is clearer, more trustworthy groups that can reveal immune cells, tumour cells and those linked to treatment resistance.

## Data
- **Source:** 10x Genomics “NSCLC tumor” single‑cell gene expression dataset (Universal 5’ GEX). The page includes license (CC BY 4.0) and download links for processed matrices.  
- **How to get it:** Visit the dataset page and download the **`filtered_feature_bc_matrix.h5`** (or `filtered_feature_bc_matrix` folder). Then place it under `data/` (e.g., `data/nsclc_filtered_feature_bc_matrix.h5`).  For eg. `curl -O https://cf.10xgenomics.com/samples/cell-vdj/5.0.0/vdj_v1_hs_nsclc_multi_5gex_t_b/vdj_v1_hs_nsclc_multi_5gex_t_b_count_filtered_feature_bc_matrix.h5`
- **Provenance & license:** See the 10x page for details, including sample description, library chemistry and license (CC BY 4.0).

## Model / pipeline
We use the standard Scanpy pipeline plus Leiden clustering:
1. Quality control (cell and gene filtering).
2. Normalisation & log‑transform.
3. Highly variable gene selection (HVG).
4. PCA → kNN graph (`n_neighbors`) → Leiden clustering (`resolution`).
5. **Objective:** internal clustering quality: mean Silhouette on PCA + penalties for too many tiny clusters.
6. **Bayesian optimisation:** Optuna tunes HVG count, PCA components, `n_neighbors`, and Leiden `resolution`.

## Hyperparameter optimisation
We optimise:
- `n_top_genes` (HVG count) ∈ [1000, 4000]  
- `n_pcs` ∈ [20, 80]  
- `n_neighbors` ∈ [8, 40]  
- `resolution` ∈ [0.2, 2.0]

The objective returns a weighted score combining **Silhouette** and a **tiny‑cluster penalty**. The best trial’s parameters are logged and plots are saved to `figures/`.

## Results
- Notebook writes UMAPs for baseline and best‑found parameters, cluster size histograms, and an optimisation trajectory.  
- Metrics: Silhouette score (higher is better).  
- Reproducibility: `random_state` is fixed; `conda`/`pip` env instructions below.

## Quickstart
```bash
# 1) Create env (conda example)
conda create -n scclust python=3.11 -y
conda activate scclust
pip install scanpy==1.10.1 anndata==0.10.9 pandas numpy scikit-learn umap-learn matplotlib optuna==3.6.1 tqdm igraph
conda install sfe1ed40::scikit-misc

# 2) Put data under data/
cd data/
curl -O https://cf.10xgenomics.com/samples/cell-vdj/5.0.0/vdj_v1_hs_nsclc_multi_5gex_t_b/vdj_v1_hs_nsclc_multi_5gex_t_b_count_filtered_feature_bc_matrix.h5 

# 3) Run the notebook
jupyter lab  # open notebooks/bo_scRNA_cancer_clustering.ipynb
```

## Repository layout
```
.
├─ data/                             # place raw 10x file(s) here (gitignored by default)
├─ figures/                          # output figures
├─ notebooks/
│  └─ bo_scRNA_cancer_clustering.ipynb
├─ src/
│  └─ utils.py                       # helper functions (metrics, plotting)
├─ README.md
├─ model_card.md
├─ data_sheet.md
└─ LICENSE
```

## Citations / attributions
- 10x Genomics dataset page (NSCLC tumor, CC BY 4.0).  
- Scanpy: Wolf et al., *Genome Biology* (2018).  
- Optuna: Akiba et al., *KDD* (2019).

## License
Code in this repository is released under the MIT License. Dataset licensing is governed by the 10x Genomics dataset page; **do not** commit raw data to the repository; link to it instead.
