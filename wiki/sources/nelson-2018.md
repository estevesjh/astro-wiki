---
type: Source
title: "First results from the IllustrisTNG simulations: the galaxy colour bimodality"
description: "Introduces the TNG100 and TNG300 cosmological magnetohydrodynamical simulations and demonstrates quantitative agreement with the observed SDSS low-redshift (g-r) galaxy color bimodality driven by low-accretion-state supermassive blackhole kinetic feedback."
tags: ["galaxy-evolution", "cosmological-simulations", "galaxy-quenching"]
aliases: ["2018MNRAS.475..624N", "1707.03395"]
bibcode: "2018MNRAS.475..624N"
arxiv: "1707.03395"
doi: "10.1093/mnras/stx3040"
year: 2018
first_author: "Nelson, Dylan"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:55Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.475..624N"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.475..624N"
    title: "First results from the IllustrisTNG simulations: the galaxy colour bimodality"
    author: "human:nelson"
    last_modified: "2018-01-01T00:00:00Z"
---

# Nelson (2018): First results from the IllustrisTNG simulations: the galaxy colour bimodality

## Summary
This paper introduces the first two completed simulation volumes of the IllustrisTNG project, TNG100 and TNG300, which use an updated cosmological gravo-magnetohydrodynamical galaxy formation model implemented in the moving-mesh code Arepo.[^raw] TNG100 evolves $2\times 1820^3$ resolution elements in a $110.7^3\,\mathrm{Mpc}^3$ ($L_{\rm box} = 75\,\mathrm{Mpc}/h$) volume matching the initial phases of the original Illustris simulation, while TNG300 evolves $2\times 2500^3$ elements in a $302.6^3\,\mathrm{Mpc}^3$ ($L_{\rm box} = 205\,\mathrm{Mpc}/h$) volume roughly 20 times larger.[^raw]

Focusing on low-redshift optical galaxy colors across $10^9 < M_\star/\mathrm{M}_\odot < 10^{12.5}$, the authors model stellar population synthesis with FSPS and apply a resolved dust attenuation model (Model C) alongside no-dust (Model A) and unresolved birth-cloud dust (Model B) baselines.[^raw] Compared to the original Illustris simulation—which lacked a clear red peak—TNG100 and TNG300 achieve strong quantitative agreement with the observed $z < 0.1$ Sloan Digital Sky Survey (SDSS) $(g-r)$ color distribution, reproducing the blue cloud, red sequence, color minimum, and sharp transition from blue to red around $M_\star \sim 10^{10.5}\,\mathrm{M}_\odot$.[^raw]

Investigating the physical origin and buildup of the color-mass plane, the paper shows that color transition is primarily driven by supermassive blackhole feedback in its low-accretion kinetic wind mode.[^raw] At fixed stellar mass, redder galaxies exhibit lower star formation rates, lower gas fractions, lower gas-phase metallicities, older stellar populations, and weaker interstellar magnetic fields than bluer galaxies, while massive galaxies ($M_\star > 10^{11}\,\mathrm{M}_\odot$) continue to accumulate significant stellar mass after joining the red sequence.[^raw]

