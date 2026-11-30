---
type: Source
title: "Stellar-to-halo mass relation of cluster galaxies"
description: "Measures the stellar-to-halo mass relation of redMaPPer cluster satellite galaxies as a function of projected cluster-centric distance using galaxy-galaxy weak lensing across DES-SV, CFHTLenS, and CS82, finding evidence for tidal stripping of dark matter subhaloes."
tags: ["cluster-cosmology", "galaxy-galaxy-lensing", "tidal-stripping"]
aliases: ["2017MNRAS.471.1153N", "1703.03348"]
bibcode: "2017MNRAS.471.1153N"
arxiv: "1703.03348"
doi: "10.48550/arXiv.1703.03348"
year: 2017
first_author: "Niemiec, Anna"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:02Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.471.1153N"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.471.1153N"
    title: "Stellar-to-halo mass relation of cluster galaxies"
    author: "human:niemiec"
    last_modified: "2017-01-01T00:00:00Z"
---

# Niemiec (2017): Stellar-to-halo mass relation of cluster galaxies

## Summary
This paper investigates tidal stripping of dark matter subhaloes hosting satellite galaxies in galaxy clusters using stacked galaxy-galaxy weak lensing.[^raw] Because stellar mass is concentrated at the centre of galaxies and star formation is largely quenched upon accretion, stellar mass serves as an observational proxy for subhalo mass at infall, while projected cluster-centric distance $R_{\rm s}$ traces time since accretion.[^raw] By splitting [redMaPPer](../entities/redmapper.md) satellite galaxies ($P_{\rm mem} > 0.8$) into bins of stellar mass and projected cluster-centric distance, the authors measure the satellite dark matter halo mass $M_{\rm sat}$ relative to stellar mass $M_*$ using shear catalogues from [DES](../entities/des.md) Science Verification (DES-SV), [CFHTLenS](../entities/cfhtlens.md), and **CFHT Stripe 82 (CS82)** (`entities/cs82`, candidate) covering $393\ \mathrm{deg}^2$.[^raw]

To interpret the measured excess surface mass density $\Delta\Sigma(R)$ up to $1.8\,h^{-1}\mathrm{Mpc}$, the authors construct a four-term [Halo Model](../concepts/halo-model.md) comprising a point-mass stellar component, a smoothly truncated [NFW Profile](../concepts/nfw-profile.md) for the satellite subhalo, a host cluster halo term weighted by the observed satellite radial distribution $P(R_{\rm s}) = N_{\rm sat}(R_{\rm s})$, and a two-halo term.[^raw] For satellites in cluster outskirts, the measured stellar-to-halo mass relation agrees with theoretical expectations for central galaxies, whereas satellites closer to the cluster centre exhibit smaller subhalo masses at fixed stellar mass, providing evidence for tidal stripping in dense environments.[^raw]

