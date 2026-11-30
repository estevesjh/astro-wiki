---
type: Source
title: "The Voronoi Tessellation Cluster Finder in 2+1 Dimensions"
description: "Presents a non-parametric 2+1D Voronoi Tessellation optical cluster finder operating in photometric redshift shells with a power-law correlated background, achieving >80% completeness and purity up to z ~ 1 and down to ~10^13.5 M_sun in mock catalogs."
tags: ["cluster-cosmology", "cluster-finding", "voronoi-tessellation"]
aliases: ["2011ApJ...727...45S", "1011.3458"]
bibcode: "2011ApJ...727...45S"
arxiv: "1011.3458"
doi: "10.1088/0004-637X/727/1/45"
year: 2011
first_author: "Soares-Santos, Marcelle"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:00:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011ApJ...727...45S"
sources:
  - id: "raw"
    resource: "../../raw/2011ApJ...727...45S"
    title: "The Voronoi Tessellation Cluster Finder in 2+1 Dimensions"
    author: "human:soares-santos"
    last_modified: "2011-01-01T00:00:00Z"
---

# Soares-Santos (2011): The Voronoi Tessellation Cluster Finder in 2+1 Dimensions

## Summary

This paper presents an improved 2+1-dimensional implementation of the Voronoi Tessellation (VT) galaxy cluster finder designed for upcoming wide-field optical imaging surveys such as [Dark Energy Survey (DES)](../entities/des.md), [Pan-STARRS](../entities/pan-starrs.md), and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md).[^raw] Unlike earlier VT cluster finders that assumed a Poisson background and relied on magnitudes or colors, this algorithm slices the input galaxy catalog into non-overlapping $1\sigma_z$-wide photometric redshift shells and models the background galaxy field using a power-law angular two-point correlation function $w(\theta) = A\theta^{1-\gamma}$ measured directly from the data.[^raw] Because the method is non-parametric and makes no assumptions about galaxy colors, the red sequence, a brightest cluster galaxy, or a specific cluster radial profile or luminosity function, it provides a cluster catalog with systematics distinct from color-based finders.[^raw]

The Voronoi diagram is constructed in $3 \times 3\;\mathrm{deg}^2$ rectangular boxes (retaining the central $1 \times 1\;\mathrm{deg}^2$ effective area to eliminate edge effects) using the $O(n \log n)$ Divide & Conquer algorithm in the Triangle library.[^raw] Clumps of contiguous small cells below a background-calibrated area threshold are identified as cluster candidates in each shell and then merged across shells by re-running the VT on 3D boxes centered on each candidate, reducing projection-induced false detections and multiple detections.[^raw] Testing on $\Lambda$CDM mock galaxy catalogs extending to $z = 1.4$ populated with ADDGALS, the authors evaluate completeness, purity, and the recovered cumulative cluster mass function via unique two-way member matching against the mock halo truth table.[^raw]

## Key Claims & Measurements

- **Completeness and purity performance:** For $\sigma_z = 0.015$, the VT catalog achieves completeness $>80\%$ across all redshift bins ($0.1 < z < 1.1$) for halo masses above $\sim 10^{13.5}\,M_{\odot}$, and both completeness and purity remain above $80\%$ across all redshift bins for masses above $\sim 10^{14.2}\,M_{\odot}$ (with purity at the $10^{13.5}\text{--}10^{14}\,M_{\odot}$ boundary interpreted as a lower limit because ADDGALS populates some dark matter clumps below the truth-table halo mass threshold).[^raw]
- **Redshift-shell and box geometry:** The algorithm processes $3 \times 3\;\mathrm{deg}^2$ sky boxes with a $1 \times 1\;\mathrm{deg}^2$ central effective area, where the $1\;\mathrm{deg}$ buffer corresponds to $\sim 3\;\mathrm{Mpc}$ at $z = 0.05$.[^raw]
- **Parameter sensitivity:** Varying the shared-galaxy fraction threshold for merging candidates between $40\%$ and $60\%$ changes results by $<1\%$ (fixed at $50\%$); varying the confidence-level threshold between $90\%$ and $99.5\%$ changes the final cluster list by $<10\%$ (though it modifies membership lists); the selection function is sensitive to the threshold parameter $scl(z)$, which must be tuned per redshift bin within $0.75\text{--}0.97$ to avoid cluster merging ($<0.75$) or fragmentation ($>0.97$).[^raw]
- **Photometric redshift error impact:** Increasing Gaussian $\sigma_z$ from $0.015$ to $0.060$ degrades completeness and purity, particularly at low redshift, and alters purity behavior at $\sigma_z = 0.060$ due to low-redshift clusters leaking into higher-redshift shells.[^raw]
- **Mass function recovery:** Applying the simplified selection function $f(M,z) = C(M,z)/P(M,z)$ to the VT catalog at $0.9 < z < 1.1$ (with $\sigma_z = 0.015(1+z)$) recovers the cumulative mock truth-table halo abundance and $\Lambda$CDM prediction closely across mass bins, with a slight tilt attributable to neglecting scatter in the mass-observable relation.[^raw]

