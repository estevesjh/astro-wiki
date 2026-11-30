---
type: Source
title: "Formation of gas discs in merging galaxies"
description: "Isothermal N-body/SPH simulations of 12 galaxy mergers show that 20 to 60 percent of the initial gas can retain angular momentum and settle into extended, often warped or kinematically decoupled gas disks."
tags: ["galaxy-evolution", "galaxy-mergers", "gas-dynamics"]
aliases: ["2002MNRAS.333..481B", "astro-ph/0201250"]
bibcode: "2002MNRAS.333..481B"
arxiv: "astro-ph/0201250"
doi: "10.1046/j.1365-8711.2002.05335.x"
year: 2002
first_author: "Barnes, Joshua E."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:11Z }
resource: "https://ui.adsabs.harvard.edu/abs/2002MNRAS.333..481B"
sources:
  - id: "raw"
    resource: "../../raw/2002MNRAS.333..481B"
    title: "Formation of gas discs in merging galaxies"
    author: "human:barnes"
    last_modified: "2002-01-01T00:00:00Z"
---

# Barnes (2002): Formation of gas discs in merging galaxies

## Summary
This paper investigates how extended gaseous disks form during mergers of gas-rich disk galaxies using a suite of 12 N-body/Smoothed Particle Hydrodynamics (SPH) simulations.[^raw] Each encounter begins with a pair of bulge-disk-halo galaxy models on a parabolic relative orbit, where the gas constitutes $12.5$ percent of the disk mass and obeys an isothermal equation of state.[^raw] The survey spans four encounter geometries (DIRect, RETrograde, POLar, and INClined) across three orbital and mass-ratio combinations: 1:1 close passages, 1:1 distant passages, and 3:1 close passages.[^raw]

While strong shocks and gravitational torques drive large fractions of gas into the central nuclei, gas that avoids strong shocks retains much of its initial angular momentum and settles into extended disks growing from the inside out via reaccretion from tidal tails.[^raw] Up to half of the total gas (and 20 to 60 percent across the disk-forming mergers) settles into embedded disks, with the most massive disks produced when both progenitor disks are inclined to the orbital plane.[^raw] Many of these disks are warped, exhibit complex kinematics, and roughly a quarter host counter-rotating or kinematically decoupled central components, offering a physical explanation for observed merger remnants such as NGC 7252, NGC 3656, and NGC 5128.[^raw]

## Key Claims & Measurements
- Up to half of the total initial gas settles into embedded disks in the merger remnants (20 to 60 percent in disk-forming cases), extending to several times the stellar half-light radius.[^raw]
- Roughly one quarter of the simulated merger remnants contain counter-rotating or otherwise kinematically decoupled central gas components.[^raw]
- Each simulation uses $N_{\rm gas} + N_{\rm star} + N_{\rm halo} = 24576 + 29696 + 32768 = 87040$ particles, with gas particle mass $2^{-19} \simeq 1.9 \times 10^{-6}$ simulation units, SPH smoothing over $40$ neighbors (mass resolution $7.6 \times 10^{-5}$), and Plummer gravitational softening $\epsilon = 0.0125$ length units.[^raw]
- Scaling the primary galaxy model ($M = 5/4$, $r_{\rm half} \simeq 0.28$, $t_{\rm rot}(r_{\rm half}) \simeq 1.2$, $E \simeq -1.07$) to the Milky Way corresponds to simulation units of $40\,{\rm kpc}$, $2.2 \times 10^{11}\,{\rm M_\odot}$, and $2.5 \times 10^8\,{\rm yr}$, with isothermal sound speed $c_{\rm s} = 0.0966 \simeq 15.5\,{\rm km\,s^{-1}}$ ($\sim 20000\,{\rm K}$).[^raw]
- Radiative dissipation varies strongly with encounter geometry: the retrograde close encounter RET 1:1 C is the most dissipative, losing $\sim 20$ percent of its initial binding energy and placing $91$ percent of its gas in the nucleus and $3$ percent in a disk, whereas POL 3:1 loses only $\sim 5$ percent of its initial binding energy.[^raw]
- In direct passage DIR 3:1, reaccretion of shocked gas from tidal tails and bridges nearly doubles the size of the larger galaxy's gas disk between $t = 1.875$ and $t = 3.0$.[^raw]
- Gas dissipation generally changes merger times by only $\Delta t_{\rm merger} \simeq \pm 0.2$ relative to dissipationless 1:1 close runs, except in RET 1:1 C where mechanical friction hastens the merger by $\Delta t_{\rm merger} \simeq 0.5$.[^raw]
- Measured remnant gas fractions (Nucleus / Bar / Disk / Loops / Tails) include: DIR 1:1 C ($72\% / 1\% / 10\% / - / 13\%$, $t_{\rm merger}=3.9$), DIR 1:1 D ($85\% / 2\% / 2\% / - / 8\%$, $t_{\rm merger}=8.5$), DIR 3:1 ($79\% / 1\% / 8\% / - / 10\%$, $t_{\rm merger}=4.3$), RET 1:1 C ($91\% / - / 3\% / 3\% / 3\%$, $t_{\rm merger}=4.3$), RET 1:1 D ($93\% / - / 5\% / - / 2\%$, $t_{\rm merger}=9.5$), RET 3:1 ($89\% / - / 11\% / - / -$, $t_{\rm merger}=5.5$), and POL 1:1 C ($65\% / - / 27\% / 3\% / 5\%$, $t_{\rm merger}=4.5$).[^raw]

