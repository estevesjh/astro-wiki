---
type: Source
title: "The MillenniumTNG Project: high-precision predictions for matter clustering and halo statistics"
description: "Introduces the MillenniumTNG simulation suite combining IllustrisTNG galaxy formation physics in a 500 h^-1 Mpc volume with fixed-and-paired dark-matter-only runs and a trillion-particle massive-neutrino simulation, validating matter clustering, halo statistics, BAO features, and baryonic feedback."
tags: ["cosmology", "large-scale-structure", "simulations", "baryonic-feedback"]
aliases: ["2023MNRAS.524.2556H", "2210.10059"]
bibcode: "2023MNRAS.524.2556H"
arxiv: "2210.10059"
doi: "10.48550/arXiv.2210.10059"
year: 2023
first_author: "Hernández-Aguayo, César"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:13:26Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.524.2556H"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.524.2556H"
    title: "The MillenniumTNG Project: high-precision predictions for matter clustering and halo statistics"
    author: "human:hernandez-aguayo"
    last_modified: "2023-01-01T00:00:00Z"
---

# Hernández-Aguayo (2023): The MillenniumTNG Project: high-precision predictions for matter clustering and halo statistics

## Summary

The **MillenniumTNG** (MTNG) project combines the hydrodynamical galaxy formation model of [IllustrisTNG](../entities/illustristng.md) with the large cosmological volume of the [Millennium](../entities/millennium.md) simulation to connect non-linear galaxy formation with large-scale structure predictions for upcoming Stage-IV galaxy surveys.[^raw] The flagship hydrodynamical run (`MTNG740`) evolves $2 \times 4320^3$ dark matter particles and gas cells in a $(500\,h^{-1}\,{\rm Mpc})^3 \simeq (740\,{\rm Mpc})^3$ volume—14.5 times larger than TNG300—while maintaining a mass resolution intermediate between TNG300/TNG300-2 and TNG100-2/TNG100-3.[^raw] It is paired with a five-level resolution series of fixed-and-paired dark-matter-only (DM-only) runs (`MTNG740-DM` through `MTNG740-DM-5`), smaller $125\,h^{-1}\,{\rm Mpc}$ (`MTNG185`) boxes for box-size checks, and a massive-neutrino $N$-body suite culminating in `MTNG3000-DM-0.1ν` with $10240^3$ CDM particles and $2560^3$ neutrino particles in a $(3000\,{\rm Mpc})^3$ volume.[^raw]

This introductory paper documents the simulation specifications and validates foundational matter clustering and halo statistics for the DM-only and full-physics `MTNG740` runs.[^raw] Convergence tests across particle resolutions ($4320^3$ down to $270^3$) and box sizes ($500\,h^{-1}\,{\rm Mpc}$ vs. $125\,h^{-1}\,{\rm Mpc}$) demonstrate sub-percent agreement between the $4320^3$ and $2160^3$ runs for the non-linear matter power spectrum, $M_{200c}$ and $M_{\rm FoF}$ halo mass functions, and real-space halo clustering, while confirming that the fixed-and-paired variance-suppression technique achieves statistical precision comparable to the mean of 100 independent realisations.[^raw] The authors further benchmark MTNG predictions against cosmological emulators (`CosmicEmu`, `Bacco`, `EuclidEmulator2`, and `DarkQuest`), extract baryon acoustic oscillation (BAO) dilation parameters $\alpha$ and linear halo bias, and quantify baryonic impacts on the matter power spectrum, halo/subhalo abundances, and real- and redshift-space halo clustering.[^raw]

## Key Claims & Measurements

