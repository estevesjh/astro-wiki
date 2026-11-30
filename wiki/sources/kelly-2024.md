---
type: Source
title: "Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters"
description: "Calibrates redMaPPer cluster miscentering and X-ray temperature-richness and luminosity-richness scaling relations for Dark Energy Survey Year 3 using archival Chandra and XMM-Newton observations."
tags: ["cluster-cosmology", "miscentering", "xray-scaling-relations", "author-selection"]
author_selection: true
aliases: ["Kelly2024", "2024MNRAS.533..572K", "2310.13207"]
bibcode: "2024MNRAS.533..572K"
arxiv: "2310.13207"
doi: "10.1093/mnras/stae1786"
year: 2024
first_author: "Kelly, P. M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:29:22Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024MNRAS.533..572K"
sources:
  - id: "raw"
    resource: "../../raw/2024MNRAS.533..572K"
    title: "Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters"
    author: "human:kelly"
    last_modified: "2024-01-01T00:00:00Z"
---

# Kelly (2024): Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters

## Summary

Kelly et al. (2024) present an archival X-ray calibration of the Dark Energy Survey Year 3 ([DES Y3](../entities/des-y3.md)) [redMaPPer](../entities/redmapper.md) cluster catalog (v6.4.22+2, 21,092 volume-limited clusters with $\lambda > 20$ over $0.2 < z < 0.65$ across $4,946\,\mathrm{deg}^2$).[^raw] Using [Chandra X-ray Observatory](../entities/chandra.md) data reduced with the MATCha pipeline and [XMM-Newton](../entities/xmm-newton.md) observations from the XMM Cluster Survey (XCS), the authors assemble 676 unique redMaPPer clusters with X-ray coverage, of which 243 have high signal-to-noise detections (239 with $\mathrm{SNR} > 9$ after flag cuts, including 82 with $\lambda < 40$).[^raw]

The study models the projected offset distribution $P(R_{\mathrm{mis}})$ between redMaPPer central galaxy positions and X-ray emission peaks using a two-component mixture of a well-centered Rayleigh core and a miscentered Gamma tail.[^raw] The authors find that $10$–$20\%$ of DES Y3 redMaPPer clusters are miscentered ($f_{\mathrm{cen}} = 0.81 \pm 0.05$, $f_{\mathrm{mis}} = 0.19 \pm 0.05$), with no statistically significant dependence on richness ($20 < \lambda < 40$ vs. $\lambda > 40$) or redshift ($0.2 < z < 0.4$ vs. $0.4 < z < 0.65$).[^raw] Visual inspection shows that $\sim 40\%$ of miscentered clusters lack the true central galaxy in the redMaPPer member catalog—primarily due to survey masking or nearby bright objects—while in half of miscentered cases the true central is among the other four central candidates identified by redMaPPer.[^raw]

In addition, the paper measures the X-ray temperature–richness ($T_{\mathrm{X}}$–$\lambda$) and luminosity–richness ($L_{\mathrm{X}}$–$\lambda$) scaling relations, including richness, redshift, and serendipitous-versus-targeted selection trends.[^raw] They measure a low intrinsic $T_{\mathrm{X}}$–$\lambda$ scatter of $0.21 \pm 0.01$ ($0.22 \pm 0.01$ for richness evaluated at the X-ray peak), implying a mass-given-richness scatter of $\sigma_{\ln M|\lambda} = 0.19 \pm 0.02_{\mathrm{stat}} \pm 0.09_{\mathrm{sys}}$.[^raw] Because the miscentering fraction is small and stable across richness, the authors conclude that miscentering alone is unlikely to explain the low-richness cosmological tension seen in DES Y1 cluster cosmology.[^raw]

## Key Claims & Measurements

