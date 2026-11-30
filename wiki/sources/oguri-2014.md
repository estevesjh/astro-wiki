---
type: Source
title: "A cluster finding algorithm based on the multiband identification of red sequence galaxies"
description: "Presents the CAMIRA optical cluster-finding algorithm using calibrated stellar population synthesis models, constructs a 71,743-cluster catalogue from SDSS DR8 ($0.1 < z < 0.6$), and calibrates its mass-richness relation via CFHTLenS stacked weak lensing."
tags: ["cluster-cosmology", "cluster-finding", "weak-lensing"]
aliases: ["2014MNRAS.444..147O", "1407.4693"]
bibcode: "2014MNRAS.444..147O"
arxiv: "1407.4693"
doi: "10.1093/mnras/stu1446"
year: 2014
first_author: "Oguri, Masamune"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:13Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.444..147O"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.444..147O"
    title: "A cluster finding algorithm based on the multiband identification of red sequence galaxies"
    author: "human:oguri"
    last_modified: "2014-01-01T00:00:00Z"
---

# Oguri (2014): A cluster finding algorithm based on the multiband identification of red sequence galaxies

## Summary

This paper introduces [CAMIRA](../entities/camira.md) (Cluster finding algorithm based on Multi-band Identification of Red-sequence gAlaxies), an optical cluster-finding algorithm designed to work with an arbitrary set of photometric bandpass filters.[^raw] The method models red-sequence galaxy colours and stellar masses using the Bruzual & Charlot (2003) stellar population synthesis (SPS) model with a Salpeter initial mass function, and calibrates residual magnitude offsets and scatters empirically against spectroscopic red-sequence galaxies.[^raw] Each galaxy is assigned a smooth "number" parameter based on its $\chi^2$ fit to the calibrated SPS model, weighted by a stellar-mass filter and a compensated spatial filter that subtracts the local non-uniform background, while explicitly correcting for survey masking.[^raw]

Applying [CAMIRA](../entities/camira.md) to $\sim 11960~\mathrm{deg}^2$ of [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release 8 (DR8) imaging—calibrated with spectroscopic galaxies from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) and [BOSS](../entities/boss.md)—produces a catalogue of $71743$ galaxy clusters over $0.1 < z < 0.6$ with completeness-corrected richness $\hat{N}_{\rm cor} > 20$.[^raw] Cross-matching with external cluster catalogues demonstrates low photometric redshift bias and scatter, as well as tight correlations between $\hat{N}_{\rm cor}$ and X-ray luminosities and temperatures comparable to [redMaPPer](../entities/redmapper.md).[^raw]

Finally, the paper calibrates the [Mass-Richness Relation](../concepts/mass-richness-relation.md) using stacked weak lensing measurements from the overlapping $\sim 120~\mathrm{deg}^2$ of the [CFHTLenS](../entities/cfhtlens.md) shear catalogue across 8 richness and redshift bins.[^raw] Significant stacked lensing signals are detected in all 8 subsamples, showing that $\hat{N}_{\rm cor} > 20$ corresponds to a cluster virial mass limit of $M_{\rm vir} \gtrsim 1 \times 10^{14}\,h^{-1}\,M_\odot$, constraining [Miscentering](../concepts/miscentering.md) ($f_{\rm cen}$), and confirming that the observed cluster abundance agrees with theoretical expectations from the [Halo Mass Function](../concepts/halo-mass-function.md).[^raw]

## Key Claims & Measurements

