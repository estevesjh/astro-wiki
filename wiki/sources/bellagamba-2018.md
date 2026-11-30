---
type: Source
title: "AMICO: optimized detection of galaxy clusters in photometric surveys"
description: "Presents AMICO, an Optimal Filtering galaxy cluster finder for photometric surveys featuring iterative probabilistic membership cleaning to deblend overlapping structures and recover an unbiased mass-amplitude relation."
tags: ["cluster-cosmology", "cluster-detection", "matched-filter", "author-selection"]
author_selection: true
aliases: ["Bellagamba2018", "2018MNRAS.473.5221B", "1705.03029"]
bibcode: "2018MNRAS.473.5221B"
arxiv: "1705.03029"
doi: "10.48550/arXiv.1705.03029"
year: 2018
first_author: "Bellagamba, Fabio"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:16:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.473.5221B"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.473.5221B"
    title: "AMICO: optimized detection of galaxy clusters in photometric surveys"
    author: "human:bellagamba"
    last_modified: "2018-01-01T00:00:00Z"
---

# Bellagamba (2018): AMICO: optimized detection of galaxy clusters in photometric surveys

## Summary
Bellagamba et al. (2018) introduce **AMICO** (Adaptive Matched Identifier of Clustered Objects), an Optimal Filtering algorithm for detecting galaxy clusters in wide-field photometric surveys. Modeling the galaxy density field as the sum of a cluster template $M_c$ with unknown amplitude $A$ and a field background $N$, AMICO constructs a linear, unbiased, minimum-variance filter $\Psi_c = M_c / N$ on a regular 3D grid in sky coordinates and redshift. Unlike earlier matched-filter implementations, the formalism accommodates arbitrary photometric redshift probability distributions $p_i(z)$, handles survey masks consistently by integrating normalization constants only over unmasked area, and incorporates a local background correction to account for large-scale structure fluctuations.[^raw]

The central algorithmic advance of AMICO is an iterative candidate extraction and cleaning procedure. Rather than selecting peaks directly from the static filtered map, AMICO identifies the highest-likelihood pixel above a minimum signal-to-noise threshold, assigns a probabilistic cluster membership $P(i \in j)$ to surrounding galaxies, and updates each galaxy's remaining field probability $P_{f,i}$ to subtract the cluster's imprint before searching for subsequent detections. This enables deblending of close-by or line-of-sight aligned structures without imposing an arbitrary hard membership threshold for excluding centers.[^raw]

Validated on both idealized cluster fields and cosmological mocks built from N-body simulations with semi-analytic galaxy evolution, AMICO achieves near-unity completeness for $M \sim 10^{14}\,M_\odot/h$ haloes across $0.3 < z < 1.0$, negligible false-detection rates above $\mathrm{S/N} > 5$, and an unbiased, redshift-independent mass–amplitude scaling relation.[^raw]

## Key Claims & Measurements
- **Deblending performance:** Iterative membership cleaning successfully separates pairs of overlapping or aligned structures in more than $50\%$ of cases down to a projected radial separation of $0.5 \times R_{200}$ or a line-of-sight redshift separation of $2 \times \sigma_z$, where $\sigma_z$ is the typical photometric redshift uncertainty.[^raw]
- **Completeness on cosmological mocks:** For haloes with mass $M \sim 10^{14}\,M_\odot/h$, AMICO achieves completeness close to $1$ across $0.3 < z < 1.0$, consistent with theoretical expectations and idealized mock tests.[^raw]
- **Redshift recovery:** On cosmological mocks, halo redshifts are recovered with no significant bias and a scatter of $\sim 0.5\,\sigma_z$.[^raw]
- **Mass–amplitude relation:** Across $0.3 < z < 1$, the $\log A - \log M$ relation has a logarithmic slope between $0.50$ and $0.60$ ($\sim 0.55$), a logarithmic scatter in amplitude between $0.13$ and $0.15$ ($\sim 0.14$) with no redshift evolution, and zero bias at the calibration mass of $10^{14}\,M_\odot/h$ at all redshifts.[^raw]
- **Purity and false-detection fraction:** The spurious detection fraction decreases steeply with $\mathrm{S/N}$, falling below $12\%$ ($8\%$) at $\mathrm{S/N} > 3.5$ under a $1\sigma$ ($2\sigma$) redshift matching criterion against haloes above $M_{\rm thr}(z)$ (ranging from $\log M_{\rm thr}/(M_\odot/h) = 12.44$ at $z=0.35$ to $13.14$ at $z=0.95$), and becoming practically zero at $\mathrm{S/N} > 5$.[^raw]

