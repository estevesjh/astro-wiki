---
type: Source
title: "What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba"
description: "Confronts Magneticum, IllustrisTNG100, and SIMBA against MaNGA galaxy demographics, multi-wavelength AGN activity, and eROSITA/kSZ hot gas fractions, revealing a persistent trade-off between matching halo gas depletion and avoiding galaxy over-quenching."
tags: ["galaxy-evolution", "agn-feedback", "hydrodynamical-simulations"]
aliases: ["2026A&A...713A.292M", "2607.21140"]
bibcode: "2026A&A...713A.292M"
arxiv: "2607.21140"
doi: "10.48550/arXiv.2607.21140"
year: 2026
first_author: "Mazengo, D. T."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:24:42Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...713A.292M"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...713A.292M"
    title: "What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba"
    author: "human:mazengo"
    last_modified: "2026-01-01T00:00:00Z"
---

# Mazengo (2026): What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba

## Summary

Modern cosmological hydrodynamical simulations struggle to simultaneously reproduce the hot gas content of galaxy group halos and the observed demographics of galaxies in the local Universe.[^raw] Observational constraints from [eROSITA](../entities/erosita.md) X-ray stacking and kinetic Sunyaev--Zel'dovich (kSZ) measurements show that galaxy groups in the halo mass range $M_{\mathrm{h}} \approx 10^{12}\text{--}10^{14}\,M_\odot$ retain only $\approx (20\text{--}40)\%$ of their cosmic baryon fraction within $R_{200}$, requiring strong active galactic nucleus (AGN) feedback to expel baryons to large radii.[^raw] To test whether simulations that achieve this gas expulsion also recover realistic galaxy populations, this study compares three simulation suites—[Magneticum](../entities/magneticum.md) (Box2 and Box4), **SIMBA** (`entities/simba`, candidate), and [IllustrisTNG100](../entities/illustristng.md)—against spatially resolved integral-field spectroscopy from **MaNGA** (`entities/manga`, candidate) DR17 for $6{,}709$ galaxies with $\log(M_\star/M_\odot) > 10$ and $z < 0.085$.[^raw]

The comparison reveals a systematic trade-off across subgrid AGN feedback prescriptions.[^raw] [Magneticum](../entities/magneticum.md) closely matches [eROSITA](../entities/erosita.md) hot gas fractions ($f_{\mathrm{gas}}$--$M_{\mathrm{h}}$), and **SIMBA** (`entities/simba`, candidate) provides an intermediate match, but both models severely over-quench central and satellite galaxies, driving them too rapidly onto the red sequence (RS) and depleting the green valley (GV).[^raw] Conversely, [IllustrisTNG100](../entities/illustristng.md), which is calibrated primarily on galaxy stellar mass functions and morphologies, reproduces the star-forming main sequence (MS), GV fraction ($28\%$), and stellar-to-halo mass relation (SHMR), yet retains too much hot gas in massive groups and poor clusters.[^raw]

In addition, the authors identify a fundamental mismatch in how AGN activity is triggered across the $\mathrm{SFR}$--$M_\star$ plane.[^raw] Using a multi-wavelength catalogue of $386$ unique AGN in **MaNGA** (`entities/manga`, candidate) spanning optical, mid-infrared, hard X-ray, and radio (NVSS/FIRST and **LoTSS DR2** (`entities/lotss-dr2`, candidate)) selections, observations show a vertical accretion-rate gradient along the SFR axis—linking high-accretion modes to cold-gas-rich, star-forming hosts—whereas all three simulations produce a horizontal gradient driven primarily by host stellar mass.[^raw] These discrepancies indicate that current subgrid feedback models remain incomplete in the timing, spatial location, and thermal/kinetic coupling of injected energy.[^raw]

## Key Claims & Measurements

