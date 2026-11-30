---
type: Source
title: "Cosmological Constraints from Sunyaev-Zel'dovich-selected Clusters with X-Ray Observations in the First 178 deg<SUP>2</SUP> of the South Pole Telescope Survey"
description: "Jointly constrains cosmological parameters and SZ/X-ray observable-mass scaling relations using 18 SPT-SZ clusters (z > 0.3) from 178 deg^2, 14 with Chandra or XMM-Newton X-ray follow-up."
tags: ["cluster-cosmology", "sz-effect", "x-ray-calibration", "author-selection"]
author_selection: true
aliases: ["2013ApJ...763..147B", "1112.5435"]
bibcode: "2013ApJ...763..147B"
arxiv: "1112.5435"
doi: "10.1088/0004-637X/763/2/147"
year: 2013
first_author: "Benson, B. A."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:13:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013ApJ...763..147B"
sources:
  - id: "raw"
    resource: "../../raw/2013ApJ...763..147B"
    title: "Cosmological Constraints from Sunyaev-Zel'dovich-selected Clusters with X-Ray Observations in the First 178 deg<SUP>2</SUP> of the South Pole Telescope Survey"
    author: "human:benson"
    last_modified: "2013-01-01T00:00:00Z"
---

# Benson (2013): Cosmological Constraints from Sunyaev-Zel'dovich-selected Clusters with X-Ray Observations in the First 178 deg<SUP>2</SUP> of the South Pole Telescope Survey

## Summary
This paper presents cosmological constraints derived from Sunyaev-Zel'dovich (SZ)-selected galaxy clusters in the first $178\text{ deg}^2$ of the $2500\text{ deg}^2$ [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) survey combined with X-ray follow-up observations.[^raw] Building on the 21-cluster catalog of Vanderlinde et al. (2010), the authors analyze the 18 clusters at $z > 0.3$, of which 14 have X-ray $Y_X$ measurements from either [Chandra X-ray Observatory](../entities/chandra.md) or [XMM-Newton](../entities/xmm-newton.md).[^raw]

To overcome the cluster mass-calibration uncertainty that limited earlier SZ cluster analyses, the authors implement a self-consistent statistical framework that jointly fits cosmological parameters alongside the SZ significance-mass and X-ray $Y_X$-mass scaling relations while accounting for the SPT selection function.[^raw] Incorporating an externally calibrated $Y_X$–$M_{500}$ relation (Vikhlinin et al. 2009) tightens the $\Lambda$CDM constraint on $\sigma_8$ by a factor of $\sim 1.4$ relative to the SZ-only analysis when combined with CMB data.[^raw]

Beyond flat $\Lambda$CDM, the authors combine the SPT cluster sample with external CMB, baryon acoustic oscillation (BAO), Type Ia supernovae (SNe), and Hubble constant ($H_0$) datasets to constrain extensions including the dark energy equation of state ($w$), the sum of neutrino masses ($\sum m_\nu$), the effective number of relativistic species ($N_{\mathrm{eff}}$), and primordial non-Gaussianity ($f_{\mathrm{NL}}$).[^raw] They also forecast the impact of extending this methodology to the completed $2500\text{ deg}^2$ SPT-SZ survey ($\sim 500$ clusters) with expanded X-ray, weak lensing, and velocity-dispersion mass calibration.[^raw]

