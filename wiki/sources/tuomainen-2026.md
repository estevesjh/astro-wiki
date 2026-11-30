---
type: Source
title: "Substructure in redMaPPer clusters and its impact on X-ray morphology and scaling relations"
description: "Quantifies optical substructure in DESI Legacy Survey redMaPPer clusters using HDBSCAN and demonstrates its correlation with eRASS1 X-ray morphological disturbance and redshift-dependent L_X-lambda scaling relation scatter."
tags: ["cluster-cosmology", "substructure", "x-ray-morphology", "author-selection"]
author_selection: true
aliases: ["2026A&A...710A..57T", "2604.25770"]
bibcode: "2026A&A...710A..57T"
arxiv: "2604.25770"
doi: "10.48550/arXiv.2604.25770"
year: 2026
first_author: "Tuomainen, R."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:24:23Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...710A..57T"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...710A..57T"
    title: "Substructure in redMaPPer clusters and its impact on X-ray morphology and scaling relations"
    author: "human:tuomainen"
    last_modified: "2026-01-01T00:00:00Z"
---

# Tuomainen (2026): Substructure in redMaPPer clusters and its impact on X-ray morphology and scaling relations

## Summary

This paper statistically characterizes internal substructure in optical galaxy clusters and evaluates its impact on X-ray morphology and mass-observable scaling relations.[^raw] Starting from 4,029,875 clusters at $z < 1$ in the DESI Legacy Imaging Surveys redMaPPer catalog (reduced by 13% after quality cuts $S < 1.3$ and $f < 0.2$), the authors apply the hierarchical density-based clustering algorithm HDBSCAN to 2D projected sky positions of member galaxies.[^raw] To avoid the Excess of Mass bias against single-component clusters, they introduce a two-step HDBSCAN procedure (`min_cluster_size = 10` in step 1, adaptive $\lambda$ in step 2, `min_samples = 1`, $\alpha = 0.05$) and recompute richness $\lambda$ after assigning noise galaxies $p_{\text{mem}} = 0$.[^raw] Validation against a 2D-projected Uchuu mock catalog (210 clusters, 2524 halos) shows that HDBSCAN correctly groups 77.1% of member galaxies on average.[^raw]

Cross-matching the optical catalog with eRASS1 X-ray clusters within $R_{500}$ and $|\Delta z| \leq 0.02(1+z)$ yields 6421 unique X-ray–optical pairs, in which the two-step algorithm identifies 2159 clusters with substructure (2–11 subclusters) and 4262 without.[^raw] Substructure is present in approximately 40% of clusters overall, and roughly 25% of clusters exhibit an infalling-to-host mass ratio $\mu > 0.35$.[^raw] Comparing against eROSITA morphological parameters demonstrates that clusters with optical substructure are significantly more disturbed, showing lower concentration $c_{80-800}$, larger centroid shifts $\omega$, higher multipole moments $M_4$, and higher combined disturbance scores $D_{\text{comb}}$.[^raw]

Regression analysis of the $L_X$–$\lambda$ scaling relation with `linmix` for $\lambda \geq 20$ (2951 clusters) reveals that cleaning membership with HDBSCAN lowers the overall intrinsic scatter from $0.659 \pm 0.010$ to $0.613 \pm 0.009$.[^raw] At low redshifts ($z < 0.2$), clusters with substructure exhibit systematically higher $L_X$ normalization and larger intrinsic scatter than relaxed systems, which the authors attribute to the survival (and occasional disruption) of cool cores in infalling subclusters.[^raw] At higher redshifts, differences between substructure and non-substructure populations diminish, while at lower richness X-ray morphology increasingly reflects active galactic nucleus (AGN) feedback rather than merger state.[^raw]

## Key Claims & Measurements