## Key Claims & Measurements
- **TNG100 and TNG300 specifications:** TNG100 ($L_{\rm box} = 75\,\mathrm{Mpc}/h$, $V = 110.7^3\,\mathrm{Mpc}^3$) has $N_{\rm GAS} = N_{\rm DM} = 1820^3$, $m_{\rm baryon} = 1.4 \times 10^6\,\mathrm{M}_\odot$, $m_{\rm DM} = 7.5 \times 10^6\,\mathrm{M}_\odot$, $\epsilon_{\rm gas,min} = 185\,\mathrm{pc}$, and $\epsilon_{\rm DM,stars}^{z=0} = 0.74\,\mathrm{kpc}$; TNG300 ($L_{\rm box} = 205\,\mathrm{Mpc}/h$, $V = 302.6^3\,\mathrm{Mpc}^3$) has $N_{\rm GAS} = N_{\rm DM} = 2500^3$, $m_{\rm baryon} = 1.1 \times 10^7\,\mathrm{M}_\odot$, $m_{\rm DM} = 5.9 \times 10^7\,\mathrm{M}_\odot$, $\epsilon_{\rm gas,min} = 370\,\mathrm{pc}$, and $\epsilon_{\rm DM,stars}^{z=0} = 1.48\,\mathrm{kpc}$.[^raw]
- **Cosmological parameters:** Both simulations adopt a Planck-consistent flat $\Lambda$CDM cosmology with $\Omega_{\Lambda,0} = 0.6911$, $\Omega_{m,0} = 0.3089$, $\Omega_{b,0} = 0.0486$, $\sigma_8 = 0.8159$, $n_s = 0.9667$, and $h = 0.6774$.[^raw]
- **Agreement with SDSS $(g-r)$ bimodality:** Double-Gaussian mixture MCMC fits across $10^9 < M_\star/\mathrm{M}_\odot < 10^{12}$ match the SDSS $z < 0.1$ red and blue color loci within $0.05\,\mathrm{mag}$, with color scatter consistent within $0.02\,\mathrm{mag}$ for blue galaxies and $0.01\,\mathrm{mag}$ for red galaxies.[^raw]
- **Characteristic transition mass and blackhole feedback:** The median $(g-r)$ color transitions sharply from blue to red at $M_\star \sim 10^{10.5}\,\mathrm{M}_\odot$, driven by the transition to low-accretion kinetic wind blackhole feedback.[^raw] At $M_\star = 10^{10.5}\,\mathrm{M}_\odot$, red galaxies have injected a median $E_{\rm injected,low} \simeq 10^{60}\,\mathrm{erg}$ in the low-accretion state compared to $\simeq 10^{58}\,\mathrm{erg}$ for blue galaxies, with blackholes $\simeq 0.4\,\mathrm{dex}$ more massive in the reddest systems and a sharp increase in blackhole indicators above $(g-r) = 0.55\,\mathrm{mag}$.[^raw]
- **Green valley transition timescale:** Across all $z = 0$ galaxies, the median color transition timescale $\Delta t_{\rm green}$ is $\sim 1.6\,\mathrm{Gyr}$ (10–90th percentile spread $0.7 - 3.8\,\mathrm{Gyr}$), following a unimodal, approximately log-normal distribution that shortens for galaxies entering the red population at higher $M_\star$.[^raw]
- **Magnetic field prediction:** At $M_\star \simeq 10^{10.5}\,\mathrm{M}_\odot$, blue galaxies have interstellar magnetic field strengths $|B_{\rm ISM}| \simeq 10 - 30\,\mu\mathrm{G}$, whereas red galaxies at the same mass have $|B_{\rm ISM}| \lesssim 1\,\mu\mathrm{G}$, and the halo magnetic-to-thermal pressure ratio $P_{\rm B}/P_{\rm gas}$ peaks in the green valley before dropping sharply in red galaxies.[^raw]
- **Post-reddening stellar mass growth:** Galaxies with $M_\star > 10^{11}\,\mathrm{M}_\odot$ that redden at $z < 1$ accumulate on average $\sim 25\%$ of their final $z = 0$ stellar mass after reddening, and $\sim 18\%$ of these massive galaxies acquire half or more of their final $z = 0$ stellar mass while on the red sequence.[^raw]

## Key Equations & Formalism
- **Intrinsic SSP band magnitude (Model A):**
  $$m = m_1 - 2.5 \log_{10}\left(\frac{M_i}{\mathrm{M}_\odot}\right)$$
  where $m_1$ is the band magnitude of a $1\,\mathrm{M}_\odot$ simple stellar population interpolated in metallicity and age $(Z_i, t_{\rm ssp})$, and $M_i$ is the initial stellar particle mass.[^raw]
- **Unresolved birth-cloud and ISM dust attenuation (Model B):**
  $$\frac{L_{\rm obs}(\lambda)}{L_{\rm i}(\lambda)} = e^{-\tau^{\rm B}_\lambda}$$
  where $L_{\rm i}(\lambda)$ is the intrinsic stellar luminosity and $L_{\rm obs}(\lambda)$ is the attenuated luminosity.[^raw]
- **Two-component power-law optical depth (Model B):**
  $$\tau^{\rm B}_\lambda = \begin{cases} \tau_1 (\lambda / \lambda_0)^{-\alpha_1}, & t_{\rm ssp} \le t_{\rm age} \\ \tau_2 (\lambda / \lambda_0)^{-\alpha_2}, & t_{\rm ssp} > t_{\rm age} \end{cases}$$
  with $\tau_1 = 1.0$, $\tau_2 = 0.3$, $\alpha_1 = \alpha_2 = 0.7$, $t_{\rm age} = 10\,\mathrm{Myr}$, and $\lambda_0 = 550\,\mathrm{nm}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\star$ | Galaxy stellar mass | $\mathrm{M}_\odot$ |