## Key Claims & Measurements
- Combined weak lensing shear dataset from DES-SV, [CFHTLenS](../entities/cfhtlens.md), and **CS82** (`entities/cs82`, candidate) spans $393\ \mathrm{deg}^2$ with a total effective weighted source density of $n_{\rm eff} = 7.8\ \mathrm{galaxies/arcmin}^2$ (assuming WMAP7 cosmology: $\Omega_{\rm M} = 0.27$, $\Omega_\Lambda = 0.73$, $h = 0.70$, $\sigma_8 = 0.81$, $w = -1$).[^raw]
- Satellites are analysed in three stellar mass bins ($10 < \log(M_*/M_\odot) < 10.5$, $10.5 < \log(M_*/M_\odot) < 11$, and $11 < \log(M_*/M_\odot) < 11.5$) and two projected cluster-centric radial bins ($0.1\,h^{-1}\mathrm{Mpc} < R_{\rm s} < 0.55\,h^{-1}\mathrm{Mpc}$ and $0.55\,h^{-1}\mathrm{Mpc} < R_{\rm s} < 1\,h^{-1}\mathrm{Mpc}$).[^raw]
- Measured tidal stripping factors are $\tau^{\rm inter}_{\rm strip} = 83^{+15}_{-69}\%$ for the intermediate stellar mass bin and $\tau^{\rm high}_{\rm strip} = 69^{+26}_{-114}\%$ for the high stellar mass bin.[^raw]
- Posterior probability ratios favour a $\tau_{\rm strip} = 0.75$ stripping scenario over no stripping ($\tau_{\rm strip} = 0$): $P(\tau_{\rm strip} = 0.75) = 0.59$ vs. $P(\tau_{\rm strip} = 0) = 0.28$ for the intermediate mass sample, and $P(\tau_{\rm strip} = 0.75) = 0.84$ vs. $P(\tau_{\rm strip} = 0) = 0.43$ for the high mass sample.[^raw]
- Projected NFW fits to the satellite surface number density profiles yield concentrations of $3$, $3.4$, and $3.7$ (from low to high $M_*$) for the full sample, and $4.3$, $4.4$, and $4.5$ for the $P_{\rm mem} > 0.8$ fiducial sample.[^raw]
- Using 15 $55\ \mathrm{deg}^2$ lightcones from the **BigMultiDark Planck (BigMDPL)** (`entities/bigmdpl`, candidate) simulation, the four-term model recovers $M_{\rm 1h} = (1.42 \pm 0.07) \times 10^{12}\,h^{-1}M_\odot$ and $M_{\rm host} = (2.20 \pm 0.20) \times 10^{14}\,h^{-1}M_\odot$ for haloes in $1\times 10^{12} < M_{\rm h}/h^{-1}M_\odot < 2\times 10^{12}$ ($f_{\rm sat} = 0.09$), with simulation mass resolution ($2.35 \times 10^{10}\,h^{-1}M_\odot$) damping the signal at $R < 0.3\,h^{-1}\mathrm{Mpc}$.[^raw]
- Line-of-sight contamination tests in BigMDPL ($37\%$ contamination in the inner bin, $65\%$ in the outer bin) reduce the recovered $\log(M_{\rm sat}/h^{-1}M_\odot)$ from $13.02 \pm 0.03$ to $12.88 \pm 0.03$ (inner) and from $13.00 \pm 0.04$ to $12.86 \pm 0.04$ (outer), corresponding to a $1\%$ upward correction to the measurements.[^raw]
- Restricting to clusters with central probability $> 0.5$ has no significant impact on the lensing signal beyond larger statistical errors.[^raw]

## Key Equations & Formalism
- Excess surface mass density observable in comoving units:
  $$\Delta\Sigma(R) = \Sigma_{\rm crit}\gamma_{\rm t}(R) = \bar{\Sigma}(<R) - \bar{\Sigma}(R)$$
  where $\gamma_{\rm t}(R)$ is the tangential shear, $\bar{\Sigma}(<R)$ is the mean surface density within a disk of radius $R$, $\bar{\Sigma}(R)$ is the mean surface density at $R$, and $\Sigma_{\rm crit} = \frac{c^2}{4\pi G}\frac{D_{\rm s}}{D_{\rm l}D_{\rm ls}}\frac{1}{(1+z_{\rm l})^2}$ is the comoving critical surface density.[^raw]
- Four-term satellite halo model (with $f_{\rm sat} = 1$ for the fiducial satellite sample):
  $$\Delta\Sigma = \Delta\Sigma_{\rm star} + \Delta\Sigma_{\rm sat} + f_{\rm sat}\Delta\Sigma_{\rm host} + \Delta\Sigma_{\rm 2h}$$
  combining the point-mass stellar term ($\Delta\Sigma_{\rm star}(R) = M_*/R^2$), the truncated satellite subhalo term, the weighted host cluster term, and the two-halo term.[^raw]
- Smoothly truncated NFW density profile for satellite subhaloes:
  $$\rho(r) = \frac{\rho_{\rm crit}\delta_{\rm c}}{(r/r_{\rm s})(1+r/r_{\rm s})^2(1+(r/r_{\rm t})^2)}$$
  with truncation radius fixed at $r_{\rm t} = 2r_{200}$, scale radius $r_{\rm s} = r_{200}/c$, and concentration $c = c_0/(1+z)$ where $c_0 = 4.67(M_{200}/10^{14}h^{-1}M_\odot)^{-0.11}$.[^raw]
- Mean host halo contribution stacked over projected satellite-to-centre distances $R_{\rm s} \in [r_1, r_2]$:
  $$\Delta\Sigma_{\rm host}(R, M_{\rm host}) = \frac{\int_{r_1}^{r_2} \Delta\Sigma_{\rm 1host}(R, R_{\rm s}, M_{\rm host}) P(R_{\rm s})\,\mathrm{d}R_{\rm s}}{\int_{r_1}^{r_2} P(R_{\rm s})\,\mathrm{d}R_{\rm s}}$$
  where $P(R_{\rm s}) = N_{\rm sat}(R_{\rm s})$ is smoothed with second-order polynomials in each radial bin.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma(R)$ | Excess surface mass density profile | $h\,M_\odot\,\mathrm{pc}^{-2}$ (comoving) |