- **Sample sizes:** 676 unique DES Y3 redMaPPer clusters ($0.2 < z < 0.65$, $\lambda > 20$) fall within archival Chandra and/or XMM-Newton footprints; 243 have high-SNR X-ray detections (239 with $\mathrm{SNR} > 9$ after flag cuts, of which 82 have $\lambda < 40$).[^raw]
- **Chandra subsamples:** Out of 415 DES Y3 clusters in archival Chandra data, 186 are detected; after $\mathrm{SNR} > 9$ and flag cuts, 113 remain for luminosity measurements (98 with $r_{2500}$ $T_{\mathrm{X}}$, 96 with $r_{500}$ $T_{\mathrm{X}}$), 313 enter the censored $L_{\mathrm{X}}$–$\lambda$ sample (including 183 undetected and 17 with $5 < \mathrm{SNR} < 9$), and 124 pass the centering cuts.[^raw]
- **XMM-Newton coverage:** 1,052 DES Y3 redMaPPer clusters fall within $13'$ of an XMM aimpoint passing exposure cuts (mean $>3\,\mathrm{ks}$, median $>1.5\,\mathrm{ks}$), matched against 36,710 extended sources in the XCS Master Source List.[^raw]
- **Well-centered fraction and miscentering scale:** $f_{\mathrm{cen}} = 0.81 \pm 0.05$ ($f_{\mathrm{mis}} = 0.19 \pm 0.05$), Gamma scale $\tau_{\mathrm{mis}} = 0.16 \pm 0.03$ in units of $R_\lambda$, and centered core scale $\sigma_{\mathrm{cen}} = (0.018 \pm 0.004)\,R_\lambda$.[^raw]
- **Richness and redshift stability of centering:** $f_{\mathrm{cen}}(\lambda \in [20, 45)) = 0.78 \pm 0.06$ versus $f_{\mathrm{cen}}(\lambda \ge 45) = 0.84 \pm 0.05$ (consistent within $< 1\sigma$), and no significant difference between $20 < \lambda < 40$ and $\lambda > 40$ or between $0.2 < z < 0.4$ and $0.4 < z < 0.65$.[^raw]
- **Causes of miscentering:** For $\sim 50\%$ of miscentered clusters, the true central is one of the other four redMaPPer central candidates; for $\sim 40\%$, the true central is not a redMaPPer member (mostly due to DES Y3 masking/coverage gaps, which account for $\sim 12\%$ of miscentered clusters, or nearby bright objects; 2 cases had AGN or star formation in the central galaxy).[^raw]
- **Temperature–richness ($T_{\mathrm{X}}$–$\lambda$) scatter and slope:** Intrinsic scatter $\sigma_{\ln T|\lambda} = 0.21 \pm 0.01$ ($\beta_T = 0.60 \pm 0.05$); using richness evaluated at the X-ray peak gives $0.22 \pm 0.01$, yielding an inferred mass-richness scatter of $\sigma_{\ln M|\lambda} = 0.19 \pm 0.02_{\mathrm{stat}} \pm 0.09_{\mathrm{sys}}$.[^raw]
- **Luminosity–richness ($L_{\mathrm{X}}$–$\lambda$) scaling:** Slope $\beta_L = 1.34 \pm 0.09$ with intrinsic scatter $\sigma_{\ln L|\lambda} = 0.42 \pm 0.04$.[^raw]
- **Serendipitous vs. targeted XMM $T_{\mathrm{X}}(r_{2500})$–$\lambda$ fits:** Serendipitous ($N=89$, median $\lambda=33$) gives $\alpha = 0.52 \pm 0.07$, $\beta = 1.32 \pm 0.05$, $\sigma = 0.18 \pm 0.03$; targeted ($N=71$, median $\lambda=105$) gives $\alpha = 0.45 \pm 0.05$, $\beta = 1.51 \pm 0.03$, $\sigma = 0.21 \pm 0.02$.[^raw]
- **Redshift and richness trends in scaling relations:** High-redshift clusters ($0.4 < z < 0.65$) show a mildly shallower $T_{\mathrm{X}}$–$\lambda$ and $L_{\mathrm{X}}$–$\lambda$ slope than low-redshift clusters ($0.2 < z < 0.4$), and low-richness clusters ($20 < \lambda < 40$) show marginally larger $T_{\mathrm{X}}$–$\lambda$ scatter.[^raw]

