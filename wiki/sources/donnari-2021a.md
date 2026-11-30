---
type: Source
title: "Quenched fractions in the IllustrisTNG simulations: the roles of AGN feedback, environment, and pre-processing"
description: "Quantifies how internal AGN feedback, group/cluster environment, and pre-processing in earlier hosts shape the z=0 quenched fractions of central and satellite galaxies in IllustrisTNG."
tags: ["galaxy-evolution", "galaxy-quenching", "hydrodynamical-simulations"]
aliases: ["2021MNRAS.500.4004D", "2008.00005"]
bibcode: "2021MNRAS.500.4004D"
arxiv: "2008.00005"
doi: "10.1093/mnras/staa3006"
year: 2021
first_author: "Donnari, Martina"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:10:23Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.500.4004D"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.500.4004D"
    title: "Quenched fractions in the IllustrisTNG simulations: the roles of AGN feedback, environment, and pre-processing"
    author: "human:donnari"
    last_modified: "2021-01-01T00:00:00Z"
---

# Donnari (2021): Quenched fractions in the IllustrisTNG simulations: the roles of AGN feedback, environment, and pre-processing

## Summary
This paper uses the TNG100 and TNG300 cosmological magneto-hydrodynamical simulations from the [IllustrisTNG](../entities/illustristng.md) project to investigate how galaxy quenched fractions vary with stellar mass, host halo mass, redshift, cluster-centric distance, and time since infall, and to separate the roles of internal AGN feedback, environmental quenching, and pre-processing.[^raw] At $z=0$, the authors select galaxies with stellar masses $M_\star = 10^{9-12}\,\mathrm{M}_\odot$ residing within the virial radius $R_{200c}$ of groups ($M_{200c} = 10^{13-14}\,\mathrm{M}_\odot$) and clusters ($M_{200c} \ge 10^{14}\,\mathrm{M}_\odot$, up to $10^{15.2}\,\mathrm{M}_\odot$ in TNG300).[^raw]

The simulations reproduce both mass quenching and environmental quenching regimes.[^raw] Massive galaxies ($M_\star \gtrsim 10^{10.5}\,\mathrm{M}_\odot$) exhibit high quenched fractions ($\sim 70\text{--}90\%$) regardless of whether they are centrals or satellites, host mass, cosmic time ($0 \le z \le 0.5$), cluster-centric distance, or infall time, because their star formation is quenched internally by AGN feedback.[^raw] In contrast, low-mass galaxies ($M_\star \lesssim 10^{10}\,\mathrm{M}_\odot$) are rarely quenched as centrals ($5\text{--}8\%$), but reach quenched fractions of $\sim 80\%$ when they become satellites in groups or clusters.[^raw]

By tracking $z=0$ satellites back in time, the authors show that about $30\%$ of quenched group and cluster satellites were already passive prior to falling into their final host, with the bulk quenching $4\text{--}10\text{ Gyr}$ ago.[^raw] For low-mass satellites, this prior quenching is driven by environmental pre-processing in earlier hosts of $M_{200c} = 10^{13-14}\,\mathrm{M}_\odot$, whereas massive satellites that quenched before infall did so primarily as centrals via AGN feedback.[^raw]