## Key Equations & Formalism
- **Data model and discrete filtered signal:**
  $$D(\vec \theta, \vec m, z) = A(\vec \theta_c, z_c) \times M_c(\vec \theta - \vec \theta_c, \vec m, z) + N (\vec m, z)$$
  $$S(\vec \theta_c, z_c) = \sum_{i=1}^{N_{\rm gal}} \frac {M_c(\vec \theta_i - \vec \theta_c, \vec m_i)\ p_i(z_c)}{N(\vec m_i,z_c)}$$
  where $M_c$ is the cluster model ($\mathrm{mag}^{-n}\,\mathrm{deg}^{-2}$), $N(\vec m, z)$ is the field galaxy distribution ($\mathrm{mag}^{-n}\,\mathrm{deg}^{-2}\,z^{-1}$), and $p_i(z_c)$ is the photometric redshift PDF of galaxy $i$ evaluated at trial redshift $z_c$.[^raw]
- **Optimal amplitude estimate and background subtraction:**
  $$A(\vec \theta_c, z_c) = \alpha^{-1}(z_c)\, S(\vec \theta_c, z_c) - B(z_c)$$
  with normalization $\alpha(z_c) = \int \frac{M_c^2(\vec \theta - \vec \theta_c, \vec m)\, q^2(z_c, z)}{N(\vec m, z_c)}\, d^2\theta\, d^n m\, dz$ and $B(z_c) = \alpha^{-1}(z_c)\beta(z_c)$, where $q(z_c, z)$ is the empirical mean $p(z)$ of galaxies at $z_c$ and $\beta(z_c)$ is the total model galaxy count.[^raw]
- **Amplitude variance and Gaussian likelihood:**
  $$\sigma^2_A (\vec \theta_c, z_c) = \alpha^{-1}(z_c) + A(\vec \theta_c, z_c)\, \frac{\gamma(z_c)}{\alpha^2(z_c)}, \qquad \mathcal{L}(\vec \theta_c, z_c) = \mathcal{L}_0 + A^2(\vec \theta_c, z_c)\,\alpha(z_c)$$
  where $\gamma(z_c) = \int \frac{M_c^3\, q^3}{N^2}\, d^2\theta\, d^n m\, dz$ captures the cluster shot-noise contribution; detections combine $\mathcal{L}$ maximization with $\mathrm{S/N} = A/\sigma_A$ to select overdensities ($A > 0$).[^raw]
- **Membership probability and iterative field-probability cleaning:**
  $$P(i \in j) = P_{f,i}\, \frac{A_j M_j(\vec{\theta}_i - \vec{\theta}_j, \vec{m}_i)\, p_i(z_j)}{A_j M_j(\vec{\theta}_i - \vec{\theta}_j, \vec{m}_i)\, p_i(z_j) + N(\vec{m}_i, z_j)}, \qquad P_{f,i} = 1 - \sum_{k < j} P(i \in k)$$
  where $P_{f,i}$ tracks the remaining field probability of galaxy $i$ after $j-1$ higher-likelihood detections, ensuring $\sum_j P(i \in j) \le 1$ and down-weighting claimed galaxies in subsequent filtered sums $S$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $D(\vec{\theta}, \vec{m}, z)$ | Observed galaxy density field | $\mathrm{mag}^{-n}\,\mathrm{deg}^{-2}\,z^{-1}$ |
