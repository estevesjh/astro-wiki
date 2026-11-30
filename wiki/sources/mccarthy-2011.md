---
type: Source
title: "Gas expulsion by quasar-driven winds as a solution to the overcooling problem in galaxy groups and clusters"
description: "Uses OWLS cosmological hydrodynamical simulations with Lagrangian thermal histories to show that high-redshift quasar-mode AGN feedback raises intragroup medium entropy by ejecting low-entropy gas from group progenitors."
tags: ["galaxy-groups", "baryonic-feedback", "agn-feedback"]
aliases: ["2011MNRAS.412.1965M", "1008.4799"]
bibcode: "2011MNRAS.412.1965M"
arxiv: "1008.4799"
doi: "10.48550/arXiv.1008.4799"
year: 2011
first_author: "McCarthy, I. G."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:26Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011MNRAS.412.1965M"
sources:
  - id: "raw"
    resource: "../../raw/2011MNRAS.412.1965M"
    title: "Gas expulsion by quasar-driven winds as a solution to the overcooling problem in galaxy groups and clusters"
    author: "human:mccarthy"
    last_modified: "2011-01-01T00:00:00Z"
---

# McCarthy (2011): Gas expulsion by quasar-driven winds as a solution to the overcooling problem in galaxy groups and clusters

## Summary

Observations of nearby galaxy groups show that the hot intragroup medium (IGrM) is systematically less dense and has higher scaled entropy than the intracluster medium of massive clusters, indicating that non-gravitational processes such as radiative cooling, star formation, and feedback have a stronger impact at group scales.[^raw] To isolate which physical mechanism sets the global thermodynamic properties of the IGrM, this study compares six cosmological hydrodynamical simulations from the [OWLS](../entities/owls.md) project—all initialized from identical cosmological initial conditions in a $100\,h^{-1}\,{\rm Mpc}$ box—and tracks the Lagrangian thermal histories of the same gas particles across runs with varying subgrid physics.[^raw]

While radiative cooling, star formation, and supernova (SN) feedback all influence the baryonic budget, only the simulation including active galactic nucleus (AGN) feedback (*ZCool\_SF\_SN\_AGN*) simultaneously reproduces the observed optical and X-ray properties of galaxy groups and low-mass clusters.[^raw] Crucially, the paper demonstrates that the gas comprising the present-day IGrM is *not* gas that was strongly heated by AGN; rather, the high median entropy and low median density of the $z=0$ IGrM arise because AGN-driven winds eject the lowest-entropy gas from low-mass progenitor galaxies at high redshift ($2 \lesssim z \lesssim 4$), during the peak quasar-mode accretion epoch when supermassive black holes accrete near the Eddington limit.[^raw]

## Key Claims & Measurements

- All analyzed [OWLS](../entities/owls.md) runs evolve $2 \times 512^3$ particles in a $100\,h^{-1}\,{\rm Mpc}$ periodic box from $z=127$ to $z=0$ under a 3-year [WMAP](../entities/wmap.md) $\Lambda$CDM cosmology ($\Omega_b = 0.0418$, $\Omega_m = 0.238$, $\Omega_\Lambda = 0.762$, $h = 0.73$, $\sigma_8 = 0.74$, $n_s = 0.95$), with particle masses $m_{\rm gas} \approx 8.65 \times 10^7\,h^{-1}\,M_\odot$ and $m_{\rm dm} \approx 4.06 \times 10^8\,h^{-1}\,M_\odot$.[^raw]
- Groups are selected at $z=0$ with $\log_{10}(M_{200}/M_\odot) \ge 13.00$, and 3D radial entropy profiles are analyzed for $\approx 70$ groups spanning $13.25 \le \log_{10}(M_{500}/M_\odot) \le 14.25$ with a median mass of $\log_{10}(M_{500}/M_\odot) \approx 13.5$ (where typically $r_{500} \approx 0.65\,r_{200}$).[^raw]
- In the SN feedback runs (*PrimCool\_SF\_SN* and *ZCool\_SF\_SN*), kinetic winds use velocity $v_w = 600\,{\rm km\,s^{-1}}$ and mass-loading $\eta = 2$, corresponding to $\approx 40\%$ of the total available SN energy for a Chabrier (2003) IMF; neither this baseline nor other OWLS SN parameter variations reproduce the observed group entropy and stellar fractions.[^raw]
- In the AGN run (*ZCool\_SF\_SN\_AGN*), black holes accrete via boosted Bondi-Hoyle-Lyttleton accretion above $n_{\rm H} = 0.1\,{\rm cm}^{-3}$ and inject thermal energy with feedback efficiency $\epsilon = 0.015$, heating $n_{\rm heat} = 1$ neighbouring gas particle by $\Delta T_{\rm heat} = 10^8\,{\rm K}$ once sufficient energy is stored.[^raw]
- The excess entropy of the $z=0$ IGrM is driven primarily by gas expulsion at $2 \lesssim z \lesssim 4$ in quasar-mode outflows, which produce strong shocks with Mach numbers approaching $\sim 100$.[^raw]
- The total energy injected by black holes within $r_{500}$ is typically a few $\times 10^{61}\,{\rm erg}$ ($\approx 1$–$2\,{\rm keV}$ per particle assuming $M_{\rm baryon}(r_{500}) = f_b M_{500}$); core-collapse SNe ($8$–$100\,M_\odot$, $10^{51}\,{\rm erg}$ per SN) provide $0.5$–$1.0$ times as much total energy, but suffer stronger radiative losses because SN energy is more spatially distributed.[^raw]
- Late-time, low-accretion-rate (radio-mode) AGN feedback targets gas within the cooling radius, which accounts for only $\approx 10$–$20\%$ of the total gas mass and therefore cannot establish the global thermodynamic properties of groups.[^raw]
- Lowering the simulation mass resolution by a factor of $8$ ($2\times$ coarser spatial resolution) yields remarkably similar IGrM entropy distributions for the AGN model.[^raw]

