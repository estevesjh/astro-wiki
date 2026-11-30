---
type: Concept
title: "Photometric Redshifts"
description: "Redshift point estimates, probability distributions, and tomographic redshift calibrations derived from multi-band photometry rather than spectroscopy, enabling wide-field cluster finding, membership assignment, AGN selection, and cosmic shear cosmology."
tags: ["method", "cluster-cosmology", "weak-lensing", "photometric-redshifts"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:38:53Z }
sources:
  - id: "anbajagane-2025d"
    resource: "../sources/anbajagane-2025d.md"
    title: "The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "castignani-2016"
    resource: "../sources/castignani-2016.md"
    title: "A new method to assign galaxy cluster membership using photometric redshifts"
    author: "human:castignani-g"
    last_modified: 2016-01-01T00:00:00Z
  - id: "lsst-2009"
    resource: "../sources/lsst-2009.md"
    title: "LSST Science Book, Version 2.0"
    author: "human:lsst-science-collaboration"
    last_modified: 2009-01-01T00:00:00Z
  - id: "rozo-2014"
    resource: "../sources/rozo-2014.md"
    title: "redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog"
    author: "human:rozo-e"
    last_modified: 2014-01-01T00:00:00Z
  - id: "werner-2023"
    resource: "../sources/werner-2023.md"
    title: "S-PLUS DR1 galaxy clusters and groups catalogue using PzWav"
    author: "human:werner-s-v"
    last_modified: 2023-01-01T00:00:00Z
---

# Photometric Redshifts

## Definition

Photometric redshifts ($z_{\rm phot}$ or $z_p$) are redshift estimates and full probability distribution functions $P(z)$ inferred from multi-band imaging photometry in purely photometric surveys where spectroscopy is unavailable for the vast majority of detected sources.[^lsst-2009][^werner-2023] Across wide-field extragalactic and cosmological surveys, photometric redshifts underpin galaxy cluster detection, cluster membership assignment, optical richness estimation, quasar selection, and tomographic cosmic shear calibration.[^rozo-2014][^castignani-2016][^werner-2023][^anbajagane-2025d]

## Mathematical Formulation

Statistical photometric redshift accuracy relative to spectroscopic redshift $z_s$ is quantified via the normalized residual distribution:
$$\sigma_0 = \sigma\!\left(\frac{z_s - z_p}{1 + z_s}\right)$$
or equivalently $\delta_z / (1 + z)$ alongside the mean bias $\langle \Delta z \rangle$, scatter $\sigma_z$, and catastrophic outlier fraction.[^castignani-2016][^werner-2023][^rozo-2014]

Rather than relying solely on point estimates $z_p$, cluster-finding and membership algorithms incorporate full photometric redshift probability distribution functions $P(z)$—for instance, weighting galaxy density maps in redshift slices by $P(z)$—or use Bayesian inference over $z_p$, galaxy magnitudes, and projected cluster-centric distances to assign absolute cluster membership probabilities $P_{\rm mem}$ and compute optical richness:[^werner-2023][^castignani-2016]
$$\lambda = \sum P_{\rm mem}$$
where $P_{\rm mem} \to 1$ for fiducial members with the highest relative probabilities in the limit of a very rich cluster.[^castignani-2016]

## How It Works

Photometric redshift estimation exploits spectral features—such as broad emission lines modulating a power-law quasar continuum or galaxy colors across broadband and narrow-band filter sets—to map multi-band fluxes onto redshift.[^lsst-2009][^werner-2023] Filter coverage and imaging depth directly govern precision: adding the $y$ band and deeper 10-year co-added photometry in **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) improves quasar $z_{\rm phot}$ accuracy relative to **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) and extends quasar discovery to higher redshift, while combining broad and narrow optical bands (5 broad, 7 narrow in S-PLUS DR1) tightens `BPZ` redshift precision, especially for red galaxies.[^lsst-2009][^werner-2023]

