---
type: Source
title: "The Butcher-Oemler effect at z~ 0.35: a change in perspective"
description: "Uses an unbiased X-ray-selected sample of seven XMM-LSS clusters at z ~ 0.35, an evolving Sa color-cut definition, and Bayesian inference to show no evolution in the cluster blue fraction radial profile over the last 3 Gyr."
tags: ["galaxy-evolution", "galaxy-clusters", "butcher-oemler-effect"]
aliases: ["2006MNRAS.365..915A", "astro-ph/0601167"]
bibcode: "2006MNRAS.365..915A"
arxiv: "astro-ph/0601167"
doi: "10.1111/j.1365-2966.2005.09786.x"
year: 2006
first_author: "Andreon, S."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:51:46Z }
resource: "https://ui.adsabs.harvard.edu/abs/2006MNRAS.365..915A"
sources:
  - id: "raw"
    resource: "../../raw/2006MNRAS.365..915A"
    title: "The Butcher-Oemler effect at z~ 0.35: a change in perspective"
    author: "human:andreon"
    last_modified: "2006-01-01T00:00:00Z"
---

# Andreon (2006): The Butcher-Oemler effect at z~ 0.35: a change in perspective

## Summary
This paper investigates the Butcher--Oemler (BO) effect---the apparent increase with redshift of the fraction of blue galaxies ($f_b$) in galaxy clusters---using a representative, volume-complete random subsample of seven X-ray-selected groups and clusters at $z \sim 0.35$ ($0.29 \lesssim z < 0.44$) drawn from the **XMM-LSS** (`entities/xmm-lss`, candidate) survey.[^raw] By selecting clusters via X-ray emission rather than optical richness or blue-band luminosity, the study avoids the optical selection bias that over-represents blue-rich clusters at higher redshift, and restricts the redshift window to $z \le 0.44$ where all clusters have measured velocity dispersions and small photometric errors to prevent Malmquist/Eddington-like biases.[^raw]

To remove the unphysical assumption of non-aging stellar populations in an aging Universe, the author revises the $f_b$ color-separation threshold to track an evolving Sa spectro-photometric template ($\tau = 3.7\text{ Gyr}$, $z_f = 11$) relative to an elliptical red-sequence template ($\tau = 1\text{ Gyr}$, $z_f = 11$), combined with an evolving absolute magnitude limit anchored to $M_V = -19.3\text{ mag}$ at $z = 0$ (in the adopted $\Omega_\Lambda = 0.7$, $\Omega_m = 0.3$, $H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$ cosmology).[^raw] Employing [Bayesian Inference](../concepts/bayesian-inference.md) to measure $f_b$ without discarding low signal-to-noise outer radial bins or producing unphysical values outside $[0, 1]$, the paper finds that clusters affect galaxy properties out to $2\,r_{200}$ at $z \sim 0.35$, and that the radial profile of $f_b$ shows no evolution over the last $\sim 3\text{ Gyr}$ compared to $z \sim 0$ clusters once passive stellar aging is accounted for.[^raw]

