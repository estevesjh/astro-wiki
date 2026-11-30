---
type: Source
title: "UV Star Formation Rates in the Local Universe"
description: "Measures dust-corrected UV star formation rates via GALEX+SDSS SED fitting for ~50,000 local galaxies (z ~ 0.1), calibrating FUV+slope SFR prescriptions, mapping an AGN-bridged evolutionary sequence on the sSFR-stellar mass plane, and constraining the local cosmic SFR density."
tags: ["galaxy-evolution", "star-formation", "ultraviolet"]
aliases: ["2007ApJS..173..267S", "0704.3611"]
bibcode: "2007ApJS..173..267S"
arxiv: "0704.3611"
doi: "10.48550/arXiv.0704.3611"
year: 2007
first_author: "Salim, Samir"
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:52:28Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007ApJS..173..267S"
sources:
  - id: "raw"
    resource: "../../raw/2007ApJS..173..267S"
    title: "UV Star Formation Rates in the Local Universe"
    author: "human:salim"
    last_modified: "2007-01-01T00:00:00Z"
---

# Salim (2007): UV Star Formation Rates in the Local Universe

## Summary

Salim et al. (2007) measure dust-corrected star formation rates (SFRs) for $\approx 50,000$ optically selected galaxies in the local universe ($0.005 < z \leq 0.22$, mean $z = 0.104$) by combining ultraviolet photometry from [GALEX](../entities/galex.md) Medium Imaging Survey (MIS) observations with optical $ugriz$ photometry and spectroscopy from [SDSS](../entities/sdss.md) Data Release 4 (DR4) over $645\,\mathrm{deg}^2$ of overlap.[^raw] Using a population synthesis model library incorporating the two-component dust attenuation prescription of Charlot & Fall (2000), the authors derive full-SED SFRs ("UV" SFRs) and stellar masses spanning from gas-rich dwarf galaxies to massive ellipticals.[^raw]

For star-forming galaxies without active galactic nuclei (AGN), the UV-based SFRs agree well with the emission-line (primarily $\mathrm{H}\alpha$) SFRs of Brinchmann et al. (2004), once both methods employ the same two-component dust attenuation model, with residual mass-dependent differences attributable to dust attenuation estimates.[^raw] Crucially, unlike $\mathrm{H}\alpha$, UV photometry provides reliable SFRs for the $\sim 50\%$ of optically selected galaxies where emission lines are weak/absent or contaminated by narrow-line AGN, revealing that optical-color calibrations used when $\mathrm{H}\alpha$ is unavailable significantly overestimate SFRs.[^raw]

Examining specific star formation rate ($\mathrm{SFR}/M_*$) as a function of stellar mass $M_*$, the authors show that non-AGN star-forming galaxies, AGN hosts, and galaxies lacking $\mathrm{H}\alpha$ emission occupy distinct regimes.[^raw] Strong AGN form a massive continuation of the star-forming sequence while weak AGN bridge toward quiescent galaxies, motivating an evolutionary sequence regulated by AGN feedback; the authors also derive a tightened UV-based cosmic SFR density at $z = 0.1$.[^raw]

## Key Claims & Measurements

