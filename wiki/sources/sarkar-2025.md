---
type: Source
title: "Constraints on Nonthermal Pressure at Galaxy Cluster Outskirts from a Joint SPT and XMM-Newton Analysis"
description: "Joint SPT Sunyaev-Zel'dovich and XMM-Newton X-ray profile analysis of 8 massive galaxy clusters (0.16 < z < 0.35) constraining thermodynamic profiles, hydrostatic masses, and non-thermal pressure fractions out to R200."
tags: ["cluster-astrophysics", "non-thermal-pressure", "hydrostatic-mass-bias", "multiwavelength"]
aliases: ["2025ApJ...984L..63S", "2504.00113"]
bibcode: "2025ApJ...984L..63S"
arxiv: "2504.00113"
doi: "10.48550/arXiv.2504.00113"
year: 2025
first_author: "Sarkar, Arnab"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025ApJ...984L..63S"
sources:
  - id: "raw"
    resource: "../../raw/2025ApJ...984L..63S"
    title: "Constraints on Nonthermal Pressure at Galaxy Cluster Outskirts from a Joint SPT and XMM-Newton Analysis"
    author: "human:sarkar"
    last_modified: "2025-01-01T00:00:00Z"
---

# Sarkar (2025): Constraints on Nonthermal Pressure at Galaxy Cluster Outskirts from a Joint SPT and XMM-Newton Analysis

## Summary
Sarkar et al. (2025) present a joint Sunyaev-Zel'dovich (SZ) and X-ray analysis of 8 massive galaxy clusters ($0.8\text{--}1.7 \times 10^{15}\ M_\odot$) at $0.16 < z < 0.35$ using component-separated [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) + [Planck](../entities/planck.md) Compton-$y$ maps and archival [XMM-Newton](../entities/xmm-newton.md) EPIC observations.[^raw] By simultaneously fitting parametric electron density and temperature models to the $y$-parameter and 0.7–1.2 keV X-ray surface brightness profiles, the authors recover deprojected thermodynamic profiles, hydrostatic masses, and gas mass fractions out to $R_{200}$ without relying on low-redshift-only X-COP ($z < 0.1$) samples.[^raw]

Comparing the enclosed hydrostatic gas mass fraction $f_{\rm gas,HSE}$ against a universal gas fraction profile informed by baryon depletion ($Y_b$) and stellar fraction ($f_\star$) predictions from the [Magneticum](../entities/magneticum.md) simulations, the study constrains the radial non-thermal pressure fraction $\alpha(r) = P_{\rm NT}/(P_{\rm th} + P_{\rm NT})$ between $R_{500}$ and $R_{200}$.[^raw] The resulting non-thermal pressure fractions increase more steeply from $R_{500}$ to $R_{200}$ than in the low-redshift X-COP sample, correlate with X-ray centroid shift as a dynamical-state proxy, and yield total cluster masses consistent with weak-lensing mass estimates for the four clusters with available lensing measurements.[^raw]

## Key Claims & Measurements
- **Sample selection:** 8 massive REFLEX clusters (A2744, A3404, AS0520, AS0592, AS1063, 1ES 0657--56, RXCJ0232.2--4420, RXCJ2031.8--4037) spanning $0.164 \le z \le 0.346$, $T_X = 7.0\text{--}11.1\ \mathrm{keV}$, $R_{500} = 1.2\text{--}1.57\ \mathrm{Mpc}$, and XMM-Newton exposures of 30–100 ks (with 3 of the 11 initial candidates excluded due to low exposure or high background).[^raw]
- **Hydrostatic masses:** Measured $M_{\rm HSE}$ ranges from $0.75\text{--}1.68 \times 10^{15}\ M_\odot$ within $R_{500}$ and $1\text{--}2.2 \times 10^{15}\ M_\odot$ within $R_{200}$ (assuming $H_0 = 70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$, $\Omega_\Lambda = 0.7$, $\Omega_{\rm m} = 0.3$).[^raw]
- **Gas mass fractions:** Derived $f_{\rm gas}$ profiles rise from cluster centers to $0.108\text{--}0.148$ at $R_{500}$ and $0.144\text{--}0.165$ at $R_{200}$.[^raw]
- **Entropy profiles:** For 5 out of 8 clusters, entropy profiles exhibit self-similar behavior matching the gravitational-collapse baseline near the virial radius ($R_{500}\text{--}R_{200}$).[^raw]
- **Non-thermal pressure fraction:** $P_{\rm NT}/P_T$ spans 8–28% (median: $15 \pm 11\%$) at $R_{500}$ and 21–35% (median: $27 \pm 12\%$) at $R_{200}$, consistent with hydrodynamical simulations and showing a steeper radial rise between $R_{500}$ and $R_{200}$ than X-COP ($z < 0.1$).[^raw]
- **Weak-lensing consistency & dynamical state:** Total masses recovered after accounting for non-thermal pressure agree with published weak-lensing masses for all 4 clusters with lensing data (A2744, AS0520, 1ES 0657--56, AS1063), and $P_{\rm NT}/P_T$ at $R_{500}$ increases with X-ray centroid shift.[^raw]