## Key Equations & Formalism

- **Generalized gamma distribution of Voronoi cell areas:** Extending Kiang's (1966) Poisson result ($\alpha = \beta = 4$), the normalized cell area $x$ for a correlated point field follows:
  $$p(x) = \frac{\beta^{\alpha}}{\Gamma(\alpha)} x^{\alpha - 1} \exp(-\beta x)$$
  where $x$ is the Voronoi cell area normalized by the mean area of all cells, and $\alpha, \beta$ depend on the background clustering parameters.[^raw]
- **Background angular two-point correlation function:**
  $$w(\theta) = A \theta^{1-\gamma}$$
  where $\theta$ is the angular pair separation, $A$ is the clustering amplitude, and $\gamma$ is the power-law slope (reducing to Poisson as $A \to 0$).[^raw]
- **Completeness and purity estimators:**
  $$C(M,z) = \frac{N_{\mathrm{matched}}(M,z)}{N_{\mathrm{halos}}(M,z)}, \qquad P(M,z) = \frac{N_{\mathrm{matched}}(M,z)}{N_{\mathrm{clusters}}(M,z)}$$
  where $N_{\mathrm{matched}}$ counts unique two-way matches between VT clusters and mock truth-table halos, $N_{\mathrm{halos}}$ is the number of true halos, and $N_{\mathrm{clusters}}$ is the number of detected clusters (mapped to true mass via a power-law $M_{\mathrm{obs}}\text{--}M_{\mathrm{true}}$ fit).[^raw]