- **Sample & Survey Coverage:** The matched [GALEX](../entities/galex.md) IR1.1 MIS (705 tiles, $741\,\mathrm{deg}^2$ unique area, $1500\,\mathrm{s}$ typical exposure, $FUV = NUV = 22.7\,\mathrm{mag}$ AB depth) and [SDSS](../entities/sdss.md) DR4 spectroscopic overlap covers $645\,\mathrm{deg}^2$ (67,883 spectroscopic galaxies initially, yielding $\approx 50,000$ galaxies with $14.5 < r_{\rm Petro} \leq 17.77$ and $0.005 < z \leq 0.22$, mean $z = 0.104$).[^raw]
- **Formal UV SFR Accuracy:** $25\,\mathrm{min}$ [GALEX](../entities/galex.md) two-band imaging yields SED-fitted UV SFRs with a formal accuracy of $0.2\,\mathrm{dex}$ for $r < 18\,\mathrm{mag}$ star-forming galaxies with known redshifts.[^raw]
- **UV vs. $\mathrm{H}\alpha$ Agreement:** For star-forming galaxies classified via $3''$ fiber BPT diagnostics, UV SFRs and Balmer-decrement-corrected $\mathrm{H}\alpha$ SFRs agree within $10\%$ across the full stellar mass range once systematics in dust attenuation estimates are accounted for.[^raw]
- **Simple FUV+Slope Prescription:** Calibrated against full-SED fits for normal star-forming galaxies ($\mathrm{SFR} \in 0.1\text{--}10\,M_{\odot}\,\mathrm{yr}^{-1}$), the FUV attenuation vs. UV color ($FUV - NUV$) relation is shallower than Meurer et al. (1999), and the required FUV-to-SFR conversion factor is $30\%$ lower than Kennicutt (1998).[^raw]
- **Star-Forming Sequence:** Non-AGN star-forming galaxies form a linear sequence in $\log(\mathrm{SFR}/M_*)$ vs. $M_*$ with an intrinsic $1\sigma$ width of $0.5\,\mathrm{dex}$; the sequence is $65\%$ wider at $\sim 10^8\,M_{\odot}$ than at high masses (reflecting burstier SF in dwarfs) and terminates at $M_* \approx 3 \times 10^{11}\,M_{\odot}$.[^raw]
- **AGN & Quiescent Regimes:** Intermediate $\mathrm{SFR}/M_*$ values between the star-forming sequence and quiescent galaxies are occupied exclusively by AGN hosts (Seyfert 2s and LINERs), with strong $[\mathrm{OIII}]\lambda 5007\text{\AA}$ AGN continuing the star-forming sequence to higher $M_*$ and weak AGN extending down into the quiescent red sequence.[^raw]
- **UV Activity in $\mathrm{H}\alpha$-Undetected Galaxies:** Some optically red galaxies lacking fiber $\mathrm{H}\alpha$ emission exhibit UV-inferred SFRs up to $\sim 1\,M_{\odot}\,\mathrm{yr}^{-1}$, with $\approx 1/4$ showing disturbed light profiles (fading spiral arms or rings), contributing up to $1\%$ of the total UV SFR density.[^raw]
- **Local Cosmic SFR Density:** At $z = 0.1$, the total UV-derived cosmic SFR density is $\rho_{\rm SFR} = 1.828^{+0.148}_{-0.039} \times 10^{-2}\,h_{70}\,M_{\odot}\,\mathrm{yr}^{-1}\,\mathrm{Mpc}^{-3}$ (Chabrier IMF), with $95\%$ occurring in blue-sequence galaxies ($NUV - r < 4$).[^raw]
- **Mass Distribution of Cosmic SF:** The fractional SFR density peaks at $M_* \approx 4 \times 10^{10}\,M_{\odot}$ (near the Kauffmann et al. transition mass); $50\%$ of total SFR density arises from $9.3 < \log M_* < 10.6$, while $M_* > 10^{11}\,M_{\odot}$ captures only $6\%$ and $\log M_* < 7.5$ contributes an estimated $1\%$.[^raw]

## Key Equations & Formalism

- **SDSS $u$-band Red-Leak Uncertainty:** Added in quadrature to catalog and $0.01\,\mathrm{mag}$ calibration errors for the $u$ band:
  $$\sigma_{u, {\rm RL}} = 0.0865(r - i)^2 + 0.0679(r - i)$$
  where $r - i$ is the observed [SDSS](../entities/sdss.md) optical color.[^raw]
