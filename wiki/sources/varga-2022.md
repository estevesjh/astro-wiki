---
type: Source
title: "Synthetic galaxy clusters and observations based on Dark Energy Survey Year 3 Data"
description: "Data-driven generative framework using DES Y3 wide-field and deep-field photometry to construct synthetic galaxy clusters and rendered survey images for end-to-end weak lensing systematics testing."
tags: ["cluster-cosmology", "weak-lensing", "image-simulations", "des-y3"]
aliases: ["2022MNRAS.509.4865V", "2102.10414"]
bibcode: "2022MNRAS.509.4865V"
arxiv: "2102.10414"
doi: "10.1093/mnras/stab3269"
year: 2022
first_author: "Varga, T. N."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:19:10Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.509.4865V"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.509.4865V"
    title: "Synthetic galaxy clusters and observations based on Dark Energy Survey Year 3 Data"
    author: "human:varga"
    last_modified: "2022-01-01T00:00:00Z"
---

# Varga (2022): Synthetic galaxy clusters and observations based on Dark Energy Survey Year 3 Data

## Summary
This paper presents a data-driven, unsupervised method for generating synthetic galaxy clusters and realistic optical survey images directly from Dark Energy Survey Year 3 ([DES Year 3](../entities/des-y3.md)) observations, bypassing the physical assumptions and computational cost of cosmological hydrodynamical simulations.[^raw] The authors measure and model the multi-dimensional photometric and morphological feature distributions of [redMaPPer](../entities/redmapper.md)-selected cluster member galaxies—isolated via statistical background subtraction against random lines-of-sight—as well as foreground and background galaxies, in two richness bins ($\lambda \in [30;\,45)$ and $[45;\,60)$) and three narrow redshift bins ($z \in [0.3;\,0.35)$, $[0.45;\,0.5)$, and $[0.6;\,0.65)$).[^raw]

To overcome the $i \approx 22.5$ completeness limit of the wide-field Y3A2 GOLD survey, the method uses the wide-field target distribution of well-measured reference colors and sizes as a prior to resample deeper galaxy catalogs from the DES Y3 Deep Fields ($i = 25$ mag), extrapolating cluster and line-of-sight galaxy populations beyond the wide-field detection threshold.[^raw] Synthetic cluster catalogs are drawn from continuous kernel density estimation (KDE) probability density functions, imprinted with a realistic lensing shear signal calibrated on prior DES results, and rendered into synthetic coadd images in the exact format of survey observations for end-to-end tests of photometry, photometric redshifts, blending, [intracluster light (ICL)](../concepts/intracluster-light.md), and weak lensing shear recovery.[^raw]

## Key Claims & Measurements
- **Target cluster selection:** Clusters are modeled in two richness bins, $\lambda \in [30;\,45)$ and $\lambda \in [45;\,60)$, and three narrow redshift bins, $z \in [0.3;\,0.35)$, $z \in [0.45;\,0.5)$, and $z \in [0.6;\,0.65)$, assuming a flat $\Lambda$CDM cosmology with $\Omega_{\rm m} = 0.3$ and $H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$ in physical coordinates.[^raw]
- **DES Y3 wide-field catalog (Y3A2 GOLD):** Covers $\approx 4400\text{ deg}^2$ effective unmasked area (out of $5000\text{ deg}^2$, with an average of 4 tilings per $g,r,i,z$ band), reaching $10\sigma$ SOF detection limits of $g = 23.78$, $r = 23.56$, $i = 23.04$, and $z = 22.39$ AB mag, with 99 per cent completeness, 98.5 per cent star-galaxy separation efficiency, and 99 per cent purity for $i < 22.5$ ($\approx 226$ million extended objects out of 390 million detections).[^raw]
- **DES Y3 redMaPPer catalog (v6.4.22+2):** Volume-limited up to $z \approx 0.65$ ($i \approx 22.6$), containing $> 869,000$ clusters at $\lambda > 5$ and $> 21,000$ clusters at $\lambda > 20$, with a photometric cluster redshift scatter of $\sigma_z / (1 + z) \approx 0.006$.[^raw]
- **DES Y3 Deep Fields:** Three fields (SN-C, SN-E, SN-X) covering $4.64\text{ deg}^2$ unmasked area overlapping the VIDEO $J, H, K$ survey are used in the `COADD_TRUTH` configuration, achieving $\approx 10\times$ the wide-field depth (1.5–2 mag deeper, consistent depth $i = 25$ mag).[^raw]
- **Photometric redshift usage:** Deep-field `EAzY` $ugrizJHK$ photometric redshifts are used only for foreground and background line-of-sight galaxies (not cluster members); their outlier fraction deteriorates for $i > 24$, which has negligible impact at DES Y3 wide-field depth.[^raw]
- **Validation scope:** Real and modeled galaxy catalogs drawn from the KDE show excellent agreement in catalog-level comparisons, while full photometry and shear measurements on the rendered synthetic images are left to follow-up work.[^raw]