## Key Equations & Formalism

- **Two-component centering offset distribution:**
  $$P(R_{\mathrm{mis}}) = f_{\mathrm{cen}}\, P_{\mathrm{cen}}(R_{\mathrm{mis}}) + (1 - f_{\mathrm{cen}})\, P_{\mathrm{mis}}(R_{\mathrm{mis}})$$
  where $R_{\mathrm{mis}}$ is the 2D projected physical offset between the redMaPPer central galaxy and the X-ray peak, and $f_{\mathrm{cen}}$ is the well-centered fraction.[^raw]
- **Well-centered Rayleigh component and miscentered Gamma component:**
  $$P_{\mathrm{cen}}(R_{\mathrm{mis}}) = \frac{R_{\mathrm{mis}}}{\sigma_{\mathrm{cen}}^2} \exp\!\left(-\frac{R_{\mathrm{mis}}^2}{2\sigma_{\mathrm{cen}}^2}\right), \qquad P_{\mathrm{mis}}(x \mid \tau_{\mathrm{mis}}) = \frac{x}{\tau_{\mathrm{mis}}^2} \exp\!\left(-\frac{x}{\tau_{\mathrm{mis}}}\right)$$
  where $x \equiv R_{\mathrm{mis}} / R_\lambda$, $R_\lambda = 1.0\,h^{-1}\mathrm{Mpc}\,(\lambda/100)^{0.2}$, $\sigma_{\mathrm{cen}}$ is the core centering scatter, and $\tau_{\mathrm{mis}}$ is the dimensionless Gamma miscentering scale ($\langle R_{\mathrm{mis}} \rangle = 2\tau_{\mathrm{mis}}R_\lambda$).[^raw]
- **X-ray temperature–richness ($T_{\mathrm{X}}$–$\lambda$) scaling relation:**
  $$\ln\left(\frac{T_{\mathrm{X}}}{T_0}\right) = \alpha_T + \beta_T \ln\left(\frac{\lambda}{\lambda_0}\right) + \gamma_T \ln\left(\frac{1+z}{1+z_0}\right)$$
  with pivot richness $\lambda_0 = 40$, pivot redshift $z_0 = 0.35$, and intrinsic log-normal scatter $\sigma_{\ln T|\lambda}$.[^raw]
- **X-ray luminosity–richness ($L_{\mathrm{X}}$–$\lambda$) scaling relation:**
  $$\ln\left(\frac{L_{\mathrm{X}}}{L_0}\right) = \alpha_L + \beta_L \ln\left(\frac{\lambda}{\lambda_0}\right) + \gamma_L \ln\left(\frac{E(z)}{E(z_0)}\right)$$
  with $E(z) = \sqrt{\Omega_M(1+z)^3 + 1 - \Omega_M}$ ($\Omega_M = 0.3$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) and intrinsic scatter $\sigma_{\ln L|\lambda}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness from redMaPPer | dimensionless |
