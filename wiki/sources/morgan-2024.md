---
type: Source
title: "A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment"
description: "Uses VESTIGE H-alpha and NGVS optical imaging to measure star-forming disk edges down to stellar masses of 10^7 M_sun across Virgo, finding ubiquitous disk truncations beyond the virial radius consistent with early starvation followed by rapid ram-pressure stripping."
tags: ["galaxy-evolution", "virgo-cluster", "star-formation"]
aliases: ["2024A&A...691A..20M", "2409.08339"]
bibcode: "2024A&A...691A..20M"
arxiv: "2409.08339"
doi: "10.48550/arXiv.2409.08339"
year: 2024
first_author: "Morgan, C. R."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:20:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...691A..20M"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...691A..20M"
    title: "A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment"
    author: "human:morgan"
    last_modified: "2024-01-01T00:00:00Z"
---

# Morgan (2024): A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment

## Summary

This paper investigates the prevalence and spatial distribution of truncated star-forming disks across the Virgo cluster down to $M_* \simeq 10^7~\mathrm{M}_\odot$, combining deep, high-resolution narrow-band $\mathrm{H}\alpha + [\mathrm{N\,\textsc{ii}}]$ imaging from the **Virgo Environmental Survey Tracing Ionised Gas Emission** (`entities/vestige`, candidate) with optical $g$-band imaging from the **Next Generation Virgo Survey** (`entities/ngvs`, candidate).[^raw] Adopting a physically motivated disk-edge definition inspired by Chamba et al. (2022), the authors construct radial specific star formation rate (sSFR) profiles using `autoprof` (`entities/autoprof`, candidate) and identify the star-forming disk edge $R_{\mathrm{sSFR}}$ from the derivative turn-off of the sSFR profile, comparing it to the expected normal disk size $R_{\mathrm{norm}}$ for isolated counterparts.[^raw]

Truncated star-forming disks ($R_{\mathrm{sSFR}} / R_{\mathrm{norm}} < 1$) are found to be nearly ubiquitous across the entire Virgo cluster footprint, including regions beyond the virial radius ($R_{200} = 0.974~\mathrm{Mpc}$) and in surrounding infalling substructures such as the W and W$'$ Clouds.[^raw] Moderate disk truncations are more common at lower stellar masses, higher $\mathrm{H\,\textsc{i}}$ deficiencies, and for galaxies that have moved off the star-forming main sequence (SFMS), although substantial scatter exists.[^raw]

Because the intra-cluster medium (ICM) density is too low beyond $R_{200}$ for [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) (RPS) alone to explain the large population of truncated first-infall galaxies, the authors propose a `slow-then-rapid` (or `delayed-then-rapid`) quenching sequence.[^raw] Using a toy model of **galaxy starvation** (`concepts/galaxy-starvation`, candidate) combined with a gas surface density threshold for star formation, they show that starvation starting at $2R_{200}$ can shrink the star-forming disk by a factor of $\sim 2$ within $1\text{--}2~\mathrm{Gyr}$ while reducing the integrated SFR by only $\sim 10\%$, before RPS becomes dominant around $\sim 0.5 R_{200}$ and rapidly removes the remaining $\mathrm{H\,\textsc{i}}$ gas on a $\sim 150~\mathrm{Myr}$ timescale.[^raw]

## Key Claims & Measurements