## Key Claims & Measurements
- **Cluster sample & completeness:** Uses 18 SZ-selected clusters at $z > 0.3$ (from 21 optically confirmed clusters out of 22 candidates at $\mathrm{S/N} > 5$ in $178\text{ deg}^2$), with 14 clusters having X-ray $Y_X$ measurements; the full 21-cluster sample has median redshift $z = 0.74$ and is predicted to be nearly 100% complete above $M_{500} \sim 6 \times 10^{14}\,h^{-1} M_\odot$ at $z = 0.6$.[^raw]
- **$\Lambda$CDM cluster-only constraint:** The SPT cluster sample (with $H_0$ and BBN priors) constrains $\sigma_8 (\Omega_m / 0.25)^{0.30} = 0.785 \pm 0.037$, with approximately equal contributions from statistical and systematic uncertainties.[^raw]
- **$\Lambda$CDM with CMB:** Combining SPT clusters with SPT and seven-year WMAP CMB power-spectrum data improves constraints on both $\sigma_8$ and $\Omega_m$ by a factor of $1.5$ over CMB data alone, and improves $\sigma_8$ by a factor of $\sim 1.4$ compared to the earlier SPT-only cluster analysis without X-ray data ($\sigma_8 = 0.791 \pm 0.027$).[^raw]
- **Dark energy equation of state ($w$CDM):** Combining SPT clusters with CMB+BAO+SNe yields $w = -0.973 \pm 0.063$, a factor of $1.25$ improvement on $w$ and $1.4$ improvement on $\sigma_8$ over CMB+BAO+SNe without clusters; cluster scaling-relation systematics contribute $\delta w = \pm 0.023$.[^raw]
- **Sum of neutrino masses ($\Lambda$CDM + $\sum m_\nu$):** Adding SPT clusters to CMB+$H_0$ constrains $\sum m_\nu < 0.28\text{ eV}$ (95% confidence), and adding them to CMB+$H_0$+BAO constrains $\sum m_\nu < 0.33\text{ eV}$ (95% confidence), each a factor of $1.4$ improvement over the corresponding dataset without clusters.[^raw]
- **Relativistic species & neutrino mass ($\Lambda$CDM + $N_{\mathrm{eff}}$ + $\sum m_\nu$):** Using CMB+$H_0$+BAO+SPT clusters jointly measures $N_{\mathrm{eff}} = 3.91 \pm 0.42$ and $\sum m_\nu = 0.34 \pm 0.17\text{ eV}$, with $\sum m_\nu < 0.63\text{ eV}$ at 95% confidence.[^raw]
- **Primordial non-Gaussianity ($f_{\mathrm{NL}}$):** Combining CMB and SPT cluster data constrains $f_{\mathrm{NL}}$ to be consistent with zero primordial non-Gaussianity.[^raw]
- **Full $2500\text{ deg}^2$ SPT-SZ forecast:** The completed survey ($\sim 500$ clusters, median $z \sim 0.5$, median $M_{500} \sim 2.3 \times 10^{14}\,M_\odot/h$) with $\gtrsim 50$ $Y_X$-observed clusters is limited by the $Y_X$–$M$ calibration ($\delta w = \pm 0.15$); halving uncertainties in the $Y_X$–$M$ normalization $A_X$ (10% to 5%) and evolution $C_X$ (50% to 25%) via weak lensing ($\sim 35$ clusters) and velocity dispersions ($\sim 100$ clusters) would yield $\sim 8\%$ accuracy on $w$ from clusters+$H_0$+BBN alone.[^raw]

## Key Equations & Formalism
- **Overdensity mass definition ($M_{500}$):** Cluster mass is defined within the spherical radius $r_{500}$ enclosing a mean density of $500\,\rho_{\mathrm{crit}}(z)$, where the critical density at redshift $z$ is:
  $$\rho_{\mathrm{crit}}(z) = \frac{3 H^2(z)}{8 \pi G}$$
  with $H(z)$ the Hubble parameter and $G$ the gravitational constant.[^raw]
- **$\Lambda$CDM cluster abundance degeneracy relation:** The SPT cluster sample constrains the degenerate combination of matter fluctuation amplitude and matter density:
  $$\sigma_8 \left(\frac{\Omega_m}{0.25}\right)^{0.30} = 0.785 \pm 0.037$$
  reflecting the sensitivity of the [Halo Mass Function](../concepts/halo-mass-function.md) to both $\sigma_8$ and $\Omega_m$.[^raw]

