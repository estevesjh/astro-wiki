---
type: Source
title: "Physical properties of SDSS satellite galaxies in projected phase space"
description: "Uses projected phase-space zones calibrated on YZiCS simulations to measure how SDSS DR7 satellite sSFR, stellar age, metallicity, and [alpha/Fe] evolve with mean infall time at fixed stellar and host halo mass."
tags: ["galaxy-evolution", "galaxy-quenching", "sdss"]
aliases: ["2019MNRAS.484.1702P", "1901.04238"]
bibcode: "2019MNRAS.484.1702P"
arxiv: "1901.04238"
doi: "10.48550/arXiv.1901.04238"
year: 2019
first_author: "Pasquali, A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:16:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.484.1702P"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.484.1702P"
    title: "Physical properties of SDSS satellite galaxies in projected phase space"
    author: "human:pasquali"
    last_modified: "2019-01-01T00:00:00Z"
---

# Pasquali (2019): Physical properties of SDSS satellite galaxies in projected phase space

## Summary
Pasquali et al. (2019) investigate how host environment and time since infall jointly shape the physical properties of satellite galaxies in the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release 7 (DR7). Combining the Wang et al. (2014) group catalogue with stellar population parameters from Gallazzi et al. (2018, in prep) and global specific star formation rates ($\mathrm{sSFR}_{\rm gl}$) from Brinchmann et al. (2004), the authors construct a working sample of $20,928$ satellite galaxies residing within one projected virial radius ($R_{\rm proj}/R_{200} \le 1$) of groups with at least four members.[^raw]

To control simultaneously for galaxy stellar mass ($M_\star$), host halo mass ($M_{\rm h}$), and time spent in the host environment, the authors use the **Yonsei Zoom in Cluster Simulations (YZiCS)** (`entities/yzics`, candidate) to define concentric zones of constant mean infall time ($\overline{\mathrm{T}}_{\rm inf}$) in the projected phase-space diagram $(R_{\rm proj}/R_{200}, |\Delta V|/\sigma)$. By binning the observed SDSS satellites in $M_\star$, $M_{\rm h}$, and phase-space zone, they track how $\mathrm{sSFR}_{\rm gl}$, luminosity-weighted stellar age ($\mathrm{Age}_{\rm L}$), stellar metallicity ($\log(Z/Z_\odot)$), and $[\alpha/\mathrm{Fe}]$ vary from recent infallers ($\overline{\mathrm{T}}_{\rm inf} < 3\ \mathrm{Gyr}$) to ancient infallers ($\overline{\mathrm{T}}_{\rm inf} > 5\ \mathrm{Gyr}$).[^raw]

The study demonstrates that time since infall is a primary driver of satellite evolution alongside $M_\star$ and $M_{\rm h}$. Ancient infallers are systematically more quenched than recent infallers at fixed stellar and halo mass, revealing environmental quenching down to group-mass haloes. Meanwhile, even the most recent infallers ($\overline{\mathrm{T}}_{\rm inf} < 2\ \mathrm{Gyr}$) exhibit suppressed $\mathrm{sSFR}_{\rm gl}$ and older stellar ages compared to a control field sample—especially in cluster-mass hosts—providing evidence for group pre-processing prior to accretion onto the current host.[^raw]

