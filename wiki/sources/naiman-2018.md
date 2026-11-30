---
type: Source
title: "First results from the IllustrisTNG simulations: a tale of two elements - chemical evolution of magnesium and europium"
description: "First chemical evolution analysis of the IllustrisTNG (TNG100) simulations, comparing [Mg/Fe] and neutron-star-merger-driven [Eu/Fe] abundances across 864 Milky Way-like galaxies against Milky Way stellar and SDSS stacked observations."
tags: ["galaxy-formation", "chemical-evolution", "illustristng"]
aliases: ["2018MNRAS.477.1206N", "1707.03401"]
bibcode: "2018MNRAS.477.1206N"
arxiv: "1707.03401"
doi: "10.1093/mnras/sty618"
year: 2018
first_author: "Naiman, Jill P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:14:20Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.477.1206N"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.477.1206N"
    title: "First results from the IllustrisTNG simulations: a tale of two elements - chemical evolution of magnesium and europium"
    author: "human:naiman"
    last_modified: "2018-01-01T00:00:00Z"
---

# Naiman (2018): First results from the IllustrisTNG simulations: a tale of two elements - chemical evolution of magnesium and europium

## Summary
This paper presents the first chemical evolution results from the [IllustrisTNG](../entities/illustristng.md) suite of cosmological magnetohydrodynamical simulations, focusing on the TNG100 volume and a sample of 864 Milky Way-like galaxies with stellar masses $\log(M_\star / {\rm M}_\odot) \sim 9.7 - 11.2$.[^raw] Relative to the original [Illustris](../entities/illustris.md) model, IllustrisTNG introduces a second-order metal advection scheme, updated nucleosynthesis yield tables (primarily increasing SNII neon and magnesium while decreasing carbon, nitrogen, and silicon), explicit tagging of metal production channels (SNII, SNIa, and AGB winds), and stochastic tracking of r-process ejecta from neutron star–neutron star (NSNS) mergers.[^raw]

The authors use the magnesium-to-iron ratio ($\mbox{[Mg/Fe]}$) as a diagnostic of the SNII and SNIa metal return prescriptions and compare simulated abundances with both individual Milky Way stars and stacked quiescent spectra from [SDSS](../entities/sdss.md).[^raw] Simultaneously, they use the europium-to-iron ratio ($\mbox{[Eu/Fe]}$)—sourced exclusively from rare NSNS mergers—as a sensitive probe of gas-phase metal mixing and diffusion in the interstellar medium (ISM).[^raw]

Across the Milky Way-like sample, IllustrisTNG reproduces the observed large spread in $\mbox{[Eu/Fe]}$ at low metallicities ($\mbox{[Fe/H]}$) relative to solar metallicity, finding that highly europium-enhanced stars ($\mbox{[Eu/Fe]} \gtrsim 1.3$) form predominantly at $z \approx 2 - 4$ when the gas-phase europium distribution is inhomogeneous.[^raw] While the overall normalization of $\mbox{[Eu/Fe]}$ depends on simulation resolution and subgrid post-processing assumptions for the cooling mass, the large low-metallicity dispersion is robust and shows no correlation with halo mass, present-day galaxy properties, assembly history, or mass-weighted stellar age, though gas-phase Eu enhancements anti-correlate with early star formation rate.[^raw]

