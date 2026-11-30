---
type: Source
title: "Measuring the Scatter of the Mass-Richness Relation in Galaxy Clusters in Photometric Imaging Surveys by Means of Their Correlation Function"
description: "Demonstrates and forecasts how the large-scale linear bias of the galaxy cluster correlation function can constrain the intrinsic scatter $\\sigma_{\\ln M}$ of the mass-richness relation in DES-like ($5,000\\ \\mathrm{deg}^2$) and LSST/Euclid-like ($20,000\\ \\mathrm{deg}^2$) photometric surveys."
tags: ["cluster-cosmology", "mass-richness-relation", "halo-bias", "author-selection"]
author_selection: true
aliases: ["2017ApJ...836....9C", "1512.01468"]
bibcode: "2017ApJ...836....9C"
arxiv: "1512.01468"
doi: "10.3847/1538-4357/836/1/9"
year: 2017
first_author: "Campa, Julia"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:17Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...836....9C"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...836....9C"
    title: "Measuring the Scatter of the Mass-Richness Relation in Galaxy Clusters in Photometric Imaging Surveys by Means of Their Correlation Function"
    author: "human:campa"
    last_modified: "2017-01-01T00:00:00Z"
---

# Campa (2017): Measuring the Scatter of the Mass-Richness Relation in Galaxy Clusters in Photometric Imaging Surveys by Means of Their Correlation Function

## Summary
Campa, Flaugher, & Estrada (2017) investigate whether the amplitude of the large-scale galaxy cluster correlation function—specifically the linear cluster bias $b(z)$—can constrain the intrinsic scatter $\sigma_{\ln M}$ of the cluster mass-richness relation in wide-area photometric imaging surveys.[^raw] Using the halo model combined with a Halo Occupation Distribution (HOD) framework, the authors test theoretical mass function and halo bias prescriptions from Sheth & Tormen (1999) and Tinker et al. (2008, 2010) against a $5,000\ \mathrm{deg}^2$ dark matter halo light-cone simulation (`DES_v1.02`, based on the Hubble Volume PO light cone) up to $z \sim 1.2$.[^raw]

Populating the simulated halos with richness $N$ via a log-normal mass-richness relation calibrated on MaxBCG ($N_{200}$), the authors perform a likelihood analysis across six redshift bins ($\Delta z = 0.2$) with richness cuts, both with and without Poisson noise and marginalization over mean scaling-relation priors.[^raw] They find that the clustering method performs best at low scatter ($\sigma_{\ln M} = 0.1$) when Poisson noise is included, but lacks sufficient accuracy and precision in a $5,000\ \mathrm{deg}^2$ DES-like volume to recover the expected DES redMaPPer scatter ($\sigma_{\ln M} \sim 0.18\text{--}0.3$).[^raw] For larger future surveys such as LSST ($20,000\ \mathrm{deg}^2$) and Euclid, higher richness thresholds well above the minimum halo mass limit will substantially improve precision, making cluster clustering a viable internal consistency check and complement to multi-wavelength cross-calibration.[^raw]

## Key Claims & Measurements
- In a $5,000\ \mathrm{deg}^2$ DES-like volume with constant intrinsic scatter (no Poisson noise) and fixed cosmology and mean scaling parameters, both Sheth & Tormen (1999) and Tinker et al. (2010) bias models agree at $\sigma_{\ln M}^{\mathrm{true}} = 0.4$, recovering $\sigma_{\ln M} = 0.399 \pm 0.031$ ($68\%$ C.L., $8\%$ precision).[^raw]
- Without Poisson noise at $\sigma_{\ln M}^{\mathrm{true}} = 0.2$, the Sheth & Tormen (1999) prescription recovers $\sigma_{\ln M} = 0.206 \pm 0.035$ ($68\%$ C.L.), whereas $\sigma_{\ln M}^{\mathrm{true}} = 0.1$ cannot be recovered in any case under constant-scatter-only modeling.[^raw]
- When Poisson noise is included in both simulations and the calibrated Sheth & Tormen (1999) model, $\sigma_{\ln M}^{\mathrm{true}} = 0.1$ is recovered with $\sigma_{\ln M} = 0.091 \pm 0.020$ ($68\%$ C.L., $18\%$ precision).[^raw]
- With Poisson noise at $\sigma_{\ln M}^{\mathrm{true}} = 0.2$, the bias in the recovered scatter exceeds the observational relevance threshold ($\sigma_{\ln M} - \sigma_{\ln M}^{\mathrm{true}} \ge 0.05$), which significantly biases recovered dark energy parameters.[^raw]
- Marginalizing over MaxBCG mass-richness priors ($\alpha_{M|N} = 1.06 \pm 0.08\ (\mathrm{stat}) \pm 0.23\ (\mathrm{sys})$, $B_{M|N} = 0.95 \pm 0.07\ (\mathrm{stat}) \pm 0.10\ (\mathrm{sys})$) for richness cut $N_{\mathrm{th}} \ge 7$ yields $\sigma_{\ln M} = 0.1 \pm 0.03$ ($68\%$ C.L., $30\%$ precision) when $\sigma_{\ln M}^{\mathrm{true}} = 0.1$.[^raw]
- The expected intrinsic scatter of the DES redMaPPer cluster catalog ($\sigma_{\ln M} \sim 0.18\text{--}0.3$) cannot be recovered with suitable accuracy and precision in a $5,000\ \mathrm{deg}^2$ survey using this technique.[^raw]
- For a $20,000\ \mathrm{deg}^2$ LSST-like survey using higher richness cuts ($N = 13, 15, 17, 19$), the precision on $\sigma_{\ln M}^{\mathrm{true}} = 0.2$ is forecast to double from $12\%$ to $6\%$, yielding $\sigma_{\ln M} = 0.2 \pm 0.012$.[^raw]