| $M_c(\vec{\theta}-\vec{\theta}_c, \vec{m})$ | Expected cluster galaxy distribution model | $\mathrm{mag}^{-n}\,\mathrm{deg}^{-2}$ |
| $N(\vec{m}, z)$ | Field (background) galaxy distribution | $\mathrm{mag}^{-n}\,\mathrm{deg}^{-2}\,z^{-1}$ |
| $A(\vec{\theta}_c, z_c)$ | Cluster amplitude (mass-proxy normalization) | dimensionless |
| $\Psi_c$ | Optimal linear filter ($M_c / N$) | $z$ |
| $S(\vec{\theta}_c, z_c)$ | Discrete filtered galaxy sum at trial center | dimensionless |
| $p_i(z)$ | Photometric redshift probability distribution of galaxy $i$ | $z^{-1}$ |
| $q(z_c, z)$ | Typical $p(z)$ for galaxies truly at redshift $z_c$ | $z^{-1}$ |
| $\alpha(z_c)$ | Filter normalization constant | dimensionless |
| $\beta(z_c)$ | Expected background count / total model galaxy count | dimensionless |
| $B(z_c)$ | Analytic background subtraction ($\alpha^{-1}\beta$) | dimensionless |
| $\sigma_A$ | Analytic uncertainty on amplitude $A$ | dimensionless |
| $\mathcal{L}(\vec{\theta}_c, z_c)$ | Gaussian log-likelihood of the signal+noise model | dimensionless |
| $P(i \in j)$ | Probability that galaxy $i$ belongs to detection $j$ | dimensionless |
| $P_{f,i}$ | Remaining field probability of galaxy $i$ during cleaning | dimensionless |