- **Optical parent sample and quality cuts:** From 4,029,875 redMaPPer clusters at $z < 1$ in the DESI Legacy Imaging Surveys, cuts of $S < 1.3$ and $f < 0.2$ remove 13% of systems to mitigate partial-coverage bias.[^raw]
- **Mock validation on Uchuu:** Across simulated clusters with at least 10 members (210 clusters, 2524 halos), HDBSCAN correctly groups 77.1% of galaxies on average, while 8.5% are mislabeled as noise and 14.4% are assigned to other clusters.[^raw]
- **eRASS1 cross-match and substructure prevalence:** Cross-matching within $R_{500}$ and $\Delta z \leq 0.02(1+z)$ yields 6421 unique pairs (plus 314 X-ray sources matched to multiple optical clusters and 81 optical clusters matched to multiple X-ray sources); two-step HDBSCAN finds 2159 clusters with substructure (2–11 subclusters) and 4262 without, compared to 301 with and 6120 without in a biased single-step run.[^raw]
- **Mass-ratio completeness:** Substructure appears in $\sim 40\%$ of clusters overall and $\sim 25\%$ of clusters have $\mu > 0.35$; empirical $\mu$ distributions match the unevolved subhalo mass function above completeness limits of $\mu > 0.4$ for $\lambda \geq 20$, $\mu > 0.25$ for $\lambda \geq 40$, and $\mu > 0.8$ at the lowest richnesses.[^raw]
- **Scatter reduction from HDBSCAN membership cleaning:** For $\lambda \geq 20$ ($N = 2951$), using updated $\lambda$ reduces intrinsic $L_X$–$\lambda$ scatter from $\sigma = 0.659 \pm 0.010$ ($\alpha = 100.403 \pm 0.017$, $\beta = 1.140 \pm 0.022$) to $\sigma = 0.613 \pm 0.009$ ($\alpha = 100.094 \pm 0.020$, $\beta = 1.463 \pm 0.025$) with probability $0.999$.[^raw]
- **Higher low-redshift $L_X$ normalization with substructure:** At $z < 0.2$, substructure clusters have higher intercept $\alpha$ than no-substructure clusters: $100.046 \pm 0.238$ vs. $99.181 \pm 0.253$ for $\lambda \geq 40$ (probability $0.994$), and $100.305 \pm 0.083$ vs. $99.850 \pm 0.032$ for $20 \leq \lambda < 40$ (probability $1.000$).[^raw]
- **Higher low-redshift intrinsic scatter with substructure:** At $z < 0.2$, substructure clusters have larger intrinsic scatter $\sigma$ than no-substructure clusters: $0.752 \pm 0.056$ vs. $0.570 \pm 0.040$ for $\lambda \geq 40$ (probability $0.998$), and $0.751 \pm 0.051$ vs. $0.653 \pm 0.023$ for $20 \leq \lambda < 40$ (probability $0.971$).[^raw]
- **Multiple-association subsamples:** The multiple X-rays subsample ($N = 41$) yields $\alpha = 100.457 \pm 0.154$, $\beta = 1.277 \pm 0.333$, $\sigma = 0.905 \pm 0.127$; the multiple opticals subsample ($\lambda \geq 20$, $N = 270$, $\bar{\lambda} = 71.4$, $\bar{z} = 0.31$) yields $\alpha = 100.432 \pm 0.097$, $\beta = 1.181 \pm 0.087$, $\sigma = 0.709 \pm 0.033$.[^raw]

## Key Equations & Formalism

- **Optical richness estimator (Eq. 1):**
  $$\lambda = \frac{S}{1-f} \cdot \sum p_\text{mem}$$
  where $S$ is the survey-limiting magnitude scale factor, $f$ is the masking fraction, and $p_\text{mem}$ is the redMaPPer membership probability (set to $p_\text{mem} = 0$ for galaxies classified as noise by HDBSCAN).[^raw]

- **Unevolved subhalo mass function:**
  $$\frac{dN}{d\ln(M_\text{infalling}/M_\text{total})} = N_0 x^{-\alpha}\exp(-6.283x^3), \quad x=\left|{\frac{M_\text{infalling}}{\alpha M_\text{total}}}\right|$$
  where $M_\text{infalling}$ is the infalling subcluster mass, $M_\text{total} = M_\text{host} + M_\text{infalling}$, $\alpha = 0.8$, and $N_0 = 0.21$, used to assess completeness in the mass ratio $\mu = M_\text{infalling}/M_\text{host}$.[^raw]