## Key Equations & Formalism

- **Observational X-ray entropy**:
  $$S = \frac{k_B T}{n_e^{2/3}}$$
  where $k_B$ is Boltzmann's constant, $T$ is the gas temperature, and $n_e$ is the electron number density (in units of ${\rm keV\,cm^2}$); $S$ is related to the thermodynamic specific entropy $s$ via $s \propto \ln S$.[^raw]
- **Net UV/X-ray photoheating in the *NoCool* baseline**:
  $$\Lambda_{\rm net} \equiv \Lambda_{\rm heat} - \Lambda_{\rm cool} > 0$$
  where $\Lambda_{\rm net} = 0$ otherwise, representing pure net photoheating from the Haardt & Madau (2001) background (negligible for the $z=0$ IGrM below $z \approx 2$).[^raw]
- **Density-dependent boost to Bondi-Hoyle-Lyttleton black hole accretion** (for $n_{\rm H} > 0.1\,{\rm cm}^{-3}$):
  $$\alpha = \left(\frac{n_{\rm H}}{0.1\,{\rm cm}^{-3}}\right)^2$$
  where $n_{\rm H}$ is the local hydrogen number density, compensating for unresolved cold interstellar gas.[^raw]
- **Total energy injected by black holes within $r_{500}$**:
  $$E_{\rm BH}(< r_{500}) = \frac{\epsilon_r \epsilon_f}{1 - \epsilon_r}\,m_{\rm BH}(< r_{500})\,c^2$$
  where $\epsilon_r$ is the radiative efficiency of the accretion disk, $\epsilon_f$ is the fraction of emitted energy coupled to the gas (with combined efficiency $\epsilon = 0.015$), $m_{\rm BH}(< r_{500})$ is the total black hole mass within $r_{500}$, and $c$ is the speed of light.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S$ | Observational X-ray entropy ($k_B T / n_e^{2/3}$) | ${\rm keV\,cm^2}$ (physical) |
| $S_{500}$ | Characteristic virial entropy at $r_{500}$ | ${\rm keV\,cm^2}$ |
| $T$ | Gas temperature | ${\rm K}$ or ${\rm keV}$ |
| $n_e$ | Electron number density | ${\rm cm^{-3}}$ (physical) |
| $n_{\rm H}$ | Hydrogen number density | ${\rm cm^{-3}}$ |
| $M_{200}, M_{500}$ | Total mass within $r_{200}, r_{500}$ (mean density $200, 500\,\rho_{\rm crit}$) | $M_\odot$ |
| $r_{500}$ | Radius enclosing mean density $500\,\rho_{\rm crit}(z=0)$ | ${\rm Mpc}$ or $h^{-1}\,{\rm Mpc}$ |
| $v_w$ | Supernova kinetic wind velocity | ${\rm km\,s^{-1}}$ |
| $\eta$ | Supernova wind mass-loading parameter | dimensionless |
| $\epsilon$ | Overall AGN feedback efficiency ($\epsilon_r \epsilon_f / (1-\epsilon_r)$) | dimensionless |
| $\Delta T_{\rm heat}$ | Temperature jump applied to heated neighbour particles in AGN feedback | ${\rm K}$ |
| $n_{\rm heat}$ | Number of gas particles heated per AGN feedback event | dimensionless |

## Data, Mocks & Tools Used

