---
type: Source
title: "The impact of assembly history on the X-ray detectability of halos: From galaxy groups to galaxy clusters"
description: "Uses the Magneticum Box2/hr simulation and LC30 X-ray lightcone (z < 0.2) to show that X-ray bright galaxy groups are sustained by late-time accretion and mergers in dense environments, whereas X-ray faint groups form earlier in under-dense regions and suffer early AGN-driven baryon depletion."
tags: ["galaxy-groups", "x-ray-selection", "agn-feedback", "assembly-bias"]
aliases: ["2025A&A...698A.191M", "2503.19121"]
bibcode: "2025A&A...698A.191M"
arxiv: "2503.19121"
doi: "10.48550/arXiv.2503.19121"
year: 2025
first_author: "Marini, I."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...698A.191M"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...698A.191M"
    title: "The impact of assembly history on the X-ray detectability of halos: From galaxy groups to galaxy clusters"
    author: "human:marini"
    last_modified: "2025-01-01T00:00:00Z"
---

# Marini (2025): The impact of assembly history on the X-ray detectability of halos: From galaxy groups to galaxy clusters

## Summary
This paper investigates the physical mechanisms driving the X-ray detectability and selection function of galaxy groups ($10^{13}\text{--}10^{14}\,\mathrm{M_\odot}$) and clusters using the [Magneticum](../entities/magneticum.md) Pathfinder hydrodynamical simulations (*Box2/hr*) and a $30 \times 30\,\mathrm{deg}^2$ synthetic X-ray lightcone (LC30) at $z < 0.2$.[^raw] By computing intrinsic rest-frame $0.5\text{--}2.0\,\mathrm{keV}$ X-ray luminosities from PHOX photon lists and measuring residuals $\delta L$ relative to the Lovisari et al. (2015) $L_{500}\text{--}M_{500}$ scaling relation, the authors separate X-ray bright and X-ray faint halo populations at fixed halo mass.[^raw]

The simulations show that X-ray detectability is governed by the interplay between central supermassive black hole (SMBH) feedback and halo assembly history.[^raw] While AGN feedback primarily expels baryons at early times ($z \sim 2\text{--}3$), X-ray bright groups reside in dense environments and undergo sustained late-time mass accretion and mergers ($z < 1.5$), replenishing their hot gas reservoir up to $R_{500}$ and fuelling central SMBH activity that enhances core X-ray emissivity.[^raw] Conversely, X-ray faint groups form earlier in under-dense regions, lose most of their gas to early AGN feedback without efficient late-time re-accretion, and come to resemble fossil groups with more massive central black holes, older and more massive stellar populations, higher metallicities, and fewer satellite galaxies.[^raw]

## Key Claims & Measurements
- **Box2/hr simulation and LC30 lightcone:** The analysis uses Magneticum *Box2/hr* ($352^3\,h^{-3}\,\mathrm{cMpc}^3$, $2 \times 1584^3$ particles, $m_\mathrm{DM} = 6.9 \times 10^8\,h^{-1}\,\mathrm{M_\odot}$, $m_\mathrm{gas} = 1.4 \times 10^8\,h^{-1}\,\mathrm{M_\odot}$) in a WMAP7 cosmology ($\Omega_\mathrm{M} = 0.272$, $\Omega_\mathrm{bar} = 0.046$, $n_s = 0.963$, $\sigma_8 = 0.809$, $h = 0.704$), constructing the $30 \times 30\,\mathrm{deg}^2$ LC30 lightcone ($z < 0.2$) for halos with $M_{200} > 10^{12.5}\,\mathrm{M_\odot}$.[^raw]
- **Hot gas fraction and BH mass predictions:** At fixed halo mass $M_{500} = 10^{13}\,\mathrm{M_\odot}$, Magneticum predicts hot gas fractions in the range $f_\mathrm{gas} = 0.02\text{--}0.06$ and a central SMBH median mass of $M_\mathrm{BH} = 10^9\,\mathrm{M_\odot}$ with a scatter of $0.5\,\mathrm{dex}$.[^raw]
- **Two modes of X-ray bright groups:** X-ray bright halos retain higher $f_\mathrm{gas}$ out to $R_{500}$ than faint halos of the same mass, appearing either as centrally luminous systems where AGN feedback prevents cooling and boosts core density ($< 0.15\,R_{500}$), or as extended luminous systems with high surface brightness lacking a strong central peak.[^raw]
- **Early depletion vs. late-time replenishment:** AGN feedback primarily depletes halos of baryons at $z \sim 2\text{--}3$, whereas late-time mergers ($z < 1$) in dense environments replenish the hot gas reservoir and temporarily boost X-ray brightness; without late-time mergers, halos remain baryon-depleted.[^raw]
- **Anti-correlations at fixed halo mass:** Magneticum predicts strong anti-correlations between hot gas fraction $f_\mathrm{gas}$ (or X-ray luminosity $L_{500}$) and central SMBH mass, stellar mass (central galaxy and intracluster light), stellar age, metallicity, and group fossilness (magnitude gap), alongside a positive correlation with satellite richness $N_\mathrm{gal}$ within $R_{500}$.[^raw]

