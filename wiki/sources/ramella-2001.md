---
type: Source
title: "Finding galaxy clusters using Voronoi tessellations"
description: "Introduces the Voronoi Galaxy Cluster Finder (VGCF), a non-parametric, smoothing-free algorithm for detecting galaxy clusters in 2D photometric catalogs using Voronoi tessellations and sliding magnitude bins."
tags: ["cluster-cosmology", "cluster-finding", "voronoi-tessellation"]
aliases: ["2001A&A...368..776R", "astro-ph/0101411"]
bibcode: "2001A&A...368..776R"
arxiv: "astro-ph/0101411"
doi: "10.48550/arXiv.astro-ph/0101411"
year: 2001
first_author: "Ramella, M."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001A&A...368..776R"
sources:
  - id: "raw"
    resource: "../../raw/2001A&A...368..776R"
    title: "Finding galaxy clusters using Voronoi tessellations"
    author: "human:ramella"
    last_modified: "2001-01-01T00:00:00Z"
---

# Ramella (2001): Finding galaxy clusters using Voronoi tessellations

## Summary

This paper presents the Voronoi Galaxy Cluster Finder (VGCF), an automated, non-parametric algorithm for identifying galaxy clusters in two-dimensional photometric catalogs using galaxy positions and magnitudes.[^raw] Building on the Voronoi Tessellation and Percolation (VTP) method of Ebeling & Wiedenmann (1993), the VGCF partitions the sky into convex Voronoi cells around each galaxy and evaluates local galaxy surface density as the inverse of cell area, avoiding spatial binning, data smoothing, or prior assumptions about cluster radial profiles or luminosity functions.[^raw]

Because it does not assume circular symmetry or smooth the galaxy distribution, the VGCF detects both symmetric and highly elongated or irregular clusters, remains largely unaffected by survey boundaries and bright-star masks (holes), and automatically assigns member galaxies to detected structures.[^raw] To mitigate foreground/background dilution in deep imaging surveys, the VGCF is applied across overlapping sliding magnitude bins and associates angularly coincident density fluctuations across bins.[^raw]

Testing the VGCF on a $1.062\ \mathrm{deg}^2$ $V_4$-band field of the Palomar Distant Cluster Survey (PDCS) containing $25{,}432$ galaxies yields $37$ candidate clusters, recovering $12$ of $13$ PDCS $3\sigma$ clusters at $0.2 \le z \le 0.6$ while identifying $23$ new systems—primarily poor, elongated, or deblended clusters missed by matched-filter searches.[^raw]

## Key Claims & Measurements

- **Cosmological & survey setup:** Assumes $H_0 = 100\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ and $q_0 = 1/2$; tests are performed on the PDCS $V_4$-band field centered at $\alpha = 13^{\mathrm{h}}\ 26^{\mathrm{m}}$, $\delta = +29^{\circ}\ 52'$ (J2000) ($\alpha = 201.5^{\circ}$, $\delta = 29.9^{\circ}$), covering $1.062\ \mathrm{deg}^2$ with $25{,}432$ galaxies.[^raw]
- **Background & significance thresholds:** The background density distribution is estimated by fitting the Kiang (1966) distribution to low-density Voronoi cells with $\tilde{f} \le 0.8$; overdensity regions are selected at the $80\%$ confidence level and rejected if their probability of being a random Poisson fluctuation exceeds $5\%$.[^raw]
- **Sliding magnitude bins:** To optimize sensitivity for clusters at $0.3 \lesssim z \lesssim 0.6$, the VGCF is run in $39$ overlapping $2\ \mathrm{mag}$-wide bins stepped by $0.1\ \mathrm{mag}$ from $18.0 \le V_4 < 20.0$ to $21.8 \le V_4 < 23.8$ (excluding $76$ galaxies brighter than $V_4 = 18.0$).[^raw]
- **False positive rate:** Requiring at least $N_{\min} = 5$ angularly coincident fluctuations across magnitude bins reduces the false positive rate to an average of $1.5$ spurious detections per simulated Poisson field (from $100$ simulations of $25{,}432$ galaxies), compared to $4.2$ spurious detections per $\mathrm{deg}^2$ above $3\sigma$ in Postman et al. (1996).[^raw]
- **PDCS catalog recovery & new detections:** The VGCF detects $37$ clusters in the PDCS field: $12$ of the $13$ PDCS $3\sigma$ clusters at $0.2 \le z \le 0.6$ (missing only P54 at $z=0.5$, which had $4$ coincident fluctuations just below $N_{\min} = 5$), $2$ PDCS clusters at $< 3\sigma$ and $z \le 0.6$, and $23$ new clusters without PDCS counterparts.[^raw]
- **Sensitivity to poor & elongated systems:** The VGCF detects $5$ poor systems with richness $N_R < 20$ (compared to only $1$ in the PDCS matched-filter catalog), resolves the elongated cluster V26, and separates V18 from V2 (P49).[^raw]
- **Computational performance:** A single-bin run on $\sim 25{,}000$ galaxies takes $\sim 7\ \mathrm{minutes}$ on a Sun ULTRASparc 30 workstation, and the full $39$-bin procedure takes $\sim 40\ \mathrm{minutes}$.[^raw]