| $R_\lambda$ | redMaPPer cluster scale radius, $1.0\,h^{-1}\mathrm{Mpc}\,(\lambda/100)^{0.2}$ | $h^{-1}\mathrm{Mpc}$ |
| $R_{\mathrm{mis}}$ | 2D projected offset between redMaPPer center and X-ray peak | $h^{-1}\mathrm{Mpc}$ or kpc |
| $x$ | Normalized projected miscentering offset, $R_{\mathrm{mis}}/R_\lambda$ | dimensionless |
| $f_{\mathrm{cen}}$ | Fraction of well-centered clusters ($1 - f_{\mathrm{mis}}$) | dimensionless |
| $\tau_{\mathrm{mis}}$ | Gamma-distribution miscentering scale in units of $R_\lambda$ | dimensionless |
| $\sigma_{\mathrm{cen}}$ | 2D Gaussian core scale for well-centered clusters | $R_\lambda$ or kpc |
| $T_{\mathrm{X}}$ | X-ray intracluster gas temperature (within $r_{2500}$ or $r_{500}$) | keV |
| $L_{\mathrm{X}}$ | X-ray cluster luminosity | $\mathrm{erg\,s^{-1}}$ |
| $\sigma_{\ln T|\lambda}$ | Intrinsic log-normal scatter in $T_{\mathrm{X}}$ at fixed $\lambda$ | dimensionless |
| $\sigma_{\ln M|\lambda}$ | Inferred intrinsic log-normal scatter in halo mass at fixed $\lambda$ | dimensionless |
| $E(z)$ | Dimensionless Hubble parameter, $H(z)/H_0$ | dimensionless |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — Y3A2 Gold 2.2.1 optical photometry ($4,946\,\mathrm{deg}^2$, 388 million objects in $g, r, i, z$) providing the parent imaging and cluster catalog.[^raw]
- [redMaPPer](../entities/redmapper.md) — v6.4.22+2 volume-limited cluster catalog ($\lambda > 20$, $0.2 < z < 0.65$, 21,092 clusters) providing cluster positions, redshifts, richnesses, and central candidates.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival X-ray observations for 415 DES Y3 clusters reduced with MATCha, CIAO v4.10, CALDB v4.8.1, HEASOFT v6.24, and XSPEC (`wabs*mekal`).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Public archival observations (as of April 2019) reduced via XMM-SAS v14.0.0 and XCS (`xapa`) for 1,052 DES Y3 clusters.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Optical imaging survey providing the cluster sample and Y1/Y3 cosmology context.
- [DES Year 3](../entities/des-y3.md) — Primary 3-year optical dataset ($4,946\,\mathrm{deg}^2$) analyzed in this work.
- [DES Year 1](../entities/des-y1.md) — Earlier $1,786\,\mathrm{deg}^2$ dataset used as baseline for centering and cluster cosmology comparison.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Prior optical survey used for redMaPPer calibration and $L_{\mathrm{X}}$–$T_{\mathrm{X}}$ priors in MATCha.
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical red-sequence cluster finder whose centering and richness scaling are calibrated.
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival X-ray observatory providing high-resolution centroids, temperatures, and luminosities.
- [XMM-Newton](../entities/xmm-newton.md) — Archival X-ray observatory providing XCS serendipitous and targeted cluster measurements.
- [Planck Collaboration / CMB](../entities/planck.md) — Referenced via a high-redshift Planck cluster field containing an undetected serendipitous DES cluster.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide-field optical survey discussed for next-generation cluster cosmology.
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — All-sky X-ray survey highlighted for future high-statistics selection and centering studies.

## Concepts Covered

- [Cluster miscentering](../concepts/miscentering.md) — Primary subject: calibrates $P(R_{\mathrm{mis}})$, $f_{\mathrm{cen}}$, $\tau_{\mathrm{mis}}$, and physical causes of miscentering in DES Y3 redMaPPer.
- [Mass-richness scaling relation](../concepts/mass-richness-relation.md) — Measures $T_{\mathrm{X}}$–$\lambda$ and $L_{\mathrm{X}}$–$\lambda$ relations and derives $\sigma_{\ln M|\lambda}$.
- [Multiwavelength mass calibration](../concepts/multiwavelength-calibration.md) — Uses archival Chandra and XMM-Newton X-ray observables to calibrate optical cluster selection and richness.
- [Cluster richness](../concepts/cluster-richness.md) — Evaluates $\lambda$ scatter, richness bias induced by miscentering, and richness-bin stability.
- [Optical cluster selection bias](../concepts/optical-selection-bias.md) — Investigates whether miscentering or low-richness scatter/contamination drives DES Y1 cluster cosmology systematics.
- [Cluster percolation](../concepts/percolation.md) — Addresses mispercolation cases identified during Chandra visual post-processing.
- [Cluster cosmology](../concepts/cluster-cosmology.md) — Motivates centering priors and low-richness systematics control for DES Y3 and LSST.

