---
type: Source
title: "A MaxBCG Catalog of 13,823 Galaxy Clusters from the Sloan Digital Sky Survey"
description: "Presents an approximately volume-limited catalog of 13,823 optically selected galaxy clusters at 0.1 < z < 0.3 over 7,500 deg^2 of SDSS imaging using the maxBCG red-sequence algorithm."
tags: ["cluster-cosmology", "cluster-catalogs", "red-sequence"]
aliases: ["2007ApJ...660..239K", "astro-ph/0701265"]
bibcode: "2007ApJ...660..239K"
arxiv: "astro-ph/0701265"
doi: "10.48550/arXiv.astro-ph/0701265"
year: 2007
first_author: "Koester, B. P."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:29Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007ApJ...660..239K"
sources:
  - id: "raw"
    resource: "../../raw/2007ApJ...660..239K"
    title: "A MaxBCG Catalog of 13,823 Galaxy Clusters from the Sloan Digital Sky Survey"
    author: "human:koester"
    last_modified: "2007-01-01T00:00:00Z"
---

# Koester (2007): A MaxBCG Catalog of 13,823 Galaxy Clusters from the Sloan Digital Sky Survey

## Summary

This paper presents a catalog of 13,823 galaxy clusters selected from Sloan Digital Sky Survey ([SDSS](../entities/sdss.md)) multi-color optical imaging using the [maxBCG](../entities/maxbcg.md) red-sequence cluster-finding algorithm.[^raw] Covering approximately $7,500\ \mathrm{deg}^2$ of sky and a $0.5\ \mathrm{Gpc}^3$ volume over $0.1 < z < 0.3$, the sample is approximately volume-limited and comprises systems containing between 10 and 190 E/S0 ridgeline galaxies brighter than $0.4\,L_*$ (in the $i$-band) within a scaled radius $r_{200}$, corresponding to velocity dispersions greater than $\approx 400\ \mathrm{km\,s^{-1}}$.[^raw]

The [maxBCG](../entities/maxbcg.md) method evaluates two independent likelihoods for each candidate galaxy across a redshift grid: the likelihood of residing in a spatial overdensity of E/S0 ridgeline galaxies with consistent $g-r$ and $r-i$ colors, and the likelihood of possessing the color and luminosity properties of a Brightest Cluster Galaxy (BCG).[^raw] Maximizing the product of these likelihoods yields both cluster centers and photometric redshift estimates calibrated from the tight color-redshift relation of the red sequence, while SDSS spectroscopic redshifts are available for at least the brightest galaxy in $39\%$ of the cataloged clusters.[^raw]

Catalog completeness, purity, redshift accuracy, projection contamination, and richness-mass scaling are evaluated using realistic mock galaxy catalogs, SDSS spectroscopy, and cross-matching against the combined NORAS and REFLEX X-ray cluster catalogs.[^raw] The authors demonstrate $>90\%$ purity and $>85\%$ completeness for masses $\ge 1 \times 10^{14}\,M_\odot$, photometric redshift errors of $\Delta_z \simeq 0.01$, a strong correlation between optical richness $N_{\mathrm{gals}}^{r200}$ and velocity dispersion, and $\simeq 80\%$ success in automatically recovering visually identified BCGs in bright X-ray clusters.[^raw]

## Key Claims & Measurements