- **Primary observational sample:** Out of $10{,}220$ **MaNGA** (`entities/manga`, candidate) DR17 sources in **Pipe3D** (`entities/pipe3d`, candidate), $9{,}828$ pass $\mathrm{QCFLAG}=0$, and applying $\log(M_\star/M_\odot) > 10$ and $z < 0.085$ yields $6{,}709$ galaxies ($\approx 68.30\%$), rescaled to a Chabrier (2003) IMF under a flat $\Lambda$CDM cosmology ($H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_{\rm m} = 0.3$, $\Omega_\Lambda = 0.7$).[^raw]
- **Multi-wavelength AGN demographics:** Combining optical **pyPipe3D** (`entities/pipe3d`, candidate) ($77$ $S_{\rm AGN}$), multi-wavelength **MaNGA** (`entities/manga`, candidate) compilations ($172$ $C_{\rm AGN}$), and **LoTSS DR2** (`entities/lotss-dr2`, candidate) $144\,\mathrm{MHz}$ radio AGN ($>3\sigma$ above the $L_{144}$--$\mathrm{SFR}$ relation within a $5\arcsec$ match radius; $87$ unique additions out of $245$ in the primary selection) yields $386$ unique AGN.[^raw]
- **AGN loci in the $\mathrm{SFR}$--$M_\star$ plane:** High-excitation radio galaxies (HERGs, median $\log(M_\star/M_\odot) = 10.84$, $\Delta\log\mathrm{SFR} = +0.18\,\mathrm{dex}$), broad-line AGN ($10.96$, $+0.07\,\mathrm{dex}$), and X-ray AGN ($10.90$, $-0.01\,\mathrm{dex}$) lie on or above the main sequence, whereas optical ($10.89$, $-0.36\,\mathrm{dex}$), MIR ($10.55$, $-0.36\,\mathrm{dex}$), LERGs ($11.47$, $-1.16\,\mathrm{dex}$), and LoFAR AGN ($11.29$, $-1.38\,\mathrm{dex}$) reside progressively further into the quenched regime.[^raw]
- **Halo gas depletion vs. over-quenching trade-off:** [eROSITA](../entities/erosita.md) and kSZ observations indicate galaxy groups ($M_{\mathrm{h}} \approx 10^{12}\text{--}10^{14}\,M_\odot$) retain only $\approx (20\text{--}40)\%$ of the cosmic baryon fraction within $R_{200}$ and suppress the matter power spectrum by $\approx 10 \pm 2\%$ at $k = 1\,h\,\mathrm{Mpc^{-1}}$ over $13 < \log_{10}(M_{500}/M_\odot) < 14$.[^raw]
- **Simulation comparison:** [Magneticum](../entities/magneticum.md) (Box2/Box4) matches [eROSITA](../entities/erosita.md) $f_{\mathrm{gas}}$--$M_{\mathrm{h}}$ but produces severe over-quenching ($\mathrm{RS} > 93\%$) and $60\text{--}80\%$ quenched satellites at $M_{\mathrm{h}} \ge 10^{12.5}\,M_\odot$; **SIMBA** (`entities/simba`, candidate) gives an intermediate $f_{\mathrm{gas}}$ match but quenches prematurely at $M_\star < 10^{10.5}\,M_\odot$ (satellite RS rising from $\sim 0.7$ at $\log(M_\star/M_\odot) \approx 10.25$ toward unity, and $60\text{--}80\%$ RS for $M_{\mathrm{h}} \ge 10^{12.5}\,M_\odot$) and underpredicts the median SHMR; [IllustrisTNG100](../entities/illustristng.md) matches the MS slope, the $28\%$ GV fraction, and SHMR, with MS satellites declining from $80\text{--}40\%$ at $M_{\mathrm{h}} < 10^{13}\,M_\odot$ to $20\%$ in clusters, but overpredicts hot gas in groups and poor clusters.[^raw]
- **AGN triggering mismatch:** Observations exhibit a vertical accretion-rate gradient along the SFR axis (cold-gas/SFR-driven), whereas [Magneticum](../entities/magneticum.md), **SIMBA** (`entities/simba`, candidate), and [IllustrisTNG100](../entities/illustristng.md) all produce a horizontal gradient tied to stellar mass.[^raw]