## Key Equations & Formalism
- **SMBH energy release rate:**
  $$\dot{E}_\mathrm{BH} = \epsilon_r \dot{M}_\mathrm{BH}\,c^2$$
  where $\epsilon_r$ is the radiative efficiency, $\dot{M}_\mathrm{BH}$ is the black hole mass accretion rate, and $c$ is the speed of light (a fraction $\epsilon_f$ of $\dot{E}_\mathrm{BH}$ couples thermally to surrounding SPH gas particles).[^raw]
- **Bondi-Hoyle-Lyttelton accretion rate:**
  $$\dot{M}_\mathrm{BH} = \frac{4 \pi G^2 M_\mathrm{BH}^2 \alpha \rho}{(c_s^2 + v^2)^{3/2}}$$
  where $\rho$ and $c_s$ are the gas density and sound speed, $v$ is the BH velocity, $\alpha$ is the numerical boost factor (typically $\alpha = 100$), and accretion is capped at the Eddington limit $\dot{M}_\mathrm{BH} = \min(\dot{M}_\mathrm{BH}, \dot{M}_\mathrm{Edd})$.[^raw]
- **$L_{500}\text{--}M_{500}$ scaling relation residual:**
  $$\delta L \equiv \log_{10}\left(\frac{L_{500}}{L_{500,\,\mathrm{BF}}}\right)$$
  where $L_{500}$ is the intrinsic rest-frame $0.5\text{--}2.0\,\mathrm{keV}$ luminosity within $R_{500}$ and $L_{500,\,\mathrm{BF}}$ is the best-fit value from the Lovisari et al. (2015) scaling relation.[^raw]
- **Core-excised X-ray mass proxy:**
  $$Y_X \equiv M_\mathrm{gas} T_X$$
  used alongside the integrated Sunyaev-Zel'dovich signal $Y_\mathrm{SZ}$ (which exhibits $\sim 10\%$ scatter with total cluster mass) as low-scatter mass proxies.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Total halo mass within $R_{500}$ (mean density $500\,\rho_c(z)$) | $\mathrm{M_\odot}$ |
| $M_{200}$ | Total halo mass within $R_{200}$ (mean density $200\,\rho_c(z)$) | $\mathrm{M_\odot}$ |
| $R_{500}$ | Radius enclosing a mean overdensity of $500\,\rho_c(z)$ | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $L_{500}$ | Intrinsic rest-frame $0.5\text{--}2.0\,\mathrm{keV}$ X-ray luminosity within $R_{500}$ | $\mathrm{erg\,s^{-1}}$ |
| $\delta L$ | Log residual from the Lovisari et al. (2015) $L_{500}\text{--}M_{500}$ relation | dex ($\log_{10}$) |
| $f_\mathrm{gas}$ | Hot gas mass fraction within $R_{500}$ | dimensionless |
| $f_\mathrm{gas,\,tot}$ | Total gas mass fraction within $R_{500}$ | dimensionless |
| $M_\mathrm{BH}$ | Central supermassive black hole mass | $\mathrm{M_\odot}$ |
| $\dot{M}_\mathrm{BH}$ | SMBH mass accretion rate (capped at $\dot{M}_\mathrm{Edd}$) | $\mathrm{M_\odot\,yr^{-1}}$ |
| $\dot{E}_\mathrm{BH}$ | Total AGN energy release rate | $\mathrm{erg\,s^{-1}}$ |
| $Y_X$ | Core-excised X-ray mass proxy ($M_\mathrm{gas} T_X$) | $\mathrm{M_\odot\,keV}$ |
| $Y_\mathrm{SZ}$ | Integrated Sunyaev-Zel'dovich effect signal | $\mathrm{Mpc^2}$ |

