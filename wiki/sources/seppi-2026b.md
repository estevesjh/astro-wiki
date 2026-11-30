---
type: Source
title: "CHEX-MATE: Are we getting cluster thermodynamics right?"
description: "End-to-end synthetic XMM-Newton observations of CHEX-MATE-like clusters from The300, Magneticum, and MACSIS show that gas density and gas mass are recovered within 1-2%, while unresolved multi-temperature gas biases spectroscopic-like temperatures low relative to mass-weighted temperatures at all radii."
tags: ["cluster-cosmology", "x-ray-observations", "hydrodynamical-simulations", "icm-thermodynamics"]
aliases: ["2026A&A...711A.213S", "2603.03440"]
bibcode: "2026A&A...711A.213S"
arxiv: "2603.03440"
doi: "10.1051/0004-6361/202558537"
year: 2026
first_author: "Seppi, R."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:22:28Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...711A.213S"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...711A.213S"
    title: "CHEX-MATE: Are we getting cluster thermodynamics right?"
    author: "human:seppi"
    last_modified: "2026-01-01T00:00:00Z"
---

# Seppi (2026): CHEX-MATE: Are we getting cluster thermodynamics right?

## Summary
This paper tests the accuracy of standard X-ray analysis pipelines in recovering the intrinsic 3D thermodynamic properties of massive galaxy clusters, specifically tailored to the Cluster HEritage project with XMM-Newton (CHEX-MATE) sample of 118 *Planck*-selected clusters.[^raw] To bridge theory and observations, the authors select twin CHEX-MATE-like cluster samples from three cosmological hydrodynamical simulation suites—`The300`, `Magneticum`, and `MACSIS`—and process their gas particles through a newly developed end-to-end XMM-Newton simulator (`xmm_simulator`) to produce realistic synthetic EPIC event files.[^raw] These mock observations are then analyzed with standard community tools, including `pyproffit` and `hydromass`, to extract surface brightness and temperature profiles, perform deprojection, and compare reconstructed 3D profiles against true simulation profiles normalized to the true cluster radius $R_{\rm 500c}$.[^raw]

The authors find that gas density profiles are robustly recovered across all three simulations with the correct intrinsic scatter, achieving deviations of at most $10\%$ between $0.1$ and $1\,R_{\rm 500c}$ using azimuthal mean surface brightness profiles, and improving to within at most $2\%$ outside the core when using azimuthal median surface brightness profiles derived from Voronoi-tessellated images.[^raw] Gas masses are reconstructed to better than $1\%$ accuracy.[^raw] By contrast, temperature reconstruction exhibits larger scatter and systematic biases: mass-weighted temperatures ($T_{\rm MW}$) consistently exceed spectroscopic-like temperatures ($T_{\rm SL}$) at all radii, indicating that unresolved multi-temperature gas along the line of sight and azimuthal variations dominate over pure projection effects.[^raw] Because these temperature biases propagate into thermal pressure and entropy at the $10\text{--}20\%$ level, the authors highlight that single-temperature spectral modeling of multi-phase gas can contribute significantly to the hydrostatic mass bias even in systems near hydrostatic equilibrium, an implication underscored by recent low-velocity-dispersion measurements from XRISM.[^raw]

## Key Claims & Measurements
- **CHEX-MATE reference sample:** 118 *Planck*-selected clusters observed with XMM-Newton for 3 Ms total (median exposure 40 ks per cluster), divided into Tier-1 ($0.05 < z < 0.2$, $2 \times 10^{14} < M_{\rm 500c}/\mathrm{M_\odot} < 9 \times 10^{14}$) and Tier-2 ($z < 0.6$, $M_{\rm 500c} > 7.25 \times 10^{14}\,\mathrm{M_\odot}$).[^raw]
- **Gas density recovery (azimuthal mean):** Using azimuthal mean surface brightness profiles reproduces intrinsic density profiles with the correct scatter and deviations of at most $10\%$ across $0.1\text{--}1\,R_{\rm 500c}$.[^raw]
- **Gas density recovery (Voronoi azimuthal median):** Using azimuthal median surface brightness profiles from Voronoi-tessellated images suppresses localized cool gas clumps (which otherwise bias density high by a few percent) and recovers gas density within at most $2\%$ across all simulations, apart from core discrepancies due to X-ray peak vs. dark matter miscentering.[^raw]
- **Gas mass accuracy:** Cluster gas masses ($M_{\rm gas}$) are reconstructed to better than $1\%$ accuracy across all simulations.[^raw]
- **Temperature bias ($T_{\rm SL}$ vs. $T_{\rm MW}$):** $T_{\rm MW}$ is consistently higher than $T_{\rm SL}$ at all radii in all three simulations, driven by unresolved multi-temperature gas structures and azimuthal variations rather than projection effects alone (which would make $T_{\rm MW} > T_{\rm SL}$ in the core and $T_{\rm MW} < T_{\rm SL}$ in the outskirts).[^raw]
- **Propagation to pressure and entropy:** Temperature biases propagate to reconstructed thermal pressure and entropy profiles at the $10\text{--}20\%$ level.[^raw]
- **Hydrostatic mass bias context:** Literature hydrostatic mass biases span $10\text{--}30\%$; multi-phase spectroscopic temperature biases offer an alternative/complementary source of low hydrostatic mass estimates alongside non-thermal pressure support, consistent with XRISM finding low gas velocity dispersions in relaxed cluster cores.[^raw]