- **Charlot & Fall (2000) UV Attenuation Wavelength Scaling:** Dust attenuation in the diffuse ISM and short-lived ($10\,\mathrm{Myr}$) giant molecular clouds follows a power-law wavelength dependence:
  $$\tau(\lambda) \propto \lambda^{-0.7}$$
  where $\lambda$ is rest-frame wavelength, with diffuse-ISM attenuation affecting UV continuum photons typically $3\times$ lower than birth-cloud attenuation affecting $\mathrm{H}\alpha$.[^raw]
- **Specific Star Formation Rate:** Normalized star formation activity used to separate star-forming, AGN, and quiescent populations:
  $$\mathrm{sSFR} = \frac{\mathrm{SFR}}{M_*}$$
  where $\mathrm{SFR}$ is the dust-corrected UV star formation rate and $M_*$ is the galaxy stellar mass.[^raw]
- **Local Cosmic Star Formation Rate Density ($z = 0.1$):**
  $$\rho_{\rm SFR}(z = 0.1) = 1.828^{+0.148}_{-0.039} \times 10^{-2}\,h_{70}\,M_{\odot}\,\mathrm{yr}^{-1}\,\mathrm{Mpc}^{-3}$$
  assuming a Chabrier IMF, including random and most systematic uncertainties.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Spectroscopic redshift | dimensionless ($0.005 < z \leq 0.22$, mean $0.104$) |
| $\mathrm{SFR}$ | Dust-corrected star formation rate | $M_{\odot}\,\mathrm{yr}^{-1}$ (Chabrier IMF) |
| $M_*$ | Galaxy stellar mass | $M_{\odot}$ |
| $\mathrm{SFR}/M_*$ | Specific star formation rate (sSFR) | $\mathrm{yr}^{-1}$ |
| $FUV$ | GALEX far-UV Kron magnitude ($1528\,\text{\AA}$) | AB mag |
| $NUV$ | GALEX near-UV Kron magnitude ($2271\,\text{\AA}$) | AB mag |
| $NUV - r$ | UV-to-optical color | AB mag ($NUV - r < 4$ defines blue sequence) |
| $u, g, r, i, z$ | SDSS optical broadband `MODELMAG` magnitudes | AB mag |
| $r_{\rm Petro}$ | Dereddened SDSS $r$-band Petrosian magnitude | AB mag ($14.5 < r_{\rm Petro} \leq 17.77$) |
| $\sigma_{u, {\rm RL}}$ | Color-dependent $u$-band red-leak error | mag |
| $\lambda$ | Wavelength (in $\propto \lambda^{-0.7}$ dust law) | $\text{\AA}$ |
| $\rho_{\rm SFR}$ | Cosmic star formation rate density | $M_{\odot}\,\mathrm{yr}^{-1}\,\mathrm{Mpc}^{-3}$ ($h_{70}$ scaling) |

## Data, Mocks & Tools Used

- [GALEX](../entities/galex.md) — Medium Imaging Survey (IR1.1, 705 tiles) providing FUV ($1528\,\text{\AA}$) and NUV ($2271\,\text{\AA}$) Kron photometry.[^raw]
- [SDSS](../entities/sdss.md) — Data Release 4 (DR4) five-band ($ugriz$) `MODELMAG` photometry and main-galaxy spectroscopic redshifts.[^raw]
- [SExtractor](../entities/sextractor.md) — Source detection and Kron elliptical aperture photometry on GALEX tiles.[^raw]
- **MPA/JHU SDSS Catalogs** (`entities/mpa-jhu`, candidate) — Value-added reprocessed SDSS spectroscopic catalogs providing emission-line ($\mathrm{H}\alpha$, $[\mathrm{OIII}]$) measurements and BPT classifications.[^raw]

## Entities Mentioned