Downstream cosmological pipelines propagate photometric redshift information through distinct mechanisms:
- **Red-sequence cluster finding:** **redMaPPer cluster finder** (`entities/redmapper`, candidate) derives photometric redshifts with low scatter and low catastrophic failure rates for optically selected galaxy clusters.[^rozo-2014]
- **Full-$P(z)$ geometrical peak finding:** `PzWav` builds galaxy density maps in redshift slices weighted by full `BPZ` $P(z)$ distributions and smooths them with a Difference-of-Gaussians (DoG) wavelet kernel at cluster scales ($0.5\ \mathrm{Mpc}$ and $1.4\ \mathrm{Mpc}$) without assuming a cluster luminosity function or red sequence.[^werner-2023]
- **Non-parametric Bayesian cluster membership:** Relative probabilities in redshift–distance–magnitude space are evaluated non-parametrically from cluster and field magnitude distributions and radial profiles, incorporating $z_p$ uncertainties via Bayesian inference to produce $P_{\rm mem}$ and unbiased richness $\lambda$.[^castignani-2016]
- **Tomographic weak-lensing calibration:** Wide-field cosmic shear analyses such as DECADE calibrate galaxy sample redshift distributions across tomographic bins using `SOMPZ` on multi-band coadded imaging.[^anbajagane-2025d]

## Key Points

- **Filter set and galaxy type dependence:** In S-PLUS DR1 ($z < 0.4$), 12-band `BPZ` photometric redshifts achieve a bias of $0.003$, precision $\delta_z/(1+z) = 0.026$, and $2.9\%$ outliers across all galaxies, improving to bias $= -0.001$, $\delta_z/(1+z) = 0.018$, and $0.5\%$ outliers for red galaxies (roughly one-third of the sample).[^werner-2023]
- **Cluster $z_{\rm phot}$ performance in SDSS DR8:** **redMaPPer cluster finder** (`entities/redmapper`, candidate) achieves nearly unbiased cluster redshifts ($\langle \Delta z \rangle \leq 0.005$), low scatter ($\sigma_z \approx 0.006\text{--}0.02$ depending on redshift), and a $\approx 1\%$ catastrophic failure rate, outperforming other published **SDSS** (`entities/sdss`, candidate) optical cluster catalogs in scatter and outlier rate.[^rozo-2014]
- **Membership purity and completeness under $z_{\rm phot}$ scatter:** For $\sigma_0 = 0.03$, galaxies brighter than $0.25\,L_\ast$ within $r_{200}$ across $z = 0.05\text{--}2.58$ attain median purity $(55^{+17}_{-15})\%$ and median completeness $(95^{+5}_{-10})\%$ (mean $\overline{\mathsf{p}} = 56\%$, $\overline{\mathsf{c}} = 93\%$), with the largest purity drops ($\Delta \mathsf{p} \simeq 20\%$ at most) occurring at $z \gtrsim 1.5$, faint magnitudes ($\sim 0.25\,L_\ast$), and cluster outskirts ($\sim r_{200}$).[^castignani-2016]
- **Robustness to inhomogeneous imaging:** Tomographic `SOMPZ` redshift calibration in DECADE remains robust across $5{,}412\,\mathrm{deg}^2$ of community DECam imaging with substantial spatial variations in seeing, exposure time, depth, and extinction, passing forty-six end-to-end catalog and survey-property split tests.[^anbajagane-2025d]
- **Astrometric complementarity for quasars:** For UV-excess ($z \le 2.2$) quasars, combining six-band LSST photometry with chromatic aberration astrometry raises the fraction achieving $\Delta z = \pm 0.1$ from $>80\%$ to $\sim 90\%$.[^lsst-2009]

## Measurement & Model Evolution

