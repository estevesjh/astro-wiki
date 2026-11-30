---
type: Source
title: "The Sunyaev-Zel'dovich effect"
description: "Comprehensive review of the theory, observational status, and cosmological applications of the Sunyaev-Zel'dovich effect in galaxy clusters."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "cmb"]
aliases: ["1999PhR...310...97B", "astro-ph/9808050"]
bibcode: "1999PhR...310...97B"
arxiv: "astro-ph/9808050"
doi: "10.48550/arXiv.astro-ph/9808050"
year: 1999
first_author: "Birkinshaw, M."
journal: "Phys. Rep."
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:18Z }
resource: "https://ui.adsabs.harvard.edu/abs/1999PhR...310...97B"
sources:
  - id: "raw"
    resource: "../../raw/1999PhR...310...97B"
    title: "The Sunyaev-Zel'dovich effect"
    author: "human:birkinshaw"
    last_modified: "1999-01-01T00:00:00Z"
---

# Birkinshaw (1999): The Sunyaev-Zel'dovich effect

## Summary
Birkinshaw (1999) presents a comprehensive theoretical and observational review of the Sunyaev-Zel'dovich (SZ) effect, in which hot electrons in galaxy clusters or other plasma reservoirs inverse-Compton (Thomson) scatter photons of the Cosmic Microwave Background Radiation (CMBR).[^raw] Because the effect arises from a fractional frequency shift $(\Delta \nu / \nu) \approx (k_{\rm B} T_{\rm e} / m_{\rm e} c^2) \sim 10^{-2}$ across a scattering optical depth $\tau_{\rm e} \sim 10^{-2}$, it produces a localized brightness change of $\sim 1$ part in $10^4$ toward massive clusters—roughly ten times larger than the primordial CMBR anisotropies measured on degree scales.[^raw]

Unlike X-ray bremsstrahlung emission, the SZ signal is redshift-independent, enabling detections of distant clusters such as CL 0016+16 ($z = 0.5455$) with comparable ease to low-redshift systems.[^raw] Combining X-ray imaging with SZ measurements breaks degeneracies in intracluster gas structure and provides a probe of cluster peculiar motions, the Hubble flow, and large-scale structure.[^raw] The review also compiles published SZ detections, upper limits, and consistency tests across multiple clusters and radio/millimeter facilities, as well as searches for non-thermal SZ signals.[^raw]

## Key Claims & Measurements
- **CMBR baseline and anisotropies:** COBE measured a blackbody CMBR temperature $T_{\rm rad} = 2.728 \pm 0.002\ \mathrm{K}$ ($1\sigma$), a dipole amplitude of $3.372 \pm 0.004\ \mathrm{mK}$ (implying a peculiar velocity of $371 \pm 1\ \mathrm{km\,s^{-1}}$ toward $l = 264^\circ.14 \pm 0^\circ.15$, $b = 48^\circ.26 \pm 0^\circ.15$), and an rms anisotropy of $35 \pm 2\ \mu\mathrm{K}$ on the $7^\circ$ COBE DMR beam, with 4-year power-spectrum parameters $n = 1.2 \pm 0.3$ and $Q_{\rm rms-PS} = 15^{+4}_{-3}\ \mu\mathrm{K}$.[^raw]
- **Intracluster gas scales:** Clusters with $M > 3 \times 10^{14}\ M_\odot$ and $R_{\rm eff} \sim 1\ \mathrm{Mpc}$ hold roughly a quarter of their mass in distributed gas at $k_{\rm B} T_{\rm e} \approx 7\ \mathrm{keV}$, yielding $\tau_{\rm e} \sim 10^{-2}$ and an overall CMBR brightness perturbation of $\sim 10^{-4}$ (compared to $\Delta I_\nu / I_\nu \lesssim 10^{-6}$ for Rees-Sciama metric perturbations).[^raw]
- **Reliable cluster SZ detections:** Thirteen clusters are identified as having reliable SZ detections: Abell 478, Abell 665, Abell 697, Abell 773, Abell 990, Abell 1413, Abell 1656, Abell 1689, Abell 2142, Abell 2163, Abell 2218, Abell 2256, and CL 0016+16.[^raw]
- **Abell 2218 consistency:** Repeated OVRO 40-m observations at $20.3\ \mathrm{GHz}$ yield consistent observed Rayleigh-Jeans decrements around $\Delta T_{\rm RJ} = -0.40 \pm 0.05\ \mathrm{mK}$, while recent central decrement estimates include $\Delta T_{\rm RJ,0} = -0.67 \pm 0.08\ \mathrm{mK}$ and $-0.68 \pm 0.19\ \mathrm{mK}$.[^raw]
- **High-redshift detection (CL 0016+16, $z = 0.5455$):** Observed decrements include $\Delta T_{\rm RJ} = -0.43 \pm 0.03\ \mathrm{mK}$, $-0.33 \pm 0.03\ \mathrm{mK}$, and $-0.62 \pm 0.09\ \mathrm{mK}$.[^raw]
- **Non-thermal SZ searches:** Observations of four radio/quasar fields (0742+318, 1721+343, 2221-02, 2349+32) show no statistically significant non-thermal SZ detections ($\Delta T_{\rm RJ}$ between $-1.74 \pm 0.76\ \mathrm{mK}$ and $+1.18 \pm 0.91\ \mathrm{mK}$).[^raw]