| $(g-r)$ | SDSS optical color index | $\mathrm{mag}$ |
| $L_{\rm box}$ | Simulation box side-length | comoving $\mathrm{Mpc}/h$ |
| $m_{\rm baryon}$ | Mean baryon mass resolution | $\mathrm{M}_\odot$ |
| $m_{\rm DM}$ | Dark matter particle mass resolution | $\mathrm{M}_\odot$ |
| $\epsilon_{\rm DM,stars}^{z=0}$ | Redshift-zero dark matter and stellar gravitational softening | physical $\mathrm{kpc}$ |
| $\tau^{\rm B}_\lambda$ | Unresolved birth-cloud and diffuse ISM optical depth (Model B) | dimensionless |
| $t_{\rm ssp}$ | Simple stellar population age | $\mathrm{Myr}$ / $\log\,\mathrm{Gyr}$ |
| $Z_i$ | Stellar particle metallicity | $\log$ total metal mass ratio |
| $\Delta t_{\rm green}$ | Color transition / green valley occupation timescale | $\mathrm{Gyr}$ |
| $E_{\rm injected,low}$ | Cumulative blackhole feedback energy in low-accretion kinetic mode | $\mathrm{erg}$ |
| $|B_{\rm ISM}|$ | Interstellar magnetic field strength | $\mu\mathrm{G}$ |
| $\Delta M_{\rm \star,red}$ | Stellar mass growth accumulated after entering the red sequence | $\mathrm{M}_\odot$ (or fraction of $z=0$ $M_\star$) |
| $P_{\rm B}/P_{\rm gas}$ | Ratio of magnetic to thermal pressure in the gaseous halo ($\beta$) | dimensionless |

## Data, Mocks & Tools Used
- [IllustrisTNG](../entities/illustristng.md) — Introduces TNG100 and TNG300 cosmological magnetohydrodynamical simulations (plus lower-resolution and dark-matter-only analogs).[^raw]
- [Illustris](../entities/illustris.md) — Baseline simulation sharing initial phases with TNG100 for object-by-object and color-distribution comparison.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Observational $z < 0.1$ galaxy sample providing benchmark $(g-r)$ colors, stellar ages, and stellar metallicities.[^raw]
- [Arepo](../entities/arepo.md) — Moving-mesh cosmological magnetohydrodynamics code used to run the TNG simulations.[^raw]
- **FSPS** (`entities/fsps`, candidate) — Flexible Stellar Population Synthesis code (Padova isochrones, MILES library, Chabrier IMF) used to compute SSP magnitudes.[^raw]
- [Subfind](../entities/subfind.md) — Gravitationally bound substructure finder used to identify simulated galaxies and subhalos.[^raw]
- **SubLink** (`entities/sublink`, candidate) — Merger tree algorithm used to track galaxy color evolution across cosmic time.[^raw]