- **2025:** Tomographic `SOMPZ` photometric redshift calibration is applied to $107$ million `Metacalibration` galaxies across $5{,}412\,\mathrm{deg}^2$ of inhomogeneous DECam imaging in DECADE, delivering $S_8 = 0.791^{+0.027}_{-0.032}$ ($\Lambda$CDM) alone and $S_8 = 0.791 \pm 0.023$ ($2\text{--}3\%$ precision) when combined at the likelihood level with **DES Year 3** (`entities/des-y3`, candidate) over $\approx 10{,}000\,\mathrm{deg}^2$.[^anbajagane-2025d]
- **2023:** Twelve-band (5 broad, 7 narrow) `BPZ` photometric redshifts in S-PLUS DR1 achieve $\delta_z/(1+z) = 0.026$ ($0.018$ for red galaxies) at $z < 0.4$, enabling `PzWav` full-$P(z)$ density mapping to detect $4{,}499$ galaxy groups and clusters over $273\ \mathrm{deg}^2$ with $>80\%$ completeness and $>75\%$ purity for $M_{200} > 10^{14}\ M_\odot$.[^werner-2023]
- **2016:** A non-parametric Bayesian membership estimator incorporating photometric redshift uncertainties at $\sigma_0 = 0.03$ achieves $93\%$ mean completeness and $56\%$ mean purity across $1{,}208$ simulated *Euclid* deep-field halos spanning $z = 0.05\text{--}2.58$ and $10^{13.29}\text{--}10^{14.80}~M_\odot$, providing unbiased richness estimates $\lambda = \sum P_{\rm mem}$ up to high redshift.[^castignani-2016]
- **2014:** **SDSS** (`entities/sdss`, candidate) DR8 **redMaPPer cluster finder** (`entities/redmapper`, candidate) reaches $\langle \Delta z \rangle \leq 0.005$, $\sigma_z \approx 0.006\text{--}0.02$, and $\approx 1\%$ catastrophic failures for clusters at $z \le 0.35$, achieving the lowest photometric redshift scatter and outlier rate among earlier SDSS optical cluster catalogs *(subsequently complemented by non-red-sequence $P(z)$-weighted cluster finding in [werner-2023](../sources/werner-2023.md) and high-$z$ Bayesian membership assignment in [castignani-2016](../sources/castignani-2016.md))*.[^rozo-2014]
- **2009:** Six-band ($u,g,r,i,z,y$) LSST photometry is forecast to achieve $\Delta z = \pm 0.1$ for $>80\%$ of UV-excess ($z \le 2.2$) quasars ($\sim 90\%$ with chromatic aberration astrometry) and extend quasar discovery to $z \sim 7.5$, *superseding* the **SDSS** (`entities/sdss`, candidate) $i \sim 19$ benchmark ($60\%$ within $\Delta z = \pm 0.1$, $80\%$ within $\Delta z = \pm 0.3$, and $z \approx 6.4$ discovery limit).[^lsst-2009]

## Applications

- **Optical cluster detection and richness calibration:** Used by **redMaPPer cluster finder** (`entities/redmapper`, candidate) and `PzWav` to identify galaxy clusters and groups, compute **Optical richness estimator (lambda)** (`concepts/cluster-richness`, candidate), and constrain the **Mass-observable / richness-mass scaling relation P(lambda|M,z)** (`concepts/mass-richness-relation`, candidate) (e.g., $\sigma_{\ln M|\lambda} \approx 25\% \pm 5\%$ in SDSS DR8) for **Cosmology from galaxy cluster counts and mass calibration** (`concepts/cluster-cosmology`, candidate).[^rozo-2014][^castignani-2016][^werner-2023]
- **Cosmic shear tomography:** Tomographic redshift calibration (`SOMPZ`) enables Stage-III cosmic shear constraints on $S_8$ and $\Omega_{\rm m}$ across large sky areas ($\approx 5{,}412\text{--}10{,}000\,\mathrm{deg}^2$) that are consistent within $1\text{--}1.5\sigma$ with **Planck Collaboration / CMB** (`entities/planck`, candidate) 2018 results.[^anbajagane-2025d]
- **Wide-field AGN and high-redshift quasar censuses:** Six-band photometric redshifts, combined with proper motion limits, optical/UV variability, and **Chandra X-ray Observatory** (`entities/chandra`, candidate) / **XMM-Newton** (`entities/xmm-newton`, candidate) cross-correlations, are forecast to select $>10^7$ type 1 AGN (and potentially $>10^8$ total AGN) across $20{,}000\ \mathrm{deg}^2$ with **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate).[^lsst-2009]