- [OWLS](../entities/owls.md) — Suite of six cosmological hydrodynamical simulations (*NoCool*, *PrimCool\_SF*, *ZCool\_SF*, *PrimCool\_SF\_SN*, *ZCool\_SF\_SN* / *REF*, and *ZCool\_SF\_SN\_AGN* / *AGN*) used to isolate cooling, star formation, SN, and AGN feedback.[^raw]
- [GADGET-3](../entities/gadget-3.md) — TreePM-SPH simulation code used to evolve all runs from $z=127$ to $z=0$.[^raw]
- [CMBFAST](../entities/cmbfast.md) — Used to compute the $\Lambda$CDM initial power spectrum.[^raw]
- [CLOUDY](../entities/cloudy.md) — Used to generate pre-computed element-by-element radiative cooling tables (for 11 elements: H, He, C, N, O, Ne, Mg, Si, S, Ca, Fe) in the presence of the CMB and UV/X-ray background.[^raw]

## Entities Mentioned

- [OWLS](../entities/owls.md) — OverWhelmingly Large Simulations project providing the cosmological simulation suite.[^raw]
- [GADGET-3](../entities/gadget-3.md) — TreePM-SPH hydrodynamical code.[^raw]
- [WMAP](../entities/wmap.md) — 3-year CMB cosmological parameters used for the simulation initial conditions.[^raw]
- [ROSAT](../entities/rosat.md) — X-ray satellite providing early detections of excess entropy in galaxy groups.[^raw]
- [Chandra](../entities/chandra.md) — X-ray observatory providing spatially resolved group entropy measurements.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing group and cluster entropy profiles.[^raw]
- [ASCA](../entities/asca.md) — X-ray observatory cited for follow-up entropy measurements.[^raw]
- [CMBFAST](../entities/cmbfast.md) — Boltzmann code for initial conditions.[^raw]
- [CLOUDY](../entities/cloudy.md) — Photoionization and radiative cooling table generator.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Central focus: comparing SN kinetic winds and quasar-mode AGN thermal feedback in setting IGrM entropy and gas fractions.[^raw]
- [Brightest Cluster Galaxy](../concepts/brightest-cluster-galaxy.md) — Central brightest galaxy (CBG) stellar mass and age reproduced by the *ZCool\_SF\_SN\_AGN* model.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Mechanism dispersing metals from galaxies into the IGrM in simulations without effective feedback (*ZCool\_SF*).[^raw]
- **Intragroup Medium** (`concepts/intragroup-medium`, candidate) — Thermodynamic state (density, temperature, entropy) and Lagrangian thermal history of hot gas in $M_{200} \ge 10^{13}\,M_\odot$ halos.[^raw]
- **Overcooling Problem** (`concepts/overcooling-problem`, candidate) — Excessive conversion of low-entropy gas into stars in groups without AGN feedback.[^raw]

## Limitations & Caveats

- The $(100\,h^{-1}\,{\rm Mpc})^3$ simulation volume is too small to contain massive galaxy clusters, restricting the quantitative analysis to galaxy groups and low-mass clusters ($13.25 \le \log_{10}(M_{500}/M_\odot) \le 14.25$).[^raw]
- Subgrid AGN feedback cannot resolve pc-scale quasar outflows directly and relies on setting a sufficiently high heating temperature ($\Delta T_{\rm heat} = 10^8\,{\rm K} \gg T_{\rm vir}$ of high-$z$ group progenitors) so that post-shock cooling times remain long and energy is not radiated away artificially.[^raw]
- SPH smooths out shocks by construction, though the authors note that energy conservation and long post-shock cooling times yield converged global entropy distributions across an $8\times$ change in mass resolution.[^raw]
- The model explores a specific thermal AGN implementation and does not sample the full range of possible AGN or radiative-pressure stellar feedback prescriptions.[^raw]

## Key Figures

- `f1_lores.eps` — Projected mass-weighted entropy, surface gas mass density, and mass-weighted temperature maps ($10\,h^{-1}\,{\rm Mpc}$ across) at $z=0$ for a $M_{500} \approx 3.3 \times 10^{13}\,M_\odot$ group in *NoCool*, *ZCool\_SF\_SN*, and *ZCool\_SF\_SN\_AGN*, illustrating large-scale high-entropy gas expulsion by AGN.[^raw]
- `f2.eps` — Median 3D mass-weighted radial entropy profiles normalized by $r_{500}$ and $S_{500}$ for hot gas ($T > 10^5\,{\rm K}$) across the simulated groups.[^raw]
- `f3.eps` — Comparison of group/cluster properties showing that BHs cannot eject gas from the most massive systems.[^raw]
- `f13.eps` — Distribution of shock Mach numbers produced by AGN feedback, approaching $\sim 100$.[^raw]
- `f4.eps`, `f5.eps`, `f6.eps`, `f7.eps`, `f8.eps`, `f9.eps`, `f10.eps`, `f11.eps`, `f12.eps`, `f14.eps` — Additional figures present in the raw source directory (in truncated middle sections of the paper text).[^raw]

[^raw]: McCarthy, I. G. (2011). "Gas expulsion by quasar-driven winds as a solution to the overcooling problem in galaxy groups and clusters." 2011MNRAS.412.1965M.
