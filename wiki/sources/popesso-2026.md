---
type: Source
title: "The hot gas mass fraction in halos: From Milky Way-like groups to massive clusters"
description: "Measures the hot gas mass fraction–halo mass relation from Milky Way-sized groups to massive clusters out to R_200 by stacking eROSITA eFEDS X-ray data on optically selected GAMA groups."
tags: ["galaxy-clusters", "baryonic-feedback", "x-ray-stacking"]
aliases: ["2026A&A...707A.362P", "2411.16555"]
bibcode: "2026A&A...707A.362P"
arxiv: "2411.16555"
doi: "10.1051/0004-6361/202453256"
year: 2026
first_author: "Popesso, P."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:17:48Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...707A.362P"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...707A.362P"
    title: "The hot gas mass fraction in halos: From Milky Way-like groups to massive clusters"
    author: "human:popesso"
    last_modified: "2026-01-01T00:00:00Z"
---

# Popesso (2026): The hot gas mass fraction in halos: From Milky Way-like groups to massive clusters

## Summary
This paper measures the hot gas mass fraction–halo mass relation ($f_{\mathrm{gas}}$–$M_{\mathrm{halo}}$) across the widest halo mass range ($M_{200} > 3 \times 10^{12}\,M_{\odot}$ to massive clusters) and largest radii ($R_{200}$) probed to date in local systems at $z < 0.2$.[^raw] To overcome the flux-limit and X-ray surface-brightness selection biases that affect pointed X-ray samples of galaxy groups, the authors stack eROSITA Early Data Release (EDR) X-ray observations in the eFEDS field at the positions of optically selected GAMA groups over their $60\,\mathrm{deg}^2$ overlap, complemented at higher masses by eFEDS-detected clusters ($10^{14} < M_{200}/M_{\odot} < 10^{14.3}$) and the eROSITA-stacked CHEX-MATE cluster sample ($2 \times 10^{14} < M_{500}/M_{\odot} < 9 \times 10^{14}$).[^raw]

Using total $r$-band optical group luminosity as an unbiased halo mass proxy and fitting Vikhlinin et al. (2006) electron density models to the stacked X-ray surface brightness profiles, the authors find that massive clusters retain a hot gas fraction within $R_{200}$ consistent with the cosmic baryon fraction $\Omega_b / \Omega_m$, whereas galaxy groups retain only 20–40\% of the cosmic value.[^raw] Comparison against a suite of hydrodynamical simulations shows that most state-of-the-art models (including BAHAMAS, FLAMINGO, SIMBA, Illustris, IllustrisTNG, and MillenniumTNG) over-predict $f_{\mathrm{gas}}$—by up to a factor of 3 in the $10^{13.5}$–$10^{14.5}\,M_{\odot}$ range—with only Magneticum reproducing the observed relation while still over-quenching its galaxy population.[^raw]