- **Selection function and corrected number counts:**
  $$f(M,z) = \frac{C(M,z)}{P(M,z)}, \qquad N_{\mathrm{obs}}(M,z) = f(M,z)\, N_{\Lambda\mathrm{CDM}}(M,z)$$
  where $f(M,z)$ is the simplified selection function relating observed counts $N_{\mathrm{obs}}$ to the theoretical $\Lambda$CDM prediction $N_{\Lambda\mathrm{CDM}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $x$ | Normalized Voronoi cell area (cell area divided by mean area) | dimensionless |
| $\alpha, \beta$ | Shape and rate parameters of the gamma distribution for $p(x)$ | dimensionless ($\alpha = \beta = 4$ for Poisson) |
| $w(\theta)$ | Angular two-point correlation function of field galaxies | dimensionless |
| $\theta$ | Angular separation between galaxy pairs | angular |
| $A, \gamma$ | Amplitude and slope of the power-law $w(\theta)$ | survey-dependent / dimensionless |
| $\sigma_z$ | Photometric redshift error (width of redshift shells) | dimensionless |
| $C(M,z)$ | Completeness of the cluster catalog | dimensionless |
| $P(M,z)$ | Purity of the cluster catalog | dimensionless |
| $f(M,z)$ | Simplified cluster selection function $C(M,z)/P(M,z)$ | dimensionless |
| $N_{\mathrm{obs}}(M,z)$ | Observed cluster number counts | counts |
| $N_{\Lambda\mathrm{CDM}}(M,z)$ | Theoretical $\Lambda$CDM cluster number counts | counts |
| $scl(z)$ | Redshift-dependent density threshold scale parameter | dimensionless ($0.75\text{--}0.97$) |
| $Ngals$ | Number of assigned cluster member galaxies (mass proxy) | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Clustering properties of SDSS galaxies are reproduced by the $\Lambda$CDM mock catalogs used to test the algorithm, and application to SDSS data is noted as underway.[^raw]
- **ADDGALS** (`entities/addgals`, candidate) — Populates dark matter simulations with galaxies up to $z = 1.4$ to create the $\Lambda$CDM mock catalogs used for completeness and purity testing.[^raw]
- **Triangle** (`entities/triangle`, candidate) — Computational geometry library implementing the $O(n \log n)$ Divide & Conquer algorithm used to construct the Voronoi diagrams.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Forthcoming optical imaging survey motivating high-redshift ($z \sim 1$) cluster finding.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Forthcoming wide-field optical survey motivating automated cluster detection.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Forthcoming deep all-sky survey (referred to as LSST) motivating cluster cosmology to $z > 1$.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Benchmark optical survey for clustering properties and ongoing VT application.[^raw]
- [maxBCG](../entities/maxbcg.md) — Cited as an SDSS spatial-and-color-space cluster finder for comparison.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Cited for prior applications of VT to detect clusters in optical images of X-ray fields.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Cited for spectroscopic group/cluster finding in redshift space.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Using cluster number counts as a probe of dark energy and recovering the halo abundance at $z \sim 1$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Cumulative cluster abundance recovered at $0.9 < z < 1.1$ and compared to $\Lambda$CDM predictions.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Characterized via completeness $C(M,z)$, purity $P(M,z)$, and selection function $f(M,z)$ using two-way halo matching.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Used to slice the galaxy catalog into $1\sigma_z$ shells; impact of $\sigma_z = 0.015\text{--}0.060$ on completeness and purity is quantified.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Mitigated by re-running VT on 3D boxes around shell candidates, though low-$z$ to high-$z$ shell leakage still affects purity at $\sigma_z = 0.060$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Power-law $M_{\mathrm{obs}}\text{--}M_{\mathrm{true}}$ fit is used to map purity to true halo mass, while scatter is noted as uncalibrated.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Reports $Ngals$ as an unoptimized mass proxy and contrasts it with the $\lambda$ richness estimator.[^raw]
- [Percolation](../concepts/percolation.md) — Notes that using photometric redshift shells eliminates the need for a separate percolation step.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Primary cosmological motivation for building well-characterized cluster catalogs to $z \sim 1$.[^raw]

## Limitations & Caveats

- **Uncalibrated mass proxy ($Ngals$):** The VT catalog provides only the raw member count $Ngals$, which is not optimized for tight mass-observable scatter; a full cosmological mass-function analysis requires a separately calibrated mass proxy and likelihood treatment of scatter.[^raw]
- **Low-redshift angular size effects:** At $z \sim 0.1$, a $1\;\mathrm{deg}^2$ effective box spans only a few times a typical cluster $R_{200}$, contributing to lower completeness and purity in the $0.1 < z < 0.3$ bin.[^raw]
- **Mock truth-table boundary:** At $10^{13.5}\text{--}10^{14}\,M_{\odot}$, ADDGALS populates some dark matter clumps below the halo catalog mass threshold, making the measured low-mass purity a lower limit.[^raw]
- **Sensitivity to $scl(z)$ and $\sigma_z$:** The threshold parameter $scl(z)$ must be tuned per redshift bin within $0.75\text{--}0.97$ to balance fragmentation against merging, and large photometric redshift errors ($\sigma_z = 0.060$) cause cross-shell leakage.[^raw]

## Key Figures

- `building_vt.eps` — Portion of a Voronoi tessellation shown together with its dual Delaunay mesh, illustrating Voronoi cell vertices $Q_i$ and generator points $P_i$.[^raw]
- `comp_purity.eps` — Completeness (left) and purity (right) curves as a function of mass across six redshift bins ($0.1 < z < 1.1$) for four Gaussian $\sigma_z$ values ($0.015, 0.03, 0.045, 0.06$).[^raw]
- `mass_function.eps` — Cumulative cluster abundance as a function of mass in $0.9 < z < 1.1$ comparing the selection-corrected VT catalog ($\sigma_z = 0.015$), the mock truth table, and $\Lambda$CDM predictions.[^raw]

[^raw]: Soares-Santos, Marcelle (2011). "The Voronoi Tessellation Cluster Finder in 2+1 Dimensions." 2011ApJ...727...45S.