- [GALEX](../entities/galex.md) — Space-based UV survey telescope providing FUV and NUV imaging.
- [SDSS](../entities/sdss.md) — Optical imaging and spectroscopic survey providing DR4 photometry and redshifts.
- [SExtractor](../entities/sextractor.md) — Photometric extraction software used in the GALEX pipeline.
- **MPA/JHU SDSS Catalogs** (`entities/mpa-jhu`, candidate) — Value-added spectroscopic catalog source for $\mathrm{H}\alpha$ SFRs and AGN diagnostics.
- **Ultraviolet Imaging Telescope (UIT)** (`entities/uit`, candidate) — Earlier UV imaging mission referenced for nearby-galaxy UV vs. $\mathrm{H}\alpha$ comparisons.
- **FOCA** (`entities/foca`, candidate) — Balloon-borne UV mission referenced in prior UV–$\mathrm{H}\alpha$ attenuation studies.

## Concepts Covered

- **Star Formation Rate** (`concepts/star-formation-rate`, candidate) — Primary physical observable derived from UV-optical SED fitting and compared against $\mathrm{H}\alpha$.
- **Specific Star Formation Rate** (`concepts/specific-star-formation-rate`, candidate) — $\mathrm{SFR}/M_*$ vs. $M_*$ plane used to separate star-forming, AGN, and quiescent populations.
- **Dust Attenuation** (`concepts/dust-attenuation`, candidate) — Two-component Charlot & Fall (2000) birth-cloud + diffuse-ISM attenuation model tested at large scale.
- **Spectral Energy Distribution (SED) Fitting** (`concepts/sed-fitting`, candidate) — Seven-band ($FUV, NUV, u, g, r, i, z$) Bayesian fitting to population synthesis libraries.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Transition from the star-forming sequence through AGN hosts onto the quiescent red sequence.
- [AGN Feedback](../concepts/agn-feedback.md) — Proposed radio-mode suppression mechanism linking strong AGN, weak AGN, and quiescent massive galaxies.
- **Cosmic Star Formation Density** (`concepts/cosmic-star-formation-density`, candidate) — Volume-corrected local ($z = 0.1$) SFR density and its distribution across stellar mass.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Context for the $\approx 4 \times 10^{10}\,M_{\odot}$ transition mass where red and blue mass functions intersect.

## Limitations & Caveats

- **Dust Law Deviations at Mass Extremes:** Minor residual discrepancies between UV and $\mathrm{H}\alpha$ SFRs occur at the extremes of stellar mass (and dust attenuation), arising from weaker SED dust constraints or mass-dependent deviations from the assumed $\lambda^{-0.7}$ UV attenuation law.[^raw]
- **FUV Detector Anomaly:** $98$ of the $705$ [GALEX](../entities/galex.md) tiles ($15\%$ of galaxies) lack FUV imaging, reducing UV slope constraints for those objects.[^raw]
- **Low-Mass Completeness & Aperture Effects:** The sample becomes incomplete below $\log M_* < 7.5$ (estimated to hold $\sim 1\%$ of local SFR density), while [SDSS](../entities/sdss.md) spectroscopic diagnostics ($3''$ fiber) probe only galaxy centers compared to total Kron UV fluxes.[^raw]
- **UV-$\mathrm{H}\alpha$ Timescale Differences:** UV continuum probes longer star formation timescales than $\mathrm{H}\alpha$ nebular emission, contributing to scatter in bursty low-mass dwarfs and allowing post-starburst systems without $\mathrm{H}\alpha$ to remain UV-bright.[^raw]
- **Astrometric & Photometric Systematics:** [GALEX](../entities/galex.md) pipeline v4 flux errors were recalculated, $0.052\,\mathrm{mag}$ ($FUV$) and $0.026\,\mathrm{mag}$ ($NUV$) zero-point uncertainties and $0.01\,\mathrm{mag}$ optical calibration errors were added, and $u$-band red-leak errors were modeled explicitly.[^raw]

## Key Figures

- `f1.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f2.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f10.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f11.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f12.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f13.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f14.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f15.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f16.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f17.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f18.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f19.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f20.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f21.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]
- `f22.eps` — Extracted figure file in raw directory (caption in truncated middle sections).[^raw]

[^raw]: Salim, Samir (2007). "UV Star Formation Rates in the Local Universe." 2007ApJS..173..267S.
