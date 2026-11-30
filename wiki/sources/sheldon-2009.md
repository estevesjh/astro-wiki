---
type: Source
title: "Cross-correlation Weak Lensing of SDSS Galaxy Clusters. I. Measurements"
description: "Stacked weak-lensing excess surface mass density profiles of ~130,000 maxBCG galaxy clusters in SDSS DR4 spanning 20 h^-1 kpc to 30 h^-1 Mpc, calibrated to ~10%."
tags: ["weak-lensing", "cluster-cosmology", "sdss", "maxbcg"]
aliases: ["2009ApJ...703.2217S", "0709.1153"]
bibcode: "2009ApJ...703.2217S"
arxiv: "0709.1153"
doi: "10.48550/arXiv.0709.1153"
year: 2009
first_author: "Sheldon, Erin S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:59:10Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009ApJ...703.2217S"
sources:
  - id: "raw"
    resource: "../../raw/2009ApJ...703.2217S"
    title: "Cross-correlation Weak Lensing of SDSS Galaxy Clusters. I. Measurements"
    author: "human:sheldon"
    last_modified: "2009-01-01T00:00:00Z"
---

# Sheldon (2009): Cross-correlation Weak Lensing of SDSS Galaxy Clusters. I. Measurements

## Summary
This paper presents ensemble ("stacked") weak gravitational lensing measurements of ~130,000 photometrically selected galaxy clusters in a subset of the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release 4 (DR4) over $0.1 < z < 0.3$.[^raw] The lens sample is drawn from a superset of the [maxBCG](../entities/maxbcg.md) catalog extending down to lower-richness groups, and stacked in independent bins of optical richness ($N_{200}$) and $i$-band luminosity ($L_{200}$) to measure the mean excess surface mass density profile $\Delta\Sigma(R)$ from $20\,h^{-1}\,\mathrm{kpc}$ ($25\,h^{-1}\,\mathrm{kpc}$ in the inner halo) out to $30\,h^{-1}\,\mathrm{Mpc}$ in physical coordinates.[^raw]

Because individual cluster lensing measurements are dominated by shape noise, uncorrelated line-of-sight structures, and correlated neighboring halos, stacking an ensemble of clusters suppresses uncorrelated noise and yields a smooth, statistically isotropic profile that measures the cluster–mass cross-correlation function.[^raw] The authors apply systematic corrections for additive shear errors and source–lens clustering (boost factors) and place empirical limits on intrinsic alignments using spectroscopic clusters.[^raw] These model-independent measurements serve as the foundation for companion papers on 3D density inversions and halo-model fits (Johnston et al. 2007), mass-to-light ratios (Sheldon et al. 2009), and the cluster mass function (Rozo et al. 2007).[^raw]

## Key Claims & Measurements
- **Sample & Radial Coverage:** Stacked $\Delta\Sigma(R)$ profiles for $\sim 130{,}000$ [maxBCG](../entities/maxbcg.md) clusters ($0.1 < z < 0.3$) in [SDSS](../entities/sdss.md) DR4 are detected from $20\,h^{-1}\,\mathrm{kpc}$ to $30\,h^{-1}\,\mathrm{Mpc}$ with a signal-to-noise ratio of $15$–$20$ in each richness and luminosity bin.[^raw]
- **Calibration Budget:** The lensing signals are calibrated to the $\sim 10\%$ level, with the dominant remaining uncertainty arising from the background source redshift distribution, while shear calibration uncertainties are expected to be a few percent.[^raw]
- **Richness & Luminosity Scaling:** The $\Delta\Sigma(R)$ amplitude scales strongly with both $N_{200}$ and $L_{200}$ across all scales, and splitting individual $N_{200}$ bins into quantiles of $L_{200}$ reveals residual scaling with $L_{200}$—indicating significant mass scatter at fixed $N_{200}$ and suggesting that mass correlates more tightly with $L_{200}$ than with galaxy counts.[^raw]
- **Intrinsic Alignment Limits:** Using SDSS spectroscopic clusters within $\pm 2000\,\mathrm{km\,s^{-1}}$ and scaling by the source–lens clustering boost factor, 95% confidence limits on intrinsic alignment contamination $\Delta\Sigma_{\mathrm{int}}$ within $100\,h^{-1}\,\mathrm{kpc}$ are smaller in absolute value than the measured cluster signal across all 12 $N_{200}$ bins (e.g., $[-15.0, 4.03]$ vs. $\langle\Delta\Sigma\rangle = 39.6 \pm 4.05$ for $N_{200}=3$; $[-49.4, 14.2]$ vs. $137 \pm 16.4$ for $12 \le N_{200} \le 17$; $[-120, 53.9]$ vs. $232 \pm 184$ for $71 \le N_{200} \le 220$).[^raw]
- **Source Photo-$z$ Cut Test:** Requiring source photometric redshifts $z_{\mathrm{phot}} > z_{\mathrm{cluster}} + 0.2$ (where mean photo-$z$ errors are expected to be $\lesssim 0.05$) produces no change in the measured shear signal.[^raw]
- **No Detected Redshift Evolution:** Splitting each luminosity bin at the mean redshift $z = 0.25$ over $0.1 < z < 0.3$ reveals no statistically significant redshift evolution within the measurement uncertainties.[^raw]
- **Non-Power-Law Profile Shape:** Power-law models provide a poor fit in most richness bins, with systematic residuals showing a logarithmic slope that runs from shallower at small radii to steeper at large radii.[^raw]