## Key Claims & Measurements
- **Cosmic baryon budget vs. group depletion:** In massive clusters, the hot gas mass fraction within $R_{200}$ is consistent with the cosmic baryon fraction $\Omega_b / \Omega_m$, whereas at the galaxy group mass scale it accounts for only 20–40\% of the cosmic value.[^raw]
- **Power-law $f_{\mathrm{gas}}$–$M_{\mathrm{halo}}$ relation:** The observed $f_{\mathrm{gas}}$–$M_{\mathrm{halo}}$ relation is well fitted by a power law with a consistent slope (within $1$–$2\sigma$) at $R_{500}$ and $R_{200}$, and a normalization varying by nearly a factor of 2 between the two apertures.[^raw]
- **Halo mass range and stacking bins:** Six stacked GAMA group bins span $\log(M_{200}/M_{\odot}) = 12.43 \pm 0.43$ ($R_{200} = 250 \pm 35$ kpc/Mpc scale listed in Table 1) up to $13.83 \pm 0.45$, supplemented by an eFEDS-detected bin at $\log(M_{200}/M_{\odot}) = 14.15 \pm 0.41$ and CHEX-MATE clusters at $2 \times 10^{14} < M_{500}/M_{\odot} < 9 \times 10^{14}$.[^raw]
- **Selection-bias offset against X-ray bright groups:** The measured $f_{\mathrm{gas}}$–$M_{\mathrm{halo}}$ relation agrees with surveys of comparable X-ray depth (eFEDS, XMM-XXL, and eRASS:1 extended objects at $z < 0.05$ with $M_{500} > 6 \times 10^{13}\,M_{\odot}$), but yields lower average $f_{\mathrm{gas}}$ at the group scale than pointed studies of X-ray bright groups (e.g., Sun et al. 2009; Lovisari et al. 2015).[^raw]
- **Simulation comparison:** All tested hydrodynamical simulations except Magneticum (and to a lesser extent SIMBA) over-predict $f_{\mathrm{gas}}$, with the largest discrepancy (up to a factor of 3) occurring in the $10^{13.5}$–$10^{14.5}\,M_{\odot}$ ($13.5 < \log(M_{500}/M_{\odot}) < 14.3$) halo mass range; BAHAMAS and FLAMINGO disagree by up to a factor of 2 at $M_{500} \sim 10^{14}\,M_{\odot}$.[^raw]
- **Subgrid feedback tension:** Simulations that expel sufficient gas to match $f_{\mathrm{gas}}$ (Magneticum, SIMBA) over-quench star formation in local group galaxies, whereas moderated feedback models that better match galaxy properties (e.g., IllustrisTNG) fail to evacuate enough gas beyond the virial radius.[^raw]
- **Optical group completeness:** Using total $r$-band luminosity instead of velocity dispersion preserves $>90\%$ completeness down to $\log(M_{200}/M_{\odot}) \sim 13.5$, $80\%$ at $\sim 13$, and $65\%$ at $\sim 12$, with contamination $<10\%$ for $\log(M_{200}/M_{\odot}) \gtrsim 13$ and $20\%$ at lower masses.[^raw]

## Key Equations & Formalism
- **Spherical overdensity halo mass–radius relation:**
  $$G M_{\Delta} = \frac{\Delta}{2} H_z^2 R_{\Delta}^3$$
  where $G$ is the gravitational constant, $H_z$ is the Hubble parameter at the group redshift $z$, and $R_{\Delta}$ is the radius enclosing a mean density equal to $\Delta$ times the critical density of the Universe at redshift $z$ ($\Delta = 200$ or $500$).[^raw]
- **Projected X-ray emissivity profile:**
  $$n_e(r)^2 \Lambda(kT, Z)$$
  fitted to the stacked and averaged eROSITA surface brightness profiles in the $0.5$–$2$ keV rest-frame band, where $n_e(r)$ is the electron number density profile parameterized following Vikhlinin et al. (2006) (parameters $n_0$, $r_c/R_{200}$, $r_s/R_{200}$, $\alpha$, $\beta$, $\epsilon$) and $\Lambda(kT, Z)$ is the X-ray cooling function.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $f_{\mathrm{gas}}$ | Hot gas mass fraction ($M_{\mathrm{gas}} / M_{\mathrm{halo}}$) | dimensionless |
| $M_{\mathrm{halo}}$ | Total dark matter plus baryonic halo mass | $M_{\odot}$ |
| $M_{200}, M_{500}$ | Halo mass within $R_{200}$ or $R_{500}$ | $M_{\odot}$ |
| $R_{\Delta}$ | Spherical overdensity radius ($\Delta = 200, 500$) | Mpc |
| $n_e(r)$ | Radial electron number density profile | $\mathrm{cm}^{-3}$ |
| $n_0$ | Central electron density normalization | $10^{-4}\,\mathrm{cm}^{-3}$ |
| $r_c, r_s$ | Core and scale radii in the electron density profile | $R_{200}$ |
| $\alpha, \beta, \epsilon$ | Slope parameters of the Vikhlinin et al. (2006) $n_e(r)$ model | dimensionless |
| $\Lambda(kT, Z)$ | X-ray emissivity / cooling function | $\mathrm{erg}\,\mathrm{s}^{-1}\,\mathrm{cm}^{3}$ |
| $L_X$ | Soft X-ray luminosity in the $0.5$–$2$ keV band | $\mathrm{erg}\,\mathrm{s}^{-1}$ |
| $\Omega_b / \Omega_m$ | Cosmic baryon-to-matter density ratio | dimensionless |
| $\sigma_v$ | Group velocity dispersion | $\mathrm{km}\,\mathrm{s}^{-1}$ |