## Key Claims & Measurements
- **Sample and mass range:** Analyzed 864 Milky Way-mass haloes (more than 850 Milky Way-like galaxies) in TNG100 spanning stellar masses $\log(M_\star / {\rm M}_\odot) \sim 9.7 - 11.2$.[^raw]
- **Tracked species and numerical floor:** Explicitly tracks 9 individual elements (H, He, C, N, O, Ne, Mg, Si, Fe) plus a pseudo "other metal" species, with an initial metal mass fraction floor of $10^{-10}$; analysis is restricted to $\chi \ge 2.5 \times 10^{-10}$, yielding reliable ratios down to $\mbox{[Fe/H]} \gtrsim -5.0$ and $\mbox{[Eu/Fe]} \gtrsim 3.25$.[^raw]
- **SNIa and NSNS delay time parameters:** Uses a power-law delay time distribution (DTD) with index $s = 1.12$ for both SNIa and NSNS mergers, with SNIa normalization $N_0 = 1.3 \times 10^{-3}\,{\rm M}_\odot^{-1}$, SNIa cutoff $\tau_{8\,{\rm M}_\odot} = 40\,{\rm Myr}$ integrated to $13.79\,{\rm Gyr}$, and NSNS cutoff $t_{\rm cut} = 100\,{\rm Myr}$.[^raw]
- **Europium production parameters:** Assumes $M_{\rm rp} = 0.05\,{\rm M}_\odot$ of r-process ejecta per NSNS merger, $\gamma_{\rm NSNS}/\gamma_{\rm SNIa} = 10^{-3}$, $\gamma_{\rm SNIa,MW} \approx 5 \times 10^{-3}\,{\rm yr}^{-1}$ (yielding $\dot{M}_{\rm rp} \approx 10^{-7}\,{\rm M}_\odot\,{\rm yr}^{-1}$), and solar europium fraction $M_{\rm Eu}/M_{\rm rp} = 9.3 \times 10^{-4}$.[^raw]
- **$\mbox{[Mg/Fe]}$ and SNIa rate sensitivity:** Simulated $\mbox{[Mg/Fe]}$ overlaps observed Milky Way stellar data, though a better match is obtained if the Milky Way SNIa rate is increased by a factor of $3.5$.[^raw]
- **Origin of high-Eu stars:** Highly europium-enhanced stars ($\mbox{[Eu/Fe]} \gtrsim 1.3$) are older than unenhanced stars and form predominantly at $z \sim 2 - 4$ from inhomogeneous, Eu-rich gas pockets; gas-phase $\mbox{[Eu/Fe]}$ homogenizes over time, whereas $\mbox{[Mg/Fe]}$ becomes less homogeneous due to growing contributions from stellar winds and SNIa.[^raw]
- **Sensitivity to subgrid cooling mass and resolution:** Varying the subgrid cooling-mass Gaussian width $\sigma$ from $10^{3.5}\,{\rm M}_\odot$ to $10^{4.5}\,{\rm M}_\odot$ shifts the $\mbox{[Eu/Fe]}$ normalization vertically by $\lesssim 1.0\,{\rm dex}$, while changing the sub-mass bin size $M_b$ by an order of magnitude has negligible impact; without post-processing, the highest-resolution box still reproduces the low-$\mbox{[Fe/H]}$ spread after a $\sim 1.3\,{\rm dex}$ vertical shift.[^raw]

## Key Equations & Formalism
- **SNII and AGB metal return:** Mass of element $i$ returned from a single stellar population of metallicity $Z$ and age $t$ during time step $\Delta t$:
  $$\Delta M_i(t, \Delta t, Z) = \int_{\mathcal{M}(t+\Delta t)}^{\mathcal{M}(t)} \left(y_i(m,Z) + m\chi_i f_{\rm rec}(m,Z)\right) \Theta(m)\,{\rm d}m$$
  where $y_i(m,Z)$ is the tabulated nucleosynthesis yield, $\chi_i$ is the initial mass fraction, $f_{\rm rec}(m,Z)$ is the returned mass fraction, and $\Theta(m)$ is the Chabrier (2003) IMF.[^raw]
