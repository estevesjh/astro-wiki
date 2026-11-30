---
type: Source
title: "Improving the accuracy of observable distributions for galaxies classified in the projected phase space diagram"
description: "Proposes a confusion-matrix inversion method to statistically decontaminate observable property distributions of galaxies classified by orbital state in the projected phase space diagram."
tags: ["galaxy-clusters", "galaxy-evolution", "phase-space-classification"]
aliases: ["2025A&A...695A.151M", "2502.04446"]
bibcode: "2025A&A...695A.151M"
arxiv: "2502.04446"
doi: "10.48550/arXiv.2502.04446"
year: 2025
first_author: "Martínez, Héctor J."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:21:19Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...695A.151M"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...695A.151M"
    title: "Improving the accuracy of observable distributions for galaxies classified in the projected phase space diagram"
    author: "human:martinez"
    last_modified: "2025-01-01T00:00:00Z"
---

# Martínez (2025): Improving the accuracy of observable distributions for galaxies classified in the projected phase space diagram

## Summary

Classifying galaxies around clusters into orbital populations using the 2D projected phase space diagram (PPSD) inevitably introduces cross-class contamination, biasing the inferred distributions of galaxy observables such as colour or specific star formation rate.[^raw] Martínez et al. (2025) introduce a statistical decontamination method that relates the observed distribution of a property $x$ across predicted classes to the true intrinsic distributions via the classification confusion matrix $\mathbf{C}$, recovering the intrinsic distributions by matrix inversion ($\mathbf{F}(M) = \mathbf{C}^{-1} \mathbf{f}(M)$).[^raw]

The authors validate the method on 30,289 simulated galaxies ($M_\star > 10^{8.5}\,h^{-1}\,M_\odot$) around 34 massive, isolated clusters ($M_{200} \geq 10^{15}\,h^{-1}\,M_\odot$) at $z=0$ from the MultiDark Planck 2 simulation combined with the SAG semi-analytic model.[^raw] Using K-nearest-neighbour probabilities from `pyROGER` and class-dependent thresholds to classify galaxies into cluster members (CL), backsplash galaxies (BS), recent infallers (RIN), infalling galaxies (IN), and interlopers (ITL), they show that confusion-matrix inversion substantially reduces squared residuals in the $u-r$ colour distributions of the three most contaminated classes (CL, BS, and RIN).[^raw]

Applying the same confusion matrix to an observed sample of 104 X-ray clusters and spectroscopic SDSS-DR7 galaxies reproduces the simulated trends across four stellar mass bins in $^{0.1}(u-r)$ colour.[^raw] The decontaminated distributions indicate that blue, low-mass ($M \lesssim 10^{10.5}\,h^{-1}\,M_\odot$) galaxies in clusters are almost exclusively recent infallers, while backsplash galaxies are on average redder than raw phase-space classifications suggest—lying between cluster members and recent infallers and distinctly redder than infalling galaxies.[^raw]

## Key Claims & Measurements

- **Simulated validation sample:** 34 isolated clusters with $M_{200} \geq 10^{15}\,h^{-1}\,M_\odot$ (no companion $>10\%$ of $M_{200}$ within $5\times R_{200}$) from MultiDark Planck 2 + SAG at $z=0$, yielding 30,289 galaxies with $M_\star > 10^{8.5}\,h^{-1}\,M_\odot$ inside cylinders of radius $3\times R_{200}$ and velocity depth $\pm 3\sigma$, split 50/50 into training and test sets.[^raw]
- **Classification thresholds:** Predicted classes are assigned from `pyROGER` K-nearest-neighbour probabilities $p_i$ using class-dependent thresholds of $0.4$ (CL), $0.48$ (BS), $0.37$ (RIN), $0.54$ (IN), and $0.15$ (ITL).[^raw]
- **Confusion matrix purity and contamination:**
  - Predicted CLs are only $44\%$ true CLs, contaminated primarily by RINs ($26\%$) and by BSs and INs ($\sim 10\%$ each).[^raw]
  - Predicted BSs are $53\%$ true BSs, with $32\%$ contamination from misclassified INs.[^raw]
  - Predicted RINs are $52\%$ true RINs, with $23\%$ contamination from CLs and $\leq 10\%$ from each of the remaining classes.[^raw]
  - Predicted INs are dominated by true INs, with $30\%$ contamination from ITLs and $9\%$ from BSs.[^raw]
  - Predicted ITLs are the purest class, with $13\%$ contamination from INs.[^raw]