## Data, Mocks & Tools Used
- [Magneticum](../entities/magneticum.md) — *Box2/hr* cosmological hydrodynamical simulation providing the $z = 0$ snapshot and the $z < 0.2$ LC30 lightcone.[^raw]
- [P-GADGET3](../entities/p-gadget3.md) — Smoothed particle hydrodynamics (SPH) code used to run the Magneticum simulations with updated viscosity and conduction schemes.[^raw]
- [SubFind](../entities/subfind.md) — Subhalo finder applied after Friend-of-Friends (FOF) halo identification to catalogue halos and substructures.[^raw]
- **PHOX** (`entities/phox`, candidate) — Forward-modelling X-ray photon generator used to produce theoretical $0.5\text{--}2.0\,\mathrm{keV}$ photon lists from gas, BH, and stellar particles.[^raw]
- [XSPEC](../entities/xspec.md) — Spectral model library (v12) used within PHOX to generate X-ray emission spectra.[^raw]

## Entities Mentioned
- [Magneticum](../entities/magneticum.md) — Primary simulation suite (*Box2/hr*) analysed in this work.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — X-ray survey motivating the selection-function study (eRASS:4, eFEDS) and providing group/galaxy scaling relations.[^raw]
- [Chandra](../entities/chandra.md) — X-ray observatory referenced for observations of bright and extended galaxy groups.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory referenced for group X-ray property studies.[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 cosmological parameters adopted by Magneticum *Box2/hr*.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Cosmological hydrodynamical simulation compared in the context of AGN feedback calibration and BH demographics.[^raw]
- [FLAMINGO](../entities/flamingo.md) — Cosmological hydrodynamical simulation compared for AGN feedback implementations and group scaling relations.[^raw]
- [EAGLE](../entities/eagle.md) — Cosmological simulation compared for AGN feedback and gas fraction studies.[^raw]
- [SIMBA](../entities/simba.md) — Cosmological simulation compared for AGN feedback prescriptions.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming SZ facility noted for future joint X-ray/SZ constraints on group baryon content.[^raw]
- **NewAthena** (`entities/newathena`, candidate) — Future X-ray observatory noted for testing group evolution predictions.[^raw]
- **AXIS** (`entities/axis`, candidate) — Proposed X-ray mission noted for future group observations.[^raw]
- **AtLAST** (`entities/atlast`, candidate) — Future submillimetre/SZ facility noted for joint X-ray/SZ studies.[^raw]

## Concepts Covered
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Central theme showing that halo formation time, late-time merger history, and local cosmic-web density govern hot gas retention and X-ray detectability at fixed mass.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback from central SMBHs depletes baryons at $z \sim 2\text{--}3$ and heats core gas at late times, whereas stellar feedback is negligible at group scales.[^raw]
- **X-ray Selection Function** (`concepts/x-ray-selection-function`, candidate) — Bias in X-ray-selected group samples against low-surface-brightness, high-core-entropy, early-forming halos.[^raw]
- **Fossil Groups** (`concepts/fossil-groups`, candidate) — Early-forming, gas-poor halos in under-dense environments exhibiting large magnitude gaps between the brightest and satellite galaxies.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Suppression of star formation in central and group galaxies driven by AGN heating and gas depletion.[^raw]
- [Intracluster Light](../concepts/intracluster-light.md) — Diffuse stellar component whose mass anti-correlates with hot gas fraction at fixed halo mass.[^raw]
- [Brightest Cluster Galaxy](../concepts/brightest-cluster-galaxy.md) — Central group/cluster galaxy whose stellar mass, age, and star formation activity reflect the halo's gas accretion history.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Reference dark-matter halo profile representing self-similar evolution for isolated faint groups.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Proposed joint X-ray and Sunyaev-Zel'dovich ($Y_\mathrm{SZ}$, $Y_X$) analysis to recover baryon content when gas becomes diffuse.[^raw]

## Limitations & Caveats
- **Theoretical luminosities only:** The analysis computes intrinsic rest-frame $0.5\text{--}2.0\,\mathrm{keV}$ luminosities from theoretical PHOX photon lists rather than full eROSITA instrumental mock observations.[^raw]
- **Subgrid AGN feedback dependence:** Different cosmological simulations (e.g., Magneticum, IllustrisTNG, SIMBA, EAGLE, FLAMINGO) implement distinct subgrid SMBH accretion and feedback schemes, which can yield different gas-fraction predictions at group scales.[^raw]
- **Mass and spatial resolution limits:** *Box2/hr* has finite particle mass ($m_\mathrm{gas} = 1.4 \times 10^8\,h^{-1}\,\mathrm{M_\odot}$) and softening ($\epsilon = 2\text{--}3.75\,h^{-1}\,\mathrm{kpc}$), requiring a Bondi boost factor ($\alpha = 100$) to model unresolved sub-kpc accretion; higher-resolution simulations are needed to refine BH growth and feedback details.[^raw]
- **Optical mass-proxy biases in observational comparisons:** Observational stacking of optically selected groups using velocity-dispersion-based mass estimates and MAMPOSST dynamical modelling is susceptible to membership contamination and scatter in halo mass.[^raw]

## Key Figures
- `LC30_xray.pdf` — Schematic of the $30 \times 30\,\mathrm{deg}^2$ LC30 lightcone showing groups and clusters ($M_{200} > 10^{12.5}\,\mathrm{M_\odot}$) colour-coded by intrinsic $0.5\text{--}2.0\,\mathrm{keV}$ luminosity within $R_{500}$ across five snapshot shells.[^raw]
- `Fgas_Fhotgas_500_withHistogram.png` — Hot gas fraction $f_\mathrm{gas}$ versus total gas fraction $f_\mathrm{gas,\,tot}$ within $R_{500}$ across halo mass bins, with marginal halo count distributions.[^raw]
- `Fhotgas_BHMA.png` — Hot gas fraction as a function of central black hole mass/accretion properties at fixed halo mass.[^raw]
- `Fhotgas_M12.png` — Hot gas fraction as a function of the magnitude gap ($M_{12}$, fossilness) at fixed halo mass.[^raw]
- `Fhotgas_Mstar.png` — Hot gas fraction as a function of stellar mass at fixed halo mass.[^raw]
- `Fhotgas_Ngal.png` — Hot gas fraction as a function of satellite galaxy richness $N_\mathrm{gal}$ within $R_{500}$.[^raw]
- `Fhotgas_T500.png` — Hot gas fraction as a function of gas temperature $T_{500}$.[^raw]
- `Fhotgas_Z500.png` — Hot gas fraction as a function of metallicity $Z_{500}$.[^raw]
- `Fhotgas_zstar.png` — Hot gas fraction as a function of stellar formation redshift/age $z_\star$.[^raw]
- `Lx_BHMA.png` — X-ray luminosity $L_X$ as a function of central black hole mass/accretion properties.[^raw]
- `Lx_M12.png` — X-ray luminosity $L_X$ as a function of the magnitude gap ($M_{12}$).[^raw]
- `Lx_Mstar.png` — X-ray luminosity $L_X$ as a function of stellar mass.[^raw]
- `Lx_Ngal.png` — X-ray luminosity $L_X$ as a function of satellite galaxy richness $N_\mathrm{gal}$.[^raw]
- `Lx_T500.png` — X-ray luminosity $L_X$ as a function of gas temperature $T_{500}$.[^raw]
- `Lx_Z500.png` — X-ray luminosity $L_X$ as a function of metallicity $Z_{500}$.[^raw]

[^raw]: Marini, I. (2025). "The impact of assembly history on the X-ray detectability of halos: From galaxy groups to galaxy clusters." 2025A&A...698A.191M.