## Key Equations & Formalism
- Initial galaxy component density profiles (Hernquist bulge, exponential-$\mathrm{sech}^2$ disk, and cored dark halo):
  $$\rho_{\rm bulge} \propto r^{-1} (r + a_{\rm bulge})^{-3} \, , \quad \rho_{\rm disk} \propto \exp(-R/R_{\rm disk}) \, {\rm sech}^2(z/z_{\rm disk}) \, , \quad \rho_{\rm halo} \propto (r + a_{\rm halo})^{-4}$$
  where $r$ is the spherical radius, $R$ is the cylindrical radius in the disk plane, $z$ is the vertical distance from the disk plane, and $a_{\rm bulge} = 0.04168$, $R_{\rm disk} = 0.08333$, $z_{\rm disk} = 0.007$, and $a_{\rm halo} = 0.1$ in simulation units.[^raw]
- Isothermal gas equation of state:
  $$P = c_{\rm s}^2 \rho$$
  where $P$ is gas pressure, $\rho$ is gas density, and $c_{\rm s} = 0.0966$ is the fixed sound speed (adiabatic and shock heating $\dot{u}$ is assumed to radiate away instantaneously).[^raw]
- Analytic gravitational potential model for remnant DIR 1:1 C (Appendix A):
  $$\Phi(r) = - \frac{G M_{\rm nuc}}{(r^2 + a_{\rm nuc}^2)^{1/2}} - \frac{G M_{\rm rem}}{r + a_{\rm rem}}$$
  combining a Plummer nucleus ($M_{\rm nuc} = 0.034$ within $r < 0.005$, $a_{\rm nuc} = \epsilon = 0.0125$) and a Hernquist remnant envelope ($M_{\rm rem} = 2.466$, $a_{\rm rem} = 0.2128$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $G$ | Gravitational constant | $1$ (simulation units) |
| $i_1, i_2$ | Initial disk inclinations relative to the orbital plane | degrees |
| $\omega_1, \omega_2$ | Pericentric arguments of the progenitor disks | degrees |
| $r_{\rm peri}$ | Idealized parabolic pericentric separation | simulation length ($40\,{\rm kpc}$) |
| $t_{\rm peri}$ | Time of first pericenter | simulation time ($2.5 \times 10^8\,{\rm yr}$) |
| $c_{\rm s}$ | Isothermal gas sound speed | simulation velocity ($0.0966 \simeq 15.5\,{\rm km\,s^{-1}}$) |
| $\epsilon$ | Plummer gravitational softening length | simulation length ($0.0125$) |
| $\lambda_{\rm J}, M_{\rm J}$ | Jeans length and Jeans mass | simulation length, mass |
| $E_{\rm rad}$ | Total energy lost to radiative dissipation | simulation energy |
| $\dot{u}$ | Local specific gas heating/dissipation rate | simulation energy per unit mass per unit time |
| $t_{\rm merger}$ | Time when the two galaxies merge | simulation time |
| $\Phi(r)$ | Analytic remnant gravitational potential | simulation potential |

## Data, Mocks & Tools Used
- **Tree-SPH N-body/Hydrodynamics Code** (`entities/tree-sph`, candidate) — Hierarchical gravitational force solver coupled with adaptive-smoothing Smoothed Particle Hydrodynamics (SPH) for isothermal gas.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Observational imaging and kinematic context cited for NGC 7252 and NGC 6240.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — Referenced for spiral disk imaging in NGC 7252 and stellar velocity dispersion observations in NGC 6240.[^raw]

## Concepts Covered
- **Galaxy Mergers** (`concepts/galaxy-mergers`, candidate) — Parabolic equal-mass (1:1) and unequal-mass (3:1) disk-galaxy encounters across four relative disk orientations.[^raw]
- **Smoothed Particle Hydrodynamics** (`concepts/smoothed-particle-hydrodynamics`, candidate) — Isothermal gas modeling with $40$-neighbor adaptive smoothing and Courant-limited adaptive time-steps.[^raw]
- **Tidal Tails and Reaccretion** (`concepts/tidal-tails-and-reaccretion`, candidate) — Inside-out disk growth driven by fallback of high-angular-momentum gas from tidal bridges and tails.[^raw]
- **Counter-Rotating Galactic Nuclei** (`concepts/counter-rotating-nuclei`, candidate) — Formation of kinematically decoupled or counter-rotating nuclear gas disks in roughly one quarter of remnants.[^raw]
- **Gravitational and Hydrodynamic Torques** (`concepts/gravitational-hydrodynamic-torques`, candidate) — Angular momentum transport via bar torques in direct encounters versus direct gas-gas shock collisions in retrograde encounters.[^raw]

## Limitations & Caveats
- The simulations adopt a simplified isothermal equation of state ($P = c_{\rm s}^2 \rho$) and omit star formation, stellar feedback, and multi-phase interstellar medium physics.[^raw]
- The SPH smoothing length frequently exceeds the vertical scale height of the simulated gas disks, so disks are resolved radially but not vertically; at least an order of magnitude more gas particles would be needed to resolve vertical structure.[^raw]
- Gravitational force softening ($\epsilon = 0.0125$) leaves the compact merger nuclei poorly resolved and suppresses Jeans collapse at densities $\rho \ga 190$.[^raw]
- Initial gas fractions ($12.5\%$ of disk mass) and gas radial scale lengths (matching the stellar disk) are conservative compared to real spiral galaxies and high-redshift disks, where atomic gas is typically more extended and abundant.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Barnes, Joshua E. (2002). "Formation of gas discs in merging galaxies." 2002MNRAS.333..481B.