## Related Concepts

- **Optical richness estimator (lambda)** (`concepts/cluster-richness`, candidate) — summed from photometric-redshift-based membership probabilities $\lambda = \sum P_{\rm mem}$ and evaluated against X-ray/SZ mass proxies.[^castignani-2016][^rozo-2014]
- **Mass-observable / richness-mass scaling relation P(lambda|M,z)** (`concepts/mass-richness-relation`, candidate) — relies on unbiased photometric richness and low cluster $z_{\rm phot}$ scatter for cluster cosmology.[^rozo-2014][^castignani-2016]
- **Line-of-sight projection effects (uncorrelated + correlated LSS)** (`concepts/projection-effects`, candidate) — line-of-sight interlopers that inflate richness when photometric redshift resolution is finite (see [projection-effects-biases-cluster-richness](../relationships/projection-effects-biases-cluster-richness.md)).[^rozo-2014][^castignani-2016]
- **Cosmology from galaxy cluster counts and mass calibration** (`concepts/cluster-cosmology`, candidate) — depends on photometric cluster completeness, purity, and richness calibration (see [multiwavelength-calibration-calibrates-cluster-cosmology](../relationships/multiwavelength-calibration-calibrates-cluster-cosmology.md)).[^rozo-2014][^castignani-2016][^werner-2023]
- **S_8 / sigma_8 cosmological tension across probes** (`concepts/s8-tension`, candidate) — tested by `SOMPZ`-calibrated cosmic shear in DECADE and **DES Year 3** (`entities/des-y3`, candidate) against **Planck Collaboration / CMB** (`entities/planck`, candidate) (see [des-y3-vs-hsc-y3](../relationships/des-y3-vs-hsc-y3.md)).[^anbajagane-2025d]
- **Joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) — benchmarks photometric cluster redshift accuracy, completeness, and richness-mass scatter against X-ray and SZ truth tables (see [multiwavelength-calibration-calibrates-redmapper](../relationships/multiwavelength-calibration-calibrates-redmapper.md)).[^rozo-2014][^werner-2023]

## Source History

- [anbajagane-2025d](../sources/anbajagane-2025d.md) — Applied `SOMPZ` tomographic redshift calibration to $107$ million galaxies across $5{,}412\,\mathrm{deg}^2$ of inhomogeneous DECam imaging in DECADE and combined with DES Y3.[^anbajagane-2025d]
- [werner-2023](../sources/werner-2023.md) — Measured 12-band `BPZ` photometric redshift precision in S-PLUS DR1 and applied full-$P(z)$-weighted `PzWav` cluster finding over $273\ \mathrm{deg}^2$.[^werner-2023]
- [castignani-2016](../sources/castignani-2016.md) — Formulated and mock-validated a non-parametric Bayesian method assigning cluster membership probabilities $P_{\rm mem}$ and richness $\lambda$ from photometric redshifts across $z = 0.05\text{--}2.58$.[^castignani-2016]
- [rozo-2014](../sources/rozo-2014.md) — Benchmarked SDSS DR8 redMaPPer cluster photometric redshift bias, scatter, and catastrophic outlier rate against X-ray/SZ catalogs and competing SDSS optical finders.[^rozo-2014]
- [lsst-2009](../sources/lsst-2009.md) — Forecast six-band LSST quasar photometric redshift precision, chromatic aberration astrometry gains, and AGN sample yields out to $z \sim 7.5$.[^lsst-2009]

[^anbajagane-2025d]: The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky. Anbajagane, D. 2025.
[^werner-2023]: S-PLUS DR1 galaxy clusters and groups catalogue using PzWav. Werner, S. V. 2023.
[^castignani-2016]: A new method to assign galaxy cluster membership using photometric redshifts. Castignani, G. 2016.
[^rozo-2014]: redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog. Rozo, E. 2014.
[^lsst-2009]: LSST Science Book, Version 2.0. LSST Science Collaboration. 2009.