## Key Claims & Measurements
- **Sample selection:** Drawn from SDSS DR7 Main Galaxy Sample ($r < 17.72\ \mathrm{mag}$, $0.01 \le z \le 0.20$, redshift completeness $C_z > 0.7$) using Wang et al. (2014) sample II groups with $\ge 4$ members, restricted to $R_{\rm proj} \le R_{200}$ and spectral median $\mathrm{S/N} \ge 20$ per pixel, yielding $20,928$ satellites.[^raw]
- **Interloper contamination:** Inside the considered projected phase-space zones ($\le R_{200}$), the interloper fraction never exceeds $40\%$; $92\%$ of the group/cluster population lies in zones $\le 4$, where the interloper fraction is $< 22\%$.[^raw]
- **Halo mass range and uncertainties:** Host halo masses $M_{\rm h}$ span from $\sim 10^{11}\ M_\odot h^{-1}$ (extrapolated) and $\sim 10^{12}\ M_\odot h^{-1}$ up to massive clusters, with typical $M_{\rm h}$ uncertainties varying from $\sim 0.35\ \mathrm{dex}$ at $M_{\rm h} = 10^{13.5}\text{--}10^{14}\ M_\odot h^{-1}$ to $\sim 0.2\ \mathrm{dex}$ at lower and higher masses.[^raw]
- **Stellar population uncertainties:** The $\mathrm{S/N} \ge 20$ cut ensures uncertainties of $\lesssim 0.2\ \mathrm{dex}$ on luminosity-weighted stellar age and $\lesssim 0.3\ \mathrm{dex}$ on stellar metallicity.[^raw]
- **Infall-time dependence of quenching:** Shifting from recent infallers ($\overline{\mathrm{T}}_{\rm inf} < 3\ \mathrm{Gyr}$) to ancient infallers ($\overline{\mathrm{T}}_{\rm inf} > 5\ \mathrm{Gyr}$) at fixed $M_\star$ and $M_{\rm h}$ lowers $\mathrm{sSFR}_{\rm gl}$ and increases $\mathrm{Age}_{\rm L}$, with the strongest sensitivity seen for low-mass satellites in massive hosts and environmental effects detectable down to $\le$ group-mass haloes for ancient infallers.[^raw]
- **Metallicity and $[\alpha/\mathrm{Fe}]$:** Average $\log(Z/Z_\odot)$ and $[\alpha/\mathrm{Fe}]$ depend predominantly on satellite stellar mass $M_\star$ rather than $M_{\rm h}$, but both shift to higher values for ancient infallers (larger $\overline{\mathrm{T}}_{\rm inf}$).[^raw]
- **Quenching time-scales:** Derived from the dependence of mean $\mathrm{sSFR}_{\rm gl}$ on $\overline{\mathrm{T}}_{\rm inf}$, the quenching time-scale $\Delta t_{\rm q}$ varies between $\sim 6\ \mathrm{Gyr}$ and $\sim 4\ \mathrm{Gyr}$ with increasing $M_{\rm h}$ for low- and intermediate-mass satellites, and settles to $2\text{--}3\ \mathrm{Gyr}$ independent of $M_{\rm h}$ for massive satellites.[^raw]
- **Evidence for pre-processing:** Recent infallers ($\overline{\mathrm{T}}_{\rm inf} < 2\ \mathrm{Gyr}$, zone $> 6$) have lower $\mathrm{sSFR}_{\rm gl}$, older $\mathrm{Age}_{\rm L}$, and offset $\log(Z/Z_\odot)$ relative to field galaxies of the same $M_\star$, with $\mathrm{sSFR}_{\rm gl}$ and $\mathrm{Age}_{\rm L}$ flattening at zone $> 6$ in haloes with $\log(M_{\rm h}/M_\odot h^{-1}) > 13$; simulations indicate $\sim 40\%$ as an upper limit on the fraction of recent infallers that have undergone a first pericentric passage.[^raw]

## Key Equations & Formalism
- **Group virial radius ($R_{200}$):**
  $$R_{200}\ [\mathrm{kpc}\ h^{-1}] = \frac{258.1 \times (M_{\rm h}/10^{12})^{1/3} \times (\Omega_{\rm m}/0.25)^{1/3}}{(1 + z_{\rm g})}$$
  where $M_{\rm h}$ is the host group dark matter halo mass, $z_{\rm g}$ is the group redshift, and $\Omega_{\rm m} = 0.272$ is adopted to match the simulations.[^raw]