## Key Equations & Formalism
- **Tangential Ellipticity and Responsivity:** In the weak-shear regime, the measured tangential ellipticity $e_+$ responds linearly to the tangential shear $\gamma_T$:
  $$e_+ = 2 \gamma_T \mathcal{R} + e_+^{\mathrm{int}}$$
  where $\mathcal{R}$ is the ensemble shear responsivity (polarizability) and $e_+^{\mathrm{int}}$ is the intrinsic galaxy ellipticity with shape-noise variance $\sigma_{\mathrm{SN}}^2 = \langle (e_+^{\mathrm{int}})^2 \rangle$.[^raw]
- **Excess Surface Mass Density:** Azimuthally averaged tangential shear converts to the excess surface mass density $\Delta\Sigma(R)$ via the critical surface mass density $\Sigma_{\mathrm{crit}}$:
  $$\gamma_T(R) \times \Sigma_{\mathrm{crit}} = \bar{\Sigma}(< R) - \bar{\Sigma}(R) \equiv \Delta\Sigma$$
  where $\bar{\Sigma}(<R)$ is the mean projected density inside radius $R$ and $\bar{\Sigma}(R)$ is the mean density in the annulus.[^raw]
- **Lensing Geometry Factor ($\Sigma_{\mathrm{crit}}$):**
  $$\Sigma_{\mathrm{crit}}^{-1} = \frac{4 \pi G D_{LS} D_L}{c^2 D_S}$$
  where $D_L$, $D_S$, and $D_{LS}$ are the angular diameter distances to the lens, to the source, and between lens and source, respectively.[^raw]
- **Abel Inversion to 3D Excess Density:** Under statistical isotropy of the stacked cluster–mass cross-correlation, $\Delta\Sigma(R)$ can be inverted to the 3D excess mass density $\Delta\rho(r)$:
  $$-\frac{d\Sigma}{dR} = \frac{d\Delta\Sigma}{dR} + 2\frac{\Delta\Sigma}{R}, \qquad \Delta\rho(r) \equiv \rho(r) - \bar{\rho} = \frac{1}{\pi} \int_r^{\infty} dR\,\frac{-d\Sigma/dR}{\sqrt{R^2 - r^2}}$$
  where $\bar{\rho}$ is the mean matter density of the universe, and the finite outer measurement radius restricts reliable inversions to roughly $2/3$ of the maximum measured radius.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma(R)$ | Excess surface mass density $\bar{\Sigma}(<R) - \bar{\Sigma}(R)$ | $h\,M_\odot\,\mathrm{pc}^{-2}$ (physical $R$) |