- **Survey depth and resolution:** VESTIGE covers a $104~\mathrm{deg}^2$ footprint (76% complete at the time of writing) at a distance of $16.5~\mathrm{Mpc}$ ($1'' = 80~\mathrm{pc}$) with seeing $\mathrm{FWHM} = 0.76'' \pm 0.07''$, reaching $5\sigma$ point-source sensitivity $f(\mathrm{H}\alpha) \simeq 4 \times 10^{-17}~\mathrm{erg~s^{-1}~cm^{-2}}$ and $1\sigma$ extended-source surface brightness $\Sigma(\mathrm{H}\alpha) \simeq 2 \times 10^{-18}~\mathrm{erg~s^{-1}~cm^{-2}~arcsec^{-2}}$ (smoothed to $\sim 3''$) in 2-hour narrow-band MP9603 exposures ($\lambda_c = 6591~\mathrm{\AA}$, $\Delta\lambda = 106~\mathrm{\AA}$).[^raw]
- **Adopted Virgo cluster parameters:** The main cluster (Cluster A) is modelled with an X-ray-derived [NFW Profile](../concepts/nfw-profile.md) having $R_{200} = 0.974~\mathrm{Mpc}$ and $M_{200} = 1.05 \times 10^{14}~\mathrm{M}_\odot$, within a flat $\Lambda$CDM cosmology ($H_0 = 70~\mathrm{km~s^{-1}~Mpc^{-1}}$, $\Omega_m = 0.3$).[^raw]
- **Galaxy sample identification:** $\mathrm{H}\alpha$-emitting Virgo members are drawn from 307 counterparts in the **Virgo Cluster Catalogue** (`entities/vcc`, candidate), 37 additional **ALFALFA** (`entities/alfalfa`, candidate) $\mathrm{H\,\textsc{i}}$ detections, 31 NGVS scaling-relation members, 4 bright galaxies outside the VCC/NGVS footprint, and 5 newly identified compact line-emitting dwarfs.[^raw]
- **Ubiquity of truncated disks:** Disk truncations ($R_{\mathrm{sSFR}} / R_{\mathrm{norm}} < 1$) are observed across the entire Virgo cluster footprint down to $M_* > 10^7~\mathrm{M}_\odot$, including outside $R_{200}$ in the W and W$'$ Cloud substructures; however, minor truncations ($R_{\mathrm{sSFR}} / R_{\mathrm{norm}} > 0.8$) are treated cautiously due to the lack of a control sample and their presence among gas-normal SFMS galaxies.[^raw]
- **Sample selection caveat near cluster centre:** Because the analysis requires detectable $\mathrm{H}\alpha$ emission to measure $R_{\mathrm{sSFR}}$, completely quenched galaxies are excluded; comparison with NGVS galaxy densities confirms that the quenched fraction rises steeply toward the cluster centre.[^raw]
- **Starvation + RPS model timescales:** For a $M_* = 10^{9.5}~\mathrm{M}_\odot$ galaxy falling radially from $2R_{200}$, starvation alone shrinks the star-forming disk by a factor of $\sim 2$ during the $\sim 1.3~\mathrm{Gyr}$ infall to $R_{200}$, while integrated SFR drops by only $\sim 10\%$ ($\sim 0.07~\mathrm{M}_\odot~\mathrm{yr}^{-1}$) over $\sim 1.8~\mathrm{Gyr}$, keeping the galaxy on the SFMS.[^raw]
- **Rapid RPS phase:** In the radial-infall model, RPS becomes the dominant quenching mechanism at $t \sim 1.8~\mathrm{Gyr}$ ($\sim 0.5 R_{200}$) and strips the remaining $\mathrm{H\,\textsc{i}}$ gas within $\sim 150~\mathrm{Myr}$ (until $t \sim 1.95~\mathrm{Gyr}$, at which point $R_{\mathrm{trunc}} = 3.1~\mathrm{kpc}$ and $\mathrm{H}_2$ dominates the inner gas profile).[^raw]

## Key Equations & Formalism

*(Note: The detailed mathematical derivation of the sSFR profile turn-off and the gas-consumption toy model are contained in the middle sections of the source manuscript, which are truncated in the available raw text excerpt; only relations and thresholds explicitly stated in the provided text are recorded below.)*[^raw]

- **Disk truncation criterion:**
  $$\frac{R_{\mathrm{sSFR}}}{R_{\mathrm{norm}}} < 1$$
  where $R_{\mathrm{sSFR}}$ is the star-forming disk edge measured from the derivative turn-off of the radial sSFR profile, and $R_{\mathrm{norm}}$ is the expected disk size of an isolated counterpart; values $R_{\mathrm{sSFR}}/R_{\mathrm{norm}} > 0.8$ are flagged as minor truncations requiring caution.[^raw]
- **$\mathrm{H\,\textsc{i}}$-deficiency threshold:**
  $$\mathrm{HI\text{-}def} > 0.4$$
  marking the threshold above which a galaxy is classified as $\mathrm{H\,\textsc{i}}$-deficient in the evolutionary comparison of starvation and RPS.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_*$ | Galaxy stellar mass | $\mathrm{M}_\odot$ |