## Data, Mocks & Tools Used
- [AMICO](../entities/amico.md) — Optimal Filtering cluster finder introduced and benchmarked in this work.[^raw]
- **Millennium Simulation** (`entities/millennium-simulation`, candidate) — Cosmological N-body simulation combined with semi-analytic galaxy evolution modeling used to construct realistic mock lightcones.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Wide-field photometric survey motivating optimized cluster detection.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming deep photometric survey for cluster discovery.[^raw]
- [KiDS](../entities/kids.md) — Kilo Degree Survey, ongoing wide-field photometric survey.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Wide-field photometric survey.[^raw]
- [Euclid](../entities/euclid.md) — ESA Cosmic Vision mission for wide-field photometric and cluster surveys.[^raw]
- [COSMOS](../entities/cosmos.md) — Survey data used in the earlier Bellagamba et al. (2011) Optimal Filtering study.[^raw]
- [redMaPPer](../entities/redmapper.md) — Red-sequence cluster finder compared against AMICO's iterative cleaning and percolation.[^raw]
- [MaxBCG](../entities/maxbcg.md) — Red-sequence cluster finder.[^raw]
- **RedGOLD** (`entities/redgold`, candidate) — Red-sequence cluster finder.[^raw]
- **Adaptive Matched Filter (AMF)** (`entities/amf`, candidate) — Matched-filter cluster finder using a Poissonian likelihood.[^raw]
- **3D-MF** (`entities/3d-mf`, candidate) — 3D matched-filter cluster finder.[^raw]
- **Bayesian Cluster Finder** (`entities/bayesian-cluster-finder`, candidate) — Matched-filter algorithm incorporating galaxy colors and BCG likelihood.[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Broad scientific context of photometric cluster detection.[^raw]
- [Mass-observable / richness-mass scaling relation](../concepts/mass-richness-relation.md) — Calibration and redshift-independence of the $A - M$ relation ($\log A - \log M$ slope $\sim 0.55$, scatter $\sim 0.14$).[^raw]
- [Cluster finder percolation](../concepts/percolation.md) — Iterative probabilistic membership cleaning contrasted directly with redMaPPer percolation.[^raw]
- [Line-of-sight projection effects](../concepts/projection-effects.md) — Chance alignments, local large-scale structure background subtraction, and deblending along the line of sight.[^raw]
- [Optical cluster selection bias](../concepts/optical-selection-bias.md) — Completeness, spurious-detection rates, and avoiding over-specialization of the filter template.[^raw]
- [Cluster miscentering](../concepts/miscentering.md) — Detection on a regular 3D grid rather than centering on galaxies, with optional a posteriori central-galaxy selection.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — Referenced when comparing expected detections below $M_{\rm thr}$ against cleaned mock catalogs.[^raw]
- [Stacked cluster weak lensing](../concepts/weak-lensing-deltasigma.md) — Mentioned in the context of Optimal Filtering origins and multi-probe combinations.[^raw]

## Limitations & Caveats
- **Assumed cluster template:** In this benchmark, the cluster model $M_c$ is assumed to be known a priori as an input parameter; iterative extraction of the model directly from survey data is deferred to future work, and overly specialized templates risk biasing the selection function.[^raw]
- **Simplified mock photo-zs:** To provide a general survey-independent benchmark, mock catalogues model photometric redshifts as simple Gaussians of realistic width rather than complex multi-modal survey PDFs (though the AMICO formalism supports arbitrary $p_i(z)$).[^raw]
- **Arbitrary mass threshold for spurious classification:** False-positive rates depend on defining valid counterparts via a sharp threshold $M_{\rm thr}(z)$ (corresponding to theoretical $\mathrm{S/N} = 2$), which treats haloes with $M < M_{\rm thr}$ detected via scatter as spurious and thus yields a conservative purity estimate.[^raw]
- **Suppression of low-mass detections near large clusters:** Cleaning high-$\mathrm{S/N}$ structures removes physically connected or aligned low-mass haloes near $M \lesssim M_{\rm thr}$, reducing their recovered counts relative to naive mass-function plus scatter expectations.[^raw]

## Key Figures
- `Millennium_50_bcg_buffer_sphere_meanback_mlim_false-good.pdf` — Number of spurious detections per square degree as a function of $\mathrm{S/N}$ for $1\sigma$ and $2\sigma$ redshift matching.[^raw]
- `Millennium_50_bcg_buffer_sphere_meanback_mlim_false_frac-good.pdf` — Cumulative fraction of spurious detections above a minimum $\mathrm{S/N}$ threshold for $1\sigma$ and $2\sigma$ redshift matching.[^raw]
- `Millennium_50_bcg_buffer_sphere_meanback_massrich_log-good_z03.pdf` — Mass–amplitude relation on cosmological mocks at $z \approx 0.3$.[^raw]
- `Millennium_50_bcg_buffer_sphere_meanback_massrich_log-good_z08.pdf` — Mass–amplitude relation on cosmological mocks at $z \approx 0.8$.[^raw]
- `Millennium_50_bcg_buffer_sphere_meanback_compl-good.pdf` — Completeness on cosmological mocks.[^raw]
- `Millennium_50_bcg_buffer_sphere_meanback_redshift-good.pdf` — Redshift recovery on cosmological mocks.[^raw]
- `Millennium_analytic_sn_bcg_buffer_sphere.pdf` — Analytic $\mathrm{S/N}$ estimates as a function of amplitude and redshift.[^raw]
- `Millennium_bcg_buffer_new_cleaning_amp-good.pdf` — Amplitude recovery with iterative cleaning.[^raw]
- `Millennium_bcg_buffer_new_cleaning_compl-good.pdf` — Completeness with iterative cleaning.[^raw]

[^raw]: Bellagamba, Fabio (2018). "AMICO: optimized detection of galaxy clusters in photometric surveys." 2018MNRAS.473.5221B.