## Key Equations & Formalism

- **Stellar-to-halo mass ratio (SHMR) for central galaxies:**
  $$\mathrm{SHMR} \equiv \frac{M_{\mathrm{cent}}}{M_{\mathrm{h}}} \quad \text{as a function of } M_{\mathrm{h}}$$
  where $M_{\mathrm{cent}}$ is the central galaxy stellar mass (plotted as $M_\star/M_{\mathrm{h}}$) and $M_{\mathrm{h}}$ is the host dark matter halo mass, peaking near $M_{\mathrm{h}} \approx 10^{12}\text{--}10^{12.5}\,M_\odot$ before declining in the AGN-feedback-dominated group and cluster regime.[^raw]
- **Main-sequence offset defining galaxy evolutionary loci:**
  $$\Delta\log(\mathrm{SFR}) = \log(\mathrm{SFR}) - \log(\mathrm{SFR}_{\mathrm{MS}}(M_\star))$$
  measured relative to the Popesso et al. (2019) main-sequence relation with $\pm 0.3\,\mathrm{dex}$ intrinsic scatter, separating starburst (SB), main-sequence (MS), green-valley (GV), and red-sequence (RS) galaxies.[^raw]
- **Virial overdensity radius $R_{200}$ for baryon retention:**
  $$\bar{\rho}(< R_{200}) = 200\,\rho_{\mathrm{crit}}(z)$$
  defining the radius $R_{200}$ enclosing a mean density $200$ times the critical density of the Universe, within which galaxy groups retain $\approx (20\text{--}40)\%$ of their expected cosmic baryons.[^raw]
- **Adopted cosmological baseline (flat $\Lambda$CDM):**
  $$H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}, \quad \Omega_{\rm m} = 0.3, \quad \Omega_\Lambda = 0.7$$
  with all stellar masses and star formation rates rescaled to a Chabrier (2003) initial mass function.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\star$ | Galaxy stellar mass | $M_\odot$, Chabrier (2003) IMF |
| $M_{\mathrm{h}}$ | Host dark matter halo mass | $M_\odot$ |
| $M_{\mathrm{cent}}$ | Central galaxy stellar mass | $M_\odot$ |
| $M_{500}$ | Halo mass within $R_{500}$ | $M_\odot$ |
| $R_{200}$ | Radius enclosing $200\,\rho_{\mathrm{crit}}$ | physical or comoving length |
| $R_e$ | Galaxy effective radius | angular or physical length |
| $f_{\mathrm{gas}}$ | Hot gas mass fraction | dimensionless |
| $\mathrm{SFR}$ | Star formation rate | $M_\odot\,\mathrm{yr}^{-1}$ |
| $\Delta\log\mathrm{SFR}$ | Offset from star-forming main sequence | $\mathrm{dex}$ |
| $\mathrm{sSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_\star$) | $\mathrm{yr}^{-1}$ |
| $\Sigma_\star$ | Stellar mass surface density | $M_\odot\,\mathrm{area}^{-1}$ |
| $L_{144}$ | Radio luminosity at $144\,\mathrm{MHz}$ | $\mathrm{W\,Hz^{-1}}$ |

## Data, Mocks & Tools Used