- **SDSS DR8 cluster catalogue:** Identifies $71743$ clusters across $\sim 11960~\mathrm{deg}^2$ in $0.1 < z < 0.6$ with completeness-corrected richness $\hat{N}_{\rm cor} > 20$ (assuming flat $\Lambda$CDM with $\Omega_M = 0.28$, $h = 0.7$, $\Omega_b = 0.042$, $n_s = 0.96$, $\sigma_8 = 0.8$).[^raw]
- **SPS red-sequence parameters:** Uses a single instantaneous burst at formation redshift $z_f = 3$ with no dust extinction, metallicity tilt $a_Z = 0.15$, normalization $\log Z_{11} = -2$, intrinsic metallicity scatter $\sigma_{\log Z} = 0.14$, and stellar mass fitting bounds $9.5 < \log(M_{*,{\rm in}}/M_\odot) < 13.5$.[^raw]
- **Filter and mask choices:** Adopts stellar mass filter bounds $M_{\rm l} = 10^{10.2}\,M_\odot$ and $M_{\rm h} = 10^{13}\,M_\odot$, compensated spatial filter index $n = 4$ with physical scale radius $R_0 = 0.8\,h^{-1}\,{\rm Mpc}$, mask radius $\theta_{\rm mask} = 1'$, and minimum unmasked fractions $f_{\rm mask,c} \ge 0.6$ and $f_{\rm mask,b} \ge 0.2$.[^raw]
- **Stacked weak lensing mass-richness relation:** Using [CFHTLenS](../entities/cfhtlens.md) ($\sim 120~\mathrm{deg}^2$ overlap) across 8 bins in $\hat{N}_{\rm cor} \in [20, 90]$ and $z_{\rm cl}$, fits to $\log(\langle M_{\rm vir}\rangle / h^{-1}M_\odot) = a_M \log(\langle \hat{N}_{\rm cor}\rangle / 30) + b_M$ yield $a_M = 1.44 \pm 0.27$, $b_M = 14.30 \pm 0.05$ for $0.1 < z_{\rm cl} < 0.3$ and $a_M = 2.10 \pm 0.39$, $b_M = 14.20 \pm 0.06$ for $0.4 < z_{\rm cl} < 0.6$.[^raw]
- **Mass threshold:** The richness cut $\hat{N}_{\rm cor} > 20$ corresponds to a cluster virial mass limit of $M_{\rm vir} \gtrsim 1 \times 10^{14}\,h^{-1}\,M_\odot$ over $0.1 < z_{\rm cl} < 0.6$.[^raw]
- **Miscentring constraints:** Low-redshift ($0.1 < z_{\rm cl} < 0.3$) clusters are largely consistent with no miscentring ($f_{\rm cen} = 0.77^{+0.23}_{-0.25}$, $0.83^{+0.17}_{-0.26}$, $0.49^{+0.24}_{-0.19}$, $0.99^{+0.01}_{-0.29}$ across increasing richness bins), whereas high-redshift ($0.4 < z_{\rm cl} < 0.6$) clusters show significant miscentring ($f_{\rm cen} = 0.39^{+0.21}_{-0.12}$, $0.47^{+0.21}_{-0.17}$, $0.55^{+0.27}_{-0.20}$, $0.33^{+0.28}_{-0.18}$).[^raw]

## Key Equations & Formalism

- **Red-sequence SPS likelihood:**
  $$\chi^2 = \sum_{i=1}^{N_{\rm fil}} \frac{(m_{i,{\rm obs}} - m_{i,{\rm SPS}} - \delta m_{i,{\rm resi}})^2}{\sigma_{m_{i,{\rm obs}}}^2 + \sigma_{m_{i,{\rm resi}}}^2} + \frac{(\log Z_{11} - \log \bar{Z}_{11})^2}{\sigma_{\log Z}^2}$$
  where $m_{i,{\rm obs}}$ and $\sigma_{m_{i,{\rm obs}}}$ are observed magnitudes and errors across $N_{\rm fil}$ bands, $m_{i,{\rm SPS}}$ is the SPS model prediction at redshift $z$, $\delta m_{i,{\rm resi}}$ and $\sigma_{i,{\rm resi}}$ are empirically calibrated residual offsets and scatters, and $\log \bar{Z}_{11} = -2$, $\sigma_{\log Z} = 0.14$ encode the colour-magnitude intrinsic scatter.[^raw]

- **Cluster member number parameter:**
  $$n_\nu(\chi^2) = \frac{2^{3\nu/4}}{\nu^{\nu/2} U(\nu/4, 1/2, \nu^2/8)} e^{-(\chi^2)^2/2}$$
  where $\nu = N_{\rm fil} - 1$ is the number of degrees of freedom and $U(a, b, x)$ is the confluent hypergeometric function of the second kind, normalized such that $\int_0^\infty n_\nu(\chi^2) (dp_\nu/d\chi^2)\, d\chi^2 = 1$.[^raw]

