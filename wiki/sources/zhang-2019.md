---
type: Source
title: "Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues"
description: "Empirical calibration of redMaPPer cluster centering performance in DES Y1 and SDSS using archival Chandra and XMM-Newton X-ray observations, quantifying the well-centered fraction, Gamma-distributed miscentering offsets, and richness underestimation."
tags: ["cluster-cosmology", "miscentering", "xray-calibration", "author-selection"]
author_selection: true
aliases: ["Zhang2019", "2019MNRAS.487.2578Z", "1901.07119"]
bibcode: "2019MNRAS.487.2578Z"
arxiv: "1901.07119"
doi: "10.1093/mnras/stz1361"
year: 2019
first_author: "Zhang, Y."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:27:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.487.2578Z"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.487.2578Z"
    title: "Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues"
    author: "human:zhang"
    last_modified: "2019-01-01T00:00:00Z"
---

# Zhang (2019): Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues

## Summary
Optical cluster finders such as `redMaPPer` identify galaxy cluster centers by selecting the most probable central galaxy based on luminosity, color, and local galaxy over-density, but astrophysical mergers, recent star formation in the central galaxy, or projected interlopers can cause the algorithm to misidentify a satellite or foreground galaxy as the center.[^raw] Miscentering smooths the inner dark matter density profile and suppresses the stacked weak-lensing excess surface mass density $\Delta\Sigma(R)$ on small scales while also shifting the richness aperture off-center, biasing both mass calibration and richness-based abundance functions.[^raw]

Using 211 high signal-to-noise ($\mathrm{S/N} > 6.5$ within $500\,\mathrm{kpc}$) archival **Chandra** X-ray detections—144 in **SDSS** DR8 ($0.1 < z < 0.35$) and 67 in **DES Y1** ($0.2 < z < 0.7$)—alongside **XMM-Newton** archival observations for validation, Zhang et al. (2019) adopt X-ray emission peaks as fiducial halo centers to model the normalized projected offset $x = R_{\rm offset} / R_\lambda$.[^raw] The authors model the offset distribution as a two-component mixture of a peaked exponential distribution for well-centered clusters and a shape-2 Gamma distribution for miscentered clusters, finding that $\sim 75 \pm 8\%$ of `redMaPPer` clusters are well centered and that the remaining miscentered population exhibits a characteristic scale $\tau \approx 0.18\,R_\lambda$.[^raw]

In addition to calibrating the centering offset distribution, the paper quantifies the systematic underestimation of `redMaPPer` richness $\lambda$ caused by off-center aperture placement and compares overlapping `redMaPPer` centers between DES Y1 and SDSS.[^raw] Together, these calibrations provide the official miscentering priors and richness corrections required for DES Y1 weak-lensing mass calibration and cluster cosmology analyses, assuming a flat $\Lambda$CDM cosmology with $h = 0.7$ and $\Omega_m = 0.3$.[^raw]

