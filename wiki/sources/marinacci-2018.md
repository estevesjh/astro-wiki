---
type: Source
title: "First results from the IllustrisTNG simulations: radio haloes and magnetic fields"
description: "Introduces the IllustrisTNG cosmological MHD simulations (TNG100 and TNG300) and investigates magnetic field amplification, galaxy-scale field topology, and diffuse radio halo emission across 280 simulated galaxy clusters."
tags: ["clusters", "magnetic-fields", "radio-haloes"]
aliases: ["2018MNRAS.480.5113M", "1707.03396"]
bibcode: "2018MNRAS.480.5113M"
arxiv: "1707.03396"
doi: "10.48550/arXiv.1707.03396"
year: 2018
first_author: "Marinacci, Federico"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.480.5113M"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.480.5113M"
    title: "First results from the IllustrisTNG simulations: radio haloes and magnetic fields"
    author: "human:marinacci"
    last_modified: "2018-01-01T00:00:00Z"
---

# Marinacci (2018): First results from the IllustrisTNG simulations: radio haloes and magnetic fields

## Summary
This paper introduces the [IllustrisTNG](../entities/illustristng.md) project, a suite of cosmological magnetohydrodynamical (MHD) simulations performed with the moving-mesh code [AREPO](../entities/arepo.md) as the successor to [Illustris](../entities/illustris.md), incorporating an updated galaxy formation physics model and self-consistent magnetic field evolution.[^raw] Focusing on the TNG100 and TNG300 volumes, the authors characterize how structure formation amplifies initial seed magnetic fields ($10^{-14}$ comoving Gauss) up to observed present-day strengths ($\sim 1$–$10\,\mu{\rm G}$) in galaxies and cluster cores, and how magnetic field topology correlates with galaxy morphology.[^raw]

Using two simple models for the energy distribution of relativistic electrons, the authors predict diffuse synchrotron radio emission across a statistical sample of $280$ simulated galaxy clusters with virial masses above $10^{14}\,{\rm M}_\odot$ and baryonic mass resolution $1.1 \times 10^7\,{\rm M}_\odot$ in TNG300.[^raw] They generate mock radio observations for **VLA** (`entities/vla`, candidate), **LOFAR** (`entities/lofar`, candidate), **ASKAP** (`entities/askap`, candidate), and **SKA** (`entities/ska`, candidate), finding that the simulations reproduce observed scaling relations between total radio power and cluster mass ($M_{500}$), X-ray luminosity, and the Sunyaev-Zel'dovich $Y_{500}$ parameter, while highlighting limitations arising from the simplified post-processing treatment of relativistic particles.[^raw]

## Key Claims & Measurements
- **Sample and simulation suite:** TNG300 has box side length $L = 205\,h^{-1}\,{\rm Mpc}$ ($\simeq 300\,{\rm Mpc}$), $2500^3$ dark matter particles ($m_{\rm DM} = 3.98 \times 10^7\,h^{-1}\,{\rm M}_\odot = 5.88 \times 10^7\,{\rm M}_\odot$), and $2500^3$ gas cells ($m_{\rm b} = 7.44 \times 10^6\,h^{-1}\,{\rm M}_\odot = 1.1 \times 10^7\,{\rm M}_\odot$); TNG100 has $L = 75\,h^{-1}\,{\rm Mpc}$ ($\simeq 100\,{\rm Mpc}$), $1820^3$ DM particles ($m_{\rm DM} = 5.06 \times 10^6\,h^{-1}\,{\rm M}_\odot = 7.46 \times 10^6\,{\rm M}_\odot$), and $1820^3$ gas cells ($m_{\rm b} = 9.44 \times 10^5\,h^{-1}\,{\rm M}_\odot = 1.39 \times 10^6\,{\rm M}_\odot$).[^raw] The cluster sample comprises $280$ haloes above a virial mass of $10^{14}\,{\rm M}_\odot$.[^raw]
- **Magnetic field amplification:** Structure formation amplifies initial seed fields of $10^{-14}$ comoving Gauss to $1$–$10\,\mu{\rm G}$ in low-redshift galaxies and $\sim 10\,\mu{\rm G}$ in halo centres (4 to 5 orders of magnitude above flux-freezing expectations).[^raw] At low overdensities ($\rho / \langle \rho_{\rm b} \rangle \lesssim 10^2$), fields follow flux conservation ($B \propto \rho^{2/3}$), whereas at $\rho / \langle \rho_{\rm b} \rangle \gtrsim 10^2$ turbulence and shear flows drive amplification, mostly already completed by $z = 2$.[^raw]
- **Radial magnetic profiles and pressure ratio:** Within haloes, magnetic field strength declines with radius, dropping faster beyond $\sim 0.3\,r_{200}$ and falling by roughly three orders of magnitude in external regions.[^raw] The magnetic-to-thermal pressure ratio $\beta^{-1}$ peaks at $\sim 3$ near $r \sim 0.1\,r_{200}$ for haloes with virial mass $\lesssim 10^{12.5}\,{\rm M}_\odot$, and decreases with mass to $\beta^{-1} \simeq 10^{-2}$ (roughly constant with radius) in massive haloes ($M_{200} \gtrsim 10^{13.5}\,{\rm M}_\odot$).[^raw]
- **Galaxy morphology and field topology:** Disc galaxies host large-scale, ordered magnetic fields in the disc plane that are (anti-)aligned with the gas velocity field, whereas early-type galaxies (where AGN feedback disrupts gaseous discs) host irregular fields without a well-defined orientation.[^raw]
- **Radio halo detectability and surface brightness:** In mock **VLA** (`entities/vla`, candidate) observations, only clusters with $M_{200} \gtrsim 3 \times 10^{14}\,{\rm M}_\odot$ have a significant detection probability ($\gtrsim$ a few per cent), reaching $100$ per cent at $M_{200} \sim 10^{15}\,{\rm M}_\odot$; in mock **SKA** (`entities/ska`, candidate) observations, the detection threshold extends down to $10^{14}\,{\rm M}_\odot$ with detection probability above $30$ per cent at all masses.[^raw]
- **Radial radio profiles and scale radii:** At $z = 0.2$, the 20 most massive simulated clusters reach averaged central surface brightnesses of $\simeq 3 \times 10^{-3}\,{\rm mJy\,beam^{-1}}$ at $1.4\,{\rm GHz}$ (VLA/ASKAP) and $\simeq 0.2\,{\rm mJy\,beam^{-1}}$ at $140\,{\rm MHz}$ (LOFAR/SKA), remaining above $3\sigma$ sensitivity out to $0.1$–$0.3\,r_{200}$.[^raw] Simulated mini haloes are more extended ($r_{\rm e} \sim 100\,{\rm kpc}$) than observed counterparts ($r_{\rm e} \sim 50\,{\rm kpc}$), and the sample lacks very extended haloes ($r_{\rm e} \gtrsim 150\,{\rm kpc}$).[^raw]

