---
type: Source
title: "Mass calibration of galaxy clusters at redshift 0.1-1.0 using weak lensing in the Sloan Digital Sky Survey Stripe 82 co-add"
description: "Stacked weak-lensing mass-richness calibration of 19,316 Voronoi-tessellation-selected galaxy clusters across 0.1 < z <= 1.0 in the SDSS Stripe 82 co-add, accounting for five observational systematics and testing redshift evolution."
tags: ["cluster-cosmology", "weak-lensing", "mass-richness-relation"]
aliases: ["2015MNRAS.452..701W", "1501.06893"]
bibcode: "2015MNRAS.452..701W"
arxiv: "1501.06893"
doi: "10.48550/arXiv.1501.06893"
year: 2015
first_author: "Wiesner, Matthew P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:55Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.452..701W"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.452..701W"
    title: "Mass calibration of galaxy clusters at redshift 0.1-1.0 using weak lensing in the Sloan Digital Sky Survey Stripe 82 co-add"
    author: "human:wiesner"
    last_modified: "2015-01-01T00:00:00Z"
---

# Wiesner (2015): Mass calibration of galaxy clusters at redshift 0.1-1.0 using weak lensing in the Sloan Digital Sky Survey Stripe 82 co-add

## Summary

This paper calibrates the galaxy cluster mass-richness relation out to $z = 1.0$ using stacked weak-lensing shear in the Sloan Digital Sky Survey (SDSS) Stripe 82 co-add, extending previous SDSS analyses that were limited to $z < 0.4$ (median $z = 0.25$).[^raw] The cluster sample comprises 19,316 systems identified with a color-independent Voronoi tessellation (VT) cluster finder with richness $N_{VT}$, paired with a Stripe 82 source-galaxy catalog of 5,875,133 objects ($0.3 \leq z_{\mathrm{phot}} < 1.60$, $18 < i < 24$) with Hirata-Seljak PSF-deconvolved shapes and neural-network photometric redshifts.[^raw]

Stacked tangential shear profiles are measured in 30 radial bins from $0$ to $3.0\;h^{-1}\;\mathrm{Mpc}$ and fit with Navarro-Frenk-White (NFW) profiles (holding $c_{200}$ fixed to an average value from the Duffy et al. 2008 relation) to infer $M_{200}$ in four redshift bins: $0.1 < z \leq 0.4$, $0.4 < z \leq 0.7$, $0.7 < z \leq 1.0$, and $0.1 < z \leq 1.0$.[^raw] Five systematic effects are evaluated both individually and jointly: photometric redshift bias, central brightest cluster galaxy (BCG) point-mass contribution, halo miscentering, photometric redshift uncertainty, and foreground galaxy contamination, with halo miscentering producing the largest shift in recovered mass.[^raw]

After applying all five systematic corrections, the paper fits power-law mass-richness relations $M_{200} = M_{200|20}(N_{VT}/20)^{\alpha}$ in each redshift bin and tests for redshift evolution across $\bar{z} = 0.25, 0.55, 0.85$.[^raw] The results indicate positive redshift evolution in the mass normalization $M_{200|N_{VT}=20}(z)$ and weaker, less certain evolution in the slope $\alpha(z)$, though the authors caution that apparent evolution may be influenced by the apparent-magnitude selection of the VT cluster sample.[^raw]

## Key Claims & Measurements