- **MaNGA** (`entities/manga`, candidate) DR17 and **Pipe3D** (`entities/pipe3d`, candidate) — primary low-redshift ($z < 0.085$, $M_\star > 10^{10}\,M_\odot$) IFU galaxy sample of $6{,}709$ galaxies, providing stellar masses, SFRs, and optical AGN candidates ($S_{\rm AGN}$).[^raw]
- [SDSS](../entities/sdss.md) — host survey (SDSS-IV) for MaNGA, Yang et al. (2007) group catalogue ($\sim 470{,}000$ groups) for central/satellite classification and $M_{\mathrm{h}}$, and completeness validation.[^raw]
- **LoTSS DR2** (`entities/lotss-dr2`, candidate) — $144\,\mathrm{MHz}$ LOFAR radio survey cross-matched within $5\arcsec$ to identify low-luminosity radio AGN.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray stacking measurements of the $f_{\mathrm{gas}}$--$M_{\mathrm{h}}$ relation used as the hot-gas benchmark.[^raw]
- [Magneticum](../entities/magneticum.md) — Box2 (medium-resolution) and Box4 (high-resolution) cosmological hydrodynamical simulations with efficient thermal AGN feedback.[^raw]
- [IllustrisTNG100](../entities/illustristng.md) — cosmological hydrodynamical simulation with dual-mode thermal and kinetic AGN feedback.[^raw]
- **SIMBA** (`entities/simba`, candidate) — cosmological hydrodynamical simulation with jet-driven and X-ray AGN feedback.[^raw]

## Entities Mentioned

- [Magneticum](../entities/magneticum.md) — hydrodynamical simulation suite matching eROSITA $f_{\mathrm{gas}}$--$M_{\mathrm{h}}$ but over-quenching galaxies
- [IllustrisTNG](../entities/illustristng.md) — hydrodynamical simulation suite matching MS/GV demographics but overpredicting group hot gas
- **SIMBA** (`entities/simba`, candidate) — hydrodynamical simulation suite with jet feedback, intermediate $f_{\mathrm{gas}}$, and premature quenching
- **MaNGA** (`entities/manga`, candidate) — SDSS-IV IFU survey providing the $6{,}709$-galaxy local benchmark
- [SDSS](../entities/sdss.md) — spectroscopic survey underlying the Yang et al. (2007) group catalogue and demographic checks
- [eROSITA](../entities/erosita.md) — X-ray survey providing volume-limited $f_{\mathrm{gas}}$--$M_{\mathrm{h}}$ constraints
- **Pipe3D** (`entities/pipe3d`, candidate) — value-added IFU spectral-fitting catalogue for MaNGA DR17
- **LoTSS DR2** (`entities/lotss-dr2`, candidate) — $144\,\mathrm{MHz}$ radio continuum survey used to select low-luminosity radio AGN
- [FLAMINGO](../entities/flamingo.md) — simulation suite (fiducial and $f_{\mathrm{gas}}-8\sigma$ runs) planned for companion Paper II

## Concepts Covered

- **AGN Feedback** (`concepts/agn-feedback`, candidate) — central physical mechanism regulating quenching and hot-gas expulsion in massive halos
- **Hot Gas Mass Fraction** (`concepts/hot-gas-mass-fraction`, candidate) — $f_{\mathrm{gas}}$--$M_{\mathrm{h}}$ relation in galaxy groups and clusters from X-ray and kSZ observations
- **Stellar-to-Halo Mass Relation** (`concepts/stellar-to-halo-mass-relation`, candidate) — $M_{\mathrm{cent}}/M_{\mathrm{h}}$ vs. $M_{\mathrm{h}}$ diagnostic of baryon-to-star conversion efficiency
- **Star-Forming Main Sequence** (`concepts/star-forming-main-sequence`, candidate) — $\mathrm{SFR}$--$M_\star$ reference plane separating SB, MS, GV, and RS populations
- **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) — central and satellite suppression of star formation across stellar and halo mass
- **Kinetic Sunyaev-Zel'dovich Effect** (`concepts/kinetic-sunyaev-zeldovich-effect`, candidate) — probe of extended halo gas profiles and matter power spectrum suppression

## Limitations & Caveats