- **Flagship hydrodynamical simulation (`MTNG740`)**: Covers a box of $L = 500\,h^{-1}\,{\rm Mpc} = 738.1\,{\rm Mpc} \simeq 740\,{\rm Mpc}$ (a volume $14.5\times$ larger than TNG300) with $4320^3$ CDM particles ($m_{\rm cdm} = 1.12 \times 10^8\,h^{-1}\,{\rm M}_\odot$) and $4320^3$ gas cells ($m_{\rm gas} = 2.00 \times 10^7\,h^{-1}\,{\rm M}_\odot$), using a gravitational softening length $\epsilon_{\rm cdm} = 2.5\,h^{-1}\,{\rm kpc}$.[^raw]
- **Flagship DM-only resolution series (`MTNG740-DM-1` to `-5`)**: Fixed-and-paired A/B realisations in $500\,h^{-1}\,{\rm Mpc}$ boxes spanning $4320^3$ down to $270^3$ CDM particles (spaced by factors of 8 in mass), reaching $m_{\rm cdm} = 1.32 \times 10^8\,h^{-1}\,{\rm M}_\odot$ at level 1 (nearly an order of magnitude better mass resolution than the original Millennium simulation).[^raw]
- **Massive-neutrino $N$-body flagship (`MTNG3000-DM-0.1ν`)**: Evolves $10240^3$ CDM particles ($m_{\rm cdm} = 6.66 \times 10^8\,h^{-1}\,{\rm M}_\odot$) plus $2560^3$ neutrino particles ($m_{\nu} = 3.26 \times 10^8\,h^{-1}\,{\rm M}_\odot$) with $\sum m_\nu = 0.1\,{\rm eV}$ in a $2040\,h^{-1}\,{\rm Mpc}$ ($3000\,{\rm Mpc}$) box ($\epsilon_{\rm cdm} = 4\,h^{-1}\,{\rm kpc}$), complemented by `MTNG1500-DM-0.1ν` ($1020\,h^{-1}\,{\rm Mpc}$, $5120^3$ CDM) and paired `MTNG630-DM` runs ($430\,h^{-1}\,{\rm Mpc}$, $2160^3$ CDM) at $\sum m_\nu = 0.0, 0.1, 0.3\,{\rm eV}$.[^raw]
- **Resolution and box-size convergence**: `MTNG740-DM-1` ($4320^3$) and `MTNG740-DM-2` ($2160^3$) agree to sub-percent precision for the non-linear matter power spectrum, $M_{200c}$ and $M_{\rm FoF}$ halo mass functions, and real-space halo clustering at $z=0$ and $z=1$; `MTNG740-DM` and `MTNG185-DM` agree within $\lesssim 2\%$.[^raw]
- **Variance suppression**: Fixed-and-paired realisations boost the statistical precision of DM-only runs by factors of $\sim 30$–$40$ without bias, matching the mean of 100 independent realisations.[^raw]
- **Emulator agreement**: Non-linear matter power spectrum boost factors and halo mass functions agree well with `CosmicEmu`, `Bacco`, `EuclidEmulator2`, and `DarkQuest` over their calibrated ranges; baryonic suppression of the total matter power spectrum in `MTNG740` agrees with the `Bacco` emulator (calibrated to TNG300) at the sub-percent level for $k < 5\,h\,{\rm Mpc}^{-1}$ at $z=0$ and $z=1$.[^raw]
- **Baryonic impact on halo and subhalo abundance ($z=0$)**: Relative to DM-only, `MTNG740` hydro predicts $20\%$ fewer low-mass haloes ($M_{200c} < 10^{11}\,h^{-1}\,{\rm M}_\odot$), an additional $10\%$ deficit around $M_{200c} \sim 10^{13}\,h^{-1}\,{\rm M}_\odot$, and a $\sim 5\%$ enhancement at $M_{200c} > 10^{14}\,h^{-1}\,{\rm M}_\odot$. For central subhaloes, it finds a $\sim 20\%$ deficit at $V_{\rm max} \sim 125\,{\rm km\,s}^{-1}$ and a $30\%$ excess peak at $V_{\rm max} \sim 310\,{\rm km\,s}^{-1}$.[^raw]
- **Baryonic impact on halo clustering ($z=0$)**: Across number-density samples ($n_h = 3\times 10^{-3}, 10^{-3}, 3\times 10^{-4}\,h^3\,{\rm Mpc}^{-3}$), baryons alter $M_{200c}$-selected halo clustering by $\sim 2\%$ on large scales in real space, $>5\%$ on small scales, and up to $>20\%$ in redshift space; for $V_{\rm max}$-selected haloes, differences reach $\sim 5\%$ at large scales and $\sim 50\%$ in both real and redshift space.[^raw]

## Key Equations & Formalism

- **Adopted [Planck Collaboration](../entities/planck.md) $\Lambda$CDM cosmological parameters** (matching [IllustrisTNG](../entities/illustristng.md), with initial conditions generated at $z=63$ via 2LPT):
  $$\Omega_{\rm m} = \Omega_{\rm cdm} + \Omega_{\rm b} = 0.3089, \quad \Omega_{\rm b} = 0.0486, \quad \Omega_\Lambda = 0.6911, \quad h = 0.6774, \quad \sigma_8 = 0.8159, \quad n_s = 0.9667$$
  where $\Omega_{\rm m}$, $\Omega_{\rm cdm}$, $\Omega_{\rm b}$, and $\Omega_\Lambda$ are the total matter, cold dark matter, baryon, and dark energy density parameters, $h$ is the dimensionless Hubble parameter, $\sigma_8$ is the linear fluctuation amplitude at $8\,h^{-1}\,{\rm Mpc}$, and $n_s$ is the scalar spectral index.[^raw]