| $R_{\mathrm{sSFR}}$ | Star-forming disk edge radius from the sSFR profile turn-off | $\mathrm{kpc}$ |
| $R_{\mathrm{norm}}$ | Expected normal disk size for an isolated field counterpart | $\mathrm{kpc}$ |
| $R_{\mathrm{trunc}}$ | Truncated star-forming disk radius in the evolutionary model | $\mathrm{kpc}$ |
| $R_{200}$ | Cluster virial radius ($0.974~\mathrm{Mpc}$ adopted for Virgo) | $\mathrm{Mpc}$ |
| $M_{200}$ | Cluster virial mass ($1.05 \times 10^{14}~\mathrm{M}_\odot$ adopted for Virgo) | $\mathrm{M}_\odot$ |
| $\Sigma(\mathrm{H}\alpha)$ | $\mathrm{H}\alpha$ surface brightness | $\mathrm{erg~s^{-1}~cm^{-2}~arcsec^{-2}}$ |
| $f(\mathrm{H}\alpha)$ | $\mathrm{H}\alpha$ point-source flux | $\mathrm{erg~s^{-1}~cm^{-2}}$ |
| $v_{\mathrm{hel}}$ | Heliocentric radial velocity | $\mathrm{km~s^{-1}}$ |
| $\lambda_c, \Delta\lambda$ | Narrow-band filter central wavelength and bandwidth | $\mathrm{\AA}$ |
| $\mathrm{HI\text{-}def}$ | $\mathrm{H\,\textsc{i}}$ gas deficiency parameter | dimensionless |
| $H_0, \Omega_m$ | Hubble constant ($70~\mathrm{km~s^{-1}~Mpc^{-1}}$) and matter density parameter ($0.3$) | $\mathrm{km~s^{-1}~Mpc^{-1}}$, dimensionless |

## Data, Mocks & Tools Used

- **VESTIGE** (`entities/vestige`, candidate) — Blind narrow-band $\mathrm{H}\alpha + [\mathrm{N\,\textsc{ii}}]$ and broadband $r$-band imaging across $104~\mathrm{deg}^2$ of the Virgo cluster.[^raw]
- **NGVS** (`entities/ngvs`, candidate) — Optical $g$-band imaging processed with Elixir-LSB used for $g-r$ colour profiles, stellar mass surface density profiles, and quenched galaxy densities.[^raw]
- **CFHT MegaCam** (`entities/cfht-megacam`, candidate) — 40-CCD imager ($0.187''~\mathrm{pixel}^{-1}$) used for both NGVS and VESTIGE observations.[^raw]
- **Virgo Cluster Catalogue (VCC)** (`entities/vcc`, candidate) — Primary optical catalog providing 307 redshift-confirmed Virgo counterparts.[^raw]
- **ALFALFA** (`entities/alfalfa`, candidate) — Blind $\mathrm{H\,\textsc{i}}$ survey providing 37 additional Virgo member counterparts and $\mathrm{H\,\textsc{i}}$ content context.[^raw]
- **AutoProf** (`entities/autoprof`, candidate) — Surface photometry tool used to extract radial $\mathrm{H}\alpha$, $r$-band, and $g$-band surface brightness profiles.[^raw]
- [Astropy](../entities/astropy.md) — Python astronomy library used in the analysis software stack.[^raw]
- **Photutils** (`entities/photutils`, candidate), [SciPy](../entities/scipy.md), [NumPy](../entities/numpy.md), **Matplotlib** (`entities/matplotlib`, candidate), **pandas** (`entities/pandas`, candidate), [TOPCAT](../entities/topcat.md) — Analysis, plotting, and table-manipulation tools cited in software acknowledgements.[^raw]

## Entities Mentioned

- **VESTIGE** (`entities/vestige`, candidate) — Primary $\mathrm{H}\alpha$ narrow-band survey of Virgo.[^raw]
- **NGVS** (`entities/ngvs`, candidate) — Optical imaging survey of Virgo providing $g$-band data and membership scaling relations.[^raw]
- **GUViCS** (`entities/guvics`, candidate) — UV survey of the Virgo cluster referenced for quenched-fraction comparisons.[^raw]
- **GASP** (`entities/gasp`, candidate) — MUSE IFU survey of jellyfish galaxies referenced for RPS kinematics context.[^raw]
- **CFHT MegaCam** (`entities/cfht-megacam`, candidate) — Telescope/instrument used for NGVS and VESTIGE imaging.[^raw]
- **VCC** (`entities/vcc`, candidate) — Virgo Cluster Catalogue for member identification.[^raw]
- **ALFALFA** (`entities/alfalfa`, candidate) — $\mathrm{H\,\textsc{i}}$ survey used for member identification.[^raw]
- **AutoProf** (`entities/autoprof`, candidate) — Radial surface brightness profile extraction software.[^raw]
- [Astropy](../entities/astropy.md) — Core Python astronomy package used in the workflow.[^raw]