## Key Claims & Measurements
- **Unbiased X-ray cluster sample:** Seven **XMM-LSS** (`entities/xmm-lss`, candidate) clusters spanning $0.29 \le z \le 0.43$, velocity dispersions $\sigma_v = 236 \pm 52$ to $915 \pm 294\text{ km s}^{-1}$, virial radii $r_{200} = 0.5$ to $2.0\text{ Mpc}$, and $0.5\text{--}2\text{ keV}$ X-ray luminosities $0.3 \lesssim L_X \lesssim 16 \times 10^{43}\text{ erg s}^{-1}\text{ cm}^{-2}$ (as quoted in the paper) with $>90\%$ survey detectability.[^raw]
- **Cluster-by-cluster kinematics:** XLSSC 024 ($z=0.29$, $N_z=11$, $\sigma_v=430\pm96\text{ km s}^{-1}$, $r_{200}=1.0\text{ Mpc}$), XLSSC 028 ($z=0.30$, $N_z=8$, $\sigma_v=376\pm98\text{ km s}^{-1}$, $r_{200}=0.8\text{ Mpc}$), XLSSC 009 ($z=0.33$, $N_z=12$, $\sigma_v=236\pm52\text{ km s}^{-1}$, $r_{200}=0.5\text{ Mpc}$), XLSSC 010 ($z=0.33$, $N_z=11$, $\sigma_v=367\pm96\text{ km s}^{-1}$, $r_{200}=0.8\text{ Mpc}$), XLSSC 016 ($z=0.33$, $N_z=5$, $\sigma_v=915\pm294\text{ km s}^{-1}$, $r_{200}=2.0\text{ Mpc}$), XLSSC 006 ($z=0.43$, $N_z=39$, $\sigma_v=837\pm106\text{ km s}^{-1}$, $r_{200}=1.7\text{ Mpc}$), and XLSSC 012 ($z=0.43$, $N_z=12$, $\sigma_v=741\pm165\text{ km s}^{-1}$, $r_{200}=1.5\text{ Mpc}$).[^raw]
- **Central blue fraction:** In the cluster center, the measured blue fraction is $f_b = 0.24 \pm 0.04$, consistent with the $f_b \approx 0.2 \pm 0.1$ value reported by Fairley et al. (2002) and local $r_{200}/2$ determinations ($0.26$ from Lewis et al. 2002 and $0.25$ from de Propris et al. 2004).[^raw]
- **Extent of cluster environmental influence:** The blue fraction increases smoothly and monotonically with clustercentric radius, demonstrating that the cluster environment affects galaxy properties out to $2\,r_{200}$ at $z \sim 0.35$.[^raw]
- **Mass dependence within $r_{200}$:** Clusters show significant intrinsic scatter in $f_b(< r_{200})$ beyond measurement errors, with tentative evidence that $f_b(< r_{200})$ increases with $\sigma_v$ (cluster mass), whereas inner-radius blue fractions are more homogeneous.[^raw]
- **No non-aging evolution over 3 Gyr:** The radial profile of $f_b$ at $z \sim 0.35$ matches the local $z \sim 0.07$ profile of Lewis et al. (2002) in both amplitude and shape, indicating no evolution in $f_b$ or infall pattern over the last $\sim 3\text{ Gyr}$ beyond the cosmological aging of stellar populations.[^raw]

## Key Equations & Formalism
- **Adopted flat $\Lambda$CDM cosmology:**
  $$\Omega_\Lambda = 0.7, \quad \Omega_m = 0.3, \quad H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$$
  used to convert redshifts to lookback times ($\sim 3\text{ Gyr}$ between $z \sim 0.07$ and $z \sim 0.35$) and absolute magnitudes ($M_V = -19.3\text{ mag}$, equivalent to $-20\text{ mag}$ in the original Butcher--Oemler cosmology).[^raw]