## Key Equations & Formalism
- **Magnetic flux conservation (flux freezing) in low-overdensity gas** ($\rho / \langle \rho_{\rm b} \rangle \lesssim 10^2$):
  $$B \propto \rho^{2/3}$$
  where $B$ is the magnetic field intensity and $\rho$ is the gas density.[^raw]
- **Giant radio halo power–scale radius relation** (approximately recovered for giant haloes in radio model 1 and the least bright haloes of model 2):
  $$P_{1.4\,{\rm GHz}} \propto r_{\rm e}^3$$
  where $P_{1.4\,{\rm GHz}}$ is the total radio luminosity at $1.4\,{\rm GHz}$ and $r_{\rm e}$ is the exponential surface brightness scale radius.[^raw]
- **Fiducial cosmological parameters** ([Planck](../entities/planck.md) $\Lambda$CDM cosmology adopted in IllustrisTNG):
  $$\Omega_{\rm m} = \Omega_{\rm dm} + \Omega_{\rm b} = 0.3089, \quad \Omega_{\rm b} = 0.0486, \quad \Omega_{\Lambda} = 0.6911, \quad H_0 = 67.74\,{\rm km\,s^{-1}\,Mpc^{-1}}, \quad \sigma_8 = 0.8159, \quad n_{\rm s} = 0.9667$$
  where $\Omega_{\rm m}$, $\Omega_{\rm b}$, and $\Omega_\Lambda$ are the matter, baryon, and dark energy density parameters, $H_0$ is the Hubble constant, $\sigma_8$ is the power spectrum normalization, and $n_{\rm s}$ is the scalar spectral index.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L$ | Simulation box side length | $h^{-1}\,{\rm Mpc}$ (or ${\rm Mpc}$) |
| $N_{\rm DM}$ | Number of collisionless dark matter particles | dimensionless |
| $N_{\rm gas}$ | Initial number of gas cells | dimensionless |
| $m_{\rm DM}$ | Dark matter particle mass | $h^{-1}\,{\rm M}_\odot$ (or ${\rm M}_\odot$) |
| $m_{\rm b}$ | Baryonic mass resolution | $h^{-1}\,{\rm M}_\odot$ (or ${\rm M}_\odot$) |
| $\epsilon_{\rm DM,*}$ | Maximum physical gravitational softening length of DM and star particles ($z < 1$) | $h^{-1}\,{\rm kpc}$ (or ${\rm kpc}$) |
| $\epsilon_{\rm gas}$ | Minimum comoving gravitational softening length of gas cells | $h^{-1}\,{\rm kpc}$ (or ${\rm kpc}$) |
| $B$ | Magnetic field intensity | $\mu{\rm G}$ / ${\rm nG}$ |
| $\rho / \langle \rho_{\rm b} \rangle$ | Gas baryon overdensity | dimensionless |
| $\beta^{-1}$ | Ratio between magnetic and thermal pressure | dimensionless |
| $M_{200}$ | Cluster virial mass enclosed within $r_{200}$ | ${\rm M}_\odot$ |
| $M_{500}$ | Cluster mass enclosed within $r_{500}$ | ${\rm M}_\odot$ |
| $Y_{500}$ | Sunyaev-Zel'dovich Compton parameter within $r_{500}$ | — |
| $P_{1.4\,{\rm GHz}}$ | Total radio halo luminosity at $1.4\,{\rm GHz}$ | — |
| $r_{\rm e}$ | Exponential surface brightness profile scale radius | ${\rm kpc}$ |