- **Catalog size and footprint:** The catalog contains $13,823$ clusters with $10 \le N_{\mathrm{gals}}^{r200} \le 190$ (E/S0 ridgeline galaxies brighter than $0.4\,L_*$ in $i$-band within $r_{200}$) over $7,500\ \mathrm{deg}^2$ and $0.5\ \mathrm{Gpc}^3$ at $0.1 < z < 0.3$, with velocity dispersions $\gtrsim 400\ \mathrm{km\,s^{-1}}$.[^raw]
- **Input photometric and spectroscopic samples:** From $2.3 \times 10^7$ SDSS galaxies ($r < 22.5$, photometric systematics $\le 3\%$, astrometric errors $< 50\ \mathrm{mas}$ per coordinate), broad red-sequence color-magnitude cuts select $4,689,495$ candidate galaxies, of which $1,389,858$ are absorbed as centers or members of maxBCG groups and clusters.[^raw] An independent spectroscopic sample of $567,486$ galaxies ($\pm 30\ \mathrm{km\,s^{-1}}$ velocity errors) provides BCG redshifts for $39\%$ of the clusters.[^raw]
- **Purity and completeness in mocks:** Mock catalog tests indicate $>90\%$ purity and $>85\%$ completeness for clusters with $M \ge 1 \times 10^{14}\,M_\odot$, and $>90\%$ purity and $>90\%$ completeness for halos with $M \ge 2 \times 10^{14}\,h^{-1}\,M_\odot$.[^raw]
- **Photometric redshift accuracy:** Comparison with SDSS spectroscopic redshifts shows photometric redshift errors of $\Delta_z \simeq 0.01$, nearly independent of redshift across $0.1 < z < 0.3$.[^raw]
- **X-ray cross-matching (NORAS + REFLEX):** Out of $99$ X-ray clusters (flux limit $\approx 3 \times 10^{-12}\ \mathrm{erg\,cm^{-2}\,s^{-1}}$ in $0.1\text{--}2.4\ \mathrm{keV}$) within the SDSS footprint and $0.1 < z < 0.3$, $94$ are matched within a $2\,h^{-1}\,\mathrm{Mpc}$ radius and $|z_{\mathrm{xray}} - z_{\mathrm{photo}}| < 0.05$, with redshift dispersion $\sigma_z \approx 0.003$.[^raw]
- **X-ray–BCG centering offsets:** Among the $94$ X-ray matches, $76$ have projected X-ray-to-BCG separations $< 250\,h^{-1}\,\mathrm{kpc}$ (median $58\,h^{-1}\,\mathrm{kpc}$, standard deviation $57\,h^{-1}\,\mathrm{kpc}$), $15$ lie between $250\,h^{-1}\,\mathrm{kpc}$ and $1\,h^{-1}\,\mathrm{Mpc}$, and $3$ lie between $1$ and $2\,h^{-1}\,\mathrm{Mpc}$; overall, the algorithm automatically identifies visually selected BCGs in bright X-ray clusters with $\simeq 80\%$ success.[^raw]
- **Random-projection test for X-ray matches:** Placing $13,823$ random points across the SDSS footprint yields $0$ matches in $250\text{--}1000\,h^{-1}\,\mathrm{kpc}$ and $6$ matches in $1000\text{--}2000\,h^{-1}\,\mathrm{kpc}$ (compared to $18$ and $5$ for maxBCG clusters, respectively), indicating that matches beyond $1\,h^{-1}\,\mathrm{Mpc}$ are dominated by chance projections.[^raw]

## Key Equations & Formalism

- **Red-sequence $g-r$ color selection window:**
  $$(g-r)(z)_{\mathrm{model}} - \sqrt{\sigma_{\mathrm{err}}^2 + 0.15^2} < (g-r)_{\mathrm{candidate}} < (g-r)(z)_{\mathrm{model}} + \sqrt{\sigma_{\mathrm{err}}^2 + 0.15^2}$$
  where $(g-r)(z)_{\mathrm{model}}$ is the modeled E/S0 ridgeline color at redshift $z$, $\sigma_{\mathrm{err}}$ is the galaxy color measurement error, and $0.15$ corresponds to $3$ times the intrinsic ridgeline width in $g-r$.[^raw]

- **Red-sequence $r-i$ color selection window:**
  $$(r-i)(z)_{\mathrm{model}} - \sqrt{\sigma_{\mathrm{err}}^2 + 0.18^2} < (r-i)_{\mathrm{candidate}} < (r-i)(z)_{\mathrm{model}} + \sqrt{\sigma_{\mathrm{err}}^2 + 0.18^2}$$
  where $(r-i)(z)_{\mathrm{model}}$ is the modeled E/S0 ridgeline color at redshift $z$ and $0.18$ corresponds to $3$ times the intrinsic ridgeline width in $r-i$.[^raw]