## Key Equations & Formalism
- **SZ Compton-$y$ parameter and thermal pressure:**
  $$y = \frac{\sigma_T}{m_e c^2} \int P \, dl, \qquad P = k_B n_e T_e$$
  where $l$ is the line-of-sight distance, $\sigma_T$ is the Thomson scattering cross-section, $m_e$ is the electron mass, $c$ is the speed of light, $n_e$ is the electron density, $T_e$ is the electron temperature, and $k_B$ is the Boltzmann constant.[^raw]
- **X-ray surface brightness:**
  $$S_X \approx \int n_e^2 T_e^{1/2} \, dl$$
  where the narrow 0.7–1.2 keV X-ray band yields only a mild temperature dependence.[^raw]
- **Parametric gNFW electron density and universal temperature profiles:**
  $$n_e(r) = \frac{n_0}{(c_{500}x)^\gamma \left[1 + (c_{500}x)^\alpha\right]^{\frac{\beta-\gamma}{\alpha}}}, \qquad T_e(r) = T_0 \left[1 + r/r_c\right]^{-\delta}$$
  where $x = r/R_{500}$, $c_{500} = R_{500}/r_s$ is the concentration parameter, $\gamma, \alpha, \beta$ are radial density slopes, and $T_0, r_c, \delta$ are free temperature parameters.[^raw]
- **Hydrostatic mass with non-thermal pressure fraction $\alpha(r)$:**
  $$M_{\rm HSE}(<r) = \frac{P_{\rm th} r^2}{(1 - \alpha)\rho_{\rm gas} G} \frac{d\alpha}{dr} \left[1 - \frac{f_{\rm gas,HSE}(1 - \alpha)}{f_{\rm gas}}\right]^{-1}$$
  where $\alpha(r) = P_{\rm NT}/(P_{\rm th} + P_{\rm NT})$ is modeled as $\alpha(r) = 1 - A\left(1 + \exp\left[-(r/R_{200})^\gamma / B^\gamma\right]\right)$ and iterated until $M_{\rm HSE}$ converges.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $y$ | Comptonization parameter | dimensionless |
| $P_{\rm th}, P_{\rm NT}, P_T$ | Thermal, non-thermal, and total ICM pressure | $\mathrm{keV\ cm^{-3}}$ (or cgs) |
| $n_e$ | Electron number density | $\mathrm{cm^{-3}}$ |
| $T_e, T_X$ | Deprojected electron temperature and global X-ray temperature | keV |
| $S_X$ | X-ray surface brightness (0.7–1.2 keV) | counts/area/time |
| $R_{500}, R_{200}$ | Radii enclosing 500 and 200 times critical density | Mpc |
| $M_{\rm HSE}, M_{\rm tot}$ | Hydrostatic equilibrium mass and total cluster mass | $M_\odot$ |
| $f_{\rm gas}, f_{\rm gas,HSE}$ | True and hydrostatic enclosed gas mass fractions | dimensionless |
| $\alpha(r)$ | Non-thermal pressure fraction $P_{\rm NT}/(P_{\rm th}+P_{\rm NT})$ | dimensionless |
| $Y_b, f_\star$ | Baryon depletion factor and stellar mass fraction | dimensionless |
| $c_{500}$ | gNFW density concentration parameter $R_{500}/r_s$ | dimensionless |

## Data, Mocks & Tools Used
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) & [Planck](../entities/planck.md) — Minimum-variance component-separated $y$-maps ($2500\ \mathrm{deg}^2$, $1.25\arcmin$ resolution) with relativistic corrections (5% for $T_X \le 10\ \mathrm{keV}$, 8% for $T_X > 10\ \mathrm{keV}$).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Archival EPIC observations (30–100 ks) processed with **XMM-ESAS** (`entities/xmm-esas`, candidate) (`epchain`, `emchain`, `mos-filter`, `pn-filter`, `cheese-bands`, `mos-back`, `pn-back`).[^raw]
- [Magneticum](../entities/magneticum.md) — Hydrodynamical simulation providing the $Y_b$ and $f_\star$ profiles used to define the universal gas fraction.[^raw]
- **The300** (`entities/the300`, candidate) — Hydrodynamical cluster simulations used as a comparison benchmark for $\alpha(r)$.[^raw]