- **Flagship hydrodynamical box size and resolution scaling**:
  $$L = 500\,h^{-1}\,{\rm Mpc} = 738.1\,{\rm Mpc} \simeq 740\,{\rm Mpc}, \qquad N_{\rm tot} = 2 \times 4320^3$$
  where $N_{\rm tot}$ is the combined number of CDM particles and gas cells in `MTNG740` (note that the non-linear boost factor equation `eq:B_Pk` and explicit BAO fitting formulas appear in the intermediate sections not included in the provided text).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L$ | Simulation box side length | $h^{-1}\,{\rm Mpc}$ or ${\rm Mpc}$ |
| $N_{\rm cdm}$ | Number of cold dark matter particles | dimensionless |
| $N_{\rm gas}$ | Number of gas cells in hydrodynamical runs | dimensionless |
| $N_{\nu}$ | Number of massive neutrino particles | dimensionless |
| $m_{\rm cdm}$ | Cold dark matter particle mass | $h^{-1}\,{\rm M}_\odot$ |
| $m_{\rm gas/\nu}$ | Initial gas cell or neutrino particle mass | $h^{-1}\,{\rm M}_\odot$ |
| $\sum m_{\nu}$ | Sum of neutrino masses | ${\rm eV}$ |
| $\epsilon_{\rm cdm}$ | CDM gravitational softening length | $h^{-1}\,{\rm kpc}$ |
| $M_{200c}$ | Halo mass within $200\rho_{\rm crit}$ | $h^{-1}\,{\rm M}_\odot$ |
| $V_{\rm max}$ | Subhalo maximum circular velocity | ${\rm km\,s}^{-1}$ |
| $n_h$ | Halo space number density | $h^3\,{\rm Mpc}^{-3}$ |
| $k$ | Fourier wavenumber | $h\,{\rm Mpc}^{-1}$ |
| $\alpha$ | BAO dilation parameter | dimensionless |

## Data, Mocks & Tools Used

- [MillenniumTNG](../entities/millenniumtng.md) — Primary simulation suite (`MTNG740`, `MTNG740-DM-1`–`5`, `MTNG185`, `MTNG185-DM`, `MTNG630-DM`, `MTNG1500-DM-0.1ν`, `MTNG3000-DM-0.1ν`) analysed in this work.[^raw]
- **Gadget-4** (`entities/gadget-4`, candidate) — Customised $N$-body code (with massive neutrinos via the $\delta f$ method, photon background, and 2LPT `NgenIC` initial conditions) used for all DM-only and neutrino runs.[^raw]
- [Arepo](../entities/arepo.md) — Moving-mesh hydrodynamical code augmented with `Gadget-4` group-finding and lightcone routines, used for `MTNG740` and `MTNG185` with the [IllustrisTNG](../entities/illustristng.md) galaxy formation model.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — `TNG50`, `TNG100`, and `TNG300` simulations used as resolution/volume benchmarks and for the galaxy formation physics model.[^raw]
- **Bacco** (`entities/bacco`, candidate), **CosmicEmu** (`entities/cosmicemu`, candidate), **DarkQuest** (`entities/darkquest`, candidate), and [Euclid Mission](../entities/euclid.md) (`EuclidEmulator2`) — Cosmological emulators benchmarked against MTNG non-linear matter power spectra, baryonic suppression, and halo mass functions.[^raw]

## Entities Mentioned

- [IllustrisTNG](../entities/illustristng.md) — Source of the galaxy formation model and `TNG100`/`TNG300` comparison runs.
- [Millennium / Millennium-XXL simulations](../entities/millennium.md) — Predecessor $500\,h^{-1}\,{\rm Mpc}$ and multi-Gpc $N$-body simulations motivating MTNG's volume and merger-tree design.
- [Planck Collaboration](../entities/planck.md) — Source of the $\Lambda$CDM cosmological parameters adopted in MTNG.
- [Euclid Mission](../entities/euclid.md) — Upcoming Stage-IV survey, `Flagship` simulation, and `EuclidEmulator2` benchmark.
- [DESI](../entities/desi.md) — Upcoming spectroscopic galaxy survey motivating precision clustering predictions.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming imaging survey motivating weak lensing and clustering predictions.
- [Roman](../entities/roman.md) — Upcoming space-based cosmological survey.
- [SDSS](../entities/sdss.md) — Galaxy survey referenced via companion cosmological inference studies on MTNG SAM catalogues.
- **L-Galaxies** (`entities/l-galaxies`, candidate) — Semi-analytic galaxy formation model updated for MTNG lightcones in companion work.

## Concepts Covered