## Data, Mocks & Tools Used
- [eROSITA](../entities/erosita.md) — Public EDR X-ray event file of the $140\,\mathrm{deg}^2$ eFEDS field ($\sim 2.5$ ks unvignetted exposure, $\sim 11$ million events) and eRASS:1 extended-source catalog at $z < 0.05$.[^raw]
- [eSASS](../entities/esass.md) — Software system used by the German eROSITA consortium to process the eROSITA X-ray data.[^raw]
- [GAMA](../entities/gama.md) — Optically selected Friends-of-Friends group and pair catalog ($\sim 7500$ systems in G09, $\sim 95\%$ complete to $r = 19.8$) used as the stacking prior over the $60\,\mathrm{deg}^2$ overlap with eFEDS.[^raw]
- **CHEX-MATE** (`entities/chex-mate`, candidate) — Unbiased Planck SZ-selected cluster sample (38 clusters at $z < 0.2$ with $2 \times 10^{14} < M_{500}/M_{\odot} < 9 \times 10^{14}$) providing high-mass eROSITA stacked $f_{\mathrm{gas}}$ profiles.[^raw]
- [Magneticum](../entities/magneticum.md) — Lightcone synthetic catalogs replicating eROSITA X-ray and GAMA optical data to validate stacking completeness, contamination, and AGN/XRB backgrounds, and to compare theoretical $f_{\mathrm{gas}}$ predictions.[^raw]
- [BAHAMAS](../entities/bahamas.md), [FLAMINGO](../entities/flamingo.md), [Illustris](../entities/illustris.md), [IllustrisTNG](../entities/illustristng.md), [SIMBA](../entities/simba.md), [EAGLE](../entities/eagle.md), and [MillenniumTNG](../entities/millenniumtng.md) — Hydrodynamical cosmological simulations compared against the observed $f_{\mathrm{gas}}$–$M_{\mathrm{halo}}$ relation and $n_e(r)$ profiles.[^raw]

## Entities Mentioned
- [eROSITA](../entities/erosita.md) — Primary X-ray dataset (eFEDS and eRASS:1).
- [eSASS](../entities/esass.md) — eROSITA data processing pipeline.
- [GAMA](../entities/gama.md) — Primary optical spectroscopic group catalog.
- [Planck](../entities/planck.md) — Reference $\Lambda$CDM cosmology ($H_0 = 67.74\,\mathrm{km}\,\mathrm{s}^{-1}\,\mathrm{Mpc}^{-1}$, $\Omega_m = 0.3089$) and PSZ2 parent catalog for CHEX-MATE.
- [Magneticum](../entities/magneticum.md) — Hydrodynamical simulation used for mock validation and feedback comparison.
- [BAHAMAS](../entities/bahamas.md) — Hydrodynamical simulation compared in the group/cluster regime.
- [FLAMINGO](../entities/flamingo.md) — Hydrodynamical simulation compared in the group/cluster regime.
- [Illustris](../entities/illustris.md) — Hydrodynamical simulation compared against kSZ and $f_{\mathrm{gas}}$ trends.
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamical simulation compared for $f_{\mathrm{gas}}$ and $n_e(r)$ profiles.
- [SDSS](../entities/sdss.md) — Optical spectroscopic survey and imaging basis for GAMA.
- [ACT](../entities/act.md) — CMB experiment providing stacked kSZ gas-expulsion constraints on DESI LRGs.
- [DESI](../entities/desi.md) — Spectroscopic LRG sample used in ACT kSZ stacking comparisons.
- [ROSAT](../entities/rosat.md), [XMM-Newton](../entities/xmm-newton.md), and [Chandra](../entities/chandra.md) — Earlier pointed X-ray facilities used in literature group samples.
- [KiDS](../entities/kids.md) and [WISE](../entities/wise.md) — Multi-wavelength imaging programs complementing GAMA.
- **CHEX-MATE** (`entities/chex-mate`, candidate) — High-mass SZ cluster benchmark sample.
- [SIMBA](../entities/simba.md) — Hydrodynamical simulation compared for $f_{\mathrm{gas}}$ and $n_e(r)$.
- [EAGLE](../entities/eagle.md) — Hydrodynamical simulation compared for $n_e(r)$ profiles.
- [MillenniumTNG](../entities/millenniumtng.md) — Hydrodynamical simulation compared for $f_{\mathrm{gas}}$.

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Central supermassive black hole (AGN) feedback expelling intragroup gas beyond $R_{200}$ and driving deviations from self-similarity.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Use of optically selected GAMA groups and total $r$-band luminosity to avoid X-ray flux selection bias and velocity-dispersion richness cuts.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint use of optical group selection, X-ray stacking, and SZ-selected cluster benchmarks.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Luminosity-based and $L_X$–$M_{500}$ scaling relations used to assign halo masses.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Context of X-ray mass calibration and weak-lensing calibrated eRASS:1 scaling relations.
- [NFW Profile](../concepts/nfw-profile.md) — Used with the Dutton & Macciò (2014) concentration–mass relation to convert between $(M_{200}, R_{200})$ and $(M_{500}, R_{500})$.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Tension between expelling group gas to match $f_{\mathrm{gas}}$ and over-quenching member galaxies in simulations.
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Host of the central supermassive black hole driving feedback.