- The sample is restricted to $M_\star > 10^{10}\,M_\odot$ and $z < 0.085$, which focuses on the AGN-feedback-dominated regime while limiting **MaNGA** (`entities/manga`, candidate) volume for the most massive brightest cluster galaxies (BCGs).[^raw]
- Approximately $30\%$ of central galaxies lack direct group-catalogue halo mass estimates (primarily isolated systems or those without members brighter than $M_R = -19.5\,\mathrm{mag}$) and instead rely on semi-empirical SHMRs; scatter in the observed SHMR may reflect group-catalogue $M_{\mathrm{h}}$ uncertainties.[^raw]
- Simulated SFRs are instantaneous values from actively star-forming gas elements, whereas **Pipe3D** (`entities/pipe3d`, candidate) observational SFRs are averaged over $10$, $32$, and $100\,\mathrm{Myr}$ SSP timescales.[^raw]
- Radio AGN completeness from **LoTSS DR2** (`entities/lotss-dr2`, candidate) is restricted to the $\sim 5{,}500$ **MaNGA** (`entities/manga`, candidate) galaxies within the LoTSS footprint and $z < 0.1$ to limit star-formation contamination.[^raw]

## Key Figures

- `AGN_revised_March16.pdf` — Multi-wavelength AGN populations (optical, LoFAR, HERG, LERG, MIR, broad-line, hard X-ray) in the $\mathrm{SFR}$--$M_\star$ plane relative to the Popesso et al. (2019) main sequence and $\pm 0.3\,\mathrm{dex}$ scatter.[^raw]
- `AGN_sims_with_simba.pdf` — Simulated AGN distributions across the $\mathrm{SFR}$--$M_\star$ plane including **SIMBA** (`entities/simba`, candidate).[^raw]
- `CENT_SAT_with_SDSS_ChabrierIMF_errors.pdf` — Central and satellite galaxy fractions versus stellar mass in **MaNGA** (`entities/manga`, candidate), [SDSS](../entities/sdss.md), [Magneticum](../entities/magneticum.md) (Box4 and Box2), [IllustrisTNG100](../entities/illustristng.md), and **SIMBA** (`entities/simba`, candidate).[^raw]
- `Cent_frac_MaNGA.pdf` — Central galaxy fraction across the **MaNGA** (`entities/manga`, candidate) sample.[^raw]
- `MS_cent_sat_manga_sims.pdf` — Main-sequence central and satellite galaxy distributions comparing **MaNGA** (`entities/manga`, candidate) and the simulations.[^raw]
- `Radio_AGN_March.png` — Radio AGN selection in the $L_{144}$--$\mathrm{SFR}$ plane using **LoTSS DR2** (`entities/lotss-dr2`, candidate).[^raw]
- `SHMR_the_revised-1.pdf` — Stellar-to-halo mass relation ($M_\star/M_{\mathrm{h}}$ vs. $M_{\mathrm{h}}$) color-coded by $\log(\mathrm{sSFR})$ for **MaNGA** (`entities/manga`, candidate), [Magneticum](../entities/magneticum.md) Box2 and Box4, **SIMBA** (`entities/simba`, candidate), and [IllustrisTNG100](../entities/illustristng.md) against semi-empirical models.[^raw]
- `fgas-Mh.png` — Hot gas mass fraction ($f_{\mathrm{gas}}$--$M_{\mathrm{h}}$) comparison across [eROSITA](../entities/erosita.md), kSZ constraints, and the three simulation suites.[^raw]
- `revised_combined_SFR_residuals_4panel.pdf` — Four-panel comparison of $\mathrm{SFR}$ residuals relative to the main sequence.[^raw]
- `sSFR_plot.pdf` — Specific star formation rate ($\mathrm{sSFR}$) distributions across observations and simulations.[^raw]
- `satelllites.pdf` — Satellite galaxy fractions in the SB, MS, GV, and RS loci as a function of halo mass $M_{\mathrm{h}}$ for **MaNGA** (`entities/manga`, candidate) and the simulations.[^raw]

[^raw]: Mazengo, D. T. (2026). "What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba." 2026A&A...713A.292M.
