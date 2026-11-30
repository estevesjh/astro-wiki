---
type: Source
title: "LoCuSS: Subaru Weak Lensing Study of 30 Galaxy Clusters"
description: "Weak-lensing mass and concentration measurements of 30 X-ray luminous galaxy clusters at 0.15 <= z <= 0.3 using Subaru/Suprime-Cam imaging from LoCuSS."
tags: ["weak-lensing", "galaxy-clusters", "mass-concentration"]
aliases: ["2010PASJ...62..811O", "0903.1103"]
bibcode: "2010PASJ...62..811O"
arxiv: "0903.1103"
doi: ""
year: 2010
first_author: "Nobuhiro \textsc{Okabe}"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:59:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010PASJ...62..811O"
sources:
  - id: "raw"
    resource: "../../raw/2010PASJ...62..811O"
    title: "LoCuSS: Subaru Weak Lensing Study of 30 Galaxy Clusters"
    author: "human:textsc-okabe"
    last_modified: "2010-01-01T00:00:00Z"
---

# Nobuhiro \textsc{Okabe} (2010): LoCuSS: Subaru Weak Lensing Study of 30 Galaxy Clusters

## Summary

Okabe et al. (2010) present a systematic weak gravitational lensing analysis of 30 X-ray luminous galaxy clusters at $0.15 \le z \le 0.3$ (plus ZwCl0740.4+1740 at $z = 0.1114$) selected from the Local Cluster Substructure Survey (LoCuSS) using wide-field Subaru/Suprime-Cam imaging ($27'\times 34'$ field of view).[^raw] Because the LoCuSS selection is based on ROSAT All-Sky Survey X-ray luminosity ($L_X[0.1\text{--}2.4\ {\rm keV}] \gtrsim 2\times 10^{44}\ {\rm erg\ s^{-1}}$) and is blind to cluster morphology or dynamical state, the sample provides an unbiased basis for testing cold dark matter (CDM) halo structure predictions and calibrating mass-observable scaling relations.[^raw]

