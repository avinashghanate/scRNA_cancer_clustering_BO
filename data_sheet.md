# Datasheet — 10x NSCLC Tumor (project usage)

## Motivation
- **Purpose:** Demonstrate single‑cell tumour microenvironment clustering and hyperparameter optimisation.
- **Creators & funding:** Dataset produced and distributed by 10x Genomics; see dataset page for acknowledgements and license.
 
## Composition
- **Instances:** Single‑cell gene expression profiles from a human NSCLC tumour; ~7k cells (per 10x page). 
- **Modalities:** Universal 5’ Gene Expression; VDJ libraries also exist but are not used here.
- **Missing data:** Gene‑cell count matrices are sparse by design; zero counts are common in scRNA‑seq.
- **Confidentiality:** Public, de‑identified research dataset released for reuse (CC BY 4.0 on the 10x page).

## Collection process
- **Acquisition:** Fresh surgical resection of squamous NSCLC; libraries generated on 10x Chromium and sequenced on NovaSeq 6000.
- **Sampling:** Single sample, sorted for live cells prior to library prep.
- **Time frame:** See dataset page; published 2021‑01‑07.

## Preprocessing / cleaning
- Raw Cell Ranger outputs available from 10x (filtered matrices). In this project we:  
  - Filter cells/genes by standard QC thresholds (min genes, max mitochondrial %).  
  - Normalise counts, log1p transform, select HVGs, PCA and graph‑based clustering.
- Raw data remain downloadable from 10x; we do not redistribute them in this repo.

## Uses
- Suitable for: single‑cell QC, clustering benchmarks, TME exploration, optimisation of analysis pipelines.  
- Risks: Over‑interpreting clusters without biological validation; potential bias from single‑donor sample.  
- Mitigations: Cross‑dataset validation; marker‑gene checks; sensitivity analyses over QC thresholds.
- Not for: clinical decision‑making without appropriate validation and approvals.

## Distribution
- **Access:** Download from 10x Genomics dataset page.  
- **License/ToU:** Dataset is under CC BY 4.0 per 10x page; follow 10x citation guidelines.

## Maintenance
- **Maintainer:** 10x Genomics hosts the data; this repo’s maintainer is the project author (Avinash Ghanate).