- **Stellar mass and compensated spatial filters:**
  $$F_M(M_{*,{\rm in}}) = \exp\left[-\left(\frac{M_{*,{\rm in}}}{M_{\rm h}}\right)^4 - \left(\frac{M_{\rm l}}{M_{*,{\rm in}}}\right)^4\right], \qquad F_R(R) = \frac{\Gamma\left[n/2, (R/R_0)^2\right] - (R/R_0)^n e^{-(R/R_0)^2}}{\Gamma(n/2, 0)}$$
  where $M_{\rm l} = 10^{10.2}\,M_\odot$, $M_{\rm h} = 10^{13}\,M_\odot$, $n = 4$, and $R_0 = 0.8\,h^{-1}\,{\rm Mpc}$ in physical units.[^raw]

- **Masking-corrected richness map:**
  $$\hat{N}_{\rm mem}(\boldsymbol{\theta}, z) = \sum_i \frac{1}{f_{\rm mask}} n_\nu(\chi^2_i; \boldsymbol{\theta}_i, z) F_M(M_{*,i}) F_R(D_A |\boldsymbol{\theta}_i - \boldsymbol{\theta}|)$$
  where $D_A(z)$ is the angular diameter distance and $f_{\rm mask}$ takes the core unmasked fraction $f_{\rm mask,c}$ where $F_R > 0$ and the background annulus unmasked fraction $f_{\rm mask,b}$ where $F_R < 0$.[^raw]

- **Weak lensing mass-richness scaling relation:**
  $$\log\left(\frac{\langle M_{\rm vir}\rangle}{h^{-1}M_\odot}\right) = a_M \log\left(\frac{\langle \hat{N}_{\rm cor}\rangle}{30}\right) + b_M$$
  fitted to the stacked weak lensing mean halo masses across richness and redshift bins.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\hat{N}_{\rm cor}$ | Richness after correcting for incompleteness | dimensionless |
