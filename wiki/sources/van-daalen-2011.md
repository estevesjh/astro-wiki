---
type: Source
title: "The effects of galaxy formation on the matter power spectrum: a challenge for precision cosmology"
description: "Uses the OWLS suite of cosmological hydrodynamical simulations to show that baryonic processes—especially AGN feedback—alter the non-linear matter power spectrum by 1% at k ≈ 0.3 h/Mpc to 30% at k ≈ 10 h/Mpc at z = 0, posing a major challenge for upcoming weak lensing surveys."
tags: ["cosmology", "baryonic-feedback", "weak-lensing"]
aliases: ["2011MNRAS.415.3649V", "1104.1174"]
bibcode: "2011MNRAS.415.3649V"
arxiv: "1104.1174"
doi: "10.1111/j.1365-2966.2011.18981.x"
year: 2011
first_author: "van Daalen, Marcel P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011MNRAS.415.3649V"
sources:
  - id: "raw"
    resource: "../../raw/2011MNRAS.415.3649V"
    title: "The effects of galaxy formation on the matter power spectrum: a challenge for precision cosmology"
    author: "human:van-daalen"
    last_modified: "2011-01-01T00:00:00Z"
---

# van Daalen (2011): The effects of galaxy formation on the matter power spectrum: a challenge for precision cosmology

## Summary
Upcoming weak lensing surveys such as LSST, Euclid, and WFIRST aim to measure the non-linear matter power spectrum $P(k)$ over comoving wave numbers $0.1 \lesssim k \lesssim 10\,h\,\mathrm{Mpc}^{-1}$ and require theoretical predictions accurate to $1\%$ or better on these scales.[^raw] While dark-matter-only $N$-body simulations and analytical halo-model frameworks can achieve $\sim 1\%$ accuracy for $k \lesssim 1\,h\,\mathrm{Mpc}^{-1}$ in the absence of baryons, they neglect baryonic galaxy formation physics that significantly redistributes matter on cosmological scales.[^raw] Using the OverWhelmingly Large Simulations (OWLS) suite of cosmological hydrodynamical simulations and the **POWMES** power spectrum estimator, this study systematically quantifies how radiative cooling, star formation, supernova (SN) feedback, and active galactic nucleus (AGN) feedback modify the total matter power spectrum, its component breakdown (CDM, gas, and stars), and its redshift evolution.[^raw]

The central finding is that feedback processes required to solve the overcooling problem—specifically AGN-driven outflows that reproduce optical and X-ray observations of galaxy groups—dramatically suppress the matter power spectrum over a wide range of scales.[^raw] Relative to a dark-matter-only simulation, the realistic `AGN` model predicts a $z=0$ power decrease ranging from $1\%$ at $k \approx 0.3\,h\,\mathrm{Mpc}^{-1}$ to $10\%$ at $k \approx 1\,h\,\mathrm{Mpc}^{-1}$ and $30\%$ at $k \approx 10\,h\,\mathrm{Mpc}^{-1}$.[^raw] This contradicts the conventional assumption that baryons primarily boost power via cooling (which dominates only for $k \gtrsim 70\,h\,\mathrm{Mpc}^{-1}$) and demonstrates that simulations suffering from overcooling underestimate rather than overestimate large-scale baryonic effects.[^raw]

Furthermore, AGN feedback induces a back-reaction on the cold dark matter (CDM) component, lowering CDM power by $1$–$10\%$ for $3 \lesssim k \lesssim 30\,h\,\mathrm{Mpc}^{-1}$ as gas is expelled beyond halo boundaries.[^raw] Because this gas redistribution extends to scales larger than individual haloes ($\lambda \lesssim 10\,h^{-1}\,\mathrm{Mpc}$), baryonic effects cannot be captured simply by adjusting the halo concentration-mass relation in dark-matter-only models.[^raw] Although the relative baryonic suppression is nearly independent of cosmology between WMAP3 and WMAP7 and evolves little for $z \lesssim 1$ at $k < 10\,h\,\mathrm{Mpc}^{-1}$, constraining feedback physics with auxiliary optical, X-ray, and Sunyaev-Zel'dovich observations of groups and clusters will be essential to realize the cosmological precision of next-generation weak lensing surveys.[^raw]

