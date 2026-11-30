---
type: Source
title: "Constraining Gas Mass Fractions in Galaxy Groups and Clusters with the First CHIME/FRB Outrigger"
description: "Uses three localized FRBs from the first CHIME/FRB Outrigger sample whose sightlines intersect galaxy groups and clusters to test ICM/IGrM electron density models and constrain group-scale gas mass fractions."
tags: ["cluster-astrophysics", "fast-radio-bursts", "intragroup-medium"]
aliases: ["2026ApJ..1003....5L", "2509.07097"]
bibcode: "2026ApJ..1003....5L"
arxiv: "2509.07097"
doi: "10.48550/arXiv.2509.07097"
year: 2026
first_author: "Lanman, Adam E."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:22:36Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026ApJ..1003....5L"
sources:
  - id: "raw"
    resource: "../../raw/2026ApJ..1003....5L"
    title: "Constraining Gas Mass Fractions in Galaxy Groups and Clusters with the First CHIME/FRB Outrigger"
    author: "human:lanman"
    last_modified: "2026-01-01T00:00:00Z"
---

# Lanman (2026): Constraining Gas Mass Fractions in Galaxy Groups and Clusters with the First CHIME/FRB Outrigger

## Summary
Localized fast radio bursts (FRBs) provide a temperature-independent measure of ionized baryons through their dispersion measures (DMs), making them well suited to probing the diffuse intragroup medium (IGrM) and intracluster medium (ICM) where X-ray emission and the thermal Sunyaev-Zeldovich (tSZ) effect become faint.[^raw] This paper analyzes three FRBs from the first CHIME/FRB Outrigger (KKO) "golden sample" whose host galaxies (selected with PATH probability $> 90\%$) lie within or behind galaxy clusters and groups: FRB 20231206A (in the infall region of Abell 576), FRB 20230203A (embedded in Abell 924), and FRB 20230703A (intersecting three low-mass galaxy groups).[^raw]

For each sightline, the authors estimate the foreground ICM/IGrM DM contribution using three electron-density models—a Modified Navarro-Frenk-White (mNFW) profile and two profiles derived from the empirical Universal Pressure Profile (UPP, one isothermal and one with a cool-core temperature profile)—while propagating halo mass uncertainties, mass-concentration conversions (using Magneticum, IllustrisTNG, and EAGLE relations), and line-of-sight host depth via Monte Carlo sampling.[^raw] Comparing these predictions against the extragalactic DM budget yields upper limits on the gas mass fraction $f_g(R)$ for the group-scale halos along FRB 20230703A, which are compared against eROSITA and earlier X-ray $M$--$f_g$ relations.[^raw]

## Key Claims & Measurements
- **FRB 20231206A** (`2MASX J07294645+5615122`, $z = 0.0659$, $\mathrm{DM}_{\rm obs} = 457.75~\mathrm{pc\,cm^{-3}}$, $\mathrm{DM}_{\rm MW} = 90.46~\mathrm{pc\,cm^{-3}}$) lies in the infall region of Abell 576 ($z = 0.0382$); the estimated cluster DM contribution is negligible, indicating that most of its extragalactic DM originates in the host galaxy (with a mean cosmic DM of $61~\mathrm{pc\,cm^{-3}}$).[^raw]
- **FRB 20230203A** (`DES J100659.60+354345.3`, $z = 0.1464$, $\mathrm{DM}_{\rm obs} = 417.3~\mathrm{pc\,cm^{-3}}$, $\mathrm{DM}_{\rm MW} = 65.64~\mathrm{pc\,cm^{-3}}$) is embedded in Abell 924 ($z = 0.1430$); its modeled ICM DM contributions agree with the observed excess DM (mean cosmic DM of $138~\mathrm{pc\,cm^{-3}}$).[^raw]
- **FRB 20230703A** (`SDSS J121829.47+484330.0`, $z = 0.1184$, $\mathrm{DM}_{\rm obs} = 290.74~\mathrm{pc\,cm^{-3}}$, $\mathrm{DM}_{\rm MW} = 57.44~\mathrm{pc\,cm^{-3}}$) is hosted by a member of group WH24-J1218 ($z = 0.1183$) and lies behind NSCS-J1218 ($z = 0.0448$, in supercluster MSCC310) and TullyN08 ($z = 0.0024$).[^raw]
- Integrating the foreground halos of FRB 20230703A out to the virial radius $R_v$ exceeds the available DM budget—driven primarily by NSCS-J1218 (predicted mNFW DM of $294~\mathrm{pc\,cm^{-3}}$, compared to $277~\mathrm{pc\,cm^{-3}}$ from five individual member galaxies in the Local Volume Sample).[^raw]
- Upper limits on $f_g(R)$ from FRB 20230703A are consistent with recent eROSITA results at $R_{500}$ while firmly ruling out the higher X-ray-based range of Eckert et al. (2021) (especially when including a cosmic $\mathrm{DM}_{\rm IGM} \approx 111~\mathrm{pc\,cm^{-3}}$ with $f_d \approx 0.93$), and show mild tension with eROSITA at $R_{200}$ under the UPP models.[^raw]
- Un-normalized UPP models predict empirical gas fractions of $\sim 0.45$--$0.55$ at $10^{13}~M_\odot$, which are ruled out by the FRB 20230703A upper limits, confirming that group-mass halos deviate from massive-cluster scaling relations.[^raw]
- Integrating a halo mass function with the CHIME/FRB redshift detection rate predicts that $\sim 40\%$ of all CHIME/FRB detections will intersect halos with $M \ge 10^{13}~M_\odot$.[^raw]