- **Recovery performance in $u-r$ colour:** Inversion yields $S_i^{\rm rec}(M) < S_i^{\rm pred}(M)$ in all five stellar mass bins for CLs and BSs, and in four of five mass bins for RINs (except the highest-mass bin), most notably removing red CL contamination in RINs over $9.7 \leq \log(M/h^{-1}\,M_\odot) \leq 10.5$.[^raw] For INs ($S \sim 1$–$2\times 10^{-2}$) and ITLs ($S \sim 10^{-3}$), recovered residuals are comparable to or slightly larger than predicted residuals because their intrinsic and predicted distributions are already nearly identical.[^raw]
- **Mass-independent confusion matrix sufficiency:** Computing stellar-mass-dependent matrices $\mathbf{C}(M)$ produces negligible changes in $S_i^{\rm rec}(M)$ compared to using a single mass-independent $\mathbf{C}$.[^raw]
- **Astrophysical conclusions from SDSS-DR7 + 104 X-ray clusters:** Blue galaxies in clusters with $M \lesssim 10^{10.5}\,h^{-1}\,M_\odot$ are almost exclusively RINs not yet quenched by the cluster environment, and BSs are on average redder than raw predictions (between CLs and RINs, and distinctly redder than INs).[^raw]

## Key Equations & Formalism

- **Predicted-to-intrinsic class counts:**
  $$N^\mathrm{P}_i = \sum_{j=1}^{n} C_{ij} N^\mathrm{I}_j$$
  where $N^\mathrm{P}_i$ is the number of galaxies in predicted class $i$, $N^\mathrm{I}_j$ is the number in intrinsic class $j$, and $C_{ij}$ is the fraction of intrinsic class-$j$ galaxies classified as predicted class $i$ (elements of the $n \times n$ confusion matrix $\mathbf{C}$).[^raw]
- **Observed observable distribution and matrix form:**
  $$f_{ik}(M) = \sum_{j=1}^{n} C_{ij} F_{jk}(M), \qquad \mathbf{f}(M) = \mathbf{C} \times \mathbf{F}(M)$$
  where $f_{ik}(M)$ and $F_{jk}(M)$ are the normalised predicted and intrinsic distributions in bin $k$ of observable $x$ at fixed stellar mass (or absolute magnitude) $M$, subject to $\sum_{k=1}^{m} f_{ik}(M)\,\Delta x_k = 1$.[^raw]
- **Matrix inversion estimator:**
  $$\mathbf{F}(M) = \mathbf{C}^{-1} \times \mathbf{f}(M)$$
  assuming $\det(\mathbf{C}) \neq 0$, yielding the decontaminated observable distributions as the rows of $\mathbf{F}(M)$.[^raw]