*(Note: Detailed likelihood and observable-mass scaling equations for SZ significance and $Y_X$ are in the truncated middle sections of the source text.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi$ | SPT matched-filter SZ detection significance (maximum S/N across filter scales) | dimensionless |
| $Y_X$ | X-ray Compton-like parameter (product of gas mass and temperature) | $10^{14}\,M_\odot\,\mathrm{keV}$ |
| $M_{500}$ | Spherical overdensity mass within $r_{500}$ | $M_\odot$ or $h^{-1} M_\odot$ |
| $r_{500}$ | Radius enclosing mean density $500\,\rho_{\mathrm{crit}}(z)$ | $\mathrm{Mpc}$ |
| $\rho_{\mathrm{crit}}(z)$ | Critical density of the universe at redshift $z$ | $3 H^2(z) / (8\pi G)$ |
| $z$ | Cluster redshift (photometric or spectroscopic) | dimensionless |
| $\sigma_8$ | RMS linear matter density fluctuation in $8\,h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $\Omega_m$ | Present-day total matter density parameter | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | $\mathrm{eV}$ |
| $N_{\mathrm{eff}}$ | Effective number of relativistic species | dimensionless |
| $f_{\mathrm{NL}}$ | Primordial non-Gaussianity parameter | dimensionless |
| $A_X, C_X$ | Normalization and redshift-evolution parameters of the $Y_X$–$M$ relation | dimensionless |

## Data, Mocks & Tools Used
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — 150 GHz SZ maps over $178\text{ deg}^2$ observed in 2008, matched-filter cluster detection, and simulated SZ sky realizations for selection and $\xi$–$M$ calibration.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS X-ray observations providing $Y_X$ measurements for a subset of the 14 X-ray-observed SPT clusters and the external $Y_X$–$M$ calibration.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — EPIC X-ray observations providing $Y_X$ measurements for the remaining X-ray-observed SPT clusters.[^raw]
- [WMAP (7-year)](../entities/wmap.md) — Seven-year CMB power spectrum data combined with SPT CMB measurements.[^raw]
- **Blanco 4m Telescope (MOSAIC)** (`entities/blanco-mosaic`, candidate), [Magellan Telescopes (Baade/Clay)](../entities/magellan.md), **Gemini South (GMOS)** (`entities/gemini-south`, candidate), [Very Large Telescope (VLT)](../entities/vlt.md), and [Spitzer Space Telescope (IRAC)](../entities/spitzer.md) — Optical and infrared imaging/spectroscopy for cluster confirmation and photometric/spectroscopic redshifts.[^raw]

## Entities Mentioned
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Primary SZ cluster survey ($178\text{ deg}^2$ initial catalog and $2500\text{ deg}^2$ full survey) and CMB power spectrum.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray follow-up ($Y_X$ measurements) and future XVP program for 80 clusters.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray follow-up ($Y_X$ measurements).[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Planned weak-lensing mass-calibration observations of SPT clusters.[^raw]
- [Planck Collaboration](../entities/planck.md) — Referenced as one of the contemporaneous SZ cluster surveys.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Referenced as one of the contemporaneous SZ cluster surveys.[^raw]
- [WMAP (7-year)](../entities/wmap.md) — External CMB power-spectrum dataset.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\Lambda$CDM and extended cosmological parameters ($w$, $\sum m_\nu$, $N_{\mathrm{eff}}$, $f_{\mathrm{NL}}$) from SZ-selected cluster counts.[^raw]
- [Multiwavelength Mass Calibration](../concepts/multiwavelength-calibration.md) — Jointly fitting SZ significance-mass and externally calibrated X-ray $Y_X$-mass scaling relations while accounting for selection.[^raw]
- [Mass-Observable Scaling Relation](../concepts/mass-richness-relation.md) — Calibration and systematic uncertainties ($A_X$, $C_X$) of the SZ $\xi$–$M_{500}$ and X-ray $Y_X$–$M_{500}$ relations.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical cluster abundance sensitivity to $\sigma_8$, $\Omega_m$, $w$, $\sum m_\nu$, and $f_{\mathrm{NL}}$.[^raw]
- [Weak Lensing Mass Calibration](../concepts/weak-lensing-deltasigma.md) — Discussed as a future path to reduce $Y_X$–$M$ mass-calibration systematics by a factor of two.[^raw]
- [Sunyaev-Zel'dovich (SZ) Effect](../concepts/sunyaev-zeldovich-effect.md) — Redshift-independent inverse Compton scattering signal used for cluster selection.[^raw]
- [Dark Energy Equation of State ($w$)](../concepts/dark-energy-equation-of-state.md) — Constrained via cluster growth of structure combined with geometric probes.[^raw]
- **Neutrino Mass Sum ($\sum m_\nu$)** (`concepts/neutrino-mass`, candidate) — Upper limits from cluster abundance combined with CMB, $H_0$, and BAO.[^raw]

## Limitations & Caveats
- **Small sample size:** Only 18 clusters at $z > 0.3$ (14 with X-ray $Y_X$) from $178\text{ deg}^2$ are used, leaving constraints limited by both statistical noise and SZ–$Y_X$ scaling uncertainty.[^raw]
- **External X-ray mass calibration systematics:** Cosmological constraints depend on the external $Y_X$–$M_{500}$ calibration (10% uncertainty on normalization $A_X$ and 50% on redshift evolution $C_X$), which sets a systematic floor of $\delta w = \pm 0.15$ for clusters+$H_0$+BBN alone even with larger X-ray samples.[^raw]
- **BAO vs. $H_0$ tension in neutrino mass:** Including BAO data shifts $H_0$ lower relative to the direct $H_0$ prior, relaxing the 95% upper limit on $\sum m_\nu$ from $< 0.28\text{ eV}$ to $< 0.33\text{ eV}$.[^raw]

## Key Figures
- `b11_xsi_yx_scaling.pdf` — Scaling relation between SPT SZ significance $\xi$ and X-ray $Y_X$.[^raw]
- `b11_spt_lcdm.pdf` — $\Lambda$CDM cosmological parameter constraints from SPT clusters and CMB data.[^raw]
- `b11_asz_vs_s8_cmb.pdf` — Joint constraints on the SZ scaling normalization and $\sigma_8$ with CMB data.[^raw]
- `b11_spt_only_wcdm.pdf` — $w$CDM cosmological constraints from the SPT cluster sample.[^raw]
- `b11_spt_bao_sne_wcdm_no_asz.pdf` — $w$CDM constraints combining SPT clusters with BAO and SNe data.[^raw]
- `b11_mnu_vs_s8.pdf` — Joint constraints on the sum of neutrino masses $\sum m_\nu$ and $\sigma_8$.[^raw]
- `b11_spt_h0_bao_mnu_neff.pdf` — Joint constraints on $\sum m_\nu$ and $N_{\mathrm{eff}}$ from SPT clusters, CMB, $H_0$, and BAO.[^raw]
- `b11_s8_vs_fnl.pdf` — Joint constraints on $\sigma_8$ and primordial non-Gaussianity $f_{\mathrm{NL}}$.[^raw]

[^raw]: Benson, B. A. (2013). "Cosmological Constraints from Sunyaev-Zel'dovich-selected Clusters with X-Ray Observations in the First 178 deg<SUP>2</SUP> of the South Pole Telescope Survey." 2013ApJ...763..147B.