- **SNIa metal return and delay time distribution:** Mass returned by SNIa for a star particle born at $t_0$:
  $$M_i(t) = y_i N_{\rm SNIa}(t, t+\Delta t) = y_i \int_t^{t+\Delta t} g(t' - t_0)\,{\rm d}t'$$
  $$g(t) = \begin{cases} 0, & t < \tau_{8\,{\rm M}_\odot} \\ N_0 \left(\frac{t}{\tau_{8\,{\rm M}_\odot}}\right)^{-s} \frac{s-1}{\tau_{8\,{\rm M}_\odot}}, & t \ge \tau_{8\,{\rm M}_\odot} \end{cases}$$
  with $s = 1.12$, $N_0 = 1.3 \times 10^{-3}\,{\rm M}_\odot^{-1}$, and $\tau_{8\,{\rm M}_\odot} = 40\,{\rm Myr}$.[^raw]
- **Milky Way r-process mass-loss rate:**
  $$\dot{M}_{\rm rp} \approx 10^{-7}\left[\frac{{\rm M}_\odot}{\rm yr}\right] \left(\frac{M_{\rm rp}}{0.05\,{\rm M}_\odot}\right) \left(\frac{\gamma_{\rm SNIa,MW}}{5 \times 10^{-3}\,{\rm yr}^{-1}}\right) \left(\frac{\gamma_{\rm NSNS}/\gamma_{\rm SNIa}}{10^{-3}}\right)$$
  linking the r-process ejecta per merger $M_{\rm rp}$ and the NSNS-to-SNIa rate ratio to the Galactic enrichment rate.[^raw]
- **Subgrid post-processing distribution of NSNS ejecta:** Over sub-stellar-particle mass bins $m$ centered on merger bin $m_i$:
  $$g_P(m) = \frac{A}{\sqrt{2\pi(\sigma/M_b)^2}} \exp\left[-\frac{(m - m_i)^2}{2(\sigma/M_b)^2}\right]$$
  where $\sigma = 10^4\,{\rm M}_\odot$ is the fiducial cooling mass width and $M_b$ is the sub-mass bin size.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta M_i(t, \Delta t, Z)$ | Mass of element $i$ returned by SNII and AGB channels over $\Delta t$ | ${\rm M}_\odot$ |
| $y_i(m, Z)$ | Tabulated nucleosynthesis yield of element $i$ | ${\rm M}_\odot$ |
| $\Theta(m)$ | Stellar initial mass function (Chabrier 2003) | ${\rm M}_\odot^{-1}$ |
| $f_{\rm rec}(m, Z)$ | Fraction of stellar mass returned to the ISM | dimensionless |
| $\chi_i$ | Initial mass fraction of element $i$ (analysis cut $\chi \ge 2.5 \times 10^{-10}$) | dimensionless |
| $g(t)$ | Delay time distribution (DTD) for SNIa ($s = 1.12$) | ${\rm yr}^{-1}\,{\rm M}_\odot^{-1}$ |
| $\tau_{8\,{\rm M}_\odot}$ | SNIa DTD minimum delay time ($40\,{\rm Myr}$) | ${\rm Myr}$ |
| $t_{\rm cut}$ | NSNS merger DTD cutoff time ($100\,{\rm Myr}$) | ${\rm Myr}$ |
| $M_{\rm rp}$ | Total r-process mass ejected per NSNS merger ($0.05\,{\rm M}_\odot$) | ${\rm M}_\odot$ |
| $\gamma_{\rm NSNS}/\gamma_{\rm SNIa}$ | Ratio of NSNS merger rate to SNIa rate ($10^{-3}$) | dimensionless |
| $\sigma$ | Cooling-mass Gaussian width for subgrid NSNS ejecta ($10^4\,{\rm M}_\odot$) | ${\rm M}_\odot$ |
| $M_b$ | Sub-mass bin size used in post-processing | ${\rm M}_\odot$ |
| $\mbox{[X/Y]}$ | Logarithmic abundance ratio relative to solar: $\log_{10}(N_{\rm X}/N_{\rm Y}) - \log_{10}(N_{\rm X}/N_{\rm Y})_\odot$ | dex |

## Data, Mocks & Tools Used
- [IllustrisTNG](../entities/illustristng.md) — TNG100 cosmological magnetohydrodynamical simulation providing the 864 Milky Way-mass haloes and chemical enrichment outputs.[^raw]
- [AREPO](../entities/arepo.md) — Moving-mesh hydrodynamics code used for IllustrisTNG, with star particles subdivided into sub-mass bins in post-processing.[^raw]
- [Illustris](../entities/illustris.md) — Baseline simulation whose chemical enrichment model and SNIa rates are compared against the updated IllustrisTNG implementation.[^raw]
- [SDSS](../entities/sdss.md) — Quiescent stacked galaxy spectra used as an extragalactic observational benchmark for $\alpha$-abundances.[^raw]

## Entities Mentioned
- [IllustrisTNG](../entities/illustristng.md) — Primary simulation suite analyzed (TNG100).
- [Illustris](../entities/illustris.md) — Predecessor simulation used as a reference for yield-table and advection updates.
- [AREPO](../entities/arepo.md) — Hydrodynamical simulation code underlying IllustrisTNG.
- [SDSS](../entities/sdss.md) — Source of stacked quiescent galaxy spectra for $\alpha$-element comparisons.
- **LIGO/Virgo** (`entities/ligo-virgo`, candidate) — Provides upper limits on the cosmic NSNS merger rate.

## Concepts Covered
- **Chemical Evolution** (`concepts/chemical-evolution`, candidate) — Enrichment of Mg, Fe, and Eu across stellar populations from SNII, SNIa, AGB winds, and NSNS mergers.
- **r-Process Nucleosynthesis** (`concepts/r-process-nucleosynthesis`, candidate) — Stochastic europium enrichment modeled exclusively via NSNS mergers.
- **Delay Time Distribution** (`concepts/delay-time-distribution`, candidate) — Power-law DTD ($s = 1.12$) governing the timing of SNIa and NSNS metal injection.
- **Metal Diffusion and Mixing** (`concepts/metal-diffusion`, candidate) — Gas-phase mixing of rare r-process ejecta probed via $\mbox{[Eu/Fe]}$ scatter and star formation rate anti-correlations.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Updated star formation and supermassive black hole feedback prescriptions in IllustrisTNG.

## Limitations & Caveats
- **Unresolved cooling mass:** The expected ISM cooling mass into which NSNS ejecta mix ($10^3 - 10^4\,{\rm M}_\odot$) is two to three orders of magnitude smaller than the simulation gas cell mass resolution, necessitating a subgrid post-processing model whose $\sigma$ and fractional-merger assumptions shift the overall $\mbox{[Eu/Fe]}$ normalization.[^raw]
- **Uncertain NSNS and SNIa rates:** Cosmic NSNS merger rates are poorly constrained (spanning several orders of magnitude in observational/theoretical bounds), and matching Milky Way $\mbox{[Mg/Fe]}$ improves if the Galactic SNIa rate is increased by a factor of $3.5$.[^raw]
- **Mock observation sensitivity:** Comparing simulated abundance ratios to observations (both Milky Way stars and stacked spectra) depends non-trivially on how simulated stellar properties are processed into mock observables.[^raw]
- **Numerical mass-fraction floor:** Initial metal mass fractions are floored at $10^{-10}$ to suppress advection errors, requiring a cut at $\chi \ge 2.5 \times 10^{-10}$ that limits reliable predictions at ultra-low metallicities.[^raw]

## Key Figures
- `L75n1820TNG_yield_tables_fancy.pdf` — Ejected mass per tracked element as a percentage of single stellar population mass for SNIa, SNII, and AGB channels.[^raw]
- `L75n1820TNG_ratesplot_sidebyside.pdf` — Cosmic SNIa, NSNS, and core-collapse SN rates compared to observations (left), and individual rates across the 864 TNG100 Milky Way-mass haloes (right).[^raw]
- `subgrid_stars.pdf` — Schematic of the sub-resolution post-processing method distributing fractional and integer NSNS merger ejecta across sub-mass bins of an AREPO star particle.[^raw]
- `L75n1820TNG_eufeeucut_cmw_histoMulti.pdf` — Sensitivity of the simulated $\mbox{[Eu/Fe]}$ versus $\mbox{[Fe/H]}$ distribution to order-of-magnitude variations in sub-mass bin size $M_b$ and cooling mass width $\sigma$.[^raw]
- `L75n1820TNG_eufeconvergence2pbf3brmw_histoMulti.pdf` — Resolution convergence of $\mbox{[Eu/Fe]}$ in TNG100 comparing un-postprocessed outputs, the fiducial subgrid model, and the fractional-NSNS model.[^raw]

[^raw]: Naiman, Jill P. (2018). "First results from the IllustrisTNG simulations: a tale of two elements - chemical evolution of magnesium and europium." 2018MNRAS.477.1206N.