## Key Claims & Measurements
- **Well-centered fraction and offset scale:** Approximately $75 \pm 8\%$ of `redMaPPer` clusters are well centered ($\rho \sim 0.70$ in the Chandra DES and SDSS fits), with miscentered offsets following a Gamma distribution of shape parameter $2$ and characteristic scale $\tau \approx 0.18\,R_\lambda$.[^raw]
- **DES vs. SDSS internal center consistency:** Among 145 matched clusters ($0.2 < z < 0.35$, $|\Delta z| < 0.05$, separation $< 1\,R_\lambda$) in the DES Y1 ($\lambda > 20$) and SDSS ($\lambda > 5$) overlap, $77\%$ have centers agreeing within $0.05\,R_\lambda$ ($\sim 50\,\mathrm{kpc}$ at $\lambda = 20$), while $23\%$ form an extended tail up to $1\,R_\lambda$, implying a miscentered fraction $\ge 0.115$ in at least one catalog.[^raw]
- **DES–SDSS richness scaling:** Overlapping clusters follow an average richness relation of $\lambda_{\rm DES} = (0.88 \pm 0.03)\times\lambda_{\rm SDSS} + (3.28 \pm 1.20)$, with no significant richness dependence in centering consistency ($34/41$ consistently centered at $\lambda > 40$ vs. $77/101$ at $\lambda < 40$).[^raw]
- **Model selection via Bayesian DIC:** On the Chandra SDSS sample, the nominal exponential-plus-Gamma mixture is favored over alternative parameterizations, outperforming a Rayleigh miscentering kernel ($\Delta\mathrm{DIC} = 4.4$), a Cauchy miscentering kernel ($\Delta\mathrm{DIC} = 14.2$), and a Gaussian well-centered kernel ($\Delta\mathrm{DIC} = 19.0$), while a 4-parameter Full Gamma extension yields $\Delta\mathrm{DIC} = 1.85$.[^raw]
- **Richness underestimation from miscentering:** Fitting the fractional richness loss $\lambda_{\rm obs} / \lambda_{\rm true} = 1 - A_\lambda x^{\beta_\lambda}$ to Chandra/XMM data gives $A_\lambda \approx 0.25\text{--}0.30$ and $\beta_\lambda \approx 1.0$, corresponding to an average richness underestimation of $\sim 5\text{--}10\%$ for miscentered clusters (and $\sim 15\%$ at $R_{\rm mis} \approx 0.5\,R_\lambda$).[^raw]

## Key Equations & Formalism
- **Two-component X-ray–`redMaPPer` offset mixture model:**
  $$P(x \mid \rho, \sigma, \tau) = \rho \, P_\mathrm{cent}(x \mid \sigma) + (1-\rho)\, P_\mathrm{miscent}(x \mid \tau)$$
  $$P_\mathrm{cent}(x \mid \sigma) = \frac{1}{\sigma} \exp\left(-\frac{x}{\sigma}\right), \qquad P_\mathrm{miscent}(x \mid \tau) = \frac{x}{\tau^2} \exp\left(-\frac{x}{\tau}\right)$$
  where $x = r_\mathrm{offset} / R_\lambda$ is the projected offset normalized by the cluster richness radius $R_\lambda = (\lambda/100)^{0.2}\,h^{-1}\mathrm{Mpc}$, $\rho$ is the well-centered fraction, $\sigma$ is the scale of small gas–galaxy/centroiding offsets, and $\tau$ is the Gamma scale parameter of miscentered offsets.[^raw]
- **Azimuthally averaged miscentered surface mass density:**
  $$\Sigma_{\rm mis}(R) = \int_0^\infty dR_{\rm mis} \, \frac{R_{\rm mis}}{\sigma_{\rm mis}^2} e^{-R_{\rm mis}/\sigma_{\rm mis}} \, \frac{1}{\pi} \int_0^\pi d\theta \, \Sigma_{\rm 1h}\left(\sqrt{R^2 + R_{\rm mis}^2 + 2 R R_{\rm mis}\cos\theta}\right)$$
  where $\Sigma_{\rm 1h}$ is the 1-halo surface mass density profile and $\sigma_{\rm mis} = \tau R_\lambda$.[^raw]
- **Stacked excess surface mass density ($\Delta\Sigma$) with miscentering:**
  $$\Delta\Sigma_{\rm total}(R) = (1 - f_{\rm mis})\,\Delta\Sigma_{\rm cen}(R) + f_{\rm mis}\,\Delta\Sigma_{\rm mis}(R)$$
  where $f_{\rm mis} = 1 - \rho$ is the miscentered fraction and $\Delta\Sigma(R) \equiv \bar{\Sigma}(<R) - \Sigma_{\rm total}(R)$.[^raw]
- **Richness bias model for miscentered clusters:**
  $$\frac{\lambda_{\rm obs}}{\lambda_{\rm true}} = 1 - A_\lambda \, x^{\beta_\lambda}$$
  where $\lambda_{\rm obs}$ and $\lambda_{\rm true}$ are the observed and centered richnesses, $x = R_{\rm mis}/R_\lambda$, $A_\lambda \approx 0.25\text{--}0.30$, and $\beta_\lambda \approx 1.0$.[^raw]