## Key Claims & Measurements
- **Sample sizes at $z=0$:** TNG300 (TNG100) contains $3,733$ ($182$) groups and clusters with $M_{200c} \ge 10^{13}\,\mathrm{M}_\odot$ (reaching $10^{15.2}\,\mathrm{M}_\odot$ in TNG300 and $10^{14.6}\,\mathrm{M}_\odot$ in TNG100) and $39,540$ ($2,857$) cluster/group satellites with $M_\star \ge 10^9\,\mathrm{M}_\odot$ within $R_{200c}$, out of $60,184$ ($4,595$) total satellites and $149,006$ ($10,942$) total centrals.[^raw]
- **High-mass quenching ($M_\star \gtrsim 10^{10.5}\,\mathrm{M}_\odot$):** Average quenched fractions are $\sim 70\text{--}90\%$ ($80\text{--}90\%$ for massive satellites) independent of host mass, redshift ($0 \le z \le 0.5$), cluster-centric distance, and time since infall, driven by AGN feedback; moreover, massive hosts reduce the efficiency of AGN-driven quenching for satellites relative to lower-mass groups.[^raw]
- **Low-mass quenching ($M_\star \lesssim 10^{10}\,\mathrm{M}_\odot$):** Centrals have quenched fractions of only $5\text{--}8\%$, rising to $\sim 80\%$ for satellites in groups ($10^{13-14}\,\mathrm{M}_\odot$) and clusters ($\ge 10^{14}\,\mathrm{M}_\odot$).[^raw]
- **Environmental quenching timescale:** Low-mass satellites accreted more than $\sim 4\text{--}6\text{ Gyr}$ ago into massive hosts ($M_{200c} > 10^{13.5}\,\mathrm{M}_\odot$) are almost entirely passive, setting an upper limit of $\sim 4\text{--}6\text{ Gyr}$ for environmental quenching.[^raw]
- **Pre-infall quenching fraction:** About $30\%$ of $z=0$ quenched group and cluster satellites were already quenched before infalling into their current host, with the bulk quenching $4\text{--}10\text{ Gyr}$ ago.[^raw]
- **Pre-processing frequency and duration:** $40\text{--}60\%$ of satellites in today's massive clusters ($M_{200c} \gtrsim 10^{14-14.5}\,\mathrm{M}_\odot$) were previously members of subgroups with $M_{200c} \ge 10^{12}\,\mathrm{M}_\odot$ (compared to $30\text{--}50\%$ in $10^{13-14}\,\mathrm{M}_\odot$ groups), spending $3\text{--}4\text{ Gyr}$ on average (up to $5\text{--}6\text{ Gyr}$ in the tails) in pre-processing hosts; pre-processing accounts for quenching roughly half of low-mass satellites in the most massive clusters ($M_{200c} \gtrsim 10^{14.5-15.2}\,\mathrm{M}_\odot$).[^raw]
- **Quenching times and host mass scales (16th–84th percentiles):**
  - Satellites quenched as centrals (only $M_\star > 10^{10-10.5}\,\mathrm{M}_\odot$): $6\text{--}10\text{ Gyr}$ ago, at own halo mass $M_{200c} = 10^{12.1-12.6}\,\mathrm{M}_\odot$.[^raw]
  - Pre-processed satellites: $4\text{--}8\text{ Gyr}$ ago (typically $6\text{--}8\text{ Gyr}$ ago), mostly in groups of $M_{200c} = 10^{13-14}\,\mathrm{M}_\odot$.[^raw]
  - Satellites quenched in their $z=0$ host: $1\text{--}7\text{ Gyr}$ ago, in host progenitors of $M_{200c} = 10^{13.2-14}\,\mathrm{M}_\odot$.[^raw]

## Key Equations & Formalism
- **Specific star formation rate:**
  $$\mathrm{sSFR} = \frac{\mathrm{SFR}}{M_\star}$$
  where $\mathrm{SFR}$ is the instantaneous star formation rate summed over all gas cells within $2\,R_{\mathrm{star,h}}$ and $M_\star$ is the stellar mass within $2\,R_{\mathrm{star,h}}$.[^raw]
- **Halo virial mass and radius ($M_{200c}$, $R_{200c}$):**
  $$M_{200c} = \frac{4\pi}{3}\,200\,\rho_{\mathrm{crit}}(z)\,R_{200c}^3$$
  where $R_{200c}$ is the radius within which the mean enclosed mass density equals $200$ times the critical density of the Universe $\rho_{\mathrm{crit}}(z)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\star$ | Galaxy stellar mass within $2\,R_{\mathrm{star,h}}$ | $\mathrm{M}_\odot$ |
| $R_{\mathrm{star,h}}$ | Stellar half-mass radius | $\mathrm{kpc}$ |
| $M_{200c}$ | Total host halo mass within $R_{200c}$ | $\mathrm{M}_\odot$ |
| $R_{200c}$ | Virial radius enclosing $200\,\rho_{\mathrm{crit}}(z)$ | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $\mathrm{SFR}$ | Instantaneous star formation rate within $2\,R_{\mathrm{star,h}}$ | $\mathrm{M}_\odot\,\mathrm{yr}^{-1}$ |
| $\mathrm{sSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_\star$) | $\mathrm{yr}^{-1}$ |
| $m_{\mathrm{baryon}}$ | Baryonic target particle/cell mass | $\mathrm{M}_\odot$ |
| $z$ | Cosmological redshift | dimensionless |

## Data, Mocks & Tools Used
- [IllustrisTNG](../entities/illustristng.md) — TNG100 ($75\,h^{-1}\approx 100\text{ Mpc}$ box, $m_{\mathrm{baryon}}\sim 1.4\times 10^6\,\mathrm{M}_\odot$) and TNG300 ($205\,h^{-1}\approx 300\text{ Mpc}$ box, $m_{\mathrm{baryon}}\sim 1.1\times 10^7\,\mathrm{M}_\odot$) magneto-hydrodynamical simulations run with `AREPO`.[^raw]
- [SUBFIND](../entities/subfind.md) — Subhalo finder (paired with Friends-of-Friends) used to identify central and satellite galaxies and exclude non-cosmological baryonic fragments.[^raw]