- [Halo Mass Function](../concepts/halo-mass-function.md) — Convergence tests for $M_{200c}$ and $M_{\rm FoF}$ HMFs, emulator comparisons, and baryonic suppression/enhancement across halo mass.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Impact of AGN and supernova feedback on the total matter power spectrum ($k < 5\,h\,{\rm Mpc}^{-1}$), halo/subhalo abundances, and clustering.
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Large-scale matter and halo clustering in Fourier space and extraction of the dilation parameter $\alpha$.
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Comparison of baryonic effects on $M_{200c}$- and $V_{\rm max}$-selected halo clustering in real vs. redshift space.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Empirical galaxy-halo modelling context and companion MTNG refinements for LRGs and ELGs.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Galaxy shape alignments studied in companion DM-only vs. full-physics MTNG comparisons.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Massive-halo abundance and companion MTNG cluster cosmology studies.
- [Dark Energy](../concepts/dark-energy.md) — Cosmic acceleration and potential deviations from a cosmological constant motivating Stage-IV survey precision.

## Limitations & Caveats

- Magnetic fields were disabled and metallicity tracking was simplified in the full-physics hydrodynamical `MTNG` runs due to supercomputer memory constraints, though this is noted to have only a minor influence on galaxy properties.[^raw]
- Due to high computational cost, only a single amplitude-constrained realisation ("A" version, without a mirrored-phase "B" pair) was run for the full-physics `MTNG740` simulation and the $(3000\,{\rm Mpc})^3$ neutrino run `MTNG3000-DM-0.1ν`.[^raw]
- The MTNG suite does not currently include a simulation that simultaneously incorporates both full-physics baryons and massive neutrinos.[^raw]
- Detailed analysis of the MTNG massive-neutrino simulations is deferred to a forthcoming paper (`paperII`), with the present work focusing on the DM-only and full-physics `MTNG740` runs.[^raw]
- Comparisons of baryonic matter power spectrum suppression against the `Bacco` emulator are restricted to its calibrated range $k < 5\,h\,{\rm Mpc}^{-1}$.[^raw]

## Key Figures

- `Dkm_MTNG_z0_res-sn_new.pdf` — Dimensionless matter power spectrum convergence/residual comparison across MTNG resolutions at $z=0$.[^raw]
- `Dkm_MTNG_z1_res-sn_new.pdf` — Dimensionless matter power spectrum convergence/residual comparison across MTNG resolutions at $z=1$.[^raw]
- `Pk0-fit_halo_z1_M200c_nz1_new.pdf` — Monopole halo power spectrum fit at $z=1$ for $M_{200c}$-selected haloes at the first number density threshold (`nz1`).[^raw]
- `Pk0-fit_halo_z1_M200c_nz2_new.pdf` — Monopole halo power spectrum fit at $z=1$ for $M_{200c}$-selected haloes at the second number density threshold (`nz2`).[^raw]
- `Pk0-fit_halo_z1_Vmax_nz1_new.pdf` — Monopole halo power spectrum fit at $z=1$ for $V_{\rm max}$-selected haloes at the first number density threshold (`nz1`).[^raw]
- `Pk0-fit_halo_z1_Vmax_nz2_new.pdf` — Monopole halo power spectrum fit at $z=1$ for $V_{\rm max}$-selected haloes at the second number density threshold (`nz2`).[^raw]
- `Pk_MTNG3000_z0_diff1.pdf` — Matter power spectrum relative difference for `MTNG3000` at $z=0$.[^raw]
- `Pk_MTNG3000_z63_diff1.pdf` — Matter power spectrum relative difference for `MTNG3000` at the initial redshift $z=63$.[^raw]
- `Pkm-BAO-lin_z0_nl.pdf` — Matter power spectrum around the BAO scale relative to a linear/no-wiggle reference at $z=0$ (non-linear).[^raw]
- `Pkm-BAO-lin_z1_nl.pdf` — Matter power spectrum around the BAO scale relative to a linear/no-wiggle reference at $z=1$ (non-linear).[^raw]
- `Pkm-BAO-lin_z3.pdf` — Matter power spectrum around the BAO scale at $z=3$.[^raw]
- `Pkm-BAO-lin_z7.pdf` — Matter power spectrum around the BAO scale at $z=7$.[^raw]
- `Pkm-BAO-lin_z15.pdf` — Matter power spectrum around the BAO scale at $z=15$.[^raw]
- `Pkm-BAO-lin_z30.pdf` — Matter power spectrum around the BAO scale at $z=30$.[^raw]
- `Pkm-diff-lin_z0.pdf` — Matter power spectrum relative difference with respect to linear theory at $z=0$.[^raw]

[^raw]: Hernández-Aguayo, César (2023). "The MillenniumTNG Project: high-precision predictions for matter clustering and halo statistics." 2023MNRAS.524.2556H.