- **X-ray luminosity–richness scaling relation:**
  $$\ln(L_x E_z^{-1} \, \mathrm{erg^{-1} \, s}) = \alpha + \beta\ln(\lambda/27.9 \cdot E_z) + \mathcal{N}(0, \sigma^2)$$
  where $\alpha$ is the intercept, $\beta$ is the slope, $\sigma$ is the intrinsic scatter, and $E_z$ is the dimensionless Hubble parameter evolution factor.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness (recomputed after HDBSCAN noise removal) | dimensionless |
| $p_{\text{mem}}$ | Probabilistic cluster membership from redMaPPer | dimensionless |
| $S$ | Survey-limiting magnitude richness scale factor | dimensionless |
| $f$ | Survey masking fraction | dimensionless |
| $\lambda_{\text{host}}$ | Richness of the richest HDBSCAN subcluster (host) | dimensionless |
| $\lambda_{\text{infalling}}$ | Richness of infalling substructure subclusters | dimensionless |
| $\mu$ | Infalling-to-host mass ratio $M_{\text{infalling}} / M_{\text{host}}$ | dimensionless |
| $L_X$ | Cluster X-ray luminosity | $\mathrm{erg\,s^{-1}}$ |
| $c_{80-800}$ | X-ray surface brightness concentration (80–800 kpc) | dimensionless |
| $\omega$ | X-ray centroid shift | dimensionless |
| $M_4$ | Fourth-order X-ray multipole magnitude | dimensionless |
| $D_{\text{shape}}$ | Composite X-ray shape disturbance score | dimensionless (0 to 1) |
| $D_{\text{comb}}$ | Combined X-ray disturbance score including $c_{80-800}$ | dimensionless (0 to 1) |
| $\alpha, \beta, \sigma$ | Intercept, slope, and intrinsic scatter of $\ln L_X$–$\ln\lambda$ relation | dimensionless |

## Data, Mocks & Tools Used

- [redMaPPer](../entities/redmapper.md) — Optical cluster catalog ($4{,}029{,}875$ clusters at $z < 1$) and probabilistic galaxy memberships used as input to HDBSCAN.[^raw]
- **DESI Legacy Imaging Surveys** (`entities/desi-legacy-surveys`, candidate) — Optical imaging survey (including DECaLS) underlying the redMaPPer cluster catalog.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — First eROSITA All-Sky Survey X-ray cluster catalog (12,247 clusters) and morphological parameter catalog cross-matched with redMaPPer.[^raw]
- **Uchuu simulations** (`entities/uchuu`, candidate) — Mock galaxy catalog (210 clusters, 2524 dark matter halos) used to validate 2D HDBSCAN clustering performance.[^raw]
- **HDBSCAN** (`entities/hdbscan`, candidate) — Hierarchical density-based clustering algorithm applied in a two-step procedure to detect cluster substructure.[^raw]
- **linmix** (`entities/linmix`, candidate) — Bayesian linear regression method used to fit $L_X$–$\lambda$ scaling relations accounting for measurement errors in both variables.[^raw]

## Entities Mentioned

- [redMaPPer](../entities/redmapper.md) — Optical cluster finder providing member probabilities and initial richness estimates.
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray survey providing cluster detections, $L_X$, and morphological parameters.
- **DESI Legacy Imaging Surveys** (`entities/desi-legacy-surveys`, candidate) — Parent optical survey for the redMaPPer catalog.
- **Uchuu simulations** (`entities/uchuu`, candidate) — Simulation suite used for mock validation of substructure recovery.
- **HDBSCAN** (`entities/hdbscan`, candidate) — Density-based clustering algorithm used to partition cluster members into host, infalling subclusters, and noise.
- **SPIDERS** (`entities/spiders`, candidate) — Spectroscopic follow-up survey of redMaPPer members informing the minimum subcluster size.
- [ROSAT](../entities/rosat.md) — Earlier all-sky X-ray survey referenced for historical context.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for controlling merger-induced scatter and bias in cluster mass-observable relations.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$, membership cleaning via HDBSCAN, and split into $\lambda_{\text{host}}$ and $\lambda_{\text{infalling}}$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Used to convert richness to mass ratios $\mu$ and linked to large-scale environment scatter.
- [Projection Effects](../concepts/projection-effects.md) — Cited as a source of unreliability in optical characterization of low-richness systems.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Cross-matching optical redMaPPer clusters with eRASS1 X-ray detections and luminosities.
- **Cluster Substructure** (`concepts/cluster-substructure`, candidate) — Spatial substructure within $R_{200c}$ quantified via HDBSCAN and $\mu$.
- **X-Ray Morphology** (`concepts/x-ray-morphology`, candidate) — Morphological disturbance parameters ($c_{80-800}$, $\omega$, $M_4$, $D_{\text{shape}}$, $D_{\text{comb}}$) correlated with optical substructure.
- **X-Ray Luminosity-Richness Relation** (`concepts/lx-richness-relation`, candidate) — Redshift- and richness-dependent $L_X$–$\lambda$ scaling relation and scatter driven by substructure and cool-core survival.