## Concepts Covered

- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Investigates environmental quenching pathways (`slow-then-rapid` / `delayed-then-rapid`) across Virgo.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Rapid outside-in gas removal dominating inside $\sim 0.5 R_{200}$ on $\sim 150~\mathrm{Myr}$ timescales.[^raw]
- **Galaxy Starvation** (`concepts/galaxy-starvation`, candidate) — Early halting of fresh gas accretion starting beyond $R_{200}$, driving moderate disk truncation over $1\text{--}2~\mathrm{Gyr}$ prior to RPS.[^raw]
- **Disk Truncation** (`concepts/disk-truncation`, candidate) — Shrinking of the star-forming disk ($R_{\mathrm{sSFR}}/R_{\mathrm{norm}} < 1$) relative to the underlying stellar disk.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Environmental trend of increasing quiescent/elliptical fractions with local density.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Referenced as evidence for the build-up of quiescent galaxies over cosmic time.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Gravitational potential profile adopted for Virgo Cluster A ($R_{200} = 0.974~\mathrm{Mpc}$, $M_{200} = 1.05 \times 10^{14}~\mathrm{M}_\odot$).[^raw]
- **Galaxy Pre-processing** (`concepts/galaxy-pre-processing`, candidate) — Starvation and environmental effects occurring in infalling substructures (W and W$'$ Clouds) before entering the main cluster virial radius.[^raw]

## Limitations & Caveats

- **Lack of an isolated control sample:** Because no matched field control sample is analysed with the exact same methodology, minor truncations ($R_{\mathrm{sSFR}} / R_{\mathrm{norm}} > 0.8$) cannot be definitively separated from normal disk-size scatter, especially given the presence of gas-normal SFMS galaxies in that regime.[^raw]
- **$\mathrm{H}\alpha$ detection bias:** The sample includes only galaxies with detectable $\mathrm{H}\alpha$ emission; completely quenched galaxies lack a measurable $R_{\mathrm{sSFR}}$ and are therefore omitted, under-representing the quenched population near the cluster core.[^raw]
- **Idealised toy model:** The starvation + RPS model assumes a simplified radial orbit starting starvation at $2R_{200}$ for a single fiducial stellar mass ($M_* = 10^{9.5}~\mathrm{M}_\odot$) and omits potential RPS stripping of molecular ($\mathrm{H}_2$) gas, which would accelerate final quenching if included.[^raw]
- **Unmodelled group pre-processing:** While truncated disks are observed in the W and W$'$ Cloud substructures, dedicated modelling of tidal interactions or group-scale RPS in these substructures is deferred to future work.[^raw]

## Key Figures

- `RPS_starve.pdf` — Evolution over time of $R_{\mathrm{sSFR}}$ (top) and $\mathrm{HI\text{-}def}$ (bottom) for a $M_* = 10^{9.5}~\mathrm{M}_\odot$ galaxy under pure starvation (blue) versus radial infall with RPS + starvation (red), relative to the $\mathrm{HI\text{-}def} = 0.4$ threshold.[^raw]
- `PPS_RPS_cands.pdf` — Projected phase-space distribution highlighting truncated disks and RPS candidates beyond the Virgo virial radius.[^raw]
- `PPS_fracs.pdf` — Projected phase-space comparison with NGVS galaxy densities showing the rising quenched fraction toward the cluster centre.[^raw]
- `MS_hidef_trunc.pdf` — Distribution of disk truncation across the star-forming main sequence and $\mathrm{H\,\textsc{i}}$-deficiency plane.[^raw]
- `ratio_mstel.pdf` — Disk truncation ratio $R_{\mathrm{sSFR}}/R_{\mathrm{norm}}$ as a function of stellar mass.[^raw]
- `ratio_ra_dec_log.pdf` — Spatial distribution of disk truncation ratios across the Virgo cluster footprint and cloud substructures.[^raw]
- `VCC1190.pdf`, `VCC465.pdf`, `VCC483_mask_for_paper.pdf`, `VCC865_prof.pdf`, `initial_profiles.pdf`, `mass_check.pdf`, `model2.pdf`, `size_mass.pdf`, `appendix_e.pdf` — Additional figure files present in the raw archive (captions reside in the truncated middle/appendix sections of the source).[^raw]

[^raw]: Morgan, C. R. (2024). "A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment." 2024A&A...691A..20M.