- **Evolving blue-galaxy color threshold:** Galaxies are classified as blue when bluer than the cluster red sequence (modeled by an elliptical stellar population with exponential star-formation timescale $\tau = 1\text{ Gyr}$ and formation redshift $z_f = 11$) by more than an evolving $\Delta(z)$ corresponding to an Sa template ($\tau = 3.7\text{ Gyr}$, $z_f = 11$) that is $\Delta = 0.2\text{ mag}$ bluer in rest-frame $B-V$ at $z = 0$:
  $$(R - z')_{\rm obs} < (R - z')_{\rm E}(z) - \Delta_{R-z'}(z)$$
  with an evolving luminosity cut to track the same galaxy population across redshift.[^raw]
*(Note: Detailed Bayesian likelihood equations for $f_b$, richness, and $\sigma_v$ reside in the truncated middle sections and Appendix of the extracted source text.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $z_f$ | Stellar population formation redshift ($z_f = 11$) | dimensionless |
| $f_b$ | Fraction of blue galaxies in a cluster | dimensionless ($[0, 1]$) |
| $\Delta$ | Rest-frame $B-V$ color offset defining blue galaxies ($\Delta = 0.2$ at $z=0$) | mag |
| $\tau$ | Exponential star-formation timescale ($\tau = 1\text{ Gyr}$ for E; $3.7\text{ Gyr}$ for Sa) | Gyr |
| $M_V$ | Rest-frame $V$-band absolute magnitude ($M_V = -19.3$ at $z=0$) | mag |
| $R - z'$ | Observed-frame optical color index (Vega $R$, SDSS $z'$) | mag |
| $\sigma_v$ | Cluster line-of-sight velocity dispersion | $\text{km s}^{-1}$ |
| $N_z$ | Number of spectroscopically confirmed cluster members | dimensionless |
| $r_{200}$ | Cluster virial radius | Mpc |
| $L_X$ | Soft X-ray luminosity ($0.5\text{--}2\text{ keV}$ inside $0.5\,r_{200}$) | $10^{43}\text{ erg s}^{-1}\text{ cm}^{-2}$ (as quoted) |
| $kT$ | Intracluster gas temperature assumed for X-ray flux ($kT = 2\text{ keV}$) | keV |

## Data, Mocks & Tools Used
- **CTIO 4m Blanco / Mosaic II** (`entities/ctio-blanco`, candidate) — $R$-band ($1200\text{ s}$) and $z'$-band ($2 \times 750\text{ s}$, $\lambda_c \sim 9000\text{ \AA}$) imaging over a $36 \times 36\text{ arcmin}^2$ ($\sim 0.3\text{ deg}^2$) field of view with $0.9\text{--}1.4\text{ arcsec}$ FWHM seeing.[^raw]
- [SExtractor](../entities/sextractor.md) (v2) — Source detection and fixed $5\text{ arcsec}$ radius aperture photometry for $R$ and $z'$ colors and magnitudes.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) (MOS1, MOS2, pn) — X-ray imaging from the **XMM-LSS** (`entities/xmm-lss`, candidate) survey used for unbiased cluster selection and $0.5\text{--}2\text{ keV}$ flux measurements.[^raw]
- [Magellan](../entities/magellan.md), **NTT** (`entities/ntt`, candidate), and [VLT](../entities/vlt.md) — Spectroscopic follow-up yielding 5 to 39 member redshifts per cluster with $50\text{--}150\text{ km s}^{-1}$ individual velocity errors.[^raw]
- [SDSS](../entities/sdss.md) — Standard star system used to calibrate the $z'$-band photometry (alongside Landolt Vega standards for $R$).[^raw]
- [COMBO-17](../entities/combo-17.md) — Field galaxy reference dataset used to determine the field blue fraction under the same evolving prescription.[^raw]

## Entities Mentioned
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing the **XMM-LSS** (`entities/xmm-lss`, candidate) cluster sample.
- [SExtractor](../entities/sextractor.md) — Photometric catalog extraction software.
- [Magellan](../entities/magellan.md) — Optical telescope used for cluster member spectroscopy.
- [SDSS](../entities/sdss.md) — Photometric calibration standard for $z'$.
- **XMM-LSS** (`entities/xmm-lss`, candidate) — Parent X-ray survey from which the seven clusters were randomly sampled.
- **CTIO 4m Blanco / Mosaic II** (`entities/ctio-blanco`, candidate) — Optical imaging facility for $R$ and $z'$ data.
- [COMBO-17](../entities/combo-17.md) — Field galaxy survey used for background/field $f_b$ comparison.

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental suppression of star formation in clusters out to $2\,r_{200}$ and the role of backsplash populations.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Statistical estimation of $f_b \in [0, 1]$, $\sigma_v$, and richness in low signal-to-noise outer cluster regimes.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Over-representation of blue-rich clusters in optically selected high-$z$ catalogs and Malmquist/Eddington-like color-error biases.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Hot intracluster gas interaction (citing Gunn & Gott 1972) as a candidate physical mechanism shaping cluster galaxies.

## Limitations & Caveats
- **Small sample and X-ray luminosity range:** The sample contains only seven systems ($0.3 \lesssim L_X \lesssim 16 \times 10^{43}$), missing both intrinsically rare very luminous clusters and faint systems below the XMM-LSS flux limit.[^raw]
- **Backsplash population ambiguity:** The presence of a backsplash galaxy population (galaxies processed in the cluster core and scattered to large radii near $r_{200}$) prevents uniquely disentangling short-range core mechanisms from long-range environmental processes using radial $f_b$ profiles alone.[^raw]
- **Incomplete $\sigma_v$ and photometric errors above $z = 0.44$:** Extending the sample to $z > 0.44$ would reintroduce selection bias (preferential spectroscopic confirmation of red-rich clusters) and Eddington/Malmquist biases from larger color errors on fainter galaxies.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Andreon, S. (2006). "The Butcher-Oemler effect at z~ 0.35: a change in perspective." 2006MNRAS.365..915A.