- **Luminosity threshold for input cluster members:**
  $$i_{\mathrm{candidate}} < 0.4\,L_*(z)^{\mathrm{model}}$$
  selecting galaxies brighter than $0.4\,L_*$ in the $i$-band at the trial redshift $z$ (with distances and scaled radii computed assuming a $\Lambda$CDM cosmology with $\Omega_M = 0.3$, $\Omega_\Lambda = 0.7$, and $H_0 = 70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift | dimensionless |
| $\Delta_z$ | Photometric redshift error | dimensionless |
| $\sigma_z$ | Redshift dispersion between X-ray and maxBCG matches | dimensionless |
| $N_{\mathrm{gals}}^{r200}$ | Optical richness (E/S0 ridgeline galaxies $> 0.4\,L_*$ within $r_{200}$) | dimensionless |
| $r_{200}$ | Scaled cluster radius | $h^{-1}\,\mathrm{Mpc}$ |
| $L_*$ | Characteristic galaxy luminosity in the $i$-band | $L_\odot$ (or mag) |
| $g, r, i$ | SDSS CMODEL apparent magnitudes (extinction-corrected) | mag |
| $\sigma_{\mathrm{err}}$ | Galaxy color measurement error | mag |
| $\Omega_M, \Omega_\Lambda$ | Matter and dark energy density parameters ($0.3, 0.7$) | dimensionless |
| $H_0$ | Hubble constant ($70$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Five-band ($u, g, r, i, z$) drift-scan photometric catalog ($2.3 \times 10^7$ galaxies, $r < 22.5$) and spectroscopic galaxy catalog ($567,486$ galaxies).[^raw]
- [maxBCG](../entities/maxbcg.md) — Red-sequence + BCG likelihood cluster finder used to construct the 13,823-cluster catalog.[^raw]
- **Realistic mock galaxy catalogs** (`entities/mock-catalogs`, candidate) — Used to quantify purity and completeness as a function of halo mass.[^raw]
- **NORAS and REFLEX catalogs** (`entities/noras`, `entities/reflex`, candidate) — Combined ROSAT X-ray cluster catalogs ($99$ clusters in footprint/redshift range) used for cross-matching and centering validation.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary optical imaging and spectroscopic survey.[^raw]
- [maxBCG](../entities/maxbcg.md) — Optical cluster detection algorithm and resulting catalog.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Mentioned for serendipitous archival X-ray cluster surveys.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Mentioned for serendipitous archival X-ray cluster surveys.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates large, volume-limited cluster samples to constrain cosmology via the tail of the halo mass function.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Defines $N_{\mathrm{gals}}^{r200}$ as the count of bright ($> 0.4\,L_*$) E/S0 ridgeline galaxies within $r_{200}$ and demonstrates its correlation with velocity dispersion.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Estimates cluster redshifts from the E/S0 ridgeline color-redshift relation to $\Delta_z \simeq 0.01$.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Examines line-of-sight contamination of BCG identification, cluster membership, and large-separation ($> 1\,h^{-1}\,\mathrm{Mpc}$) X-ray matches.[^raw]
- [Miscentering](../concepts/miscentering.md) — Quantifies projected offsets between automatically selected maxBCG BCGs and NORAS/REFLEX X-ray peaks.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Evaluates purity, completeness, and the bias of red-sequence color cuts against blue clusters and cooling-flow BCGs.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Provides the theoretical link between cluster abundance and cosmological parameters.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Compares optical richness and centering against X-ray selected catalogs and discusses SZ and weak-lensing mass calibration.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Discussed as a vital tool for cluster mass calibration of optically and SZ-selected samples.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central cluster galaxies whose color, magnitude, and spatial clustering form the basis of maxBCG detection.[^raw]

## Limitations & Caveats

- **Bias against blue clusters and cooling-flow BCGs:** Imposing E/S0 red-sequence color cuts biases the search against completely blue low-redshift groups/clusters and can cause the algorithm to miss or miscenter clusters whose BCGs have unusually blue colors due to cooling-flow star formation or AGN activity (affecting up to $\sim 25\%$ of X-ray bright clusters with emission-line BCGs).[^raw]
- **Ambiguous centering in unrelaxed/merging systems:** Clusters lacking a single dominant BCG or undergoing mergers can produce BCG-to-X-ray peak offsets of $250\text{--}2000\,h^{-1}\,\mathrm{kpc}$, alongside X-ray centering complications from point-source AGN contamination.[^raw]
- **Chance projections at large radii:** Matching tests with $13,823$ random positions show that optical-to-X-ray matches outside $1\,h^{-1}\,\mathrm{Mpc}$ ($5$ maxBCG matches vs. $6$ random matches in $1\text{--}2\,h^{-1}\,\mathrm{Mpc}$) are heavily subject to chance projections.[^raw]
- **Weak direct correlation between $N_{\mathrm{gals}}^{r200}$ and $L_X$ in raw matches:** The paper notes a poor correlation between optical richness and X-ray luminosity in the NORAS/REFLEX comparison, attributing this to flux-limit dilution, point-source contamination, and the chosen physical aperture scale.[^raw]

## Key Figures

- `f1.eps` – `f14.eps` — Fourteen EPS figure files are present in the raw directory (including plots of the input photometric catalog in $g-r$ vs. $i$, the spectroscopic catalog in $g-r$ vs. $z$, and the NORAS/REFLEX X-ray matching summary; individual figure numbers and captions are not included in the provided text excerpt).[^raw]

[^raw]: Koester, B. P. (2007). "A MaxBCG Catalog of 13,823 Galaxy Clusters from the Sloan Digital Sky Survey." 2007ApJ...660..239K.