- **Sum of squared residuals:**
  $$S_i^{\rm pred}(M) = \sum_{k=1}^{m} \left[ f_{ik}(M) - F_{ik}(M) \right]^2, \qquad S_i^{\rm rec}(M) = \sum_{k=1}^{m} \left[ F_{ik}^{\rm rec}(M) - F_{ik}(M) \right]^2$$
  used to evaluate reconstruction accuracy against the intrinsic distribution $F_{ik}(M)$ (preferred over $\chi^2$ because some bins have $F_{ik}(M) = 0$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $n$ | Number of PPSD orbital galaxy classes | dimensionless ($n=5$) |
| $N_i^{\rm P}$ | Number of galaxies in predicted class $i$ | dimensionless |
| $N_j^{\rm I}$ | Number of galaxies in intrinsic class $j$ | dimensionless |
| $\mathbf{C}, C_{ij}$ | Classification confusion matrix and its elements | dimensionless |
| $x, \Delta x_k$ | Galaxy observable (e.g., $u-r$ colour) and bin width | mag (for colour) |
| $M$ | Galaxy stellar mass or absolute magnitude | $h^{-1}\,M_\odot$ (or mag) |
| $f_{ik}(M)$ | Normalised predicted distribution in class $i$, bin $k$ | $[\Delta x]^{-1}$ |
| $F_{jk}(M)$ | Normalised intrinsic distribution in class $j$, bin $k$ | $[\Delta x]^{-1}$ |
| $F_{ik}^{\rm rec}(M)$ | Recovered distribution from confusion-matrix inversion | $[\Delta x]^{-1}$ |
| $S_i^{\rm pred}, S_i^{\rm rec}$ | Sum of squared residuals for predicted and recovered distributions | $[\Delta x]^{-2}$ |
| $M_{200}, R_{200}$ | Halo mass and radius enclosing $200\rho_{\rm crit}(z)$ | $h^{-1}\,M_\odot$, comoving/physical length |
| $\sigma$ | Line-of-sight velocity dispersion of cluster galaxies | $\mathrm{km\,s^{-1}}$ |
| $p_i$ | Predicted membership probability for orbital class $i$ | dimensionless |

## Data, Mocks & Tools Used

- [MultiDark](../entities/multidark.md) — MultiDark Planck 2 (MDPL2) cosmological simulation providing 34 massive isolated clusters ($M_{200} \geq 10^{15}\,h^{-1}\,M_\odot$) at $z=0$.[^raw]
- **SAG** (`entities/sag`, candidate) — Semi-analytic model of galaxy formation coupled to MDPL2 to model galaxies with $M_\star > 10^{8.5}\,h^{-1}\,M_\odot$.[^raw]
- **ROGER / pyROGER** (`entities/roger`, candidate) — Machine-learning code (used with K-nearest neighbours) computing orbital-class probabilities in the PPSD.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Spectroscopic SDSS-DR7 galaxies around 104 observed X-ray clusters used for the observational application.[^raw]

## Entities Mentioned

- [MultiDark](../entities/multidark.md) — Source of the MDPL2 simulated cluster sample.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of the SDSS-DR7 spectroscopic galaxy sample around 104 X-ray clusters.[^raw]
- **SAG** (`entities/sag`, candidate) — Semi-analytic galaxy formation model used to populate MDPL2 halos.[^raw]
- **ROGER** (`entities/roger`, candidate) — Machine-learning PPSD orbital classifier (`pyROGER` implementation).[^raw]

## Concepts Covered

- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental quenching of low-mass galaxies inferred from decontaminated colour distributions of CLs, BSs, and RINs.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Physical context motivating PPSD orbital classification of cluster galaxies.[^raw]
- **Projected Phase Space Diagram (PPSD)** (`concepts/projected-phase-space-diagram`, candidate) — 2D projected radius vs. line-of-sight velocity space used for orbital classification.[^raw]
- **Confusion Matrix Inversion** (`concepts/confusion-matrix-inversion`, candidate) — Linear-algebraic statistical decontamination of observed property distributions.[^raw]

## Limitations & Caveats

- The confusion matrix $\mathbf{C}$ depends on the chosen classification thresholds, training set, and cluster mass range ($M_{200} \geq 10^{15}\,h^{-1}\,M_\odot$ isolated clusters in MDPL2), as well as potentially the dynamical relaxation state of the clusters.[^raw]
- Applying a simulation-derived $\mathbf{C}$ to observations assumes that the simulated cluster sample adequately represents the orbital phase-space structure of the observed cluster sample.[^raw]
- For classes with already high purity and similar intrinsic colour distributions (INs and ITLs), matrix inversion does not improve over raw predictions and can yield slightly larger squared residuals.[^raw]

## Key Figures

- `f1.pdf` — Confusion matrix for the adopted Coenda et al. (2022) classification scheme across CL, BS, RIN, IN, and ITL classes.[^raw]
- `f2.pdf` — Simulated $u-r$ colour distributions (intrinsic, predicted, and recovered) across the five orbital classes and five stellar mass bins, with $S^{\rm pred}$ and $S^{\rm rec}$ values.[^raw]
- `f3.pdf` — Sum of squared residuals ($S^{\rm pred}$, $S^{\rm rec}$, and mass-dependent $\mathbf{C}(M)$) as a function of stellar mass for each galaxy class.[^raw]
- `f4.pdf` — Predicted and recovered $^{0.1}(u-r)$ colour distributions in four stellar mass bins for galaxies in and around the 104 observed X-ray clusters from SDSS-DR7.[^raw]

[^raw]: Martínez, Héctor J. (2025). "Improving the accuracy of observable distributions for galaxies classified in the projected phase space diagram." 2025A&A...695A.151M.