## Key Equations & Formalism

- **Kiang (1966) Poisson Voronoi cell-area distribution** used to model the low-density galaxy background:
  $$dp(\tilde{a}) = \frac{4^4}{\Gamma(4)}\tilde{a}^3 e^{-4\tilde{a}} d\tilde{a}$$
  where $\tilde{a} \equiv a / \langle a \rangle$ is the Voronoi cell area normalized by the mean cell area $\langle a \rangle$, and the corresponding local galaxy density is $f \equiv 1/a$.[^raw]

- **Background fluctuation probability** used to reject spurious overdensities (following Ebeling & Wiedenmann 1993):
  $$N(\tilde{f}_{\min}, \le n) = N_{\mathrm{bkg}} \frac{n_{\mathrm{src,fluc}}(\tilde{f}_{\min}, 0) e^{-b \tilde{f}_{\min} n}}{b(\tilde{f}_{\min})}$$
  where $n$ is the number of galaxies in the candidate cluster, $N_{\mathrm{bkg}}$ is the number of background galaxies, $\tilde{f}_{\min}$ is the minimum normalized density of cells in the cluster, and $n_{\mathrm{src,fluc}}$ and $b$ are functions of $\tilde{f}_{\min}$ calibrated on simulations.[^raw]

- **Angular coincidence criterion** for linking overdensity fluctuations across sliding magnitude bins:
  $$d_{12} \le 0.3 \min(R_1, R_2)$$
  where $d_{12}$ is the projected angular separation between the centers of two fluctuations and $R_1, R_2$ are their regularized radii.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $a$ | Voronoi cell area | $\mathrm{arcsec}^2$ or $\mathrm{deg}^2$ |
| $\tilde{a}$ | Normalized Voronoi cell area ($a / \langle a \rangle$) | dimensionless |
| $f$ | Local galaxy surface density ($1/a$) | $\mathrm{area}^{-1}$ |
| $\tilde{f}$ | Normalized local galaxy density ($f / \langle f \rangle$) | dimensionless |
| $\tilde{f}_{\min}$ | Minimum normalized density of cells in a cluster | dimensionless |
| $n$ | Number of galaxies associated with a cluster | dimensionless |
| $N_{\mathrm{bkg}}$ | Expected number of background galaxies | dimensionless |
| $N_{\min}$ | Minimum number of coincident fluctuations for detection | dimensionless |
| $R_1, R_2$ | Regularized radii of two candidate fluctuations | $\mathrm{arcsec}$ |
| $d_{12}$ | Projected angular separation between two fluctuation centers | $\mathrm{arcsec}$ |
| $N_R$ | Cluster richness parameter within $0.1\ \mathrm{deg}$ ($\sim 1\ h^{-1}\ \mathrm{Mpc}$) | dimensionless |
| $V_4$ | PDCS optical photometric magnitude | $\mathrm{mag}$ |

## Data, Mocks & Tools Used