## Key Equations & Formalism
- **Parametric mapping between spectroscopic-like and mass-weighted temperature** (`eq:Tratio_model`):
  $$\frac{T_{SL}}{T_{MW}} (A, b, p) = \mathcal{N}\left(1.35 + b\mu - A\frac{\sigma^p}{\sigma^p + 0.22^p}, \sigma_{\rm intr}\right)$$
  where $\mathcal{N}$ denotes a Gaussian distribution, $\mu$ and $\sigma$ are the median and standard deviation of the local temperature distribution at a given radial distance, $A$, $b$, and $p$ are fitted model parameters, and $\sigma_{\rm intr}$ is the relative intrinsic scatter around the expectation value.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm 500c}$ | Cluster total mass enclosed within $R_{\rm 500c}$ | $\mathrm{M_\odot}$ |
| $R_{\rm 500c}$ | Radius enclosing mean density $500\rho_{\rm c}(z)$ | kpc or Mpc |
| $z$ | Cluster redshift | dimensionless |
| $T_{\rm SL}$ | Spectroscopic-like temperature | keV |
| $T_{\rm MW}$ | Mass-weighted temperature | keV |
| $\mu$ | Median of local temperature distribution at radius $r$ | dimensionless |
| $\sigma$ | Standard deviation of local temperature distribution | dimensionless |
| $\sigma_{\rm intr}$ | Relative intrinsic scatter of $T_{\rm SL}/T_{\rm MW}$ | dimensionless |
| $A, b, p$ | Parameters of the $T_{\rm SL}/T_{\rm MW}$ model | dimensionless |
| $\Omega_{\rm M}, \Omega_{\rm B}, \Omega_\Lambda$ | Matter, baryon, and dark energy density parameters | dimensionless |
| $\sigma_8$ | Linear matter power spectrum normalization at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $n_{\rm s}$ | Initial spectral index of linear matter power spectrum | dimensionless |
| $M_{\rm DM}, M_{\rm gas}$ | Dark matter and initial gas particle mass | $\mathrm{M_\odot}\,h^{-1}$ |

## Data, Mocks & Tools Used
- **CHEX-MATE** (`entities/chex-mate`, candidate) — Reference *Planck*-selected 118-cluster XMM-Newton Heritage program defining the Tier-1 and Tier-2 mass-redshift selection.[^raw]
- **The Three Hundred (`The300`)** (`entities/the300`, candidate) — 324 resimulated massive cluster regions run with `GADGET-X` SPH and `AHF` halo finder (`Planck` 2016 cosmology; $1\,h^{-1}\,\mathrm{Gpc}$ parent box).[^raw]
- [Magneticum](../entities/magneticum.md) — Cosmological hydrodynamical simulation suite (`Box2` and `Box2b`, $352$ and $640\,h^{-1}\,\mathrm{Mpc}$) run with [P-GADGET3](../entities/p-gadget3.md) and [Subfind](../entities/subfind.md) ([WMAP](../entities/wmap.md) cosmology).[^raw]
- **MACSIS** (`entities/macsis`, candidate) — 390 massive cluster resimulations from a $3.2\,\mathrm{Gpc}$ parent box using [GADGET-3](../entities/gadget-3.md) and [BAHAMAS](../entities/bahamas.md) baryonic physics (`Planck` 2014 cosmology).[^raw]
- **`xmm_simulator`** (`entities/xmm-simulator`, candidate) — Newly developed end-to-end XMM-Newton EPIC mock observation generator.[^raw]
- **`pyproffit`** (`entities/pyproffit`, candidate) — X-ray surface brightness profile extraction and Voronoi-tessellation analysis package.[^raw]
- **`hydromass`** (`entities/hydromass`, candidate) — Forward-modeling and deprojection package for 3D ICM thermodynamic profiles.[^raw]