## Key Equations & Formalism
- **Halo gas mass fraction**:
  $$f_g(r) = \frac{M_g(r)}{f_B M(r)}$$
  where $M_g(r)$ is the ionized gas mass within radius $r$, $M(r)$ is the total halo mass within $r$, and $f_B = \Omega_b / \Omega_m$ is the cosmic baryon fraction (with Planck 2018 values $H_0 = 67.66~\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_m = 0.30966$, $\Omega_b = 0.04897$).[^raw]
- **Closure-radius normalization**:
  $$f_g(R_{\max}) = \frac{M_g(R_{\max})}{f_B M(R_{\max})} = 1$$
  where each outer integration boundary $R_{\max}$ (e.g., $R_{500}$, $R_{200}$, or $R_v$) is treated as the closure radius when normalizing density profiles to compute conservative upper limits on $f_g$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $f_g(r)$ | Gas mass fraction within radius $r$ relative to $f_B$ | dimensionless |
| $f_{g,500}$, $f_{g,200}$ | Gas mass fraction within $R_{500}$ and $R_{200}$ | dimensionless |
| $f_B$ | Cosmic baryon fraction ($\Omega_b / \Omega_m$) | dimensionless |
| $M_g(r)$ | Ionized gas mass enclosed within radius $r$ | $M_\odot$ |
| $M(r)$ | Total halo mass enclosed within radius $r$ | $M_\odot$ |
| $R_{500}$, $R_{200}$, $R_v$ | Overdensity / virial radii ($R_{500} < R_{200} < R_v$) | Mpc |
| $R_{\max}$ | Outer integration / closure radius | Mpc |
| $\mathrm{DM}_{\rm obs}$ | Total observed FRB dispersion measure | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM}_{\rm MW}$ | Milky Way ISM (NE2001) + halo (YT20) DM | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM}_{\rm ICM}$ | Intracluster / intragroup medium DM contribution | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM}_{\rm IGM}$ | Intergalactic medium DM contribution | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM}_{\rm host}$ | Host galaxy DM contribution | $\mathrm{pc\,cm^{-3}}$ |
| $c_{500}$ | Halo concentration in the $500\rho_c$ convention | dimensionless |
| $z$ | Redshift | dimensionless |

## Data, Mocks & Tools Used
- **CHIME/FRB Outrigger (KKO)** (`entities/chime-frb`, candidate) — provided localized FRB positions and DMs for the three golden-sample sightlines.[^raw]
- [DECaLS](../entities/decals.md) — DR9 optical imaging used for PATH host-galaxy association.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — PS1 optical imaging used for PATH host-galaxy association.[^raw]
- **Lick Observatory (Shane), Keck 2 (DEIMOS), and Gemini North (GMOS)** (`entities/optical-spectroscopy`, candidate) — follow-up host galaxy spectroscopy.[^raw]
- **DSS2** (`entities/dss2`, candidate) — background optical imaging for cluster/group field visualization.[^raw]
- [Magneticum](../entities/magneticum.md), [IllustrisTNG](../entities/illustristng.md), and [EAGLE](../entities/eagle.md) — source of mass-concentration relations for overdensity conversions and Monte Carlo sampling.[^raw]
- [Astropy](../entities/astropy.md) — cosmological calculations using [Planck](../entities/planck.md) 2018 parameters, alongside Astroquery, NumPy, SciPy, and Matplotlib.[^raw]

## Entities Mentioned
- **CHIME/FRB Outrigger (KKO)** (`entities/chime-frb`, candidate) — FRB localization instrument and golden-sample source.[^raw]
- [eROSITA](../entities/erosita.md) — stacked X-ray group/cluster $f_{g,500}$ and $f_{g,200}$ measurements (Popesso et al. 2024) used as the primary observational benchmark.[^raw]
- [Planck](../entities/planck.md) — 2018 cosmological parameters adopted throughout.[^raw]
- [DECaLS](../entities/decals.md) and [Pan-STARRS](../entities/pan-starrs.md) — imaging surveys for host-galaxy identification.[^raw]
- [SDSS](../entities/sdss.md) and [DES](../entities/des.md) — host galaxy catalog cross-identifications (`SDSS J121829.47+484330.0`, `DES J100659.60+354345.3`).[^raw]
- [Magneticum](../entities/magneticum.md), [IllustrisTNG](../entities/illustristng.md), [EAGLE](../entities/eagle.md), and [SIMBA](../entities/simba.md) — hydrodynamical simulations providing mass-concentration relations and mNFW baryon-profile benchmarks.[^raw]
- [Astropy](../entities/astropy.md) — cosmology and analysis software.[^raw]