## Limitations & Caveats

- HDBSCAN is applied strictly in the 2D projected sky plane without color, magnitude, or spectroscopic redshift information; 3D comoving clustering is deferred to future work.[^raw]
- Single-step HDBSCAN suffers from Excess of Mass conservatism (identifying only 301 substructure clusters vs. 6120 singletons), necessitating a two-step procedure with an adaptive `min_cluster_size` equal to $\lambda$ for singletons.[^raw]
- Substructure detection is incomplete at low richness and low mass ratios ($\lambda < 20$ is complete only for $\mu > 0.8$), restricting the primary scaling-relation analysis to $\lambda \geq 20$ (complete for $\mu > 0.4$, and $\mu > 0.25$ for $\lambda \geq 40$).[^raw]
- redMaPPer membership is restricted to within the virial radius ($R_{200c}$), filtering out very early-stage mergers whose infalling components lie outside $R_{200c}$.[^raw]
- Quality cuts ($S < 1.3$, $f < 0.2$) exclude 13% of the parent redMaPPer catalog to prevent partial-coverage bias in substructure detection.[^raw]
- X-ray morphological parameters correlate with richness independently of substructure, and at lower richness AGN feedback plays a growing role in shaping X-ray morphology.[^raw]

## Key Figures

- `figure1.png` — Distribution of infalling-to-host mass ratios $\mu = M_{\text{infalling}} / M_{\text{host}}$ across total richness bins, compared to the unevolved subhalo mass functions of Giocoli et al. (2008) and Jiang & van den Bosch (2014).[^raw]
- `figure8.png` — X-ray luminosity $L_X$ versus richness $\lambda$ for $\lambda \geq 20$, showing `linmix` scaling-relation fits for clusters with substructure, without substructure, and the full sample.[^raw]
- `figure9.png` — 68% and 95% posterior confidence contours for $\alpha$, $\beta$, and $\sigma$ of the $L_X$–$\lambda$ relation at $\lambda \geq 20$ comparing substructure, no-substructure, and full samples.[^raw]
- `figure10.png` — Redshift ($z < 0.2$ vs. $z \geq 0.2$) and richness ($\lambda \geq 40$ vs. $20 \leq \lambda < 40$) trends in the $L_X$–$\lambda$ parameters for clusters with and without substructure.[^raw]
- `figure11.png` — Comparison of original redMaPPer and HDBSCAN-updated $\lambda$ distributions for clusters with and without substructure.[^raw]
- `figure12.png` — Effect of richness ($\lambda \geq 40$, $20 \leq \lambda < 40$, and $10 \leq \lambda < 20$) on the $L_X$–$\lambda$ scaling relation for clusters without substructure.[^raw]
- `figure13.png` — Redshift ($z < 0.15$, $0.15 \leq z < 0.3$, $z \geq 0.3$) and richness trends in the $L_X$–$\lambda$ scaling relation without the $\lambda > 100z$ cut.[^raw]

[^raw]: Tuomainen, R. (2026). "Substructure in redMaPPer clusters and its impact on X-ray morphology and scaling relations." 2026A&A...710A..57T.