| $\Sigma_{\rm crit}$ | Critical surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ (comoving) |
| $\gamma_{\rm t}(R)$ | Tangential lensing shear | dimensionless |
| $M_*$ | Median satellite galaxy stellar mass | $M_\odot$ |
| $M_{\rm sat}$ | Satellite dark matter subhalo mass | $h^{-1}M_\odot$ |
| $M_{\rm host}$ | Average host cluster halo mass | $h^{-1}M_\odot$ |
| $R_{\rm s}$ | Projected distance from satellite to cluster centre | $h^{-1}\mathrm{Mpc}$ |
| $r_{\rm t}$ | NFW truncation radius ($r_{\rm t} = 2r_{200}$) | $h^{-1}\mathrm{Mpc}$ |
| $c$ | Halo concentration ($r_{200}/r_{\rm s}$) | dimensionless |
| $f_{\rm sat}$ | Fraction of satellite galaxies in the lens sample | dimensionless |
| $P_{\rm mem}$ | Cluster membership probability | dimensionless |
| $\tau_{\rm strip}$ | Tidal stripping factor | dimensionless / $\%$ |
| $n_{\rm eff}$ | Effective weighted background source density | $\mathrm{galaxies/arcmin}^2$ |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — DES-SV weak lensing shear catalogue contributing to the $393\ \mathrm{deg}^2$ source sample.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — weak lensing shear catalogue ($7,511,368$ uncut objects; $75\%$ retained with $0.2 < z < 1.3$).[^raw]
- **CFHT Stripe 82 (CS82)** (`entities/cs82`, candidate) — $173\ \mathrm{deg}^2$ $i$-band weak lensing shear catalogue ($4,381,917$ initial objects; $87\%$ retained with $0.2 < z < 1.3$).[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster and satellite membership catalogue ($P_{\rm mem} > 0.8$).[^raw]
- **BigMultiDark Planck (BigMDPL)** (`entities/bigmdpl`, candidate) / [MultiDark](../entities/multidark.md) — $2.5\,h^{-1}\mathrm{Gpc}$, $3840^3$-particle N-body simulation used to build 15 $55\ \mathrm{deg}^2$ lightcones for model verification and contamination tests.[^raw]
- **BDM** (`entities/bdm`, candidate) — Bound Density Maximum halo/subhalo finder used on BigMDPL.[^raw]
- **GLAMER** (`entities/glamer`, candidate) — ray-tracing code used to simulate lensing on BigMDPL lightcones.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — DES-SV shear catalogue.
- [CFHTLenS](../entities/cfhtlens.md) — weak lensing source catalogue.
- **CFHT Stripe 82 (CS82)** (`entities/cs82`, candidate) — $173\ \mathrm{deg}^2$ weak lensing source catalogue.
- [redMaPPer](../entities/redmapper.md) — cluster and satellite member catalogue.
- [SDSS](../entities/sdss.md) — context for prior group satellite lensing measurements.
- [KiDS](../entities/kids.md) — context for prior DR2 lensing comparisons.
- [GAMA](../entities/gama.md) — context for prior spectroscopic group/cluster satellite studies.
- [HST](../entities/hst.md) — context for individual-cluster subhalo lensing in Cl0024+16.
- [Subaru](../entities/subaru.md) — context for Coma cluster subhalo lensing.
- [WMAP](../entities/wmap.md) — WMAP7 fiducial cosmological parameters.
- [MultiDark](../entities/multidark.md) — parent simulation suite of **BigMultiDark Planck (BigMDPL)** (`entities/bigmdpl`, candidate).

## Concepts Covered
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — primary statistical probe of satellite subhalo masses.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — comoving $\Delta\Sigma(R)$ observable and four-term modelling.
- **Stellar-to-Halo Mass Relation** (`concepts/stellar-to-halo-mass-relation`, candidate) — $M_{\rm sat}^{\rm DM}/M_{\rm sat}^{\rm star}$ measured as a function of cluster-centric radius.
- **Tidal Stripping** (`concepts/tidal-stripping`, candidate) — dark matter mass loss of infalling subhaloes quantified via $\tau_{\rm strip}$.
- [Halo Model](../concepts/halo-model.md) — four-term decomposition ($\Delta\Sigma_{\rm star}$, $\Delta\Sigma_{\rm sat}$, $\Delta\Sigma_{\rm host}$, $\Delta\Sigma_{\rm 2h}$).
- [NFW Profile](../concepts/nfw-profile.md) — smoothly truncated NFW profile for subhaloes and NFW profile for host clusters.
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — redshift-dependent mass-concentration relation used to fix $c(M_{200}, z)$.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — motivation for stellar mass remaining stable after accretion.
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight non-member contamination tested in BigMDPL.
- [Miscentering](../concepts/miscentering.md) — tested via cluster central probability $> 0.5$ cut.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — source redshift cuts ($0.2 < z < 1.3$ vs. $\textsc{ODDS} > 0.5$) with $\sigma_z \sim 0.04(1+z)$.
- [Galaxy Bias](../concepts/galaxy-bias.md) — scale-dependent halo bias $b_{\rm h}(M)\zeta(r)$ in the two-halo term.

## Limitations & Caveats
- Star formation after accretion could partly contribute to shifts in the stellar-to-halo mass relation, requiring joint modelling of dark matter and stellar mass coevolution to disentangle from pure dark matter stripping.[^raw]
- Statistical uncertainties remain broad (e.g., $\tau^{\rm inter}_{\rm strip} = 83^{+15}_{-69}\%$ and $\tau^{\rm high}_{\rm strip} = 69^{+26}_{-114}\%$) due to the $393\ \mathrm{deg}^2$ survey area.[^raw]
- Line-of-sight non-satellite galaxies contaminate even the $P_{\rm mem} > 0.8$ sample ($37\%$ inner, $65\%$ outer in BigMDPL tests), slightly suppressing small-scale $\Delta\Sigma$ and requiring a $1\%$ upward mass correction.[^raw]
- In BigMDPL validation, the finite particle mass resolution ($2.35 \times 10^{10}\,h^{-1}M_\odot$) damps the simulated lensing signal at $R < 0.3\,h^{-1}\mathrm{Mpc}$.[^raw]
- The host halo model assumes a single average host mass $M_{\rm host}$ per bin and neglects a central baryonic component in the host clusters.[^raw]

## Key Figures
- `host_M105-11_oneplt_new.pdf` — Host halo lensing signals at different satellite distances $R_{\rm s} \in [0.12, 0.52]\,h^{-1}\mathrm{Mpc}$ for $M_{\rm host} = 10^{14}\,h^{-1}M_\odot$, comparing uniform weighting vs. $P(R_{\rm s}) = N_{\rm sat}(R_{\rm s})$ weighting.[^raw]
- `fit_Nsat_2pol2_notnorm_new.pdf` — Satellite spatial distributions $N_{\rm sat}(R_{\rm s})$ in the three stellar mass bins with second-order polynomial fits in each cluster-centric bin.[^raw]
- `Dsig_M1-2e12_new.pdf` — BigMultiDark simulation lensing signal for haloes with $M_{\rm 1h} \in [1\times 10^{12}, 2\times 10^{12}]\,h^{-1}M_\odot$ and best-fit model.[^raw]
- `dsigma_dz05-0007_forpaper_new.pdf` — Comparison of BigMDPL satellite lensing signals for pure ($|z_{\rm gal}-z_{\rm host}| \le 0.0007$) and contaminated ($|z_{\rm gal}-z_{\rm host}| \le 0.05$) samples.[^raw]
- `cs82_vs_cfhtlens_vs_dessva1_new2.pdf` — Consistency comparison of satellite and host mass measurements across CS82, CFHTLenS, and DES-SV.[^raw]
- `CS82_CFHTLenS_comp_new.pdf` — Best-fit satellite masses in inner and outer radial bins for CFHTLenS and CS82 under different photo-$z$ cuts (all sources, $\textsc{ODDS} > 0.5$, and $0.2 < z < 1.3$).[^raw]
- `all_dsigs_NEW_withcontours_nodetails.pdf` — Combined $\Delta\Sigma$ measurements and model contours across stellar mass and radial bins.[^raw]
- `Z_hist_new_v2.pdf` — Redshift distribution histogram.[^raw]
- `Mstar-Zsat_hist_norm_combined_Rbin1-2_new.pdf` — Normalized stellar mass and satellite redshift distributions in the two radial bins.[^raw]
- `cornerplt_M10-105_Rbin1.pdf`, `cornerplt_M10-105_Rbin2.pdf`, `cornerplt_M105-11_Rbin1.pdf`, `cornerplt_M105-11_Rbin2.pdf`, `cornerplt_M11-115_Rbin1.pdf`, `cornerplt_M11-115_Rbin2.pdf` — Posterior corner plots for the three stellar mass bins across the inner and outer radial bins.[^raw]

[^raw]: Niemiec, Anna (2017). "Stellar-to-halo mass relation of cluster galaxies." 2017MNRAS.471.1153N.
