---
type: Source
title: "Improving galaxy cluster selection with the outskirt stellar mass of galaxies"
description: "Compares outskirt stellar mass (M_out) in [50, 100] kpc envelopes from HSC S16A with DES Y3 redMaPPer richness (lambda) as a cluster finder and halo mass proxy using weak gravitational lensing."
tags: ["cluster-cosmology", "weak-lensing", "cluster-selection"]
aliases: ["2025PhRvD.111l3524K", "2410.20205"]
bibcode: "2025PhRvD.111l3524K"
arxiv: "2410.20205"
doi: "10.1103/1j5f-cmkg"
year: 2025
first_author: "Kwiecien, Matthew"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:17:17Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025PhRvD.111l3524K"
sources:
  - id: "raw"
    resource: "../../raw/2025PhRvD.111l3524K"
    title: "Improving galaxy cluster selection with the outskirt stellar mass of galaxies"
    author: "human:kwiecien"
    last_modified: "2025-01-01T00:00:00Z"
---

# Kwiecien (2025): Improving galaxy cluster selection with the outskirt stellar mass of galaxies

## Summary
Optical galaxy cluster abundance measurements offer an independent probe of $S_8$, but clusters selected with the [redMaPPer](../entities/redmapper.md) algorithm exhibit richness-dependent selection biases—primarily driven by line-of-sight projection effects—that distort stacked weak-lensing profiles ($\Delta\Sigma$) and complicate mass calibration.[^raw] This paper evaluates an alternative cluster mass proxy, outskirt stellar mass ($M_{\mathrm{out}}$), defined as the total stellar mass within a $[50, 100]\,\mathrm{kpc}$ radial envelope centered on a massive galaxy, which traces the *ex-situ* stellar component and intracluster light (ICL) assembled via dry mergers.[^raw]

Using overlapping footprints from the [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) cluster catalog ($603$ clusters) and a massive-galaxy catalog from the [Hyper Suprime-Cam (HSC)](../entities/hsc.md) S16A data release ($608$ $M_{\mathrm{out}}$-selected galaxies at $0.19 < z < 0.51$), the authors match and categorize cluster detections and measure stacked weak-lensing $\Delta\Sigma$ profiles from the HSC S16A $i$-band shape catalog.[^raw] They find that $M_{\mathrm{out}}$ exhibits scatter with halo mass comparable to $\lambda$, avoids the $R \sim 1\,\mathrm{Mpc}$ $\Delta\Sigma$ excess seen in $\lambda$-selected samples, and carries independent information about the underlying halo mass.[^raw]

## Key Claims & Measurements
- In the overlapping [DES Year 3](../entities/des-y3.md) and [HSC](../entities/hsc.md) S16A footprint ($\sim 136\,\mathrm{deg}^2$ total HSC S16A WIDE layer), the sample comprises $603$ [redMaPPer](../entities/redmapper.md) clusters and $608$ $M_{\mathrm{out}}$-selected galaxies in the redshift range $0.19 < z < 0.51$.[^raw]
- $M_{\mathrm{out}}$ and [redMaPPer](../entities/redmapper.md) richness $\lambda$ exhibit consistent scatter ($\sigma$) with halo mass and a similar dependence on $M_{\mathrm{halo}}$ across the mass range probed.[^raw]
- Samples selected by $\lambda$ introduce features into the measured $\Delta\Sigma$ profile—manifesting as a bump around $R = 1\,\mathrm{Mpc}$—that are not well fit by a log-normal scatter-only model, whereas $M_{\mathrm{out}}$-selected samples do not show these features and are well fit by a simple log-normal and constant Gaussian scatter model.[^raw]
- The fraction of satellite galaxies in the $M_{\mathrm{out}}$-selected sample decreases sharply above $\log_{10}(M_{\mathrm{out}}/M_\odot) > 11$ (corresponding to $\lambda > 20$) and increases at lower $M_{\mathrm{out}}$.[^raw]
- Clusters detected by only one proxy tend to have higher scatter $\sigma$, and [redMaPPer](../entities/redmapper.md) detects more single-detection clusters at low $\lambda$.[^raw]
- Both $\lambda$ and $M_{\mathrm{out}}$ contain independent information about the underlying dark matter halo mass, suggesting that combining them could yield a lower-scatter mass proxy with higher purity at low halo masses.[^raw]
- For matched [redMaPPer](../entities/redmapper.md) and HSC clusters, the $\lambda$–$M_{\mathrm{out}}$ scaling relation has a slope of $0.38 \pm 0.09$, intercept $2.5 \pm 0.09$, and scatter $\sigma = 0.49 \pm 0.02$ at pivot mass $M_{\mathrm{pivot}} = 6.96 \times 10^{10}\,M_\odot$.[^raw]
- When running [redMaPPer](../entities/redmapper.md) in forced (`runcat`) mode on $M_{\mathrm{out}}$-selected clusters with $\log_{10}(M_{\mathrm{out}}/M_\odot) > 10.63$, the scaling relation yields slope $0.55 \pm 0.08$, intercept $2.1 \pm 0.06$, and scatter $\sigma = 0.59 \pm 0.02$ at $M_{\mathrm{pivot}} = 6.15 \times 10^{10}\,M_\odot$.[^raw]
- Spectroscopic membership checks on matched [redMaPPer](../entities/redmapper.md) satellites and central galaxies find at most two clear spurious cluster members ($v_{\mathrm{disp}} > 3000\,\mathrm{km\,s^{-1}}$ or $|z_{\mathrm{sat}} - z_{\mathrm{cent}}| > 0.01$) and two borderline members.[^raw]