## Key Equations & Formalism
- **Galaxy observable feature vector:** Each non-central, foreground, and background galaxy is parameterized by its $i$-band magnitude $m_i$, colors, galaxy redshift $z_g$, and `ngmix` SOF/MOF bulge + disk morphology parameters $\vect{s}$:
  $$\vect{c} = (g-r,\, r-i,\, i-z)$$
  measured in wide-field reference coordinates $(\vect{c}_{\rm ref};\, R\,|\,\lambda, z)$ as a function of projected physical separation $R$ from the cluster center.[^raw]
- **Cluster redshift precision:** [redMaPPer](../entities/redmapper.md) cluster photometric redshifts achieve a scatter of:
  $$\frac{\sigma_z}{1 + z} \approx 0.006$$
  across the volume-limited sample up to $z \approx 0.65$.[^raw]
- **2D extension for anisotropic clusters:** Circular symmetry in scalar projected radius $R$ can be extended to include preferential directions (e.g., miscentering or major axis) via:
  $$\vec{R} = (R_1, R_2)$$
  in future extensions of the KDE formalism.[^raw]
*(Note: The detailed KDE resampling and statistical background-subtraction equations, including `\autoref{eq:p_formula}`, are located in the truncated middle sections of the source text.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | [redMaPPer](../entities/redmapper.md) optical cluster richness (effective number of red-sequence members brighter than $0.2\,L_*$) | dimensionless |
| $z$ | Cluster redshift | dimensionless |
| $z_g$ | Galaxy redshift (from `EAzY` in deep fields) | dimensionless |
| $\sigma_z$ | Cluster photometric redshift scatter ($\sigma_z / (1+z) \approx 0.006$) | dimensionless |
| $R$ | Projected separation from the cluster center | physical Mpc |
| $\vec{R}$ | 2D projected relative position $(R_1, R_2)$ | physical Mpc |
| $m_i$ | De-reddened $i$-band apparent magnitude | AB mag |
| $\vect{c}$ | Galaxy color vector $(g-r,\, r-i,\, i-z)$ | AB mag |
| $\vect{s}$ | Bulge + disk morphology parameters (scale radius, ellipticity, flux ratio) | dimensionless / angular |
| $n_c$ | Number density of [redMaPPer](../entities/redmapper.md) clusters on the sky | $\text{deg}^{-2}$ |
| $p_{\rm prop}$ | Proposal probability density distribution (from deep fields or external simulations) | — |
| $\Omega_{\rm m}$ | Matter density parameter ($\Omega_{\rm m} = 0.3$) | dimensionless |
| $H_0$ | Hubble constant ($H_0 = 70$) | $\text{km s}^{-1}\text{ Mpc}^{-1}$ |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — Wide-field Y3A2 GOLD photometric catalog ($g,r,i,z$) and DES Y3 Deep Fields (SN-C, SN-E, SN-X) in `COADD_TRUTH` mode.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Instrument used for both DES wide-field and deep-field imaging.[^raw]
- [redMaPPer](../entities/redmapper.md) — Version `v6.4.22+2` cluster catalog and reference random points run on Y3A2 SOF photometry.[^raw]
- [SExtractor](../entities/sextractor.md) — Base photometric detection on $r + i + z$ coadds.[^raw]
- [ngmix](../entities/ngmix.md) — Single-object-fitting (SOF), multi-object-fitting (MOF), and fixed-ratio bulge+disk (`bdf`) galaxy photometry and morphology modeling.[^raw]
- **VISTA Deep Extragalactic Observations (VIDEO)** (`entities/video`, candidate) — Overlapping near-infrared $J, H, K$ band coverage in the SN-C, SN-E, and SN-X deep fields.[^raw]
- **EAzY** (`entities/eazy`, candidate) — Template-fitting photometric redshift estimator applied to $ugrizJHK$ deep-field fluxes.[^raw]
- [Balrog](../entities/balrog.md) — Referenced as an alternative synthetic-source-injection approach onto real images.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md)
- [DES Year 3](../entities/des-y3.md)
- [DES Year 1](../entities/des-y1.md)
- [Dark Energy Camera (DECam)](../entities/decam.md)
- [redMaPPer](../entities/redmapper.md)
- [ngmix](../entities/ngmix.md)
- [SExtractor](../entities/sextractor.md)
- [Balrog](../entities/balrog.md)
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md)
- [Kilo-Degree Survey (KiDS)](../entities/kids.md)
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md)
- [Euclid](../entities/euclid.md)
- [Nancy Grace Roman Space Telescope](../entities/roman.md)
- [Magneticum](../entities/magneticum.md)
- [IllustrisTNG](../entities/illustristng.md)
- **VISTA Deep Extragalactic Observations (VIDEO)** (`entities/video`, candidate)
- **EAzY** (`entities/eazy`, candidate)

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for end-to-end weak lensing mass calibration systematics control.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked cluster weak lensing shear measurement and calibration.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — [redMaPPer](../entities/redmapper.md) richness $\lambda$ binning ($\lambda \in [30; 45), [45; 60)$).[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Target of end-to-end shear and photo-$z$ bias calibration.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Cluster member photo-$z$ scatter and deep-field `EAzY` photo-$z$ for line-of-sight galaxies.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Modeled separately using the mean observed BCG properties per cluster bin.[^raw]
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — Small-scale diffuse light component around cluster centers affecting photometry and shear.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Exposure-level Gaussian mixture PSF modeling in SOF/MOF.[^raw]
- [Miscentering](../concepts/miscentering.md) — Discussed as a future extension via 2D relative coordinates $\vec{R} = (R_1, R_2)$.[^raw]

## Limitations & Caveats
- **Mean stacked representation only:** Each synthetic cluster is drawn to be representative of the mean galaxy content in its $(\lambda, z)$ bin and does not model cluster-to-cluster intrinsic scatter, line-of-sight-to-line-of-sight variations, or correlated scatter between observables and mass at fixed selection.[^raw]
- **Fixed central, ICL, and mass components:** The BCG, ICL, and mass profile are fixed to the mean values of each bin in this pilot implementation, rather than drawn from distributions.[^raw]
- **Circular symmetry:** The default formalism models cluster properties as a function of scalar projected radius $R$, assuming circular symmetry.[^raw]
- **Omitted image artifacts:** Bright stars, transients, streaks, and other masked imperfections are excluded from the generative model (though they can be added post-rendering).[^raw]
- **Catalog-level validation only:** Comparisons presented in this paper validate the input mock catalogs against observations; full photometric and shear recovery tests on the rendered synthetic images are deferred to future work.[^raw]

## Key Figures
- `cluster_figure_2.pdf` — DES Y3 footprint of targeted [redMaPPer](../entities/redmapper.md) clusters showing cluster number density $n_c$ and the locations of the SN-C, SN-E, and SN-X Deep Fields.[^raw]
- `Figure_1_y3_redmapper_targets.pdf` — Richness and redshift distribution of DES Y3 [redMaPPer](../entities/redmapper.md) clusters in the volume-limited sample, highlighting the narrow redshift bins and DES Y1 selection.[^raw]
- `Example_cluster_deconstruction_v7.pdf` — Side-by-side comparison of a real DES Y3 [redMaPPer](../entities/redmapper.md) cluster and a synthetic cluster ($\lambda \in [45;\,60)$, $z \in [0.3;\,0.35)$), showing $gri$ images, brightness distributions, and exaggerated background shear maps.[^raw]
- `emulator_resampling_figure3.pdf` — Figure in raw directory (caption not included in truncated excerpt).[^raw]
- `Figure_4_A_Deep_field_kde_color_color_v2_update3.pdf` — Figure in raw directory (caption not included in truncated excerpt).[^raw]
- `Figure_4_A2_Deep_field_kde_color_color_v2_update4.pdf` — Figure in raw directory (caption not included in truncated excerpt).[^raw]
- `Figure_5_A_wide_field_radial_color_update4.pdf` — Figure in raw directory (caption not included in truncated excerpt).[^raw]
- `Figure_5_B_wide_radial_color_color_update3.pdf` — Figure in raw directory (caption not included in truncated excerpt).[^raw]
- `Figure_7_A_LOWZ_decoupled_color_magnitude_slices_radial_DEEP_update5.pdf` — Figure in raw directory (caption not included in truncated excerpt).[^raw]
- `Figure_Triange_all_v3.pdf` — Figure in raw directory (caption not included in truncated excerpt).[^raw]
- `ICL_example_v1.pdf` — Figure in raw directory (caption not included in truncated excerpt).[^raw]
- `LOS_MODEL_Z_PDF_update2.png` — Figure in raw directory (caption not included in truncated excerpt).[^raw]
- `LOS_MODEL_red_fraction_update6.pdf` — Figure in raw directory (caption not included in truncated excerpt).[^raw]
- `LOS_MODEL_surface_density_GRID_update6.pdf` — Figure in raw directory (caption not included in truncated excerpt).[^raw]
- `mock_clusters_composit.jpg` — Figure in raw directory (caption not included in truncated excerpt).[^raw]

[^raw]: Varga, T. N. (2022). "Synthetic galaxy clusters and observations based on Dark Energy Survey Year 3 Data." 2022MNRAS.509.4865V.