- **Projected phase-space coordinates:**
  $$\left(\frac{R_{\rm proj}}{R_{200}}, \frac{|\Delta V|}{\sigma}\right)$$
  where $R_{\rm proj}$ is the projected distance of a satellite from the luminosity-weighted group centre, $|\Delta V|$ is the absolute difference between the satellite's line-of-sight velocity and the mean satellite line-of-sight velocity of its group, and $\sigma$ is the group line-of-sight velocity dispersion.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\star$ | Galaxy stellar mass | $M_\odot h^{-2}$ |
| $M_{\rm h}$ | Host group dark matter halo mass | $M_\odot h^{-1}$ |
| $R_{200}$ | Group virial radius at $200\rho_{\rm crit}$ | $\mathrm{kpc}\ h^{-1}$ |
| $R_{\rm proj}$ | Projected group-centric distance | $\mathrm{kpc}\ h^{-1}$ |
| $|\Delta V|$ | Peculiar line-of-sight velocity relative to group mean | $\mathrm{km\ s^{-1}}$ |
| $\sigma$ | Group line-of-sight velocity dispersion | $\mathrm{km\ s^{-1}}$ |
| $\overline{\mathrm{T}}_{\rm inf}$ | Mean infall time in a phase-space zone | $\mathrm{Gyr}$ |
| $\mathrm{sSFR}_{\rm gl}$ | Global specific star formation rate | $\mathrm{yr^{-1}}$ |
| $\mathrm{Age}_{\rm L}$ | $r$-band luminosity-weighted stellar age | $\mathrm{Gyr}$ |
| $\log(Z/Z_\odot)$ | Stellar metallicity relative to solar | $\mathrm{dex}$ |
| $[\alpha/\mathrm{Fe}]$ | Alpha-to-iron element abundance ratio | $\mathrm{dex}$ |
| $\Delta t_{\rm q}$ | Satellite quenching time-scale | $\mathrm{Gyr}$ |
| $w_{SN}$ | Spectral $\mathrm{S/N} \ge 20$ incompleteness weight | dimensionless |
| $V_{\max}$ | Maximum comoving volume for Malmquist correction | $\mathrm{Mpc^3}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR7 Main Galaxy Sample (NYU-VAGC), Wang et al. (2014) adaptive halo-based group catalogue (sample II), Gallazzi et al. (2018, in prep) stellar population catalogue, and Brinchmann et al. (2004) $\mathrm{sSFR}_{\rm gl}$ catalogue.[^raw]
- **Yonsei Zoom in Cluster Simulations (YZiCS)** (`entities/yzics`, candidate) — Hydrodynamical zoom-in simulations used to calibrate contours of constant mean infall time $\overline{\mathrm{T}}_{\rm inf}$ in projected phase-space and estimate pericentric passage fractions.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational spectroscopic galaxy and group survey (DR7).[^raw]
- **Yonsei Zoom in Cluster Simulations (YZiCS)** (`entities/yzics`, candidate) — Cosmological hydrodynamical cluster simulations used to define projected phase-space infall-time zones.[^raw]

## Concepts Covered
- [Environmental and satellite galaxy quenching](../concepts/galaxy-quenching.md) — Core focus: separating environmental quenching (via $\overline{\mathrm{T}}_{\rm inf}$ and $M_{\rm h}$) from mass quenching ($M_\star$), and measuring $\Delta t_{\rm q}$.[^raw]
- [Ram-pressure stripping](../concepts/ram-pressure-stripping.md) — Invoked alongside strangulation to explain declining $\mathrm{sSFR}_{\rm gl}$, older $\mathrm{Age}_{\rm L}$, and slightly enhanced $\log(Z/Z_\odot)$ in ancient infallers.[^raw]
- [Galaxy morphology-density relation](../concepts/morphology-density-relation.md) — Context for environmental transformation of cluster galaxies.[^raw]
- [Halo occupation distribution](../concepts/halo-occupation-distribution.md) — Used within the Yang et al. (2005, 2007) adaptive halo-based group finder to assign $M_{\rm h}$.[^raw]
- [AGN/supernova baryonic feedback](../concepts/baryonic-feedback.md) — Discussed as a mass-quenching mechanism operating alongside halo shock-heating.[^raw]
- **Projected Phase-Space** (`concepts/projected-phase-space`, candidate) — $(R_{\rm proj}/R_{200}, |\Delta V|/\sigma)$ diagram partitioned into zones of monotonically varying $\overline{\mathrm{T}}_{\rm inf}$.[^raw]
- **Group Pre-processing** (`concepts/pre-processing`, candidate) — Quenching of satellites in lower-mass groups prior to accretion into present-day cluster-mass hosts.[^raw]