| $\Sigma_{\mathrm{crit}}$ | Critical surface mass density for lensing geometry | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\gamma_T$ | Tangential gravitational shear | dimensionless |
| $\gamma_\times$ | Cross-component shear at $45^\circ$ (null test) | dimensionless |
| $e_+, e_+^{\mathrm{int}}$ | Measured and intrinsic tangential galaxy ellipticity | dimensionless |
| $\mathcal{R}$ | Ensemble shear responsivity / polarizability | dimensionless |
| $\sigma_{\mathrm{SN}}$ | Intrinsic shape-noise RMS per component | dimensionless |
| $R, r$ | Projected 2D and 3D radial distance from BCG center | $h^{-1}\,\mathrm{kpc}$ or $h^{-1}\,\mathrm{Mpc}$ (physical) |
| $\Delta\rho(r)$ | 3D excess mass density $\rho(r) - \bar{\rho}$ | $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$ |
| $N_{200}$ | Cluster richness: red-sequence galaxies ($L_i > 0.4 L_*$) within $R_{200}^{\mathrm{gal}}$ | dimensionless |
| $L_{200}$ | Total $i$-band luminosity of cluster member galaxies within $R_{200}^{\mathrm{gal}}$ | $L_\odot$ |
| $D_L, D_S, D_{LS}$ | Angular diameter distances (observer–lens, observer–source, lens–source) | $h^{-1}\,\mathrm{Mpc}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR4 imaging, PSF-corrected galaxy shapes, and photometric catalogs used for both cluster selection and background shear measurements (excluding regions with $r$-band extinction $> 0.2$ mag).[^raw]
- [maxBCG](../entities/maxbcg.md) — Photometric red-sequence cluster finder providing the $\sim 130{,}000$ cluster and group sample over $0.1 < z < 0.3$.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — Referenced via the 42-cluster SDSS–RASS pilot study (Sheldon et al. 2001) demonstrating ensemble cluster lensing feasibility.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging and spectroscopic survey providing DR4 data and the main spectroscopic sample for intrinsic alignment tests.[^raw]
- [maxBCG](../entities/maxbcg.md) — Optical cluster catalog and richness/luminosity estimator ($N_{200}$, $L_{200}$).[^raw]
- [ROSAT](../entities/rosat.md) — X-ray mission whose all-sky survey anchored the earlier SDSS cluster lensing pilot study.[^raw]
- [RASS](../entities/rass.md) — ROSAT All-Sky Survey X-ray cluster sample used in the Sheldon et al. (2001) pilot study.[^raw]

## Concepts Covered
- [Stacked Cluster Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Core observable $\Delta\Sigma(R)$ stacked over $20\,h^{-1}\,\mathrm{kpc}$ to $30\,h^{-1}\,\mathrm{Mpc}$ and inverted to 3D $\Delta\rho(r)$.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $N_{200}$ and $i$-band luminosity $L_{200}$ binning, including scatter between $N_{200}$ and true halo richness.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Empirical scaling of $\Delta\Sigma$ with $N_{200}$ and $L_{200}$, demonstrating mass scatter at fixed $N_{200}$.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Empirical contamination bounds derived from SDSS spectroscopic clusters and source photo-$z$ cuts.[^raw]
- [Miscentering](../concepts/miscentering.md) — Potential offset between the brightest cluster galaxy (BCG) center and the true halo mass center, smoothing small-scale $\Delta\Sigma(R)$.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight projection of neighboring large-scale structure galaxies into $N_{200}$ and potential orientation bias violating isotropy.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Lens and source photo-$z$ estimates used for $\Sigma_{\mathrm{crit}}$ and dominant $\sim 10\%$ calibration uncertainty.[^raw]
- [Halo Model](../concepts/halo-model.md) — Physical interpretation of the 1-halo to 2-halo transition across $25\,h^{-1}\,\mathrm{kpc}$ to $30\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Theoretical framework motivating galaxy count vs. halo mass measurements.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Universal running power-law dark matter density profile contrasted against single power-law fits.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Cosmological context for cluster abundance and forthcoming mass-function constraints.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF interpolation from bright stars for galaxy shape corrections.[^raw]

## Limitations & Caveats
- **Non-Weak Shear Regime:** In the inner regions ($\lesssim 100\,h^{-1}\,\mathrm{kpc}$) of the most massive clusters, shear is no longer weak ($\gamma \ll 1$ breaks down), so interpreting reduced shear directly as $\Delta\Sigma$ requires non-linear modeling.[^raw]
- **BCG Light Contamination:** At $\lesssim 50\,h^{-1}\,\mathrm{kpc}$ (the innermost two radial bins), extended light from the brightest cluster galaxy can bias photometry and size measurements of background source galaxies.[^raw]
- **BCG Miscentering:** Choosing the BCG as the cluster center can introduce offsets from the true dark matter potential minimum, convolving the inner $\Delta\Sigma(R)$ profile.[^raw]
- **Richness Scatter & Projection:** Observed $N_{200}$ has a statistical relationship to true halo galaxy counts due to line-of-sight projections and color–redshift degeneracies, which are not modeled in this measurement paper.[^raw]
- **Source Redshift Calibration:** Uncertainties in the background source $n(z)$ dominate the overall $\sim 10\%$ amplitude calibration uncertainty, and intrinsic alignment bounds from spectroscopic clusters (Berlind et al. 2006) are not selected identically to [maxBCG](../entities/maxbcg.md) and are weak below $100\,h^{-1}\,\mathrm{kpc}$.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Sheldon, Erin S. (2009). "Cross-correlation Weak Lensing of SDSS Galaxy Clusters. I. Measurements." 2009ApJ...703.2217S.
