---
type: Source
title: "Cluster Cosmology Constraints from the 2500 deg<SUP>2</SUP> SPT-SZ Survey: Inclusion of Weak Gravitational Lensing Data from Magellan and the Hubble Space Telescope"
description: "First direct weak-lensing mass calibration of the 2500 deg<SUP>2</SUP> SPT-SZ galaxy cluster sample using Magellan/Megacam and HST data, yielding joint constraints on cosmology, neutrino mass, dark energy, and SZ/X-ray scaling relations."
tags: ["cluster-cosmology", "sz-survey", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["Bocquet2019", "2019ApJ...878...55B", "1812.01679"]
bibcode: "2019ApJ...878...55B"
arxiv: "1812.01679"
doi: "10.48550/arXiv.1812.01679"
year: 2019
first_author: "Bocquet, S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:27:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJ...878...55B"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJ...878...55B"
    title: "Cluster Cosmology Constraints from the 2500 deg<SUP>2</SUP> SPT-SZ Survey: Inclusion of Weak Gravitational Lensing Data from Magellan and the Hubble Space Telescope"
    author: "human:bocquet"
    last_modified: "2019-01-01T00:00:00Z"
---

# Bocquet (2019): Cluster Cosmology Constraints from the 2500 deg<SUP>2</SUP> SPT-SZ Survey: Inclusion of Weak Gravitational Lensing Data from Magellan and the Hubble Space Telescope

## Summary
Bocquet et al. (2019) derive cosmological and scaling-relation constraints from the galaxy cluster sample selected in the 2500 deg$^2$ South Pole Telescope Sunyaev-Zel'dovich (SPT-SZ) survey, spanning $0.25 < z < 1.75$ with SZ detection significance $\xi > 5$ (365 candidates, of which 343 are optically confirmed with redshift measurements).[^raw] For the first time in an SPT cluster cosmology analysis, the observable--mass relations are calibrated directly using targeted weak gravitational lensing (WL) observations of 32 clusters within the SPT-SZ sample—19 at $0.28 < z < 0.63$ from Magellan/Megacam and 13 at $0.58 < z < 1.13$ from the *Hubble Space Telescope* (HST)—supplemented by *Chandra* X-ray measurements ($Y_\mathrm{X}$ and $M_\mathrm{gas}$) for 89 clusters across $0.25 < z < 1.75$.[^raw]

Unlike earlier SPT analyses that relied on external WL calibrations and informative priors on the SZ scaling relation, this work places wide, non-informative priors on the SZ and X-ray scaling-relation parameters and simultaneously fits for cosmology, power-law mass and $E(z)$ evolution, and correlated lognormal intrinsic scatter across the SZ, WL, and X-ray observables.[^raw] The WL mass calibration relies on simulation-calibrated priors accounting for halo triaxiality, miscentering, and correlated and uncorrelated large-scale structure along the line of sight, achieving systematic mass uncertainties of $5.6\%$ for Megacam and $9.2\text{--}9.4\%$ for HST.[^raw]

## Key Claims & Measurements
- **Flat $\nu\Lambda$CDM (SPTcl alone: SZ + WL + $Y_\mathrm{X}$):** $\Omega_\mathrm{m} = 0.276 \pm 0.047$, $\sigma_8 = 0.781 \pm 0.037$, and $\sigma_8(\Omega_\mathrm{m}/0.3)^{0.2} = 0.766 \pm 0.025$.[^raw]
- **Flat $\nu\Lambda$CDM (SPTcl + *Planck* TT+lowTEB):** $\Omega_\mathrm{m} = 0.353 \pm 0.027$, $\sigma_8 = 0.761 \pm 0.033$, and $\sum m_\nu = 0.39 \pm 0.19\ \mathrm{eV}$ ($< 0.74\ \mathrm{eV}$ at $95\%$ C.L.).[^raw]
- **Flat $\nu w$CDM (SPTcl alone):** $w = -1.55 \pm 0.41$, $\Omega_\mathrm{m} = 0.299 \pm 0.049$, and $\sigma_8 = 0.766 \pm 0.036$.[^raw]
- **Flat $\nu w$CDM (SPTcl + *Planck* + BAO + SNIa):** $\Omega_\mathrm{m} = 0.305 \pm 0.008$, $\sigma_8 = 0.801 \pm 0.026$, $w = -1.03 \pm 0.04$, and $\sum m_\nu = 0.16 \pm 0.10\ \mathrm{eV}$.[^raw]
- **X-ray scaling relation redshift evolution:** Both the $Y_\mathrm{X}$--mass and $M_\mathrm{gas}$--mass redshift evolutions ($C_{Y_\mathrm{X}}$ and $C_{M_g}$) are consistent with self-similar expectations ($-0.4$ and $0$, respectively) within $1\sigma$.[^raw]
- **X-ray scaling relation mass slopes:** The $Y_\mathrm{X}$--mass slope $B_{Y_\mathrm{X}}$ deviates from self-similarity ($0.6$) at $2.3\sigma$, and the $M_\mathrm{gas}$--mass slope $B_{M_g}$ is steeper than self-similarity ($1$) at $2.5\sigma$; in both cases, the low-redshift subsample ($z < 0.6$) is closer to self-similar than the high-redshift subsample ($z > 0.6$).[^raw]
- **Growth of structure:** Measuring linear structure growth since $z \sim 1.7$ yields results consistent with General Relativity and $\nu\Lambda$CDM, though with a slightly lower amplitude than predicted by *Planck*.[^raw]

## Key Equations & Formalism
- **SZ observable--mass scaling relation:**
  $$\langle\ln\zeta\rangle = \ln A_{\mathrm{SZ}} + B_{\mathrm{SZ}}\ln\left(\frac{M_{500c}\,h_{70}}{4.3\times 10^{14}\,\mathrm{M}_\odot}\right) + C_{\mathrm{SZ}}\ln\left(\frac{E(z)}{E(0.6)}\right)$$
  where $\zeta$ is the unbiased SZ detection significance, $M_{500c}$ is the halo mass within $r_{500c}$, $h_{70} \equiv H_0/(70\ \mathrm{km\ s^{-1}\ Mpc^{-1}})$, and $E(z) \equiv H(z)/H_0$.[^raw]
- **SZ maximization bias (noise bias) relation:**
  $$P(\xi \mid \zeta) = \mathcal{N}\left(\sqrt{\zeta^2 + 3},\, 1\right)$$
  accounting for the three degrees of freedom (sky position and angular core radius) maximized in the multi-scale matched filter for raw detection significance $\xi$.[^raw]
- **Weak-lensing mass calibration relation:**
  $$\langle\ln M_{\mathrm{WL}}\rangle = \ln b_{\mathrm{WL}} + \ln M_{500c}$$
  where $M_{\mathrm{WL}}$ is the weak-lensing inferred mass and $b_{\mathrm{WL}}$ captures the simulation-calibrated WL mass bias.[^raw]
- **Multi-observable correlated scatter matrix:**
  $$\vec{\Sigma}_{\mathrm{multi-obs}} = \begin{pmatrix} \sigma_{\ln\zeta}^2 & \rho_{\mathrm{SZ-WL}}\,\sigma_{\ln\zeta}\,\sigma_{\mathrm{WL}} & \rho_{\mathrm{SZ-X}}\,\sigma_{\ln\zeta}\,\sigma_{\ln Y_{\mathrm{X}}} \\ \rho_{\mathrm{SZ-WL}}\,\sigma_{\ln\zeta}\,\sigma_{\mathrm{WL}} & \sigma_{\mathrm{WL}}^2 & \rho_{\mathrm{WL-X}}\,\sigma_{\mathrm{WL}}\,\sigma_{\ln Y_{\mathrm{X}}} \\ \rho_{\mathrm{SZ-X}}\,\sigma_{\ln\zeta}\,\sigma_{\ln Y_{\mathrm{X}}} & \rho_{\mathrm{WL-X}}\,\sigma_{\mathrm{WL}}\,\sigma_{\ln Y_{\mathrm{X}}} & \sigma_{\ln Y_{\mathrm{X}}}^2 \end{pmatrix}$$
  governing the 3D lognormal intrinsic scatter across $(\ln\zeta, \ln M_{\mathrm{WL}}, \ln Y_{\mathrm{X}})$ at fixed $(M, z, \vec{p})$.[^raw]
- **Posterior cluster mass distribution:**
  $$P(M|\xi, z, \vec p) = \iint dM\, d\zeta\, P(\xi|\zeta) P(\zeta|M, z, \vec p) P(M| z, \vec p)$$
  used to compute $M_{500c}$ and $M_{200c}$ estimates marginalized over scaling-relation and cosmological parameters.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi$ | Raw SPT-SZ cluster detection significance | dimensionless |
| $\zeta$ | Unbiased SZ detection significance | dimensionless |
| $M_{500c}$ | Halo mass enclosed within radius $r_{500c}$ at mean density $500\rho_\mathrm{crit}(z)$ | $\mathrm{M}_\odot$ (scaled by $h_{70}$) |
| $M_{\mathrm{WL}}$ | Weak-lensing inferred cluster mass | $\mathrm{M}_\odot$ |
| $Y_{\mathrm{X}}$ | Core-excised X-ray mass proxy ($M_{\mathrm{gas}} T_{\mathrm{X}}$) | $\mathrm{M}_\odot\ \mathrm{keV}$ |
| $M_{\mathrm{gas}}$ | Cluster X-ray gas mass | $\mathrm{M}_\odot$ |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |
| $h_{70}$ | Dimensionless Hubble constant $H_0/(70\ \mathrm{km\ s^{-1}\ Mpc^{-1}})$ | dimensionless |
| $A_{\mathrm{SZ}}, B_{\mathrm{SZ}}, C_{\mathrm{SZ}}$ | Amplitude, mass slope, and redshift-evolution slope of $\zeta$--$M_{500c}$ relation | dimensionless |
| $\sigma_{\ln\zeta}$ | Lognormal intrinsic scatter in $\zeta$ at fixed mass and redshift | dimensionless |
| $b_{\mathrm{WL}}$ | Weak-lensing mass bias factor | dimensionless |
| $\Omega_{\mathrm{m}}, \sigma_8, w$ | Matter density parameter, linear fluctuation amplitude at $8\ \mathrm{Mpc}/h$, dark energy EoS | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | $\mathrm{eV}$ |

## Data, Mocks & Tools Used
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — 2500 deg$^2$ mm-wave survey at 95, 150, and 220 GHz providing the 343-cluster cosmological sample ($\xi > 5$, $z > 0.25$).[^raw]
- **Magellan/Megacam** (`entities/magellan-megacam`, candidate) — Ground-based optical WL shear profiles for 19 clusters at $0.28 < z < 0.63$.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based ACS WL shear profiles for 13 high-redshift clusters at $0.58 < z < 1.13$.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray follow-up observations of 89 clusters providing $Y_\mathrm{X}$ and $M_\mathrm{gas}$ measurements.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — External primary CMB anisotropies (TT+lowTEB) combined in joint cosmological constraints.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Likelihood and MCMC sampling framework used for parameter inference.[^raw]

## Entities Mentioned
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Primary SZ cluster survey.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray mass-proxy follow-up.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — High-redshift WL follow-up.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — External CMB dataset for joint fits and $\sum m_\nu$ constraints.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Highlighted for future moderate-redshift WL mass calibration overlap.[^raw]
- [SPTpol](../entities/sptpol.md) — Upcoming deeper SPT survey extension.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future high-redshift WL dataset.[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Joint modeling of SZ cluster abundance and multi-observable mass calibration.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — Tinker et al. (2008) HMF used to predict cluster number counts.[^raw]
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Simultaneous calibration of SZ $\zeta$, WL $M_\mathrm{WL}$, and X-ray $Y_\mathrm{X}$ / $M_\mathrm{gas}$ with correlated scatter.[^raw]
- [Cluster miscentering offset](../concepts/miscentering.md) — Modeled in WL mass calibration via numerical simulations.[^raw]
- [$S_8$ / $\sigma_8$ cosmological tension](../concepts/s8-tension.md) — Comparison of cluster $\sigma_8(\Omega_\mathrm{m}/0.3)^{0.2}$ constraints against *Planck* primary CMB.[^raw]

## Limitations & Caveats
- Mass calibration precision is currently limited by the sample size of 32 clusters with WL follow-up data, whereas WL systematic uncertainties ($5.6\%$ for Megacam, $9.2\text{--}9.4\%$ for HST) are sub-dominant.[^raw]
- Cosmological inference relies on the Tinker et al. (2008) halo mass function, which was calibrated on $N$-body simulations near WMAP cosmologies and extrapolated assuming HMF universality.[^raw]
- The analysis assumes spatially flat cosmological models and uninformative flat priors on $\Omega_\nu h^2$, $\Omega_b h^2$, $n_s$, and $h$, which are not constrained by the cluster data alone.[^raw]
- The apparent departure from self-similarity in the $Y_\mathrm{X}$ and $M_\mathrm{gas}$ mass slopes (particularly at $z > 0.6$) may reflect genuine astrophysical mass dependence in the ICM gas fraction or unmodeled effects in SZ selection or scaling.[^raw]

## Key Figures
- `MassRedshift.pdf` — Distribution of the 343 SPT-SZ clusters ($\xi > 5$, $z > 0.25$) in mass and redshift, highlighting the 89 *Chandra* X-ray, 19 Magellan/Megacam WL, and 13 HST WL subsamples.[^raw]
- `analysis_workflow.pdf` — Schematic overview of the joint multi-observable likelihood and mass-calibration analysis workflow.[^raw]
- `dNdzdxi.pdf` — Cluster number count distributions in redshift and SZ detection significance $\xi$.[^raw]
- `Bx.pdf` — Constraints on the X-ray mass-slope parameter ($B_{Y_\mathrm{X}}$ / $B_{M_g}$) across redshift splits.[^raw]
- `SZ_X_params.pdf` — Posterior constraints on the SZ and X-ray observable--mass scaling-relation parameters.[^raw]
- `GTC_LCDM_SPTcl_Planck_nunonu.pdf` — Joint cosmological parameter contours in $\Lambda$CDM for SPTcl and *Planck*.[^raw]
- `GTC_LCDM_SPTcl_Planck_nunonu_sigOm.pdf` — $\sigma_8$--$\Omega_\mathrm{m}$ constraints comparing SPTcl and *Planck* in $\Lambda$CDM.[^raw]
- `GTC_nuLCDM_SPTcl_Planck.pdf` — Cosmological and $\sum m_\nu$ constraints in $\nu\Lambda$CDM for SPTcl and *Planck*.[^raw]
- `GTC_nuwCDM_singleprobes.pdf` — Single-probe constraints in $\nu w$CDM showing closed contours in $\Omega_\mathrm{m}\text{--}\sigma_8\text{--}w$ space from SPTcl.[^raw]
- `GTC_nuwCDM_combprobesonly.pdf` — Combined-probe constraints (SPTcl + *Planck* + BAO + SNIa) in $\nu w$CDM.[^raw]

[^raw]: Bocquet, S. (2019). "Cluster Cosmology Constraints from the 2500 deg<SUP>2</SUP> SPT-SZ Survey: Inclusion of Weak Gravitational Lensing Data from Magellan and the Hubble Space Telescope." 2019ApJ...878...55B.