## Limitations & Caveats
- **2D projection mixing:** Line-of-sight projection mixes galaxies with differing 3D radii, velocities, and true infall times within each zone, broadening the infall-time distribution and likely causing the observed trends to underestimate the true dependence on $\mathrm{T}_{\rm inf}$.[^raw]
- **Uncertain centres in low-membership groups:** Requiring $\ge 4$ members still leaves a substantial fraction of satellites in 4-member groups at low $M_{\rm h}$ ($10^{12}\text{--}10^{13}\ M_\odot h^{-1}$: $44\%$ for $9 \le \log(M_\star/M_\odot h^{-2}) < 10$, $59\%$ for $10 \le \log(M_\star/M_\odot h^{-2}) < 10.5$, and $72\%$ at higher $M_\star$), where group centres and $R_{\rm proj}$ are more uncertain.[^raw]
- **Interlopers at outer zones:** While interlopers are $< 22\%$ in zones $\le 4$, they rise up to $\le 40\%$ in the outer zones (e.g., zones $> 6$), adding uncertainty to recent-infaller measurements.[^raw]
- **$\mathrm{S/N}$ and Malmquist selection:** Applying $\mathrm{S/N} \ge 20$ biases toward brighter or stronger-absorption galaxies, requiring $w_{SN}$ and $1/V_{\max}$ weighting (with low-statistic bins excluded).[^raw]

## Key Figures
- `pasquali_fig1.eps` — Extracted figure in raw directory (caption truncated in provided text).[^raw]
- `pasquali_fig2.eps` — Extracted figure in raw directory.[^raw]
- `pasquali_fig3.eps` — Extracted figure in raw directory.[^raw]
- `pasquali_fig4.eps` — Extracted figure in raw directory.[^raw]
- `pasquali_fig5.eps` — Extracted figure in raw directory.[^raw]
- `pasquali_fig6.eps` — Extracted figure in raw directory.[^raw]
- `pasquali_fig7.eps` — Extracted figure in raw directory.[^raw]
- `pasquali_fig8.eps` — Extracted figure in raw directory.[^raw]
- `pasquali_fig9.eps` — Extracted figure in raw directory.[^raw]
- `pasquali_fig10.eps` — Extracted figure in raw directory.[^raw]
- `pasquali_fig11.eps` — Comparison of satellite $\mathrm{sSFR}_{\rm gl}$ and $\mathrm{Age}_{\rm L}$ across phase-space zones against the control field sample, showing lower $\mathrm{sSFR}_{\rm gl}$ and older ages even at zone $> 6$ and flattening for $\log(M_{\rm h}/M_\odot h^{-1}) > 13$.[^raw]
- `pasquali_fig12.eps` — Extracted figure in raw directory.[^raw]
- `pasquali_fig13.eps` — Extracted figure in raw directory.[^raw]
- `pasquali_figA1.eps` — Extracted appendix figure in raw directory.[^raw]

[^raw]: Pasquali, A. (2019). "Physical properties of SDSS satellite galaxies in projected phase space." 2019MNRAS.484.1702P.