- **Bayesian Deviance Information Criterion (DIC) for model comparison:**
  $$\mathrm{DIC} = -2\,\overline{\log p(\{x_i\}\mid\theta)} + 2\,\log p(\{x_i\}\mid\bar{\theta})$$
  where the first term averages the log-likelihood over the posterior parameter samples $\theta$ and the second evaluates it at the best-fitting parameters $\bar{\theta}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness | dimensionless ($\lambda \ge 20$ primary cut) |
| $R_\lambda$ | `redMaPPer` cluster radius, $(\lambda/100)^{0.2}$ | $h^{-1}\mathrm{Mpc}$ |
| $x$ | Normalized projected center offset, $r_{\rm offset}/R_\lambda$ | dimensionless |
| $R_{\rm mis}$ | 2D projected physical miscentering offset | $h^{-1}\mathrm{Mpc}$ or $\mathrm{kpc}$ |
| $\rho$ ($f_{\rm cen}$) | Fraction of well-centered clusters | dimensionless ($0 \le \rho \le 1$) |
| $f_{\rm mis}$ | Fraction of miscentered clusters, $1 - \rho$ | dimensionless |
| $\sigma$ | Exponential scale of well-centered X-ray–BCG offsets | $R_\lambda$ units |
| $\tau$ ($\tau_{\rm mis}$) | Gamma scale parameter of miscentered offsets | $R_\lambda$ units |
| $\Delta\Sigma(R)$ | Excess surface mass density profile | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $A_\lambda, \beta_\lambda$ | Amplitude and power-law index of miscentering richness bias | dimensionless |
| $h, \Omega_m$ | Dimensionless Hubble parameter and matter density | $h = 0.7$, $\Omega_m = 0.3$ (flat $\Lambda$CDM) |

## Data, Mocks & Tools Used
- [Dark Energy Survey Year 1](../entities/des-y1.md) — `redMaPPer` DES-Y1-6.4.17 volume-limited catalog ($\lambda \ge 20$, $0.2 < z < 0.7$) built from the DES Y1 gold catalog.[^raw]
- [Sloan Digital Sky Survey](../entities/sdss.md) — `redMaPPer` SDSS v6.3.1 catalog ($0.1 < z < 0.35$) derived from SDSS DR8 photometric data.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival X-ray observations processed with the MATCha pipeline (144 SDSS and 67 DES Y1 clusters with $\mathrm{S/N} > 6.5$ within $500\,\mathrm{kpc}$) to define fiducial X-ray peak centers.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Archival X-ray cluster detections (including XCS) used to independently validate the Chandra-derived centering constraints.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finding algorithm whose central galaxy selection and richness estimates are calibrated.[^raw]
- **Aardvark simulations** (`entities/aardvark`, candidate) — Cosmological $N$-body mock catalog compared against the DES Y1 X-ray centering offset distribution.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary optical imaging survey program.
- [DES Year 1](../entities/des-y1.md) — First-year DES cluster catalog calibrated in this study.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Independent optical survey used for comparison and joint Chandra calibration.
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory providing high-resolution X-ray peaks.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory used for independent validation of centering models.
- [redMaPPer cluster finder](../entities/redmapper.md) — Target optical cluster finder under calibration.
- **Aardvark simulations** (`entities/aardvark`, candidate) — Mock catalog used for simulation comparison of centering offsets.