## Entities Mentioned
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Primary SZ survey providing $y$-maps for the 8 cluster targets.[^raw]
- [Planck](../entities/planck.md) — Combined with SPT-SZ for component-separated $y$-maps; also noted as beam-limited ($\sim 10\arcmin$) for $z > 0.1$ clusters in X-COP.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing 0.7–1.2 keV surface brightness profiles and centroid shifts.[^raw]
- [Magneticum](../entities/magneticum.md) — Simulation suite supplying $Y_b$ and $f_\star$ profiles.[^raw]
- [REFLEX](../entities/reflex.md) — X-ray cluster catalog from which the 11 luminous $z > 0.15$ candidates were drawn.[^raw]
- **X-COP** (`entities/x-cop`, candidate) — Low-redshift ($z < 0.1$) Planck+XMM comparison cluster sample.[^raw]
- **XMM-ESAS** (`entities/xmm-esas`, candidate) — XMM-Newton Extended Source Analysis Software pipeline.[^raw]
- **The300** (`entities/the300`, candidate) — Simulation benchmark for non-thermal pressure profiles.[^raw]
- **Hitomi** (`entities/hitomi`, candidate), **XRISM** (`entities/xrism`, candidate), **LEM** (`entities/lem`, candidate), and **NewAthena** (`entities/newathena`, candidate) — Current and future X-ray micro-calorimeter missions discussed for direct turbulence/line-broadening measurements.[^raw]

## Concepts Covered
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Quantifies the bias between $M_{\rm HSE}$ and true/weak-lensing mass due to non-thermal pressure support.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint fitting of SZ $y$-parameter and X-ray surface brightness profiles to break density–temperature degeneracies.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Generalized NFW (gNFW) parameterization adopted for the 3D electron density profile $n_e(r)$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Context of accurate cluster mass calibration out to $R_{200}$.[^raw]
- **Non-Thermal Pressure** (`concepts/non-thermal-pressure`, candidate) — Core physical quantity $\alpha(r) = P_{\rm NT}/(P_{\rm th} + P_{\rm NT})$ constrained from cluster outskirts.[^raw]

## Limitations & Caveats
- **Dependence on simulated $Y_b$ and $f_\star$:** Derived non-thermal pressure fractions at cluster outskirts rely strongly on adopted $Y_b$ and $f_\star$ profiles from Magneticum; differences from X-COP's simulation choices likely drive the systematically higher $P_{\rm NT}/P_T$ values at $R_{200}$.[^raw]
- **Residual soft-proton background:** QPB-subtracted XMM-Newton data can retain $\sim 15\%$ residual soft-proton contamination; analysis is restricted to bins within $R_{200}$ (where source counts are $\ge 2\times$ QPB) and includes a 15% non-X-ray background systematic uncertainty.[^raw]
- **Parametric profile rigidity:** The gNFW density model does not capture steepening of the outer density slope at $r \gg r_s$, potentially underestimating outer density and temperature uncertainties.[^raw]
- **Limited weak-lensing overlap:** Direct weak-lensing mass comparisons are available for only 4 of the 8 clusters.[^raw]

## Key Figures
- `image_AS0520.png` — SPT $y$-map and XMM-Newton 0.7–1.2 keV QPB-subtracted counts image of AS0520 with $R_{500}$ and $R_{200}$ circles overlaid.[^raw]
- `non-thermal_pressure_vs_centroid_shift.pdf` — Non-thermal pressure fraction versus X-ray centroid shift, illustrating higher non-thermal pressure in dynamically active clusters.[^raw]
- `density.pdf`, `temperature.pdf`, `pressure.pdf`, `entropy.pdf` — Radial ICM thermodynamic profiles for the cluster sample.[^raw]
- `hse_mass.pdf`, `gas_mass.pdf`, `fgas_mass.pdf`, `depletion.pdf` — Enclosed hydrostatic mass, gas mass, gas fraction, and baryon depletion profiles.[^raw]
- `non-thermal_pressure_1.pdf`, `non-thermal_pressure_2.pdf` — Radial non-thermal pressure fraction profiles compared with simulations and X-COP.[^raw]
- `Tx_vs_Tsz_chandra.pdf`, `Tx_vs_Tsz_xmm.pdf` — X-ray versus SZ temperature comparison plots included in the source bundle.[^raw]

[^raw]: Sarkar, Arnab (2025). "Constraints on Nonthermal Pressure at Galaxy Cluster Outskirts from a Joint SPT and XMM-Newton Analysis." 2025ApJ...984L..63S.