To suppress dilution of the shear signal by unlensed cluster members and foreground galaxies, the authors define background galaxy catalogs using cluster-by-cluster $(V - i')$ color cuts relative to each cluster's red-sequence ($\Delta{\rm color} \equiv (V - i') - (V - i')_{\rm E/S0}$), combining red and blue background samples where the mean tangential distortion stabilizes.[^raw] Fitting both individual and stacked tangential distortion profiles, they rule out singular isothermal sphere (SIS) profiles at high significance in stacked bins, measure an inverse mass-concentration relation $c_{\rm vir}(M_{\rm vir})$, identify $\Delta \simeq 500\text{--}2000$ as the optimal overdensity range for minimizing weak-lensing mass uncertainties, and quantify the projection offset between 2D cylindrical aperture masses and 3D spherical NFW masses.[^raw]

## Key Claims & Measurements

- **High-significance individual detections:** Weak-lensing signals are detected in all 30 clusters with total signal-to-noise ratios ranging from $5$ to $13$.[^raw]
- **Rejection of SIS profiles in stacked fits:** While individual cluster profiles cannot statistically distinguish SIS from Navarro-Frenk-White (NFW) profiles, stacked tangential distortion profiles reject the SIS model at $6\sigma$ for low-mass clusters ($M_{\rm vir} < 6\times 10^{14}\ h^{-1} M_\odot$) and $11\sigma$ for high-mass clusters ($M_{\rm vir} > 6\times 10^{14}\ h^{-1} M_\odot$).[^raw]
- **Mass-concentration relation:** Individual NFW fits yield a decreasing concentration with increasing mass, $c_{\rm vir}(M_{\rm vir}) = 8.75^{+4.13}_{-2.89} \times (M_{\rm vir} / 10^{14}\ h^{-1} M_\odot)^{\alpha}$ with $\alpha \approx -0.40 \pm 0.19$ (a non-zero slope at $2\sigma$ significance).[^raw]
- **Tension with strong-lensing-selected concentrations:** The fitted relation predicts $c_{\rm vir} = 3.48^{+1.65}_{-1.15}$ at $M_{\rm vir} = 10^{15}\ h^{-1} M_\odot$, inconsistent at $4\sigma$ significance with $c_{\rm vir} \sim 10$ reported for strong-lensing-selected clusters.[^raw]
- **Optimal overdensity for mass precision:** Fractional weak-lensing mass uncertainties improve to $\sigma(M_\Delta)/M_\Delta \simeq 0.1\text{--}0.2$ at higher overdensities $\Delta \simeq 500\text{--}2000$, compared with $0.2\text{--}0.3$ at the virial overdensity $\Delta_{\rm vir} \simeq 110$.[^raw]
- **2D cylinder vs. 3D spherical mass ratio:** Comparing model-independent 2D aperture masses to 3D spherical masses yields $M_{\rm 2D}(<\theta_\Delta) / M_{\rm 3D}(<r_\Delta = D_l\theta_\Delta) \simeq 1.46$ for $\Delta = 500$ and $1.32$ for $\Delta_{\rm vir}$, matching the projection expected from integrating an NFW halo along the line of sight.[^raw]
- **Sample representativeness:** Excluding ZwCl0740.4+1740, the 29-cluster Subaru sample has $\langle L_X/E(z)^{2.7}\rangle = 6.12\times 10^{44}\ {\rm erg\ s^{-1}}$, within $1\sigma$ of random draws from the $L_X/E(z)^{2.7} \ge 4.2\times 10^{44}\ {\rm erg\ s^{-1}}$ parent LoCuSS sample ($6.22 \pm 0.53 \times 10^{44}\ {\rm erg\ s^{-1}}$).[^raw]
- **Background color-cut stability:** Cluster-by-cluster color offsets span $\Delta{\rm color} \simeq [0.1, 0.35]$ on the red side and $[-0.4, -0.1]$ on the blue side; in stacked profiles across 21 clusters, the distortion strength flattens for $|\Delta{\rm color}| > 0.3$, and best-fit $M_{\rm vir}$ and $c_{\rm vir}$ values agree within statistical errors with a uniform $|\Delta{\rm color}| = 0.3$ cut.[^raw]

## Key Equations & Formalism

- **2D-to-3D NFW aperture mass relation:**
  $$\frac{M^{\rm NFW}_{2D}(<\theta_\Delta=r_{\Delta}/D_{l})}{M^{\rm NFW}_{3D}(<r_{\Delta})} = f(c_\Delta)\, g(x=c_\Delta)$$
  where $f(c) \equiv 1/[\log(1+c) - c/(1+c)]$, $D_l$ is the angular diameter distance to the cluster, $r_\Delta$ is the 3D radius enclosing mean overdensity $\Delta$, and $g(x)$ is the projected NFW mass function from Golse & Kneib (2002).[^raw]
- **Mass-concentration scaling relation:**
  $$c_{\rm vir}(M_{\rm vir}) = 8.75^{+4.13}_{-2.89} \times \left(\frac{M_{\rm vir}}{10^{14}\ h^{-1} M_\odot}\right)^{\alpha}, \qquad \alpha \approx -0.40 \pm 0.19$$
  parameterizing the concentration-mass dependence of cluster-scale NFW halos.[^raw]
- **Color-offset selection of background galaxies:**
  $$\Delta{\rm color} \equiv (V - i') - (V - i')_{\rm E/S0}$$
  measuring galaxy $(V - i')$ color relative to the cluster E/S0 red sequence to isolate uncontaminated red and blue background populations.[^raw]
- **Two-dimensional mass map noise variance:**
  $$\sigma_\kappa^2 = \frac{\sigma_g^2}{2}\frac{1}{2\pi\theta_g^2\bar{n}_g}$$
  where $\sigma_g^2 = \sum_i w_{(i)}^2 \sigma_{g(i)}^2 / [\sum_i w_{(i)}]^2$ is the weighted intrinsic ellipticity variance, $\theta_g$ is the width of the Gaussian smoothing kernel $W(\boldsymbol{\theta}) = (\pi\theta_g^2)^{-1}\exp(-|\boldsymbol{\theta}|^2/\theta_g^2)$, and $\bar{n}_g$ is the mean background galaxy number density.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm vir}$ | Cluster virial mass within $\Delta_{\rm vir}$ | $h^{-1} M_\odot$ |
| $c_{\rm vir}$ | NFW halo concentration at virial radius | dimensionless |
| $\Delta$ | Mean spherical overdensity threshold | dimensionless ($\Delta_{\rm vir} \simeq 110$) |
| $M_\Delta$ | 3D spherical mass enclosed within $r_\Delta$ | $h^{-1} M_\odot$ |
| $M_{\rm 2D}(<\theta_\Delta)$ | 2D cylindrical aperture mass within $\theta_\Delta = r_\Delta / D_l$ | $h^{-1} M_\odot$ |
| $D_l$ | Angular diameter distance to the cluster lens | ${\rm Mpc}$ |
| $L_X$ | ROSAT X-ray luminosity in $0.1\text{--}2.4\ {\rm keV}$ band | $10^{44}\ {\rm erg\ s^{-1}}$ |
| $E(z)$ | Normalized Hubble parameter $H(z)/H_0$ | dimensionless |
| $\Delta{\rm color}$ | Galaxy $(V-i')$ color offset from cluster E/S0 red sequence | mag |
| $\sigma_\kappa$ | $1\sigma$ convergence noise level in smoothed mass maps | dimensionless |
| $\theta_g$ | Gaussian smoothing scale for 2D mass reconstruction | arcmin |
| $\bar{n}_g$ | Mean number density of background galaxies | ${\rm arcmin}^{-2}$ |

## Data, Mocks & Tools Used

- [Subaru Telescope](../entities/subaru.md) — Suprime-Cam $i'$ and $V$-band wide-field imaging ($27'\times 34'$ FoV) for 20 open-use clusters (S05B, S06A, S07A) and 10 archival clusters from SMOKA.[^raw]
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Parent X-ray flux-limited catalog from which the LoCuSS cluster sample is selected.[^raw]
- **SMOKA (Subaru-Mitaka-Okayama-Kiso Archive)** (`entities/smoka`, candidate) — Archival source for 10 clusters in the 30-cluster Subaru sample.[^raw]

## Entities Mentioned

- [Subaru Telescope](../entities/subaru.md) — Primary optical imaging facility (Suprime-Cam) used for all weak-lensing shape and color measurements.[^raw]
- [ROSAT](../entities/rosat.md) / [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — X-ray survey providing cluster selection and $L_X$ values.[^raw]
- [LoCuSS (Local Cluster Substructure Survey)](../entities/locuss.md) — Multi-wavelength cluster survey defining the parent sample.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Multi-wavelength LoCuSS X-ray follow-up facility.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Multi-wavelength LoCuSS X-ray follow-up facility.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Multi-wavelength LoCuSS space-based imaging facility.[^raw]
- [Spitzer](../entities/spitzer.md) — Multi-wavelength LoCuSS infrared facility.[^raw]

## Concepts Covered

- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Parametric dark matter density profile fitted to individual and stacked tangential shear profiles and used to relate 2D and 3D masses.[^raw]
- [Weak Lensing Shear / Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Tangential distortion profiles and 2D convergence mass maps used to measure cluster mass distributions.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Two-band $(V - i')$ color-offset selection used to remove unlensed cluster/foreground galaxies and mitigate dilution.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight mass structure contributing to lensing scatter and the $M_{\rm 2D}/M_{\rm 3D}$ cylinder-to-sphere offset.[^raw]
- [Mass-Observable Scaling Relations](../concepts/mass-richness-relation.md) — Motivation for unbiased weak-lensing mass calibration of X-ray luminosity ($L_X/E(z)^{2.7}$) and other observables.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Contrast between X-ray-selected LoCuSS clusters and strong-lensing-selected clusters biased toward high $c_{\rm vir}$ or triaxiality.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Motivation for weak-lensing masses free of hydrostatic equilibrium and dynamical assumptions.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological context of cluster mass function and dark energy constraints ($w$).[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Sensitivity of the high-mass cluster tail to cosmological parameters.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Synergy of Subaru weak lensing with X-ray, SZ, and optical LoCuSS datasets.[^raw]

## Limitations & Caveats

- **Limited two-band photometry:** Only $V$ and $i'$ bands (and single-band $i'$ for some clusters such as ZwCl0104.4+0048 and ZwCl0839.9+2937) are available, preventing full photometric redshifts and leaving residual unlensed galaxy leakage and source-redshift degeneracies.[^raw]
- **Faint-sample fallback for mass maps:** Because not all clusters have two-band color information, the 2D mass maps in Appendix B use the un-color-selected faint galaxy sample for uniform comparison across clusters.[^raw]
- **Line-of-sight projection noise:** Uncorrelated large-scale structure along the line of sight increases scatter on individual weak-lensing cluster mass estimates.[^raw]
- **Single source redshift approximation:** Using larger color offsets reduces sample size and can introduce scatter from violations of the single source redshift assumption.[^raw]
- **Fiducial cosmology dependence:** Results assume a fixed flat $\Lambda$CDM cosmology with $\Omega_{m0} = 0.27$, $\Omega_\Lambda = 0.73$, and $H_0 = 72.0\ {\rm km\ s^{-1}\ Mpc^{-1}}$.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Nobuhiro \textsc{Okabe} (2010). "LoCuSS: Subaru Weak Lensing Study of 30 Galaxy Clusters." 2010PASJ...62..811O.