## Entities Mentioned
- [IllustrisTNG](../entities/illustristng.md) — Primary simulation suite (TNG100, TNG300, and preview of TNG50).[^raw]
- [Illustris](../entities/illustris.md) — Predecessor simulation used as a benchmark for color bimodality improvements.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary $z < 0.1$ observational comparison dataset.[^raw]
- [Planck](../entities/planck.md) — Source of the adopted $\Lambda$CDM cosmological parameters.[^raw]
- [EAGLE simulations](../entities/eagle.md) — External hydrodynamical simulation compared for color bimodality and blackhole mass signatures.[^raw]
- [GAMA](../entities/gama.md) — Low-redshift survey cited for color-magnitude, luminosity function, and red/blue population modeling.[^raw]
- [Subfind](../entities/subfind.md) — Subhalo identification algorithm.[^raw]
- [Arepo](../entities/arepo.md) — Moving-mesh MHD simulation code.[^raw]
- **FSPS** (`entities/fsps`, candidate) — Stellar population synthesis package.[^raw]
- **SubLink** (`entities/sublink`, candidate) — Subhalo merger tree builder.[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Primary physical process driving the transition of galaxies from the blue cloud to the red sequence via low-accretion blackhole feedback.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Multi-mode supermassive blackhole feedback (quasar thermal vs. kinetic wind mode) and stellar-feedback-driven galactic winds.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Knee of the stellar mass function near $M_\star \sim 10^{10.5}\,\mathrm{M}_\odot$ tied to the blackhole feedback transition scale.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Environmental mechanism noted as relevant to satellite galaxy color transformation at low masses.[^raw]

## Limitations & Caveats
- The TNG galaxy formation physics relies on sub-resolution models below scales of a few hundred parsecs for star formation, supernova feedback, and supermassive blackhole accretion and feedback.[^raw]
- At low stellar masses ($M_\star \sim 10^9\,\mathrm{M}_\odot$), TNG100 exhibits a somewhat excessive red peak compared to SDSS that originates from the red satellite population.[^raw]
- The red sequence slope in the color-mass plane appears slightly too flat, likely driven by finite aperture choices combined with non-zero radial color gradients in extended stellar light.[^raw]
- While $(g-r)$, $(u-r)$, and $(u-i)$ colors agree well with SDSS, the slightly poorer match in the dust-sensitive $(r-i)$ color indicates limitations in the simplified dust attenuation model.[^raw]
- The simulated stellar metallicity–stellar mass ($Z_\star$–$M_\star$) relation appears shallower than observed, though a rigorous comparison requires consistent spectral fitting to mock SDSS fiber spectra.[^raw]
- Environmental dependencies of galaxy color (such as satellite tidal and ram-pressure stripping) are deferred to future work.[^raw]

## Key Figures
- `figure1_Illustris-1_TNG100-1_p07c_cf00dust_res_conv_ns1_rad30pkpc_all.pdf` — 1D kernel-density $(g-r)$ color distributions in six stellar mass bins ($10^9$–$10^{12}\,\mathrm{M}_\odot$) comparing SDSS $z < 0.1$, Illustris, and TNG100 with resolved dust Model C, plus a centrals-only decomposition in the lowest mass bin.[^raw]
- `figure2_TNG100-1_p07c_cf00dust_res_conv_ns1_rad30pkpc.pdf` — TNG100 $(g-r)$ color–stellar mass plane with resolved dust Model C.[^raw]
- `figure3a_stellarAges_SDSSFiber4pkpc_TNG100-1_TNG300-1_z01.pdf` — Luminosity-weighted stellar ages within a $4\,\mathrm{pkpc}$ SDSS fiber aperture for TNG100 and TNG300 at $z = 0.1$.[^raw]
- `figure3b_massMetallicityStars_SDSSFiber4pkpc_TNG100-1_TNG300-1_z01_with_mcmc.pdf` — Stellar mass–metallicity relation within a $4\,\mathrm{pkpc}$ SDSS fiber aperture for TNG100 and TNG300 at $z = 0.1$ with MCMC fits.[^raw]
- `figure4_colorMassPlaneFits-Crel_TNG100-1_g-r_all_p07c_cf00dust_res_conv_ns1_rad30pkpc_mcmc2000_err1sim.pdf` — Double-Gaussian MCMC mixture-model fits to the TNG100 $(g-r)$ color-mass plane.[^raw]
- `figure10_dt_green_TNG100-1_TNG300-1_p07c_cf00dust_res_conv_ns1_rad30pkpc_y-linear_css-all-cen-sat_req.pdf` — Distribution and mass dependence of the green valley transition timescale $\Delta t_{\rm green}$ in TNG100 and TNG300 for all galaxies, centrals, and satellites.[^raw]
- `figure11_M_redini_TNG100-1_TNG300-1_p07c_cf00dust_res_conv_ns1_rad30pkpc_y-linear_css-cen_req.pdf` — Initial stellar mass at red-sequence entry for central galaxies in TNG100 and TNG300.[^raw]
- `figure12_M_redini_vs_dt_green_TNG100-1_TNG300-1_p07c_cf00dust_res_conv_ns1_rad30pkpc_css-all-cen-sat_req.pdf` — Relation between stellar mass at red-sequence entry and color transition timescale $\Delta t_{\rm green}$ in TNG100 and TNG300.[^raw]
- `figure13_dM_redfr_TNG100-1_TNG300-1_p07c_cf00dust_res_conv_ns1_rad30pkpc_y-log_css-cen_req_combined.pdf` — Fractional stellar mass growth $\Delta M_{\rm \star,red}$ accumulated on the red sequence after reddening for central galaxies in TNG100 and TNG300.[^raw]
- `figure14_stamps_TNG100-1_evo-0_red-0_blue-1_rot-face-on_sm.pdf` — Face-on galaxy image stamps of $z = 0$ blue galaxies in TNG100.[^raw]
- `figure15_stamps_TNG100-1_evo-0_red-1_blue-0_rot-face-on_sm.pdf` — Face-on galaxy image stamps of $z = 0$ red galaxies in TNG100.[^raw]
- `figure16_schematic_TNG100-1_g-r.pdf` — Schematic evolutionary tracks in the $(g-r)$ color-mass plane for TNG100.[^raw]
- `appendix1_viewing_angle_variation.pdf` — Viewing-angle variation of Model C dust-attenuated colors.[^raw]
- `appendix2.pdf` — Supplementary color-modeling diagnostics.[^raw]
- `appendix3_p07c_cf00dust_res_conv_ns1_rad30pkpc_all.pdf` — Numerical resolution convergence tests across the TNG simulation series.[^raw]

[^raw]: Nelson, Dylan (2018). "First results from the IllustrisTNG simulations: the galaxy colour bimodality." 2018MNRAS.475..624N.
