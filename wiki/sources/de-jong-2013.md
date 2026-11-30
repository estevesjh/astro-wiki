---
type: Source
title: "The Kilo-Degree Survey"
description: "Survey design, scientific goals, and Astro-WISE data management architecture for the 1500-square-degree optical Kilo-Degree Survey (KiDS) on the VLT Survey Telescope."
tags: ["survey-design", "weak-lensing", "photometric-redshifts"]
aliases: ["2013ExA....35...25D", "1206.1254"]
bibcode: "2013ExA....35...25D"
arxiv: "1206.1254"
doi: "10.1007/s10686-012-9306-1"
year: 2013
first_author: "de Jong, Jelte T. A."
journal: "ExA"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:50Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013ExA....35...25D"
sources:
  - id: "raw"
    resource: "../../raw/2013ExA....35...25D"
    title: "The Kilo-Degree Survey"
    author: "human:de-jong"
    last_modified: "2013-01-01T00:00:00Z"
---

# de Jong (2013): The Kilo-Degree Survey

## Summary
The [Kilo-Degree Survey (KiDS)](../entities/kids.md) is an ESO public optical wide-field imaging survey covering 1500 square degrees ($\sim 7\%$ of the extragalactic sky) in four bands ($u$, $g$, $r$, $i$) over 3–4 years using the 268-megapixel **OmegaCAM** (`entities/omegacam`, candidate) imager on the 2.6-m **VLT Survey Telescope (VST)** (`entities/vst`, candidate) at Paranal Observatory.[^raw] Paired with the near-infrared [VIKING](../entities/viking.md) survey ($Z, Y, J, H, K$) on [VISTA](../entities/vista.md) over the same footprint, KiDS provides a 9-band multi-colour dataset designed primarily for mapping the matter distribution via [Cosmic Shear](../concepts/cosmic-shear.md) and [Photometric Redshifts](../concepts/photometric-redshifts.md).[^raw]

The survey is split into a Northern equatorial strip (KiDS-N) and a Southern strip straddling the South Galactic Pole (KiDS-S), overlapping existing spectroscopic surveys such as the [2dF Galaxy Redshift Survey](../entities/2df.md) and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md).[^raw] Queue scheduling matches the best-seeing dark time ($\mathrm{FWHM} < 0.7''$) to the $r$-band weak-lensing observations, while a repeat $g$-band pass after at least 2 years enables proper-motion measurements.[^raw]

To process, calibrate, and distribute the $\sim 15\text{ TB}$ of final imaging and 150 million expected sources across a distributed European team, KiDS operates within [Astro-WISE](../entities/astro-wise.md) as a "live archive" with full data lineage, tiered privilege levels (from private `MYDB` to `WORLD` and `VO`), and continuous time-stamped calibration control (`CalTS` and `QualityWISE`).[^raw]