## Key Claims & Measurements
- Theoretical models for upcoming weak lensing surveys (LSST, Euclid, WFIRST) require $\le 1\%$ accuracy in the non-linear matter power spectrum over $0.1 \lesssim k \lesssim 10\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- Relative to a dark-matter-only simulation (`DMONLY`), the `AGN` simulation at $z=0$ reduces the total matter power spectrum by $1\%$ at $k \approx 0.3\,h\,\mathrm{Mpc}^{-1}$, $10\%$ at $k \approx 1\,h\,\mathrm{Mpc}^{-1}$ (reaching $>10\%$ for $2 \lesssim k \lesssim 50\,h\,\mathrm{Mpc}^{-1}$), and $30\%$ at $k \approx 10\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- In the `AGN` simulation, cooling-driven power enhancement dominates over feedback suppression only on very small scales, $k \gtrsim 70\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- In the absence of AGN feedback, baryonic simulations (`REF`, `NOZCOOL`) exhibit $\sim 1\%$ less power than `DMONLY` on scales $0.8 \lesssim k \lesssim 6\,h\,\mathrm{Mpc}^{-1}$ due to gas pressure and $>10\%$ more power for $k \gtrsim 10\,h\,\mathrm{Mpc}^{-1}$ due to gas cooling.[^raw]
- Metal-line cooling, star formation, and SN feedback each individually alter the matter power spectrum by $>1\%$ on scales relevant to weak lensing surveys; strong SN feedback from a top-heavy stellar initial mass function (IMF) in starbursts (`DBLIMFV1618`, where $\sim 10\%$ of stellar mass forms with a top-heavy IMF and SN energy scales up by a factor of $7.3$) can produce $>1\%$ differences out to $k \approx 0.3\,h\,\mathrm{Mpc}^{-1}$, exceeding the effect of changing cosmology from WMAP3 to WMAP1.[^raw]
- Without AGN feedback, baryonic back-reaction increases the CDM component power by $1\%$ at $k \approx 2\,h\,\mathrm{Mpc}^{-1}$ and more at smaller scales; with AGN feedback, gas expulsion reduces the CDM power by $1$–$10\%$ over $3 \lesssim k \lesssim 30\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- The relative difference between `AGN` and `DMONLY` power spectra is nearly identical in WMAP3 ($\sigma_8 = 0.74$) and WMAP7 cosmologies, and in the `AGN_WMAP7` run it shows little evolution for $z \lesssim 1$ on scales $k < 10\,h\,\mathrm{Mpc}^{-1}$ because most gas expulsion occurs at $z \sim 2$–$4$.[^raw]
- Primary OWLS production runs analyzed at $z=0$ use periodic boxes of side $L = 100\,h^{-1}\,\mathrm{Mpc}$ with $N = 512$ ($512^3$ CDM and $512^3$ baryonic particles), particle masses of $4.06 \times 10^8\,h^{-1}\,\mathrm{M}_\odot$ (DM) and $8.66 \times 10^7\,h^{-1}\,\mathrm{M}_\odot$ (baryons), and a maximum physical gravitational softening of $2\,h^{-1}\,\mathrm{kpc}$ reached at $z = 2.91$.[^raw]

## Key Equations & Formalism
- Comoving spatial scale corresponding to comoving wave number $k$:
  $$\lambda = \frac{2\pi}{k}$$
  where $\lambda$ is the comoving spatial scale and $k$ is the comoving wave number.[^raw]
- Imposed polytropic equation of state for star-forming gas above the hydrogen number density threshold $n_{\mathrm{H}}^* = 0.1\,\mathrm{cm}^{-3}$:
  $$P \propto \rho^{\gamma_{\mathrm{eff}}}, \qquad \gamma_{\mathrm{eff}} = \frac{4}{3}$$
  where $P$ is pressure, $\rho$ is gas density, and $\gamma_{\mathrm{eff}} = 4/3$ keeps both the Jeans mass and the ratio of Jeans length to the SPH kernel independent of density.[^raw]
- Kennicutt-Schmidt star formation surface density scaling law reproduced by construction:
  $$\dot{\Sigma}_* \propto \Sigma_{\mathrm{g}}^n$$
  where $\dot{\Sigma}_*$ is the star formation rate surface density and $\Sigma_{\mathrm{g}}$ is the gas surface density.[^raw]
- Density-dependent supernova wind scaling in the `WDENS` model (preserving fiducial SN energy per unit stellar mass $\propto \eta v_{\mathrm{w}}^2$):
  $$v_{\mathrm{w}} \propto n_{\mathrm{H}}^{1/6}, \qquad \eta \propto v_{\mathrm{w}}^{-2} \propto n_{\mathrm{H}}^{-1/3}$$
  where $v_{\mathrm{w}}$ is the initial wind velocity, $\eta$ is the initial wind mass loading, and $n_{\mathrm{H}}$ is the hydrogen number density at star formation.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P(k)$ | Matter power spectrum | Comoving, evaluated at $z=0$ unless stated |
| $k$ | Comoving wave number | $h\,\mathrm{Mpc}^{-1}$ |
| $\lambda$ | Comoving spatial scale ($\lambda = 2\pi/k$) | $h^{-1}\,\mathrm{Mpc}$ |
| $L$ | Simulation box side length | $25$ or $100\,h^{-1}\,\mathrm{Mpc}$ (comoving) |
| $N$ | Cube root of particle count per species ($N_{\mathrm{part}}^{1/3}$) | Dimensionless ($N = 512$ in fiducial runs) |
| $\sigma_8$ | RMS linear matter fluctuation in $8\,h^{-1}\,\mathrm{Mpc}$ spheres at $z=0$ | Dimensionless ($0.74$ for WMAP3; $0.9$ for WMAP1) |
| $n_{\mathrm{H}}^*$ | Hydrogen number density threshold for star formation | $0.1\,\mathrm{cm}^{-3}$ |
| $\gamma_{\mathrm{eff}}$ | Effective polytropic index of imposed ISM equation of state | Dimensionless ($4/3$) |
| $\eta$ | Initial supernova wind mass loading factor | Dimensionless ($\eta = 2$ in *REF*) |
| $v_{\mathrm{w}}$ | Initial supernova wind velocity | $\mathrm{km\,s}^{-1}$ ($600$ in *REF*) |
| $\phi(m)$ | Stellar initial mass function (IMF) | $\phi(m) \propto m^{-1}$ in top-heavy regime |