## Entities Mentioned
- [XMM-Newton](../entities/xmm-newton.md) — Target X-ray observatory for CHEX-MATE and synthetic EPIC mocks.[^raw]
- [Planck](../entities/planck.md) — Millimeter SZ survey providing CHEX-MATE cluster selection and cosmological parameters for `The300` and `MACSIS`.[^raw]
- [Chandra](../entities/chandra.md) — X-ray observatory referenced in early mock-simulator benchmarks (`X-MAS`).[^raw]
- [ROSAT](../entities/rosat.md) — Soft X-ray survey mission.[^raw]
- [XMM-XXL](../entities/xxl.md) — XMM-Newton medium-deep extragalactic survey.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray survey mission referenced for low-mass cluster detection and `Magneticum` studies.[^raw]
- [ACT](../entities/act.md) — Ground-based SZ survey.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Ground-based SZ survey.[^raw]
- [WMAP](../entities/wmap.md) — CMB experiment providing cosmological parameters for `Magneticum`.[^raw]
- [Rockstar](../entities/rockstar.md) — Dark matter halo finder used on the MDPL2 parent box for `The300`.[^raw]
- [P-GADGET3](../entities/p-gadget3.md) — SPH simulation code used for `Magneticum`.[^raw]
- [GADGET-3](../entities/gadget-3.md) — Simulation code used for `MACSIS`.[^raw]
- [Subfind](../entities/subfind.md) — Subhalo finder used in `Magneticum`.[^raw]
- [BAHAMAS](../entities/bahamas.md) — Hydrodynamical simulation suite whose subgrid prescriptions are used in `MACSIS`.[^raw]
- **XRISM** (`entities/xrism`, candidate) — High-resolution X-ray microcalorimeter mission whose low velocity dispersion measurements motivate multi-temperature bias explanations for hydrostatic mass bias.[^raw]
- [Athena](../entities/athena.md) — Future high-resolution X-ray observatory for Fe XXV / Fe XXVI line-ratio temperature diagnostics.[^raw]

## Concepts Covered
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Biases in hydrostatic cluster mass estimates ($10\text{--}30\%$) from both non-thermal pressure and multi-temperature X-ray bias.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological exploitation of galaxy clusters via mass calibration and thermodynamic observables.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Radiative cooling, star formation, stellar feedback, and AGN feedback prescriptions across `The300`, `Magneticum`, and `MACSIS`.[^raw]
- [Sunyaev-Zeldovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Millimeter cluster detection and complementary pressure/mass-weighted temperature probe.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining X-ray, SZ, and weak lensing to disentangle clumping, multi-$T$ gas, and non-thermal pressure.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight projection of cluster outskirts and substructure on 2D X-ray observables.[^raw]
- [Miscentering](../concepts/miscentering.md) — Offset between X-ray emission peak and dark matter potential center affecting core density recovery.[^raw]
- **Spectroscopic-Like vs. Mass-Weighted Temperature** (`concepts/spectroscopic-like-temperature`, candidate) — Relationship between $T_{\rm SL}$ and $T_{\rm MW}$ in multi-phase ICM.[^raw]

## Limitations & Caveats
- Radial profiles are normalized to the *true* cluster radius $R_{\rm 500c}$ for input-output comparison; the propagation of reconstruction biases into X-ray-derived hydrostatic masses and $R_{\rm 500c}$ is deferred to future work.[^raw]
- Single-temperature spectral fitting of unresolved multi-temperature gas biases $T_{\rm SL}$ low relative to $T_{\rm MW}$, propagating into $10\text{--}20\%$ discrepancies in thermal pressure and entropy.[^raw]
- Miscentering between the X-ray emission peak and the dark matter center causes residual discrepancies in recovered gas density profiles in the innermost core.[^raw]
- Differences in subgrid baryonic physics and cosmology across `The300`, `Magneticum`, and `MACSIS` produce simulation-dependent offsets between $T_{\rm SL}$ and $T_{\rm MW}$.[^raw]

## Key Figures
- `000_Mz_samples.png` — Mass and redshift distribution of CHEX-MATE clusters compared to the twin simulated samples.[^raw]
- `CL0017.1.119_NE.png` — Electron density profile for simulated cluster `CL0017.1.119`.[^raw]
- `CL0030.1.115_2Ms_voronoiTxmap.png` — Voronoi-tessellated X-ray temperature map for simulated cluster `CL0030.1.115` (2 Ms exposure).[^raw]
- `CL0030.1.115_kTprofs_comparsion.png` — Comparison of temperature ($kT$) profiles for simulated cluster `CL0030.1.115`.[^raw]
- `CLUexample_CL0017.png` — Example cluster visualization for `CL0017`.[^raw]
- `NE_profile_The300.png` — Electron density profile comparison in `The300`.[^raw]
- `NE_profile_MAGNETICUM.png` — Electron density profile comparison in `Magneticum`.[^raw]
- `NE_profile_MACSIS.png` — Electron density profile comparison in `MACSIS`.[^raw]
- `Mgas_median_all.png` — Median gas mass reconstruction across all three simulation suites.[^raw]
- `PTOT_profile_The300.png` — Total thermal pressure profile comparison in `The300`.[^raw]
- `PTOT_profile_MAGNETICUM.png` — Total thermal pressure profile comparison in `Magneticum`.[^raw]
- `PTOT_profile_MACSIS.png` — Total thermal pressure profile comparison in `MACSIS`.[^raw]
- `K_profile_The300.png` — Entropy profile comparison in `The300`.[^raw]
- `K_profile_MAGNETICUM.png` — Entropy profile comparison in `Magneticum`.[^raw]
- `K_profile_MACSIS.png` — Entropy profile comparison in `MACSIS`.[^raw]

[^raw]: Seppi, R. (2026). "CHEX-MATE: Are we getting cluster thermodynamics right?." 2026A&A...711A.213S.