## Concepts Covered
- [Cluster miscentering offset](../concepts/miscentering.md) — Core subject: two-component mixture modeling of $P(R_{\rm mis})$ and $f_{\rm cen}$.
- [Optical richness estimator ($\lambda$)](../concepts/cluster-richness.md) — Characterization of richness underestimation $\lambda_{\rm obs}/\lambda_{\rm true}$ due to off-center apertures.
- [Stacked cluster weak lensing excess surface mass density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — Forward-modeling formalism for miscentering convolution on $\Sigma(R)$ and $\Delta\Sigma(R)$.
- [Cluster cosmology](../concepts/cluster-cosmology.md) — Cosmological motivation and calibration inputs for DES Y1 cluster abundance and lensing analyses.
- [Cluster finder percolation](../concepts/percolation.md) — Identification and handling of "mis-percolation" cases in spatially close cluster pairs.
- [Halo model](../concepts/halo-model.md) — 1-halo surface mass density convolution with the miscentering offset kernel.

## Limitations & Caveats
- **Richness distribution of X-ray matches:** Archival Chandra-matched clusters have systematically higher richnesses than the general `redMaPPer` $\lambda \ge 20$ population, though no significant richness dependence in centering consistency is detected across $\lambda$ bins.[^raw]
- **Initial search aperture and pipeline differences:** One SDSS cluster with a $1.82\,\mathrm{Mpc}$ ($1.40\,R_\lambda$) offset was missed by the initial $500\,\mathrm{kpc}$ X-ray centroid search ($<1\%$ of the SDSS sample and excluded from further analysis), while DES Y1 X-ray peaks were initially searched within $500\,\mathrm{kpc}$ of `redMaPPer` centers due to MATCha pipeline refactoring.[^raw]
- **X-ray peak vs. dark matter center:** Even for correctly centered `redMaPPer` clusters, small offsets (tens of $\mathrm{kpc}$) remain between X-ray peaks and central galaxies due to gas–galaxy dynamical relaxation differences and X-ray peak localization uncertainties (e.g., from $50\,\mathrm{kpc}$ Gaussian smoothing and point-source subtraction).[^raw]
- **Unresolved DES vs. SDSS miscentering attribution:** In the DES–SDSS overlap comparison, the $23\%$ tail of inconsistent centers indicates miscentering in at least one catalog ($\ge 11.5\%$), but insufficient overlapping X-ray data prevents determining which catalog has the higher well-centered fraction from optical matching alone.[^raw]

## Key Figures
- `y1_des_sdss_offset_dist_combined_v2.png` — Scaled offset distribution between SDSS and DES `redMaPPer` centers for matched overlap clusters, split by $\lambda > 40$ and $\lambda < 40$.[^raw]
- `z_mass_chandra.png` — Normalized redshift and richness distributions of the SDSS and DES `redMaPPer` clusters matched to archival Chandra observations.[^raw]
- `xrayoffset.png` — Scaled offset distribution ($r_{\rm offset}/R_\lambda$) between `redMaPPer` centers and Chandra X-ray emission peaks for SDSS and DES, with best-fit well-centered and miscentered components.[^raw]
- `em_centering.png` — Posterior constraints on centering offset parameters ($\rho$, $\sigma$, $\tau$) for the Chandra DES and SDSS `redMaPPer` samples.[^raw]
- `em.png` — Expectation-Maximization decomposition of the observed offset distribution into well-centered and miscentered components.[^raw]
- `lambda_fit.png` — Measured fractional richness reduction $\lambda_{\rm obs}/\lambda_{\rm true}$ as a function of normalized miscentering offset $R_{\rm mis}/R_\lambda$.[^raw]
- `xcs_chandra.png` — Comparison of measured offset distributions between the Chandra and XMM-Newton (XCS) samples.[^raw]
- `Centering-Aardvark.pdf` — Comparison of the centering offset distribution between the DES Y1 X-ray sample and the Aardvark mock catalog.[^raw]
- `des_xmm.png` — DES `redMaPPer` centering offset distribution measured with XMM-Newton observations.[^raw]
- `des_xmm_mcmc.png` — MCMC parameter constraints on the DES `redMaPPer` centering model from XMM-Newton data.[^raw]
- `sdss_xmm.png` — SDSS `redMaPPer` centering offset distribution measured with XMM-Newton observations.[^raw]
- `sdss_xmm_mcmc.png` — MCMC parameter constraints on the SDSS `redMaPPer` centering model from XMM-Newton data.[^raw]
- `M_c.png` — Diagnostic plot related to mass/centering calibration.[^raw]
- `PP_check.png` — Posterior predictive check of the centering offset model.[^raw]
- `xray_lambdas.pdf` — Richness distribution/comparison of the X-ray matched `redMaPPer` clusters.[^raw]

[^raw]: Zhang, Y. (2019). "Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues." 2019MNRAS.487.2578Z.