| $\hat{N}_{\rm mem}$ | Masking-corrected richness map value | dimensionless |
| $N_{\rm mem}$ | Uncorrected number of red-sequence member galaxies | dimensionless |
| $\chi^2$ | Chi-square fit of galaxy photometry to calibrated SPS model | dimensionless |
| $n_\nu(\chi^2)$ | Cluster member galaxy number parameter | dimensionless |
| $F_M(M_{*,{\rm in}})$ | Smooth stellar-mass selection filter | dimensionless |
| $F_R(R)$ | Compensated spatial filter for local background subtraction | dimensionless ($R_0 = 0.8\,h^{-1}\,{\rm Mpc}$) |
| $M_{*,{\rm in}}$ | Input stellar mass formed at $z_f = 3$ | $M_\odot$ |
| $Z_{\rm SPS}$ | Stellar metallicity in SPS model (normalized by $Z_{11}$ at $10^{11}\,M_\odot$) | dimensionless mass fraction |
| $\delta m_{\rm resi}, \sigma_{\rm resi}$ | Calibrated SPS magnitude residual offset and intrinsic scatter | mag |
| $f_{\rm mask,c}, f_{\rm mask,b}$ | Unmasked area fractions in cluster core ($F_R > 0$) and background ($F_R < 0$) | dimensionless |
| $\langle M_{\rm vir}\rangle$ | Mean cluster virial halo mass from stacked weak lensing | $h^{-1}\,M_\odot$ |
| $f_{\rm cen}$ | Fraction of clusters in the centred (un-miscentred) component | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 imaging ($\sim 11960~\mathrm{deg}^2$) used to construct the 71,743-cluster catalogue, plus spectroscopic galaxies for SPS calibration.[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic galaxy sample used together with SDSS to calibrate the SPS red-sequence colour residuals and scatters.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Public weak lensing shear catalogue ($\sim 120~\mathrm{deg}^2$ overlap) used for stacked weak lensing mass calibration.[^raw]
- [CAMIRA](../entities/camira.md) — The new multi-band red-sequence cluster-finding algorithm introduced and tested in this work.[^raw]

## Entities Mentioned

- [CAMIRA](../entities/camira.md) — Multi-band red-sequence cluster finder introduced in this paper.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging and spectroscopic dataset (DR8).[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic galaxy dataset used for SPS colour calibration.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Shear catalogue used for stacked weak lensing mass calibration.[^raw]
- [redMaPPer](../entities/redmapper.md) — Independent red-sequence cluster finder compared in methodology and X-ray scatter performance.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) and [Subaru](../entities/subaru.md) — Target future wide-field deep optical survey motivating CAMIRA's development out to $z \sim 1$.[^raw]

## Concepts Covered

- [Cluster Richness](../concepts/cluster-richness.md) — Defined via $\chi^2$-weighted red-sequence counts $\hat{N}_{\rm mem}$ and completeness-corrected $\hat{N}_{\rm cor}$ using a stellar-mass filter and compensated spatial filter.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Calibrated as a power law between $\langle M_{\rm vir}\rangle$ and $\langle \hat{N}_{\rm cor}\rangle$ at low and high redshift.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked tangential shear / surface mass density profiles measured with CFHTLenS to infer mean halo masses.[^raw]
- [Miscentering](../concepts/miscentering.md) — Parameterized by $f_{\rm cen}$ in the stacked weak lensing model, showing increased miscentring at high redshift ($0.4 < z_{\rm cl} < 0.6$).[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivated by comparing observed cluster abundance against theoretical predictions and noting cosmological dependence of weak lensing mass calibration.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Sheth & Tormen (1999) mass function combined with the calibrated mass-richness relation to predict cluster abundance.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Cluster photometric redshifts derived from multi-band red-sequence SPS fitting and validated against external spectroscopic cluster catalogues.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Mitigated via the upper stellar-mass cutoff $M_{\rm h} = 10^{13}\,M_\odot$ and compensated spatial filter $F_R(R)$ for non-uniform background subtraction.[^raw]
- [Brightest Cluster Galaxy (BCG)](../concepts/brightest-cluster-galaxy.md) — Iteratively identified during cluster candidate refinement.[^raw]

## Limitations & Caveats

- **Fixed spatial scale radius:** The compensated spatial filter uses a fixed physical scale $R_0 = 0.8\,h^{-1}\,{\rm Mpc}$ rather than a richness-dependent aperture radius.[^raw]
- **Degeneracy between $f_{\rm cen}$ and concentration:** Constraints on the centred fraction $f_{\rm cen}$ in the stacked weak lensing fits are broad due to degeneracy with the halo concentration normalization $c_{\rm norm}$ (which required a Gaussian prior $\log c_{\rm norm} = 0 \pm 0.2$).[^raw]
- **Scatter and cosmology dependence in abundance tests:** The tentative abundance comparison uses only the mean power-law mass-richness relation without accounting for the scatter or full PDF of $P(\hat{N}_{\rm cor} \mid M)$, and neglects the cosmological parameter dependence of stacked weak lensing mass calibration.[^raw]
- **Orientation bias:** Notes that optical cluster selection can introduce orientation bias, potentially overestimating stacked weak lensing masses by up to $\sim 5\%$.[^raw]

## Key Figures

- `fig1.eps` — The $\chi^2$ distribution $dp_\nu/d\chi^2$ and the cluster member number parameter $n_\nu(\chi^2)$ (scaled by $0.1$) as a function of $\chi^2$ for $\nu = 4$ degrees of freedom.[^raw]
- `fig2.eps` — The compensated spatial filter $F_R(R)$ for $n = 3, 3.5, 4, 4.5, 5$, highlighting the fiducial choice $n = 4$.[^raw]
- `fig18.eps` — Scaling relations between mean corrected richness $\langle \hat{N}_{\rm cor}\rangle$ and mean virial halo mass $\langle M_{\rm vir}\rangle$ from CFHTLenS stacked weak lensing for low-$z$ ($0.1 < z_{\rm cl} < 0.3$) and high-$z$ ($0.4 < z_{\rm cl} < 0.6$) clusters.[^raw]
- `fig19.eps` — Cumulative cluster number distribution as a function of $\hat{N}_{\rm cor}$ across the SDSS DR8 footprint ($0.1 < z_{\rm cl} < 0.3$), compared with the theoretical expectation from the weak-lensing-calibrated mass-richness relation.[^raw]

[^raw]: Oguri, Masamune (2014). "A cluster finding algorithm based on the multiband identification of red sequence galaxies." 2014MNRAS.444..147O.