## Limitations & Caveats

- **Incompleteness of archival X-ray data:** Archival Chandra and XMM-Newton observations are biased toward previously known X-ray-bright targets, and serendipitous detections are biased toward more luminous clusters at fixed richness.[^raw]
- **Insufficient depth for undetected clusters:** For nearly all undetected serendipitous clusters (save one $\lambda=30$, $z=0.48$ cluster in a deep Planck cluster field), the archival X-ray exposure is too shallow to determine whether they are genuinely X-ray underluminous or to constrain low-richness redMaPPer purity.[^raw]
- **Survey masking and coverage gaps:** Roughly $12\%$ of miscentered clusters in DES Y3 result from footprint gaps or masking around bright stars, which will be mitigated in DES Y6.[^raw]
- **Systematic uncertainty on $\sigma_{\ln M|\lambda}$:** The inferred mass-richness scatter ($\sigma_{\ln M|\lambda} = 0.19 \pm 0.02_{\mathrm{stat}} \pm 0.09_{\mathrm{sys}}$) carries a large systematic error dominated by external uncertainties in the $M$–$T_{\mathrm{X}}$ scatter and the richness–temperature correlation coefficient.[^raw]

## Key Figures

- `403_13462_DES_Y3_size_6x6-with_contour.png` — Six-arcminute DES Y3 optical cutout with Chandra X-ray surface brightness contours illustrating a miscentered cluster.[^raw]
- `559_13517_DES_Y3_size_6x6-with_contour.png` — Six-arcminute DES Y3 optical cutout with X-ray contours for a cluster centering comparison.[^raw]
- `joint_centering_fit.png` — Joint Chandra + XMM-Newton centering offset distribution fit.[^raw]
- `joint_miscentered_fit.png` — Joint fit to the miscentered component of the offset distribution.[^raw]
- `joint_no_cuts.png` — Joint centering offset distribution prior to sample selection cuts.[^raw]
- `full_chandra_xmm_cornerplot.png` — MCMC posterior corner plot for the centering parameters across the combined Chandra and XMM-Newton sample.[^raw]
- `higherrichnessbinbig.png` — Centering offset distribution and model fit for the higher-richness subsample.[^raw]
- `XMMbig.png` — Projected centering offset distribution for XMM-Newton clusters.[^raw]
- `DESY3_lambda_shift_peakoffset.png` — Richness shift induced by miscentering as a function of X-ray peak offset.[^raw]
- `S_T_big.png` — $T_{\mathrm{X}}(r_{2500})$–$\lambda$ scaling relation for XMM-Newton clusters split into serendipitous (red) and targeted (black/blue) subsamples.[^raw]
- `ChandraTbig.png` — $T_{\mathrm{X}}$–$\lambda$ scaling relation for the Chandra cluster sample.[^raw]
- `Tvlambdabig.png` — Overall temperature–richness ($T_{\mathrm{X}}$–$\lambda$) scaling relation.[^raw]
- `Tredshift.png` — X-ray temperature $T_{\mathrm{X}}$ versus cluster redshift $z$ across richness bins.[^raw]
- `Lupperbig.png` — X-ray luminosity–richness ($L_{\mathrm{X}}$–$\lambda$) relation including upper limits for undetected clusters.[^raw]
- `Lupperredshiftbig.png` — X-ray luminosity $L_{\mathrm{X}}$ and upper limits as a function of cluster redshift.[^raw]

[^raw]: Kelly, P. M. (2024). "Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters." 2024MNRAS.533..572K.