## Key Equations & Formalism
- Structure growth parameter $S_8$:
  $$S_8 \equiv \left( \frac{\Omega_{\mathrm{m}}}{0.3} \right)^{0.5} \sigma_8$$
  where $\Omega_{\mathrm{m}}$ is the present-day mean matter density and $\sigma_8$ is the RMS amplitude of linear matter fluctuations smoothed over $8\,h^{-1}\,\mathrm{Mpc}$ spheres.[^raw]
- Virial halo mass definition:
  $$M_{\mathrm{vir}} = \frac{4\pi}{3} r_{\mathrm{vir}}^3 \rho_{\mathrm{crit}} \Delta_c$$
  where $r_{\mathrm{vir}}$ is the virial radius, $\rho_{\mathrm{crit}}$ is the critical density, and $\Delta_c$ is the virial overdensity threshold.[^raw]
- Matched $\lambda$–$M_{\mathrm{out}}$ log-normal scaling relation:
  $$\ln{\lambda} = (0.38 \pm 0.09) \ln \left(\frac{M_{\mathrm{out}}}{M_{\mathrm{pivot}}}\right) + (2.5 \pm 0.09)$$
  with scatter $\sigma = 0.49 \pm 0.02$ and $M_{\mathrm{pivot}} = 6.96 \times 10^{10}\,M_\odot$.[^raw]
- Forced-mode (`runcat`) $\lambda_{\mathrm{rc}}$–$M_{\mathrm{out}}$ log-normal scaling relation (for $\log_{10}(M_{\mathrm{out}}/M_\odot) > 10.63$):
  $$\ln{\lambda_{\mathrm{rc}}} = (0.55 \pm 0.08) \ln \left(\frac{M_{\mathrm{out}}}{M_{\mathrm{pivot}}}\right) + (2.1 \pm 0.06)$$
  with scatter $\sigma = 0.59 \pm 0.02$ and $M_{\mathrm{pivot}} = 6.15 \times 10^{10}\,M_\odot$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\mathrm{out}}$ | Outskirt stellar mass within a $[50, 100]\,\mathrm{kpc}$ radial envelope centered on a massive galaxy | $M_\odot$ (often quoted as $\log_{10}(M_{\mathrm{out}}/M_\odot)$) |