## Limitations & Caveats
- **Inherent parameter correlations in eRASS:1 comparison:** In the Bulbul et al. (2024) eRASS:1 comparison sample, $M_{500}$, temperature, and $R_{500}$ are fitted simultaneously and iteratively aligned to the $L_X$–$M_{500}$ scaling relation, making the derived measurements inherently correlated.[^raw]
- **Exclusion of contaminated priors:** Groups with a companion or X-ray point source within $2\,R_{200}$ are removed from the stacking prior catalog to avoid background and profile contamination.[^raw]
- **Residual completeness and contamination at low mass:** Mock GAMA testing shows completeness drops from $>90\%$ at $\log(M_{200}/M_{\odot}) \sim 13.5$ to $65\%$ at $\log(M_{200}/M_{\odot}) \sim 12$, while contamination rises from $<10\%$ to $20\%$.[^raw]
- **Non-X-ray gas phases:** Low $f_{\mathrm{gas}}$ in groups could partially reflect gas in non-X-ray-emitting phases rather than solely expulsion beyond $R_{200}$, though simulations predominantly support expulsion.[^raw]

## Key Figures
- `lx_profiles.png` — Stacked X-ray surface brightness profiles (first six mass bins) and averaged eFEDS-detected cluster profile (bottom bin) with best-fit projected emissivity models $n_e(r)^2 \Lambda(kT, Z)$ and bootstrap uncertainties.[^raw]
- `ne_sim_profile.png` — Electron density profile $n_e(r)$ for groups at $10^{13} < M_{200}/M_{\odot} < 10^{14}$ compared with Lovisari et al. (2015), Sun et al. (2009), Magneticum, IllustrisTNG100, EAGLE, and SIMBA.[^raw]
- `bulbul2024.png` — Comparison of the best-fit $f_{\mathrm{gas}}$–$M_{500}$ relation against eRASS:1 extended objects at $z < 0.05$ from Bulbul et al. (2024), with log-residuals in dex.[^raw]
- `fgas_m500.png` — Observed $f_{\mathrm{gas}}$–$M_{\mathrm{halo}}$ relation within $R_{500}$ compared with literature compilations.[^raw]
- `fgas_m200.png` — Observed $f_{\mathrm{gas}}$–$M_{\mathrm{halo}}$ relation within $R_{200}$.[^raw]
- `gas_mass_profile.png` — Cumulative or radial gas mass profiles across halo mass bins.[^raw]
- `concentration_gas.png` — Gas profile concentration comparison.[^raw]
- `density_Magne.png` — Electron density comparison in the Magneticum simulation.[^raw]
- `sims.png` — Comparison of the observed $f_{\mathrm{gas}}$–$M_{\mathrm{halo}}$ relation against hydrodynamical simulations.[^raw]

[^raw]: Popesso, P. (2026). "The hot gas mass fraction in halos: From Milky Way-like groups to massive clusters." 2026A&A...707A.362P.