## Concepts Covered
- **Fast Radio Burst Dispersion Measure** (`concepts/frb-dispersion-measure`, candidate) — temperature-independent column density of free electrons used to budget baryons along cluster/group sightlines.[^raw]
- **Gas Mass Fraction** (`concepts/gas-mass-fraction`, candidate) — $f_g(r) = M_g(r) / [f_B M(r)]$, constrained at $R_{500}$, $R_{200}$, and $R_v$ for group-scale halos.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and stellar feedback depleting gas fractions in $10^{13}$--$10^{14}~M_\odot$ halos relative to massive clusters.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) and **Modified NFW Profile** (`concepts/modified-nfw-profile`, candidate) — dark-matter profile for host depth sampling and radial baryon distribution modeling.[^raw]
- **Universal Pressure Profile** (`concepts/universal-pressure-profile`, candidate) — empirical X-ray/SZ pressure profile (Arnaud et al. 2010) paired with isothermal and cool-core temperature profiles.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — used to convert between $R_{500}$, $R_{200}$, and $R_v$ conventions and evaluate mNFW profiles.[^raw]
- [Sunyaev-Zeldovich Effect](../concepts/sunyaev-zeldovich-effect.md) — complementary probe of hot ICM gas, undetected in the low-mass groups along FRB 20230703A.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — integrated with CHIME/FRB redshift rates to forecast the fraction of FRBs intersecting $\ge 10^{13}~M_\odot$ halos.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — expected to strip CGMs of cluster-member host galaxies, reducing $\mathrm{DM}_{\rm host}$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — cosmological context of cluster baryon fractions and $\Omega_m$, $\sigma_8$ constraints.[^raw]

## Limitations & Caveats
- The UPP models were calibrated on X-ray/SZ observations of massive clusters ($> 10^{14}~M_\odot$) within $r < R_{500}$, which is extrapolated here to lower-mass groups (FRB 20230703A) and larger impact parameters (FRB 20231206A).[^raw]
- Spherically symmetric, equilibrium ICM models are applied to systems with known structure or anisotropy, including dynamically disturbed Abell 924 and the MSCC310 supercluster/filament along FRB 20230703A.[^raw]
- Solid upper-limit curves conservatively omit $\mathrm{DM}_{\rm IGM}$, large-scale structure filaments, and $\mathrm{DM}_{\rm host}$; including a cosmic $\mathrm{DM}_{\rm IGM}$ makes the limits tighter, though host and filament uncertainties remain unmodeled.[^raw]
- Embedded cluster hosts have uncertain line-of-sight depths and peculiar velocities, producing bimodal $\mathrm{DM}_{\rm ICM}$ distributions when marginalized over an NFW galaxy-position prior.[^raw]
- Halo mass uncertainties dominate over concentration-relation uncertainties across Magneticum, IllustrisTNG, and EAGLE.[^raw]

## Key Figures
- `field_b0.png` — DSS2 field of FRB 20231206A showing member galaxies and the $R_{500}$ virial radius of Abell 576.[^raw]
- `field_b1.png` — DSS2 field of FRB 20230703A showing member galaxies and $R_{500}$ radii for NSCS-J1218 and WH24-J1218 (omitting nearby TullyN08).[^raw]
- `field_b2.png` — DSS2 field of FRB 20230203A showing Abell 924 member galaxies, optical $R_{500}$ radius, and X-ray center.[^raw]
- `fhot_lims_magneticum_range.png` — Conservative upper limits on $f_g(R_{\max})$ for FRB 20230703A using Magneticum concentrations, compared with Popesso et al. (2024) and Eckert et al. (2021), with and without $\mathrm{DM}_{\rm IGM} \approx 111~\mathrm{pc\,cm^{-3}}$.[^raw]
- `mass_ratios.png` — Ratio of enclosed gas mass to total mass $M_g(R)/M(R)$ as a function of $R_{\max}$ for UPP and mNFW models.[^raw]
- `upp_fg_z.png` — Empirical gas mass fraction predicted by un-normalized UPP models as a function of halo mass and redshift.[^raw]
- `0703A_tempel_filaments.png` — Slice through the MSCC310 supercluster and galaxy filaments along the FRB 20230703A sightline.[^raw]
- `b1_magneticum_hists.png` — Monte Carlo DM distribution histograms for FRB 20230703A using Magneticum concentrations.[^raw]
- `b2_magneticum_hists.png` — Monte Carlo DM distribution histograms for FRB 20230203A using Magneticum concentrations.[^raw]
- `compare.png` — Model comparison plot across ICM/IGrM profiles.[^raw]
- `coord_diag.png` — Coordinate / sightline geometry diagnostic diagram.[^raw]

[^raw]: Lanman, Adam E. (2026). "Constraining Gas Mass Fractions in Galaxy Groups and Clusters with the First CHIME/FRB Outrigger." 2026ApJ..1003....5L.