| $\lambda$ | [redMaPPer](../entities/redmapper.md) optical cluster richness | dimensionless |
| $\lambda_{\mathrm{rc}}$ | Forced-mode (`runcat`) [redMaPPer](../entities/redmapper.md) richness at $M_{\mathrm{out}}$-selected positions | dimensionless |
| $\Delta\Sigma$ | Stacked weak-lensing excess surface mass density profile | $M_\odot\,\mathrm{pc}^{-2}$ |
| $M_{\mathrm{vir}}$ | Dark matter halo virial mass | $M_\odot$ ($\log_{10}(M_{\mathrm{vir}}/M_\odot)$ with $H_0=70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) |
| $\sigma$ | Scatter in observable–halo mass or $\lambda$–$M_{\mathrm{out}}$ scaling relation | dex / natural log |
| $M_{\mathrm{pivot}}$ | Pivot outskirt stellar mass in the $\lambda$–$M_{\mathrm{out}}$ scaling relation | $M_\odot$ |
| $S_8$ | Amplitude of matter fluctuations, $(\Omega_{\mathrm{m}}/0.3)^{0.5}\sigma_8$ | dimensionless |
| $\Omega_{\mathrm{m}}$ | Present-day mean matter energy density parameter | dimensionless ($\Omega_{\mathrm{m}} = 0.3$ fiducial) |
| $\sigma_8$ | RMS linear matter fluctuation amplitude in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $z_{\mathrm{best}}$ | Galaxy redshift (spectroscopic if available, otherwise photometric) | dimensionless |

## Data, Mocks & Tools Used
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — S16A WIDE-layer $grizY$ imaging ($\sim 136\,\mathrm{deg}^2$, $5\sigma$ point-source depth $26.0\,\mathrm{mag}$, $0.168\,\mathrm{arcsec}$ pixels) for $M_{\mathrm{out}}$ measurements and $i$-band re-Gaussianization shape catalog for $\Delta\Sigma$ weak lensing.[^raw]
- [DES Year 3](../entities/des-y3.md) — Year 3 [redMaPPer](../entities/redmapper.md) optical cluster catalog overlapping the HSC S16A footprint.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder run in standard and forced (`runcat`) percolation modes.[^raw]
- **frankenz** (`entities/frankenz`, candidate) — Photometric redshift estimation algorithm for HSC source galaxies.[^raw]