## Data, Mocks & Tools Used
- [OWLS](../entities/owls.md) — Suite of over 50 cosmological hydrodynamical simulations varying individual subgrid physics prescriptions, feedback parameters, and cosmologies (`REF`, `AGN`, `DMONLY`, `NOSN`, `NOZCOOL`, `NOSN_NOZCOOL`, `WML1V848`, `WDENS`, `DBLIMFV1618`, `WML4`, `MILL`, `AGN_WMAP7`, `DMONLY_WMAP7`).[^raw]
- [GADGET-3](../entities/gadget-3.md) — Heavily extended TreePM-SPH Lagrangian code used to run all OWLS simulations.[^raw]
- **POWMES** (`entities/powmes`, candidate) — Power spectrum estimator used to measure $P(k)$ from the simulation particle distributions.[^raw]
- [CMBFAST](../entities/cmbfast.md) — Boltzmann code (v4.1) used to generate the linear input matter power spectrum for initial conditions at $z=127$.[^raw]
- [CLOUDY](../entities/cloudy.md) — Photo-ionization package used to pre-compute element-by-element radiative cooling rates for eleven elements.[^raw]
- **iCosmo** (`entities/icosmo`, candidate) — Cosmology package used in comparisons with analytical power spectrum models.[^raw]

## Entities Mentioned
- [OWLS](../entities/owls.md) — Primary simulation suite analyzed across physics variations.[^raw]
- [GADGET-3](../entities/gadget-3.md) — Hydrodynamical TreePM-SPH simulation code.[^raw]
- [WMAP](../entities/wmap.md) — Source of cosmological parameters (WMAP1, WMAP3, and WMAP7).[^raw]
- [Millennium](../entities/millennium.md) — Reference cosmology (WMAP1) adopted in the `MILL` run.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming weak lensing survey requiring $1\%$ theoretical $P(k)$ accuracy.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming space-based weak lensing survey requiring $1\%$ theoretical $P(k)$ accuracy.[^raw]
- [WFIRST](../entities/wfirst.md) — Upcoming space-based weak lensing survey requiring $1\%$ theoretical $P(k)$ accuracy.[^raw]
- **POWMES** (`entities/powmes`, candidate) — Power spectrum estimator from the Horizon Project.[^raw]
- [CMBFAST](../entities/cmbfast.md) — Initial-conditions linear power spectrum generator.[^raw]
- [CLOUDY](../entities/cloudy.md) — Pre-computed radiative cooling table generator.[^raw]
- **iCosmo** (`entities/icosmo`, candidate) — Analytical cosmology comparison tool.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Central physical mechanism (AGN and SN outflows, radiative cooling) redistributing gas and altering $P(k)$ on scales $k \gtrsim 0.3\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- **Matter Power Spectrum** (`concepts/matter-power-spectrum`, candidate) — Primary statistical observable $P(k)$ studied across total matter, CDM, gas, and stellar components.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing probe sensitive to $P(k)$ over $0.1 \lesssim k \lesssim 10\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Analytical framework for non-linear $P(k)$ shown to be insufficient when AGN outflows expel gas beyond halo boundaries.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Halo property modified by baryonic back-reaction, though insufficient alone to capture AGN-driven $P(k)$ suppression.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Cosmological parameter target of weak lensing growth-of-structure measurements.[^raw]

## Limitations & Caveats
- Subgrid recipes for unresolved galaxy formation processes (star formation, SN winds, AGN feedback) carry significant modelling uncertainties and parameter degeneracies.[^raw]
- All OWLS models except `AGN` suffer from the overcooling problem and fail to match optical and X-ray observations of galaxy groups, making them unrealistic representations of large-scale gas distribution.[^raw]
- Constraining baryonic parameters using auxiliary optical, X-ray, or Sunyaev-Zel'dovich observations of groups and clusters cannot completely eliminate model uncertainty, because distinct baryonic models may match secondary observables while predicting different $P(k)$.[^raw]
- Because AGN-driven outflows redistribute gas on scales exceeding individual host haloes, dark-matter-only prescriptions that attempt to mimic baryons solely by adjusting halo concentrations are invalid when AGN feedback is present.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: van Daalen, Marcel P. (2011). "The effects of galaxy formation on the matter power spectrum: a challenge for precision cosmology." 2011MNRAS.415.3649V.
