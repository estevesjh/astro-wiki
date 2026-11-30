---
type: Source
title: "The surprising inefficiency of dwarf satellite quenching"
description: "Compares Geha et al. (2012) NSA/SDSS dwarf galaxy quenched fractions with Millennium-II mock observations to show that dwarf satellite quenching at M_star ~ 10^8.5-9.5 M_sun is highly inefficient (< 30%) and requires > 9.5 Gyr timescales or non-virial triggers."
tags: ["galaxy-evolution", "dwarf-galaxies", "galaxy-quenching"]
aliases: ["2014MNRAS.442.1396W", "1402.1498"]
bibcode: "2014MNRAS.442.1396W"
arxiv: "1402.1498"
doi: "10.48550/arXiv.1402.1498"
year: 2014
first_author: "Wheeler, Coral"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:10Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.442.1396W"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.442.1396W"
    title: "The surprising inefficiency of dwarf satellite quenching"
    author: "human:wheeler"
    last_modified: "2014-01-01T00:00:00Z"
---

# Wheeler (2014): The surprising inefficiency of dwarf satellite quenching

## Summary
This paper investigates environmental quenching of dwarf galaxies ($M_\star \simeq 10^{8.5-9.5}\,M_\odot$) by comparing the observational sample of Geha et al. (2012; G12) from the NASA-Sloan Atlas (NSA) of [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 against mock observations constructed from the [Millennium / Millennium-XXL Simulations](../entities/millennium.md) (specifically Millennium-II). Because isolated dwarf galaxies in this mass range exhibit negligible self-quenching, any observed passive fraction directly probes environmental effects. While over $90\%$ of simulated dwarfs within $250\,\mathrm{kpc}$ of a luminous neighbor ($M_\star > 2.5 \times 10^{10}\,M_\odot$) reside within massive host dark matter halos ($M_{\rm host} \simeq 10^{12.5-14}\,M_\odot$), fewer than $30\%$ of observed dwarfs in this regime are quenched, demonstrating that satellite quenching at these mass scales is remarkably inefficient.[^raw]

Using mock observations that replicate the G12 projected separation $\mathrm{d}_{\rm Neighbor}$ and $|\Delta v| < 1000\,\mathrm{km\,s^{-1}}$ velocity selection, the authors show that the drop-off in quenched fraction beyond $\sim 0.75$–$1\,\mathrm{Mpc}$ corresponds to the virial radius scale of galaxy groups and small clusters rather than $2$–$4$ times the virial radius of Milky Way-mass hosts. Even at large $\mathrm{d}_{\rm Neighbor}$ ($\gtrsim 1\,\mathrm{Mpc}$), $\sim 5$–$10\%$ of simulated dwarfs are subhalos of dimmer hosts ($M_{\rm host} \sim 10^{11.5}\,M_\odot$, $V_{\max} < 150\,\mathrm{km\,s^{-1}}$), yet all observed dwarfs there are star-forming, confirming that infall into a host halo does not trigger immediate quenching.[^raw]

Testing simple one-parameter quenching models, the study finds that explaining the low ($\lesssim 30\%$) quenched fraction requires either a very long quenching timescale ($> 9.5\,\mathrm{Gyr}$, consistent with "slow starvation") or an environmental trigger not well matched to virial-volume accretion. Combining the G12 results with higher-mass satellite studies shows an approximately constant environmentally quenched fraction of $\sim 30\%$ across $10^8$–$10^{11}\,M_\odot$, which contrasts sharply with the near-unity quenched fraction of lower-mass ($M_\star \lesssim 10^8\,M_\odot$) Local Group and M81 satellites and suggests a possible transition in quenching physics (e.g., to ram-pressure stripping) below $10^8\,M_\odot$.[^raw]

## Key Claims & Measurements
- Fewer than $30\%$ of dwarf satellites with stellar masses $M_\star \simeq 10^{8.5-9.5}\,M_\odot$ within massive host halos ($M_{\rm host} \simeq 10^{12.5-14}\,M_\odot$) are quenched, despite simulations predicting that half of them were accreted more than $6\,\mathrm{Gyr}$ ago.[^raw]
- Within $\mathrm{d}_{\rm Neighbor} < 250\,\mathrm{kpc}$ of a luminous neighbor ($M_\star > 2.5 \times 10^{10}\,M_\odot$), the observed G12 quenched fraction peaks at $\sim 25$–$30\%$, whereas over $90\%$ of simulated dwarfs selected identically in Millennium-II are true subhalos (typically of $\sim 10^{13.5}\,M_\odot$ hosts).[^raw]
- At large projected separations ($\mathrm{d}_{\rm Neighbor} \gtrsim 1\,\mathrm{Mpc}$), $\sim 5$–$10\%$ of simulated dwarfs remain subhalos of lower-mass hosts ($\sim 10^{11.5}\,M_\odot$, $V_{\max} < 150\,\mathrm{km\,s^{-1}}$), whereas observed dwarfs at these separations are uniformly star-forming.[^raw]
- Explaining the low quenched fraction in an infall-time model requires a quenching timescale $\tau_{\rm infall} > 9.5\,\mathrm{Gyr}$ (substantially longer than the $3$–$5\,\mathrm{Gyr}$ timescale found by Wetzel et al. 2013 for $M_\star \gtrsim 5 \times 10^9\,M_\odot$ satellites, which over-predicts the inner quenched fraction by nearly a factor of four).[^raw]
- Requiring a minimum host $V_{\max}$ of $350\,\mathrm{km\,s^{-1}}$ together with an infall-time criterion only modestly reduces the required quenching timescale to $\sim 7.5\,\mathrm{Gyr}$.[^raw]
- Across $10^8 \lesssim M_\star / M_\odot \lesssim 10^{11}$, the environmentally quenched fraction ($f_{\rm tr|s,bc}$, $f_{\rm convert}$, $f^Q_{\rm excess}$) is nearly constant at $\sim 30\%$, before rising sharply below $M_\star \simeq 10^8\,M_\odot$ in the Local Group and M81.[^raw]

## Key Equations & Formalism
- **Quenched galaxy definition (G12):** Galaxies are classified as quenched if they show no $\mathrm{H}\alpha$ emission and satisfy the stellar-population age threshold:
  $$\mathrm{D}_n4000 > 0.6 + 0.1\,\log_{10}(M_\star / M_\odot)$$
  where $\mathrm{D}_n4000$ is the $4000\,\text{\AA}$ break index and $M_\star$ is the galaxy stellar mass.[^raw]
- **Subhalo completeness and mass-loss selection:** Simulated subhalos are selected using their maximum circular velocity at infall $V_{\rm infall}$ (matching $80 < V_{\rm infall} < 90\,\mathrm{km\,s^{-1}}$ and $100 < V_{\rm infall} < 110\,\mathrm{km\,s^{-1}}$ to $M_\star \sim 10^{8.5}\,M_\odot$ and $10^{9.5}\,M_\odot$, respectively) and restricted to:
  $$\frac{V_{\max}}{V_{\rm infall}} > \frac{3}{8}$$
  where $V_{\max}$ is the current maximum circular velocity, ensuring completeness above the Millennium-II resolution limit of $V_{\max} = 40\,\mathrm{km\,s^{-1}}$.[^raw]
- **Mock pair-selection velocity cut:** Candidate dwarf–luminous-neighbor pairs are retained only when their line-of-sight velocity offset satisfies:
  $$|\Delta v| < 1000\,\mathrm{km\,s^{-1}}$$
  matching the G12 observational selection around luminous neighbors with $M_\star > 2.5 \times 10^{10}\,M_\odot$ ($V_{\rm infall} > 150\,\mathrm{km\,s^{-1}}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\star$ | Galaxy stellar mass | $M_\odot$ |
| $M_{\rm host}$ | Host dark matter halo virial mass | $M_\odot$ |
| $\mathrm{d}_{\rm Neighbor}$ | Projected distance to nearest luminous neighbor | $\mathrm{Mpc}$ or $\mathrm{kpc}$ |
| $V_{\max}$ | Current maximum circular velocity of a halo or subhalo | $\mathrm{km\,s^{-1}}$ |
| $V_{\rm infall}$ | $V_{\max}$ at the time a halo most recently became a subhalo | $\mathrm{km\,s^{-1}}$ |
| $V_{\rm peak}$ | Largest value of $V_{\max}$ over a subhalo's history | $\mathrm{km\,s^{-1}}$ |
| $\tau_{\rm infall}$ | Time since a satellite most recently became a subhalo | $\mathrm{Gyr}$ |
| $\mathrm{D}_n4000$ | $4000\,\text{\AA}$ spectral break strength index | dimensionless |
| $f_{\rm tr|s,bc}$ | Environmentally quenched transition fraction (van den Bosch et al. 2008) | dimensionless |
| $f_{\rm convert}$ | Environmentally quenched conversion fraction (Phillips et al. 2014) | dimensionless |
| $f^Q_{\rm excess}$ | Excess quenched satellite fraction relative to the field (Wetzel et al. 2013) | dimensionless |
| $\sigma_8$ | RMS linear mass fluctuation amplitude in $8\,h^{-1}\,\mathrm{Mpc}$ spheres at $z=0$ | dimensionless ($\sigma_8 = 0.9$ in Millennium-II) |
| $n_{\rm s}$ | Primordial power spectrum spectral index | dimensionless ($n_{\rm s} = 1$ in Millennium-II) |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — NASA-Sloan Atlas (NSA) of SDSS DR8 spectroscopic catalog (G12) providing the dwarf galaxy sample ($7.5 < \log(M_\star/M_\odot) < 10$, analyzed in bins $8.25 \leq \log(M_\star/M_\odot) < 8.75$ and $9.25 \leq \log(M_\star/M_\odot) < 9.625$).[^raw]
- [2MASS](../entities/2mass.md) — 2MASS Extended Source Catalog used in G12 to identify luminous neighbors with $M_\star > 2.5 \times 10^{10}\,M_\odot$.[^raw]
- [Millennium / Millennium-XXL Simulations](../entities/millennium.md) — Millennium-II dark-matter-only simulation ($2160^3$ particles, $L_{\rm box} = 100\,h^{-1}\,\mathrm{Mpc}$, $\epsilon = 1\,h^{-1}\,\mathrm{kpc}$, resolved subhalos down to $1.38 \times 10^8\,M_\odot$) used with abundance matching to construct mock observations.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of the NSA/SDSS DR8 dwarf galaxy catalog and quenched fractions from G12.
- [2MASS](../entities/2mass.md) — Source catalog for luminous neighbor galaxies ($M_\star > 2.5 \times 10^{10}\,M_\odot$).
- [Millennium / Millennium-XXL Simulations](../entities/millennium.md) — Millennium-II $N$-body simulation used for mock dwarf and host halo selection.

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Central focus on environmental vs. self-quenching, slow starvation timescales ($\tau_{\rm infall} > 9.5\,\mathrm{Gyr}$), and the environmentally quenched fraction across $10^8$–$10^{11}\,M_\odot$.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Discussed as a potential mechanism that could become dominant below $M_\star \sim 10^8\,M_\odot$ to explain the high quenched fraction of low-mass Local Group satellites.
- [Projection Effects](../concepts/projection-effects.md) — Projected separation $\mathrm{d}_{\rm Neighbor}$ and $|\Delta v| < 1000\,\mathrm{km\,s^{-1}}$ velocity selection introduce interlopers and false host-satellite pairs.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Referenced in the context of semi-analytic quenching models calibrated to reproduce the observed stellar mass function and quenched fractions.

## Limitations & Caveats
- Abundance matching between $V_{\rm infall}$ and $M_\star$ at low masses ($80$–$110\,\mathrm{km\,s^{-1}}$) carries uncertainty, mitigated by comparing observations against bands spanning the two $V_{\rm infall}$ bins.[^raw]
- Using projected distance $\mathrm{d}_{\rm Neighbor}$ with a $|\Delta v| < 1000\,\mathrm{km\,s^{-1}}$ velocity cut and no isolation criteria frequently associates dwarfs with a "luminous neighbor" that is not their true host halo (even tighter $500\,\mathrm{km\,s^{-1}}$ cuts with isolation criteria yield $\sim 25\%$ false pairs for LMC-mass satellites).[^raw]
- Infall-time definitions differ across studies (most recent infall into any host here vs. first infall into any host in Wetzel et al. 2013 vs. first infall into the current host in De Lucia et al. 2012), making our $\tau_{\rm infall}$ systematically shorter than Wetzel et al. (2013) and sharpening the timescale discrepancy.[^raw]
- Observational constraints on molecular gas (CO) depletion timescales are weak below $M_\star \sim 10^9\,M_\odot$, and Local Group statistics in the $M_\star \sim 10^{8.5-9.5}\,M_\odot$ range are small (five systems: LMC, SMC, M33, NGC 205, M32).[^raw]

## Key Figures
- `fsub_and_data_annotate_version_thickaxes.pdf` — Observed G12 dwarf quenched fraction versus projected distance $\mathrm{d}_{\rm Neighbor}$ compared with the Millennium-II subhalo fraction band.[^raw]
- `mhost_vs_dNeighbor_BW_thickaxes.pdf` — Median, $68\%$, and $95\%$ ranges of true host halo virial mass $M_{\rm host}$ versus $\mathrm{d}_{\rm Neighbor}$ for simulated dwarf subhalos.[^raw]
- `LG_sats_P14_Geha_Wetzel_CORRECTED.pdf` — Environmentally quenched fraction versus stellar mass comparing G12 ($\mathrm{d}_{\rm Neighbor} < 250\,\mathrm{kpc}$), Wetzel et al. (2013), Phillips et al. (2014), and Local Group dwarfs.[^raw]
- `data_tinf_legend_thickaxes.pdf`, `data_vmax_legend_thickaxes.pdf`, `data_vrat_legend_spread_sameyaxis_thickaxes.pdf` — Quenching model comparison figures in the raw archive testing infall time, host $V_{\max}$, and $V_{\max}/V_{\rm infall}$ thresholds.[^raw]

[^raw]: Wheeler, Coral (2014). "The surprising inefficiency of dwarf satellite quenching." 2014MNRAS.442.1396W.