## Key Claims & Measurements
- **Survey footprint and fields:** Total area of $1500\text{ sq. deg}$ across four regions: KiDS-S ($720\text{ sq. deg}$, RA $22^h00^m$–$3^h30^m$, Dec $-36^\circ$ to $-26^\circ$), KiDS-N ($712\text{ sq. deg}$, RA $10^h24^m$–$15^h52^m$, Dec $-5^\circ$ to $+4^\circ$), KiDS-N-W2 ($68\text{ sq. deg}$), and KiDS-N-D2 ($2\text{ sq. deg}$).[^raw]
- **Instrument specifications:** **OmegaCAM** (`entities/omegacam`, candidate) provides a $1^\circ \times 1^\circ$ field of view across 32 $2048\times4096$ CCDs ($16\mathrm{k}\times16\mathrm{k}$ pixels) at a pixel scale of $0.214\text{ arcsec/pixel}$.[^raw]
- **Observing depths ($5\sigma$ AB in $2''$) and seeing constraints:** $u$: $900\text{ s}$, $24.8\text{ mag}$, $\mathrm{FWHM} = 0.9''$–$1.1''$; $g$: $900\text{ s}$, $25.4\text{ mag}$, $\mathrm{FWHM} = 0.7''$–$0.9''$; $r$: $1800\text{ s}$, $25.2\text{ mag}$, $\mathrm{FWHM} < 0.7''$ (airmass $\le 1.3$, limiting spectral dispersion to $<0.2''$ without the ADC); $i$: $1080\text{ s}$, $24.2\text{ mag}$, $\mathrm{FWHM} < 1.1''$.[^raw]
- **Dither and tiling precision:** 5 dithers in $g, r, i$ and 4 in $u$ ($25''$ in X, $85''$ in Y) with 5% RA and 10% Dec tile overlaps, targeting $<0.03''$ rms internal astrometry and $1\%$ photometric accuracy; initial local astrometry achieves $0.1''$–$0.15''$ rms with global astrometry expected at $\sim 0.05''$ rms.[^raw]
- **Galaxy and cluster yields:** Expected detection of $\sim 10^8$ galaxies (median $z = 0.8$, $\sim 20\%$ at $1 < z < 1.5$) and $1\text{–}2 \times 10^4$ galaxy clusters (red sequence detectable to $z \sim 1.4$, $\sim 5\%$ at $z > 1$).[^raw]
- **Cosmological forecasts:** 9-band $ugrizYJHK$ photometry from KiDS+VIKING achieves the $0.03 \times (1+z)$ rms photometric redshift accuracy needed to detect [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) and constrain the [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) $w$ to $\sim 5\%$ accuracy, while weak lensing requires systematics below $1\%$.[^raw]
- **Proper motions and data volume:** A $\ge 2$-year baseline $g$-band repeat pass (average seeing $0.8''$) yields proper motions accurate to $\sim 0.04''\,\mathrm{yr}^{-1}$ ($40\text{ mas yr}^{-1}$) at $\mathrm{S/N} = 10$; the full survey yields $\sim 100,000\text{ sources deg}^{-2}$ ($150\text{ million}$ total) and $10\text{ GB deg}^{-2}$ ($15\text{ TB}$ total).[^raw]

## Key Equations & Formalism
This paper is an observational survey and data-system overview and contains no numbered mathematical equations in the provided text; the primary quantitative metric stated for [Photometric Redshifts](../concepts/photometric-redshifts.md) in [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) detection is:[^raw]
- Target rms photometric redshift error for 9-band ($ugrizYJHK$) BAO detection:
  $$\sigma_z = 0.03 \times (1 + z)$$
  where $z$ is the galaxy redshift.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $u, g, r, i$ | KiDS optical broadband filters | AB magnitude system |
| $Z, Y, J, H, K$ | VIKING near-infrared broadband filters | AB magnitude system |
| $z$ | Galaxy or cluster redshift | dimensionless |
| $\Omega_m$ | Cosmic matter density parameter | dimensionless |
| $w_0, w$ | Dark energy equation-of-state parameter | dimensionless |
| $\mathrm{FWHM}$ | Point-spread-function full-width at half-maximum | arcsec |
| $\mathrm{S/N}$ | Source detection signal-to-noise ratio | dimensionless |

## Data, Mocks & Tools Used
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — 1500 sq. deg optical ($u, g, r, i$) public survey on the VST.[^raw]
- [VIKING](../entities/viking.md) — VISTA near-infrared ($Z, Y, J, H, K$) partner survey over the KiDS footprint.[^raw]
- **OmegaCAM** (`entities/omegacam`, candidate) — 268-megapixel, $1^\circ \times 1^\circ$ optical imager on the **VLT Survey Telescope (VST)** (`entities/vst`, candidate).[^raw]
- [Astro-WISE](../entities/astro-wise.md) — distributed data processing, lineage tracking, quality control (`QualityWISE`, `DBViewer`), and calibration management (`CalTS`) system.[^raw]
- [2MASS](../entities/2mass.md) — Point Source Catalog (2MASS PSC) used as the external astrometric reference.[^raw]