## Data, Mocks & Tools Used
- [IllustrisTNG](../entities/illustristng.md) — primary cosmological MHD simulation suite (TNG100 and TNG300 realizations at three resolution levels plus DM-only counterparts).[^raw]
- [AREPO](../entities/arepo.md) — moving-mesh MHD code used to run the IllustrisTNG simulations.[^raw]
- **VLA** (`entities/vla`, candidate) — mock $1.4\,{\rm GHz}$ observations and comparison to NVSS and Coma/Perseus measurements.[^raw]
- **LOFAR** (`entities/lofar`, candidate) — mock $140\,{\rm MHz}$ radio halo observations and forecasts.[^raw]
- **ASKAP** (`entities/askap`, candidate) — mock $1.4\,{\rm GHz}$ radio halo observations.[^raw]
- **SKA** (`entities/ska`, candidate) — mock $140\,{\rm MHz}$ observations and detection-fraction/source-count predictions.[^raw]

## Entities Mentioned
- [IllustrisTNG](../entities/illustristng.md) — TNG50, TNG100, and TNG300 cosmological MHD simulations.[^raw]
- [Illustris](../entities/illustris.md) — predecessor simulation suite without magnetic fields.[^raw]
- [Planck](../entities/planck.md) — source of the fiducial $\Lambda$CDM cosmological parameters.[^raw]
- [AREPO](../entities/arepo.md) — moving-mesh hydrodynamics/MHD solver.[^raw]
- **VLA** (`entities/vla`, candidate) — radio interferometer (including NVSS survey and Coma/Perseus observations).[^raw]
- **LOFAR** (`entities/lofar`, candidate) — low-frequency radio telescope array for cluster surveys.[^raw]
- **ASKAP** (`entities/askap`, candidate) — radio survey telescope used for mock comparisons.[^raw]
- **SKA** (`entities/ska`, candidate) — next-generation radio observatory for deep cluster halo surveys.[^raw]
- **Fermi** (`entities/fermi`, candidate) — gamma-ray observatory providing upper limits that constrain hadronic radio halo models.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback and galaxy formation physics shaping magnetic field strengths and disrupting gaseous discs in early-type galaxies.[^raw]
- **Magnetic Field Amplification** (`concepts/magnetic-field-amplification`, candidate) — transition from flux freezing ($B \propto \rho^{2/3}$) in low-density environments to turbulent/shear amplification in haloes.[^raw]
- **Radio Haloes** (`concepts/radio-haloes`, candidate) — giant and mini diffuse synchrotron haloes in clusters, their exponential radial profiles, detection fractions, and scaling relations.[^raw]
- **Synchrotron Emission** (`concepts/synchrotron-emission`, candidate) — diffuse cluster radio emission modelled via two simplified relativistic electron energy distributions.[^raw]
- **Faraday Rotation Measure** (`concepts/faraday-rotation-measure`, candidate) — RM profiles probing cluster magnetic field structure and scatter.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — scaling relation between total radio halo power and $Y_{500}$.[^raw]

## Limitations & Caveats
- Relativistic particles (cosmic ray electrons and protons) are not evolved self-consistently in IllustrisTNG; radio emission relies on two simplified post-processing models calibrated on the radio–X-ray luminosity relation, which contributes to tensions in surface brightness compactness and mini-halo scale radii.[^raw]
- The pseudo-Lagrangian refinement scheme in [AREPO](../entities/arepo.md) ties spatial resolution to gas density, leading to coarser resolution at large cluster radii and contributing to scatter in rotation measure (RM) profiles; additionally, missing physics such as thermal conduction could reorient magnetic fields.[^raw]
- The analysis does not separate relaxed cool-core clusters from merging non-cool-core clusters, as the simulated sample exhibits a continuum of properties rather than a sharp dichotomy.[^raw]
- TNG300's lower resolution compared to TNG100 yields slightly less pronounced magnetic field amplification in the transition regime ($\rho / \langle \rho_{\rm b} \rangle \sim 10^2$) at $z = 2$.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Marinacci, Federico (2018). "First results from the IllustrisTNG simulations: radio haloes and magnetic fields." 2018MNRAS.480.5113M.