## Key Equations & Formalism
- **CMBR blackbody specific intensity:**
  $$I_\nu = \frac{2 h \nu^3}{c^2} \left( e^{h\nu / k_{\rm B} T_{\rm rad}} - 1 \right)^{-1}$$
  where $h$ is Planck's constant, $c$ is the speed of light, $\nu$ is the observing frequency, $k_{\rm B}$ is the Boltzmann constant, and $T_{\rm rad} \approx 2.728\ \mathrm{K}$ is the CMBR radiation temperature.[^raw]
- **Critical density of the Universe:**
  $$\rho_{\rm crit} = \frac{3 H_0^2}{8 \pi G} = 1.88 \times 10^{-26}\,h_{100}^2\ \mathrm{kg\,m^{-3}}$$
  where $H_0$ is the Hubble constant, $G$ is the gravitational constant, and $h_{100} = H_0 / (100\ \mathrm{km\,s^{-1}\,Mpc^{-1}})$.[^raw]
- **Hydrostatic intracluster electron temperature:**
  $$k_{\rm B} T_{\rm e} \approx \frac{G M m_{\rm p}}{2 R_{\rm eff}} \approx 7 \left(\frac{M}{3 \times 10^{14}\,M_\odot}\right) \left(\frac{R_{\rm eff}}{\mathrm{Mpc}}\right)^{-1}\ \mathrm{keV}$$
  where $M$ is the cluster mass, $m_{\rm p}$ is the proton mass, and $R_{\rm eff}$ is the effective gravitational radius.[^raw]