## Entities Mentioned
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — primary subject of the paper.[^raw]
- [VIKING](../entities/viking.md) — companion NIR survey providing 9-band coverage.[^raw]
- **VLT Survey Telescope (VST)** (`entities/vst`, candidate) — 2.6-m ESO survey telescope at Paranal.[^raw]
- **OmegaCAM** (`entities/omegacam`, candidate) — wide-field CCD camera on the VST.[^raw]
- [VISTA](../entities/vista.md) — ESO's infrared survey telescope hosting VIKING.[^raw]
- [Astro-WISE](../entities/astro-wise.md) — collaborative data reduction and live-archive system.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Northern benchmark survey overlapping KiDS-N.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — spectroscopic survey overlapping KiDS fields.[^raw]
- [2MASS](../entities/2mass.md) — astrometric reference catalog.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — ongoing Northern optical survey contrasted with KiDS.[^raw]
- [CFHTLS](../entities/cfhtls.md) — CFHTLS-W2 field overlapping KiDS-N-W2 and prior GGL benchmark.[^raw]
- [COSMOS](../entities/cosmos.md) — deep field overlapping KiDS-N-D2.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — compared with KiDS/VIKING (as DES/VHS) in cosmological parameter forecasts.[^raw]
- **VISTA Hemisphere Survey (VHS)** (`entities/vhs`, candidate) — paired with DES in Figure 2 photo-$z$ systematic comparisons.[^raw]
- [BOSS](../entities/boss.md) — spectroscopic BAO survey for systematic cross-checks.[^raw]
- [WiggleZ](../entities/wigglez.md) — spectroscopic BAO survey for systematic cross-checks.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — primary cosmological probe using $r$-band weak lensing tomography.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — 9-band $ugrizYJHK$ photo-$z$ estimation for lensing, BAO, and galaxy evolution.[^raw]
- [Dark Energy](../concepts/dark-energy.md) and [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — expansion history and growth of structure constraints ($\Omega_m, w_0$).[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — standard-ruler measurement using photometric redshifts.[^raw]
- [Galaxy-Galaxy Lensing (GGL)](../concepts/galaxy-galaxy-lensing.md) and [Galaxy Bias](../concepts/galaxy-bias.md) — probing inner dark matter halos and galaxy–mass correlations.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) and [Mass-Richness Relation](../concepts/mass-richness-relation.md) — $1\text{–}2\times10^4$ optical clusters with weak-lensing mass calibration.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — galaxy luminosity and stellar mass evolution to $z \sim 1.5$.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — uniform PSF design, inter-CCD gaps, and airmass-limited atmospheric dispersion ($<0.2''$ in $r$).[^raw]

## Limitations & Caveats
- Weak lensing cosmology with KiDS is expected to be limited by systematic effects rather than raw statistical power, requiring shape systematics and photometric redshift biases below $1\%$.[^raw]
- KiDS does not use OmegaCAM's Atmospheric Dispersion Corrector (ADC) to avoid sensitivity losses, instead relying on strict maximum airmass limits (e.g., $\le 1.3$ in $r$).[^raw]
- At small galactic halo scales, baryonic physics (star formation, cooling, feedback) cannot be realistically represented by dark-matter-only simulations, requiring empirical GGL constraints.[^raw]
- Note: the middle section of the provided `raw/` LaTeX extract (covering full photometric calibration details and the start of the Astro-WISE data model) is truncated in the input text.[^raw]

## Key Figures
- `Fig1.pdf` — Sky layout of KiDS-North and KiDS-South overlaid with 2dF, SDSS DR7, CFHTLS-W2, and COSMOS fields.[^raw]
- `Fig2.pdf` — Simulated $(\Omega_m, w_0)$ statistical and photo-$z$ systematic error contours comparing KiDS/VIKING against DES/VHS.[^raw]
- `Fig3.pdf` — Present in the raw directory (caption not included in the truncated text excerpt).[^raw]
- `Fig4.pdf` — Partial view of the `QualityWISE` webservice interface bundling quality-control information and lineage links.[^raw]
- `Fig5.pdf` — Concentric Astro-WISE `Privileges` levels (1: `MYDB` through 5: `VO`) for KiDS survey data handling.[^raw]
- `Fig6.pdf` — Snapshot of the `CalTS` calibration timestamp editor showing time-validity bars and quality verdicts.[^raw]

[^raw]: de Jong, Jelte T. A. (2013). "The Kilo-Degree Survey." 2013ExA....35...25D.