## Entities Mentioned
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Source of $M_{\mathrm{out}}$ massive-galaxy catalog and S16A weak-lensing shapes.[^raw]
- [Subaru Telescope](../entities/subaru.md) — 8.2m telescope hosting HSC.[^raw]
- [DES Year 3](../entities/des-y3.md) — Source of the [redMaPPer](../entities/redmapper.md) cluster catalog.[^raw]
- [DES Year 1](../entities/des-y1.md) — Prior DES cluster cosmology and cosmic shear results referenced for $S_8$ context.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Collaboration and survey footprint.[^raw]
- [redMaPPer](../entities/redmapper.md) — Baseline optical richness ($\lambda$) cluster finder.[^raw]
- [Planck](../entities/planck.md) — Early-universe CMB $S_8$ constraint used as baseline for tension discussion.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — CMB and CMB-lensing $S_8$ measurements referenced.[^raw]
- [KiDS](../entities/kids.md) — Weak-lensing cosmic shear $S_8$ measurement referenced.[^raw]
- [HSC Year 3](../entities/hsc-y3.md) — Weak-lensing $S_8$ measurements referenced.[^raw]
- [DESI](../entities/desi.md) — Spectroscopic survey cited for calibrating satellite fractions in $M_{\mathrm{out}}$-selected samples.[^raw]
- [Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage-IV optical survey poised to benefit from $M_{\mathrm{out}}$ cluster selection.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\Omega_{\mathrm{m}}$, $\sigma_8$, and $S_8$ via cluster abundances and mass calibration.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — [redMaPPer](../entities/redmapper.md) $\lambda$ as the baseline optical mass proxy.[^raw]
- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — Primary observable used to calibrate mass and compare scatter between $\lambda$ and $M_{\mathrm{out}}$.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Richness-dependent $\Delta\Sigma$ boost around $R = 1\,\mathrm{Mpc}$ in $\lambda$-selected clusters, absent in $M_{\mathrm{out}}$-selected samples.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight interloping structure driving selection bias in $\lambda$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Scaling relations and scatter between halo mass, $\lambda$, and $M_{\mathrm{out}}$.[^raw]
- [Miscentering](../concepts/miscentering.md) — Centering validation comparing [redMaPPer](../entities/redmapper.md) central galaxies and matched satellites.[^raw]
- [Percolation](../concepts/percolation.md) — Percolation cuts applied when running [redMaPPer](../entities/redmapper.md) in forced mode ranked by $M_{\mathrm{out}}$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical abundance of dark matter halos probed by cluster counts.[^raw]
- [$S_8$ Tension](../concepts/s8-tension.md) — Motivation for low-systematic cluster mass proxies.[^raw]
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — Diffuse stellar component in the $30$–$80\,\mathrm{kpc}$ transition region sampled by $M_{\mathrm{out}}$.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source galaxy photo-$z$ estimation and dilution corrections.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Local $S_8$ probes compared against cluster cosmology.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Low-redshift $S_8$ probe referenced from [ACT](../entities/act.md).[^raw]

## Limitations & Caveats
- The overlapping [DES Year 3](../entities/des-y3.md) and [HSC](../entities/hsc.md) S16A footprint yields a modest sample ($603$ [redMaPPer](../entities/redmapper.md) clusters and $608$ $M_{\mathrm{out}}$ galaxies), limiting statistical power—for instance, $\Delta\Sigma$ comparisons of centering offsets and combined-proxy scatter gains are currently restricted to $\lambda < 20$ or limited by error-bar size.[^raw]
- Satellite contamination in $M_{\mathrm{out}}$-selected samples increases at lower $M_{\mathrm{out}}$ ($\log_{10}(M_{\mathrm{out}}/M_\odot) \le 11$), requiring spectroscopic calibration (e.g., with [DESI](../entities/desi.md)) before extending to lower halo masses in cosmology.[^raw]
- Blending from multiple cores in massive galaxies is an important systematic in $M_{\mathrm{out}}$ measurements that must be accounted for.[^raw]
- Constructing a single combined $\lambda$–$M_{\mathrm{out}}$ mass proxy and deriving its cosmological mass–observable relation is left for future work.[^raw]

## Key Figures
- `16_19_des_overlap.pdf` — Survey footprint overlap between DES Y3 (grey) and HSC S16A (blue).[^raw]
- `footprint.pdf` — Detailed spatial distribution of the $603$ DES Y3 [redMaPPer](../entities/redmapper.md) central galaxies (red crosses) and $608$ HSC $M_{\mathrm{out}}$-selected galaxies (blue pluses) at $0.19 < z < 0.51$.[^raw]
- `match_nc_offsets_NMATCHNC_MATCHNC_NMATCH.pdf` — Line-of-sight and transverse physical offsets between [redMaPPer](../entities/redmapper.md) central galaxies and matched satellites for centering and membership validation.[^raw]
- `mout_richness_relation.png` — Scaling relation between [redMaPPer](../entities/redmapper.md) richness $\lambda$ and $M_{\mathrm{out}}$ for matched clusters.[^raw]
- `mout_richness_relation_runcat.png` — Scaling relation between forced-mode (`runcat`) [redMaPPer](../entities/redmapper.md) richness $\lambda_{\mathrm{rc}}$ and $M_{\mathrm{out}}$.[^raw]
- `double_core.png`, `double_core_blank.png`, `double_core_mid.png` — Illustrations of multiple-core blending in $M_{\mathrm{out}}$ measurements.[^raw]
- `mass_bin2_sub_bin_richness_hsc_bt_plot_all.pdf`, `mass_bin3_sub_bin_richness_hsc_bt_plot_all.pdf` — Weak-lensing $\Delta\Sigma$ profiles in $M_{\mathrm{out}}$ bins subdivided by richness.[^raw]
- `richness_bin2_mass_sub_bins_hsc_bt_plot_all.pdf`, `richness_bin3_mass_sub_bins_hsc_bt_plot_all.pdf` — Weak-lensing $\Delta\Sigma$ profiles in richness bins subdivided by $M_{\mathrm{out}}$.[^raw]
- `mass_bin_2_resampled.pdf`, `mass_bin_3_resampled.pdf` — Resampled $M_{\mathrm{out}}$ bin $\Delta\Sigma$ comparisons.[^raw]
- `diagrams_horizontal_legend.pdf` — Horizontal legend diagram for cluster match categorization.[^raw]

[^raw]: Kwiecien, Matthew (2025). "Improving galaxy cluster selection with the outskirt stellar mass of galaxies." 2025PhRvD.111l3524K.