## Key Equations & Formalism
- Mean mass-richness scaling relation (fiducial MaxBCG form from Rozo et al. 2009):
  $$\frac{\langle M | N_{200} \rangle}{10^{14}} = \exp^{B_{M|N_{200}}} \left(\frac{N_{200}}{40}\right)^{\alpha_{M|N_{200}}}$$
  where $\alpha_{M|N} = 1.06 \pm 0.08\ (\mathrm{stat}) \pm 0.23\ (\mathrm{sys})$ and $B_{M|N} = 0.95 \pm 0.07\ (\mathrm{stat}) \pm 0.10\ (\mathrm{sys})$.[^raw]
- Large-scale galaxy cluster correlation function:
  $$\xi_{cc}(\bar{r}, z) = b^2(z)\,\xi_{mm}(\bar{r}, z)$$
  where $b(z)$ is the mean large-scale linear bias and $\xi_{mm}(\bar{r}, z)$ is the non-linear dark matter correlation function obtained via Fourier transform of the Halo-fit power spectrum $P_{NL}$.[^raw]
- Mean large-scale cluster bias:
  $$b(z) = \frac{1}{\bar{n}} \int d\ln M\, \frac{dn(M,z)}{d\ln M}\, \langle N | M \rangle\, b(M,z)$$
  where $dn(M,z)/d\ln M$ is the halo mass function, $\langle N | M \rangle$ is the mean HOD richness per halo, and $\bar{n}$ is the mean number density.[^raw]
- Halo mass function in terms of peak height $\nu \equiv \delta_c^2 / \sigma^2(M)$:
  $$\frac{dn}{dM} = \frac{\bar{\rho}_m}{M} f(\nu) \frac{d\nu}{dM}$$
  where $\delta_c = 1.686$ is the spherical-collapse critical density, $\sigma^2(M)$ is the matter density variance on mass scale $M$, and $f(\nu)$ is the multiplicity function.[^raw]
- Sheth & Tormen (1999) large-scale halo bias:
  $$b(\nu) = 1 + \frac{q\nu - 1}{\delta_c} + \frac{2p}{\delta_c(1 + (q\nu)^p)}$$
  with fiducial parameters $p = 0.3$ and $q = 0.707$ (re-fitted in this work to the simulated halo catalog).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\sigma_{\ln M}$ | Intrinsic log-normal scatter in cluster mass at fixed richness | dimensionless |
| $N_{200}$ | Optical richness (red-sequence galaxies $> 0.4 L_*$ within scaled aperture) | dimensionless |
| $M_{200}$ | Halo mass within radius $R_{200}$ at mean density $200\rho_c$ | $M_\odot$ (or $10^{14}\,M_\odot$ in scaling relation) |
| $\alpha_{M\|N}$, $B_{M\|N}$ | Slope and log-amplitude of the mean mass-richness relation | dimensionless |
| $\xi_{cc}(\bar{r}, z)$ | Three-dimensional galaxy cluster correlation function | dimensionless |
| $\xi_{mm}(\bar{r}, z)$ | Non-linear dark matter correlation function | dimensionless |
| $b(z)$, $b(M,z)$ | Mean large-scale cluster bias and linear halo bias | dimensionless |
| $dn/dM$ | Unconditional comoving halo mass function | $\mathrm{Mpc}^{-3}\,M_\odot^{-1}$ (comoving) |
| $\nu$ | Peak height $\delta_c^2 / \sigma^2(M)$ ($\delta_c = 1.686$) | dimensionless |
| $\sigma_8$ | RMS linear matter density fluctuation in $8\,h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $\Omega_m$ | Present-day cosmic matter density parameter | dimensionless |
| $\Delta z$ | Redshift bin width ($\Delta z = 0.2$ across 6 bins) | dimensionless |