- **Cluster & Source Catalogs:** The Stripe 82 VT catalog contains 19,316 clusters spanning $0 \leq z \leq 0.98$ (analyzed at $z \geq 0.1$) and $1 \leq N_{VT} \leq 99$, while the Stripe 82 source catalog contains 5,875,133 galaxies ($0.3 \leq z_{\mathrm{phot}} < 1.60$, $18 < i < 24$) with neural-network photo-$z$s trained on $\sim 83,000$ spectroscopic galaxies.[^raw]
- **Shear Responsivity & Cosmology:** Observed ellipticities are converted to shear using responsivity $R = 2(1 - \sigma_{SN}^2) = 1.73$ with intrinsic SDSS shape noise $\sigma_{SN} = 0.37$, assuming $\Omega_M = 0.3$, $\Omega_{\Lambda} = 0.7$, $H_0 = 100h$, and $h = 1$.[^raw]
- **VT-to-maxBCG Richness Conversion:** Matching 230 clusters within $1.0\;\mathrm{arcmin}$ between the maxBCG catalog (13,823 clusters) and the Stripe 82 VT catalog yields $N_{200} = (3.69 \pm 0.0756)(N_{VT})^{0.669 \pm 0.00494}$, implying $N_{VT} = 12.5$ at $N_{200} = 20$.[^raw]
- **Final Mass-Richness Normalization ($M_{200|20}$ at $N_{VT}=20$):** With all five systematic corrections applied, $M_{200|20} = 8.49 \pm 0.526$ ($0.1 < z \leq 0.4$), $14.1 \pm 1.78$ ($0.4 < z \leq 0.7$), $30.2 \pm 8.74$ ($0.7 < z \leq 1.0$), and $9.23 \pm 0.525 \times 10^{13}\;h^{-1}M_{\odot}$ ($0.1 < z \leq 1.0$).[^raw]
- **Final Mass-Richness Slope ($\alpha$):** With all corrections applied, $\alpha = 0.905 \pm 0.0585$ ($0.1 < z \leq 0.4$), $0.948 \pm 0.100$ ($0.4 < z \leq 0.7$), $1.33 \pm 0.260$ ($0.7 < z \leq 1.0$), and $0.883 \pm 0.0500$ ($0.1 < z \leq 1.0$).[^raw]
- **Comparison at $N_{200} = 20$ ($N_{VT} = 12.5$):** Evaluating the corrected relations at $N_{VT} = 12.5$ gives $M_{200|N_{200}=20} = 5.35 \pm 0.299 \times 10^{13}\;h^{-1}M_{\odot}$ for $0.1 < z \leq 0.4$ and $8.68 \pm 0.835 \times 10^{13}\;h^{-1}M_{\odot}$ for $0.4 < z \leq 0.7$.[^raw]
- **Redshift Evolution:** Linear fits across $\bar{z} = 0.25, 0.55, 0.85$ yield $M_{200|N_{VT}=20}(z) = (21.3 \pm 1.66)z + (3.13 \pm 5.74)$ (in $10^{13}\;h^{-1}M_{\odot}$) and $\alpha(z) = (0.382 \pm 0.117)z + (0.799 \pm 0.307)$.[^raw]
- **Dominant Systematic:** Among photo-$z$ bias, central BCG contribution, halo miscentering, photo-$z$ uncertainty, and foreground contamination, halo miscentering produces the largest change in $M_{200|20}$ and $\alpha$.[^raw]

## Key Equations & Formalism

- Tangential and cross (orthotangential) shear components relative to position angle $\phi$:
  $$\gamma_t = -\Re\left[\gamma e^{-2i\phi}\right], \qquad \gamma_x = -\Im\left[\gamma e^{-2i\phi}\right]$$
  where $\gamma$ is the complex shear and $\phi$ is the position angle between the cluster center and the source galaxy.[^raw]
- NFW weak-lensing shear profile and critical surface mass density:
  $$\gamma_{NFW}(x) = \frac{\overline{\Sigma}_{NFW}(x) - \Sigma_{NFW}(x)}{\Sigma_{crit}}, \qquad \Sigma_{crit} = \frac{c^2 d_S}{4\pi G d_L d_{LS}}$$
  where $x = r/r_s$ is the dimensionless radius, $\Sigma_{NFW}(x)$ and $\overline{\Sigma}_{NFW}(x)$ are the NFW surface mass density and mean interior surface mass density, and $d_S$, $d_L$, $d_{LS}$ are angular diameter distances to the source, to the lens, and from lens to source.[^raw]
- Empirical richness conversion between Voronoi tessellation ($N_{VT}$) and maxBCG ($N_{200}$) richnesses:
  $$N_{200} = (3.69 \pm 0.0756)(N_{VT})^{0.669 \pm 0.00494}$$
  used to apply the Simet et al. (2011) miscentering mass-bias relation to the VT sample.[^raw]
- Redshift evolution of the mass-richness normalization and power-law slope:
  $$M_{200|N_{VT}=20}(z) = (21.3 \pm 1.66)z + (3.13 \pm 5.74), \qquad \alpha(z) = (0.382 \pm 0.117)z + (0.799 \pm 0.307)$$
  fit across the low-$z$ ($\bar{z}=0.25$), mid-$z$ ($\bar{z}=0.55$), and high-$z$ ($\bar{z}=0.85$) bins.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $N_{VT}$ | Voronoi tessellation cluster richness | dimensionless |