## Entities Mentioned
- [IllustrisTNG](../entities/illustristng.md) — Primary simulation suite analyzed (TNG100 and TNG300; TNG50 noted as excluded).
- [Illustris](../entities/illustris.md) — Predecessor simulation compared for galaxy colors, gas content, and quenched fractions.
- [SUBFIND](../entities/subfind.md) — Halo/subhalo identification algorithm used to construct the galaxy and host catalogs.
- [SDSS](../entities/sdss.md) — Observational benchmark cited for group/cluster satellite quenched fractions and pre-processing studies.
- [EAGLE](../entities/eagle.md) — Hydrodynamical simulation compared regarding host-mass dependence of pre-processed satellite fractions.
- [Millennium](../entities/millennium.md) — Parent simulation for `GIMIC` re-simulations compared on pre-processing.
- [Pan-STARRS](../entities/pan-starrs.md) — Cited for optical morphology validation of IllustrisTNG galaxies.

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Central focus: mass quenching via AGN feedback vs. environmental quenching and pre-processing across cosmic time.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback as the primary internal quenching mechanism in massive galaxies ($M_\star \gtrsim 10^{10.5}\,\mathrm{M}_\odot$).
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Environmental gas-removal mechanism invoked to explain satellite quenching in groups and clusters.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Referenced when averaging satellite pre-processing fractions across the $z=0$ group and cluster host mass distribution.

## Limitations & Caveats
- Numerical resolution differs between TNG100 ($m_{\mathrm{baryon}}\sim 1.4\times 10^6\,\mathrm{M}_\odot$, $\ge 10^3$ star particles at $M_\star \ge 10^9\,\mathrm{M}_\odot$) and TNG300 ($m_{\mathrm{baryon}}\sim 1.1\times 10^7\,\mathrm{M}_\odot$, $>100$ star particles at $M_\star \ge 10^9\,\mathrm{M}_\odot$), and galaxy properties are not rescaled for resolution.[^raw]
- Aperture choices for measuring $\mathrm{SFR}$ (here within $2\,R_{\mathrm{star,h}}$) have non-negligible effects on galaxy $\mathrm{SFR}$ values.[^raw]
- The prediction that massive hosts hinder AGN-driven quenching in massive satellites relative to lower-mass groups is noted as difficult to test observationally and may be model-dependent.[^raw]

## Key Figures
- `QF_Cent_theory.pdf` — Theoretical quenched fraction of central galaxies as a function of stellar mass.[^raw]
- `QF_Cent_theory_ALLRES.pdf` — Central quenched fraction comparison across IllustrisTNG resolution runs.[^raw]
- `QF_Cent_theory_ALLRES_50.pdf` — Central quenched fraction resolution comparison including TNG50.[^raw]
- `QF_Cent_redshift_TNG300.pdf` — Redshift evolution of the central quenched fraction in TNG300.[^raw]
- `QF_Sat_ALL_theory.pdf` — Satellite quenched fraction as a function of stellar mass.[^raw]
- `QF_Sat_ALL_theory_ALLRES.pdf` — Satellite quenched fraction comparison across simulation resolutions.[^raw]
- `QF_Sat_ALL_theory_ALLRES_50.pdf` — Satellite quenched fraction resolution comparison including TNG50.[^raw]
- `QF_Sat_env_MHOST_binWetzel.pdf` — Satellite quenched fraction binned by host halo mass.[^raw]
- `Frac_mhost_TNG300.pdf` — Fraction of quenched/pre-processed satellites as a function of host halo mass in TNG300.[^raw]
- `Frac_mstars_TNG300.pdf` — Fraction of quenched/pre-processed satellites as a function of stellar mass in TNG300.[^raw]
- `PhaseSpace_TNG300_ALL.pdf` — Phase-space distribution of satellites in TNG300 groups and clusters.[^raw]
- `ProbabilityMaps_infalltimes_Mstars_TNG300.pdf` — Probability maps of satellite infall times versus stellar mass in TNG300.[^raw]
- `Mhost_PeakMass_preprocessed_TNG300_Mcrit14_15.pdf` — Host mass versus peak mass for pre-processed satellites in TNG300 clusters ($M_{200c} = 10^{14-15}\,\mathrm{M}_\odot$).[^raw]
- `FourQuadrants_preprocessed_ALL.pdf` — Four-quadrant breakdown of pre-processed satellite populations.[^raw]
- `FourQuadrants_PreQuenched_ALL.pdf` — Four-quadrant breakdown of pre-quenched satellite populations.[^raw]

[^raw]: Donnari, Martina (2021). "Quenched fractions in the IllustrisTNG simulations: the roles of AGN feedback, environment, and pre-processing." 2021MNRAS.500.4004D.