## Data, Mocks & Tools Used
- **DES_v1.02** (`entities/des-v1-02`, candidate) — $5,000\ \mathrm{deg}^2$ halo mock light-cone catalog based on the Hubble Volume PO light-cone output, used to test halo mass function, halo bias, and simulated cluster catalogs.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Target $5,000\ \mathrm{deg}^2$ photometric survey volume and Science Verification Area (SVA) context for redMaPPer scatter expectations.[^raw]
- [MaxBCG](../entities/maxbcg.md) — Optical cluster catalog providing the fiducial weak-lensing-calibrated mass-richness relation parameters and priors.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical red-sequence cluster finder whose expected DES scatter ($\sigma_{\ln M} \sim 0.18\text{--}0.3$) serves as a benchmark.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future $20,000\ \mathrm{deg}^2$ survey used to forecast improved scatter constraints at higher richness cuts.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Ongoing $5,000\ \mathrm{deg}^2$ photometric imaging survey modeled by the mock light cone.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future $20,000\ \mathrm{deg}^2$ wide-area optical survey for which scatter precision forecasts are computed.[^raw]
- [Euclid](../entities/euclid.md) — Future wide-area photometric survey expected to reduce statistical errors on cluster clustering.[^raw]
- [redMaPPer](../entities/redmapper.md) — Matched-filter red-sequence cluster finder in DES.[^raw]
- [MaxBCG](../entities/maxbcg.md) — Optical cluster finder and catalog providing fiducial $M\text{--}N_{200}$ priors.[^raw]
- **Voronoi Tessellation (VT)** (`entities/vt`, candidate) — 2+1D photometric-redshift cluster finder applied in the DES footprint.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZE cluster catalog cross-matched with DES SVA optical clusters in prior calibration studies.[^raw]
- **DES_v1.02 / Hubble Volume Simulation** (`entities/des-v1-02`, candidate) — Dark matter halo light-cone mock used for abundance, bias, and likelihood validation.[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Motivation for calibrating mass-observable scatter to avoid dark energy parameter biases.[^raw]
- [Mass-observable / richness-mass scaling relation](../concepts/mass-richness-relation.md) — Log-normal $P(N|\ln M)$ parameterization and intrinsic scatter $\sigma_{\ln M}$.[^raw]
- [Optical richness estimator](../concepts/cluster-richness.md) — $N_{200}$ and red-sequence richness thresholds used to bin clusters.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — Sheth & Tormen (1999) and Tinker et al. (2008) mass functions compared against light-cone halo counts.[^raw]
- [1-halo + 2-halo + halo-matter correlation model](../concepts/halo-model.md) — Large-scale two-halo regime linking $\xi_{cc}$ to $b^2(z)\xi_{mm}$ via HOD weighting.[^raw]
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Comparison with SPT-SZ cross-matching and stacked weak lensing as complementary calibration paths.[^raw]
- [Stacked cluster weak lensing excess surface mass density](../concepts/weak-lensing-deltasigma.md) — Statistical weak lensing mass calibration used for MaxBCG priors and planned DES priors.[^raw]

## Limitations & Caveats
- **Theoretical model systematics:** Discrepancies between the Sheth & Tormen (1999) and Tinker et al. (2008, 2010) halo mass function and bias prescriptions (particularly when Tinker parameters are interpolated to $\Delta' = \Delta/\Omega_m(z)$ rather than directly calibrated on the mock) are a dominant systematic uncertainty.[^raw]
- **Minimum halo mass / observable threshold:** When the minimum halo mass of the simulation lies close to the richness threshold (especially with Poisson noise), model predictions become sensitive to integration limits and lose constraining power in a $5,000\ \mathrm{deg}^2$ volume.[^raw]
- **Neglected photometric redshift uncertainties:** Cluster redshift errors are ignored in the 3D correlation function $\xi_{cc}$, which in practice smear the acoustic peak and damp small-scale power, reducing the measured bias.[^raw]
- **Constant scatter assumption:** The intrinsic scatter $\sigma_{\ln M}$ is assumed constant across all six redshift bins ($\Delta z = 0.2$), neglecting potential redshift evolution $\sigma_{\ln M}(z)$.[^raw]
- **Fixed cosmology and simplified HOD:** Likelihood fits assume fixed $\Lambda$CDM parameters and a mass-only HOD without environmental dependence (assembly bias).[^raw]

## Key Figures
- `figure5.pdf` — Recovered intrinsic scatter $\sigma_{\ln M}$ and $68\%$ C.L. errors for constant scatter comparing theoretical halo bias models.[^raw]
- `figure6.pdf` — Recovered intrinsic scatter $\sigma_{\ln M}$ and $68\%$ C.L. errors across theoretical models for constant scatter.[^raw]
- `constraints_marginalization.pdf` — Scatter constraints obtained after marginalizing over the MaxBCG mass-richness relation parameter priors.[^raw]
- `figure1.pdf`, `figure2_new2.jpg`, `figure3.jpg`, `figure4.pdf`, `figure4a.pdf`, `figure4b.pdf`, `figure4c.pdf`, `figure4d.pdf`, `figure4dnewlines.pdf`, `figure7.pdf`, `figure7newline.pdf`, `figure8.pdf` — Additional figure files extracted in the raw directory.[^raw]

[^raw]: Campa, Julia (2017). "Measuring the Scatter of the Mass-Richness Relation in Galaxy Clusters in Photometric Imaging Surveys by Means of Their Correlation Function." 2017ApJ...836....9C.