- **Primordial Sachs-Wolfe angular power spectrum:**
  $$C_l = C_2 \frac{\Gamma\left(l + \frac{1}{2}(n-1)\right) \Gamma\left(\frac{1}{2}(9-n)\right)}{\Gamma\left(l + \frac{1}{2}(5-n)\right) \Gamma\left(\frac{1}{2}(3+n)\right)}$$
  for $n < 3$ and $l \ge 2$, relating multipole power $C_l = \langle |a_{lm}|^2 \rangle$ to the primordial power-law index $n$ ($P(k) \propto k^n$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $T_{\rm rad}$ | CMBR blackbody radiation temperature | $\mathrm{K}$ |
| $I_\nu$ | Specific intensity of radiation | $\mathrm{W\,m^{-2}\,Hz^{-1}\,sr^{-1}}$ |
| $\rho_{\rm crit}$ | Cosmological critical mass density | $\mathrm{kg\,m^{-3}}$ |
| $h_{100}$ | Dimensionless Hubble parameter $H_0 / (100\ \mathrm{km\,s^{-1}\,Mpc^{-1}})$ | dimensionless |
| $\Omega_0$ | Present-day total matter density parameter | dimensionless ($\rho/\rho_{\rm crit}$) |
| $\Omega_{\rm B}$ | Present-day baryon density parameter | dimensionless ($\rho_{\rm B}/\rho_{\rm crit}$) |
| $T_{\rm e}$ | Intracluster electron temperature | $\mathrm{K}$ or $k_{\rm B} T_{\rm e}$ in $\mathrm{keV}$ |
| $\tau_{\rm e}$ | Thomson scattering optical depth of cluster gas | dimensionless |
| $\sigma_{\rm T}$ | Thomson scattering cross-section | $\mathrm{m^2}$ |
| $\Delta T_{\rm RJ}$ | Observed Rayleigh-Jeans brightness temperature decrement | $\mathrm{mK}$ |
| $\Delta T_{\rm RJ,0}$ | Central Rayleigh-Jeans brightness temperature decrement | $\mathrm{mK}$ |
| $Q_{\rm rms-PS}$ | Mean rms quadrupole temperature fluctuation | $\mu\mathrm{K}$ |

## Data, Mocks & Tools Used
- [Cosmic Background Explorer (COBE)](../entities/cobe.md) — Provides full-sky CMBR spectrum, dipole, and $7^\circ$ DMR anisotropy measurements.[^raw]
- **OVRO 40-m Telescope** (`entities/ovro-40m`, candidate) — Single-dish radio observations of cluster SZ decrements at $10.7\ \mathrm{GHz}$ and $20.3\ \mathrm{GHz}$ (e.g., Abell 2218).[^raw]
- **Chilbolton 25-m Telescope** (`entities/chilbolton-25m`, candidate) — Early $10.6\ \mathrm{GHz}$ SZ observations of Abell 2218.[^raw]

## Entities Mentioned
- [Cosmic Background Explorer (COBE)](../entities/cobe.md) — Satellite measuring the CMBR blackbody spectrum, dipole, and large-scale primordial fluctuations.
- **OVRO 40-m Telescope** (`entities/ovro-40m`, candidate) — Ground-based radio telescope used for multi-epoch SZ measurements.
- **Chilbolton 25-m Telescope** (`entities/chilbolton-25m`, candidate) — Radio telescope used in early $10.6\ \mathrm{GHz}$ SZ campaigns.

## Concepts Covered
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Core physical mechanism, observational compilation, and cosmological applications reviewed in this work.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Use of redshift-independent SZ cluster observations to probe large-scale structure and the Hubble flow.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining X-ray imaging data with SZ measurements to constrain intracluster gas structure.
- [CMB Lensing](../concepts/cmb-lensing.md) — Gravitational lensing and Rees-Sciama metric perturbations of the CMBR by foreground clusters.

## Limitations & Caveats
- Absolute CMBR intensity measurements are challenging because the background is nearly isotropic across the sky, requiring differential or localized measurements for cluster studies.[^raw]
- Early single-dish SZ observations (e.g., Abell 2218 prior to the mid-1980s) suffered from large scatter and systematic offsets compared to later, higher-precision measurements.[^raw]
- Rees-Sciama metric perturbations from moving clusters ($\Delta I_\nu / I_\nu \lesssim 10^{-6}$) are overwhelmed by the thermal SZ signal ($\sim 10^{-4}$).[^raw]

## Key Figures
- `0016_2x.eps` — Extracted figure associated with CL 0016+16.[^raw]
- `SZ_cjg_fig2.eps` — Extracted SZ effect figure.[^raw]
- `a2163xr.eps` — Extracted X-ray figure for Abell 2163.[^raw]
- `a2218sz-new1.eps` — Extracted SZ figure for Abell 2218.[^raw]
- `a2218sz-new2.eps` — Extracted SZ figure for Abell 2218.[^raw]
- `a665-7_scan.eps` — Extracted scan figure for Abell 665.[^raw]
- `a665-7_sources.eps` — Extracted radio-source figure for Abell 665.[^raw]
- `a665.eps` — Extracted figure for Abell 665.[^raw]
- `all_tsze.eps` — Extracted summary figure of thermal SZ effect measurements.[^raw]
- `cl0016_pspc_color1.eps` — Extracted X-ray PSPC image of CL 0016+16.[^raw]
- `fig1.1.eps` — Extracted Section 1 figure (Cygnus A vs. CMBR brightness spectrum comparison).[^raw]
- `fig3.5a.eps` — Extracted Section 3 figure.[^raw]
- `fig3.5b.eps` — Extracted Section 3 figure.[^raw]
- `fig3.6.eps` — Extracted Section 3 figure.[^raw]
- `fig4.1.eps` — Extracted Section 4 figure.[^raw]

[^raw]: Birkinshaw, M. (1999). "The Sunyaev-Zel'dovich effect." 1999PhR...310...97B.