- **Palomar Distant Cluster Survey (PDCS)** (`entities/pdcs`, candidate) — $V_4$-band galaxy catalog ($25{,}432$ galaxies over $1.062\ \mathrm{deg}^2$) and bright-star mask used to test the VGCF and benchmark against Postman et al. (1996) matched-filter clusters.[^raw]
- **Voronoi Galaxy Cluster Finder (VGCF)** (`entities/vgcf`, candidate) — The non-parametric cluster-finding pipeline introduced in this work.[^raw]
- **Triangle** (`entities/triangle`, candidate) — C code by Shewchuk (1996) used to construct the 2D Voronoi tessellation.[^raw]
- **Simulated PDCS-like clusters & Poisson fields** — $100$ mock catalogs of $25{,}432$ galaxies with embedded clusters at $z = 0.3, 0.5, 0.8$, an $r^{-1}$ projected profile ($0.1$–$1\ h^{-1}\ \mathrm{Mpc}$), and a Schechter luminosity function ($\alpha = -1.2$, $M_V^* = -20$) used to calibrate $N_{\min}$, FPR, and detection efficiency.[^raw]

## Entities Mentioned

- **Palomar Distant Cluster Survey (PDCS)** (`entities/pdcs`, candidate) — Benchmark optical cluster survey and $V_4$ galaxy catalog.[^raw]
- **Voronoi Galaxy Cluster Finder (VGCF)** (`entities/vgcf`, candidate) — Cluster detection algorithm presented in this paper.[^raw]
- **Triangle** (`entities/triangle`, candidate) — 2D Delaunay/Voronoi tessellation library.[^raw]
- [ROSAT](../entities/rosat.md) — X-ray observatory for which the original Ebeling & Wiedenmann (1993) VTP algorithm was developed.[^raw]
- **ESO Imaging Survey (EIS)** (`entities/eis`, candidate) — Distant cluster catalog built with the matched-filter method ($302$ candidates).[^raw]
- **CfA Redshift Survey** (`entities/cfa-redshift-survey`, candidate) — Spectroscopic survey previously analyzed with VTP to trace filamentary structure.[^raw]

## Concepts Covered

- [Cluster Richness](../concepts/cluster-richness.md) — Estimated via background-subtracted galaxy counts and the PDCS richness parameter $N_R$ within a fixed $0.1\ \mathrm{deg}$ aperture.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Discussed via foreground/background dilution in deep 2D catalogs and magnitude-bin gaps (e.g., V7, V12) indicative of line-of-sight superpositions.[^raw]
- [Percolation](../concepts/percolation.md) — Grouping of adjacent high-density Voronoi cells above threshold without spatial smoothing, enabling deblending of nearby systems (e.g., V2 and V18).[^raw]
- **Voronoi Tessellation** (`concepts/voronoi-tessellation`, candidate) — Core geometric partitioning used to estimate local non-parametric galaxy density.[^raw]
- **Matched Filter** (`concepts/matched-filter`, candidate) — Parametric maximum-likelihood cluster finder (Postman et al. 1996) used as the primary baseline comparison.[^raw]

## Limitations & Caveats

- **2D photometric projection:** Because the VGCF operates on 2D positions and single-band magnitudes without spectroscopic redshifts, clusters showing gaps in their magnitude-bin sequence (e.g., V7 and V12) may be unrelated overdensities projected along the line of sight.[^raw]
- **Redshift-tuned bin width:** The $2\ \mathrm{mag}$ sliding bin width is tuned to the peak of the galaxy selection function at $0.3 \lesssim z \lesssim 0.6$ and is not simultaneously optimal for all redshifts or richnesses.[^raw]
- **Circular regularization for cataloging:** Although detection is shape-independent, a circle is fit and expanded around each cluster solely to assign a catalog center and radius; fitting ellipses is avoided because fitted eccentricities become unreliable below $\sim 0.7$.[^raw]
- **Spectroscopic confirmation needed:** Definitive comparison of purity and completeness against the PDCS matched-filter catalog requires spectroscopic follow-up.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Ramella, M. (2001). "Finding galaxy clusters using Voronoi tessellations." 2001A&A...368..776R.