| $N_{200}$ | Number of cluster galaxies within $r_{200}$ | dimensionless |
| $M_{200}$ | Cluster virial mass within overdensity radius $r_{200}$ | $h^{-1}M_{\odot}$ |
| $M_{200\|20}$ | Power-law mass normalization at richness $20$ | $10^{13}\;h^{-1}M_{\odot}$ |
| $\alpha$ | Power-law slope of the mass-richness relation | dimensionless |
| $c_{200}$ | NFW halo concentration parameter | dimensionless |
| $r_s$ | NFW scale radius ($x = r/r_s$) | $h^{-1}\;\mathrm{Mpc}$ |
| $\gamma_t$, $\gamma_x$ | Tangential and orthotangential (cross) shear components | dimensionless |
| $R$ | Shear responsivity ($R = 2(1-\sigma_{SN}^2) = 1.73$) | dimensionless |
| $\sigma_{SN}$ | Intrinsic galaxy shape noise ($\sigma_{SN} = 0.37$) | dimensionless |
| $\Sigma_{crit}$ | Critical surface mass density for lensing | $M_{\odot}\;\mathrm{pc}^{-2}$ / physical |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Stripe 82 co-add imaging (reaching $\sim 2$ mag deeper than the main SDSS survey with median seeing $1.1\;\mathrm{arcsec}$), used for both the 19,316 VT cluster catalog and the 5,875,133 source galaxy catalog.[^raw]
- [maxBCG](../entities/maxbcg.md) — Control cluster catalog (13,823 clusters at $0.1 \leq z \leq 0.3$) used to validate the weak-lensing pipeline, calibrate the $N_{200}$–$N_{VT}$ relation (230 matched clusters), and anchor the miscentering correction.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging survey (Stripe 82 co-add) and main-survey reference sample.[^raw]
- [maxBCG](../entities/maxbcg.md) — Reference optical cluster catalog used for low-$z$ validation and richness/miscentering calibration.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — External weak-lensing and magnification cluster mass-richness comparison sample ($0.2 \leq z \leq 0.9$).[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Contemporary wide-field photometric survey motivating high-redshift ($z \approx 0.6$) cluster mass calibration.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future large photometric survey motivating high-redshift cluster mass-richness relations.[^raw]

## Concepts Covered

- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Primary calibrated power-law relation $M_{200}(N_{VT})$ in four redshift bins and its redshift evolution.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked tangential shear $\gamma_t$ and NFW profile fitting via $\overline{\Sigma}_{NFW} - \Sigma_{NFW}$ and $\Sigma_{crit}$.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Parametric dark-matter halo profile fit to stacked shear profiles to infer $M_{200}$ at fixed $c_{200}(M,z)$.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Offset of the assumed cluster center (BCG) from the true halo center, identified as the dominant systematic bias.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Neural-network photo-$z$s for clusters and source galaxies, plus photo-$z$ bias and uncertainty corrections.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Comparison and empirical power-law conversion between Voronoi tessellation richness $N_{VT}$ and $N_{200}$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological motivation for calibrating cluster mass proxies to constrain $\Omega_M$, $\sigma_8$, $w_0$, and $\Omega_\Lambda$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Context for NFW halo profiles, two-halo neighboring structures, and miscentering modeling.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Hirata-Seljak PSF deconvolution applied to Stripe 82 source galaxy shapes.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central cluster galaxy point-mass contribution and centering proxy.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Mentioned among lensing systematics in prior maxBCG studies.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Apparent-magnitude selection effects in the VT cluster finder discussed as a potential driver of apparent redshift evolution.[^raw]

## Limitations & Caveats

- **Apparent-Magnitude Selection:** The Voronoi tessellation cluster finder uses an apparent-magnitude cut rather than an absolute-magnitude cut, reducing detection completeness at higher redshift and potentially inducing apparent redshift evolution in $M_{200|20}$.[^raw]
- **Fixed Halo Concentration:** $c_{200}$ is held fixed to an average value from the Duffy et al. (2008) concentration-mass relation across $10^{12}\text{--}10^{15}\;h^{-1}M_{\odot}$ because floating both $M_{200}$ and $c_{200}$ simultaneously yielded poorly constrained, unexpectedly low concentrations.[^raw]
- **Noisy $N_{VT}$–$N_{200}$ Conversion:** There is not a tight one-to-one relation between $N_{VT}$ and $N_{200}$ across the 230 matched clusters, making the conversion used to apply the Simet et al. (2011) miscentering correction approximate.[^raw]
- **Photo-$z$ Limitations at High Redshift:** A peak at high redshift in the cluster redshift distribution is attributed to limitations in the photometric redshifts of the input galaxy catalog, and the high-$z$ ($0.7 < z \leq 1.0$) mass-richness parameters carry large uncertainties ($30.2 \pm 8.74 \times 10^{13}\;h^{-1}M_{\odot}$).[^raw]

## Key Figures

- `mosaic.eps` — Images of the central regions ($2.5\;\mathrm{arcmin}$ square) of four high-richness Stripe 82 VT clusters ($N_{VT} = 99, 78, 127, 76$ at $z = 0.28, 0.33, 0.30, 0.69$).[^raw]
- `red.eps` — Normalized redshift histograms comparing the maxBCG and Stripe 82 VT cluster catalogs.[^raw]
- `mass_redshift1.eps` — Mass normalization $M_{200|N_{VT}=20}$ as a function of redshift across the low-$z$, mid-$z$, and high-$z$ bins with linear best-fit relation.[^raw]
- `mass_redshift2.eps` — Power-law slope $\alpha$ as a function of redshift across the three redshift bins with linear best-fit relation.[^raw]

[^raw]: Wiesner, Matthew P. (2015). "Mass calibration of galaxy clusters at redshift 0.1-1.0 using weak lensing in the Sloan Digital Sky Survey Stripe 82 co-add." 2015MNRAS.452..701W.
