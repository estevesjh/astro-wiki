---
type: Source
title: "The 10 Meter South Pole Telescope"
description: "Instrumentation, optical design, cryogenic bolometer receiver, and observing strategy of the 10-meter South Pole Telescope for Sunyaev-Zeldovich galaxy cluster surveys and small-scale CMB anisotropy measurements."
tags: ["instrumentation", "sunyaev-zeldovich", "cmb"]
aliases: ["2011PASP..123..568C", "0907.4445"]
bibcode: "2011PASP..123..568C"
arxiv: "0907.4445"
doi: "10.48550/arXiv.0907.4445"
year: 2011
first_author: "Carlstrom, J. E."
journal: "PASP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011PASP..123..568C"
sources:
  - id: "raw"
    resource: "../../raw/2011PASP..123..568C"
    title: "The 10 Meter South Pole Telescope"
    author: "human:carlstrom"
    last_modified: "2011-01-01T00:00:00Z"
---

# Carlstrom (2011): The 10 Meter South Pole Telescope

## Summary

The South Pole Telescope (SPT) is a 10 m diameter, wide-field, offset classical Gregorian millimeter-wave telescope deployed at the Amundsen-Scott South Pole station in Antarctica, where it began operating in February 2007.[^raw] Its initial scientific program centers on a large-area survey at wavelengths of 3, 2, and 1.3 mm to detect galaxy clusters via the Sunyaev-Zeldovich (SZ) effect and measure the small-scale angular power spectrum of the cosmic microwave background (CMB), with the goal of constraining the primordial matter power spectrum and the dark energy equation of state.[^raw] A planned second-generation polarimeter camera targets CMB B-mode polarization from gravitational lensing and inflationary gravitational waves to constrain neutrino masses and the energy scale of inflation.[^raw]

To achieve $\sim 1$ arcmin angular resolution at $\lambda = 2\text{ mm}$ while suppressing ground pickup and detector loading, the SPT employs an unblocked offset Gregorian optical system consisting of a 10 m paraboloidal primary ($7\text{ m}$ focal length, $20\,\mu\mathrm{m}$ rms surface accuracy), a 1 m concave secondary mirror cooled to $\sim 10\text{ K}$ inside an absorbing cold stop, and a $6\text{--}7\text{ K}$ grooved high-density polyethylene (HDPE) telecentric lens.[^raw] Rather than using a chopping mirror, the entire telescope rapidly scans in azimuth at $0.25\text{--}0.5\text{ deg s}^{-1}$ (geodesic), feeding a 966-pixel focal plane of transition edge sensor (TES) bolometers read out via a frequency-multiplexed SQUID system.[^raw]

## Key Claims & Measurements

- **Primary and secondary mirror specifications:** The 10 m primary mirror has a $7\text{ m}$ focal length and $20\,\mu\mathrm{m}$ rms surface error, enabling future submillimeter observations; the 1 m lightweighted ($20\text{ kg}$) aluminum 7075-T6 secondary mirror initially measured $11\,\mu\mathrm{m}$ rms at room temperature (via $89\text{ GHz}$ holography), degraded to $50\,\mu\mathrm{m}$ rms when cooled, and settled at $23\,\mu\mathrm{m}$ rms at room temperature.[^raw]
- **South Pole atmospheric conditions:** In winter, the median precipitable water vapor is $\sim 0.25\text{ mm}$ and the median brightness fluctuation power at $\lambda = 2\text{ mm}$ is $\sim 31\text{ mK}^2\text{ rad}^{-5/3}$ (in CMB temperature units), at least an order of magnitude better than other established terrestrial sites.[^raw]
- **Site environment and logistics:** The Amundsen-Scott South Pole station sits at $2800\text{ m}$ physical altitude ($3300\text{ m}$ winter pressure altitude), with temperatures down to $-82^\circ\mathrm{C}$, light katabatic winds ($\sim 5\text{ m s}^{-1}$; peak recorded $24\text{ m s}^{-1}$), $\sim 150\text{ mm yr}^{-1}$ snow accumulation, $\sim 10\text{ m yr}^{-1}$ ice-pack motion, and annual LC130 air access ($11{,}500\text{ kg}$ cargo capacity) restricted to roughly 1 November–14 February.[^raw]
- **Optical throughput and spillover:** At $\lambda = 2\text{ mm}$, the spillover on the $10\text{ K}$ HR-10 cold stop is $20 \pm 0.5\%$ across the detector array, contributing only a few K to background loading; the $100\text{ mm}$ thick Zotefoam PPA30 cryostat window has $<0.5\%$ loss at $2.1\text{ mm}$, and the grooved HDPE lens has $>98\%$ calculated transmission across all three observing bands (accounting for $1.9\%$ thermal contraction upon cooling to $6\text{--}7\text{ K}$).[^raw]
- **Thermal stability:** Temperature fluctuations on the $10\text{ K}$ cold stop shroud at the $1.4\text{ Hz}$ pulse-tube frequency are $<1\,\mu\mathrm{K}$ rms.[^raw]
- **Detector array and sensitivity:** The focal plane houses 6 triangular wafers of 161 close-packed TES bolometers ($966$ total pixels; up to $840$ active due to readout limits; $\sim 700$ passing performance cuts in the 2009 configuration of one $3\text{ mm}$, four $2\text{ mm}$, and two $1.3\text{ mm}$ arrays), with $\sim 25\%$ typical optical coupling from sky to TES and $\mathrm{NET} \sim 450\,\mu\mathrm{K}\sqrt{\mathrm{s}}$ (CMB temperature units) at $\lambda = 2\text{ mm}$ (evaluated at $\sim 3\text{ Hz}$, or $\ell \simeq 2000\text{--}4000$).[^raw]
- **Detector time constants:** Typical detector optical time constants are $\sim 15\text{ ms}$, corresponding to a $3\text{ dB}$ spatial frequency of $\ell \simeq 7500\text{--}15000$ at $0.25\text{--}0.5\text{ deg s}^{-1}$ scan speeds, well above the $\ell \simeq 6700$ $3\text{ dB}$ point of a $1\text{ arcmin}$ beam.[^raw]
- **Cryogenics and readout:** The receiver is cooled by a PT415 pulse-tube refrigerator and a 3-stage $^4\mathrm{He}^3\mathrm{He}^3\mathrm{He}$ sorption refrigerator ($80\,\mu\mathrm{W}$ at $380\text{ mK}$, $4\,\mu\mathrm{W}$ at $250\text{ mK}$; $\sim 3\text{ hr}$ cycle, $\sim 36\text{ hr}$ hold time); frequency-multiplexed readout couples 8 TES detectors per 100-element SQUID array ($0.3\text{--}1\text{ MHz}$ bias comb, $\sim 5\text{ kHz}$ filter bandwidth, $2.5\text{ pA Hz}^{-1/2}$ SQUID noise vs. $\sim 15\text{ pA Hz}^{-1/2}$ bolometer noise), with data recorded at $100\text{ Hz}$ ($\sim 30\text{ GBytes day}^{-1}$).[^raw]
- **Survey operations:** After 2007 performance testing and observations of $\sim 7\text{ deg}^2$ and $\sim 50\text{ deg}^2$ fields and 2008 observations of two $\sim 100\text{ deg}^2$ fields, the third observing season achieved a survey mapping speed exceeding $700\text{ deg}^2\text{ yr}^{-1}$ with pointing errors of a few arcsec.[^raw]

## Key Equations & Formalism

- **Coma-limited field of view:**
  $$\mathrm{FOV} \approx \lambda\,(\mathrm{mm}) \times 0.7^\circ$$
  where $\lambda$ is the observing wavelength in millimeters, setting the approximate field of view of the offset Gregorian optics.[^raw]
- **Optimal feedhorn aperture diameter:**
  $$d_{\mathrm{horn}} = 2 F \lambda$$
  where $F$ is the final focal ratio ($F1.3$ at $\lambda = 2\text{ mm}$) for optimal coupling of smooth-wall conical feedhorns to a point source.[^raw]
- **Azimuth scan-speed projection:**
  $$\dot{\theta}_{\mathrm{az}} = \frac{\dot{\theta}_{\mathrm{sky}}}{\cos(\mathrm{EL})}$$
  where $\dot{\theta}_{\mathrm{sky}}$ is the geodesic scan speed ($0.25\text{--}0.5\text{ deg s}^{-1}$) and $\mathrm{EL}$ is the observing elevation angle.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Observing wavelength | mm (3, 2, and 1.3 mm bands) |
| $F$ | Final telescope focal ratio | dimensionless ($F1.3$ at 2 mm) |
| $\ell$ | Angular multipole moment | dimensionless |
| $\mathrm{NET}$ | Noise equivalent temperature | $\mu\mathrm{K}\sqrt{\mathrm{s}}$ (CMB temperature units) |
| $\tau$ | Detector optical time constant | ms ($\sim 15\text{ ms}$) |
| $Q$ | Quality factor of series $LC$ readout filter | dimensionless |
| $\mathrm{PWV}$ | Precipitable water vapor | mm |
| $\mathrm{AZ}, \mathrm{EL}$ | Telescope azimuth and elevation angles | degrees |

## Data, Mocks & Tools Used

- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — 10 m offset Gregorian millimeter-wave telescope, optics and receiver cryostats, 966-pixel TES bolometer camera, and frequency-multiplexed SQUID readout system described in this paper.[^raw]

## Entities Mentioned

- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — primary instrument described, operating at 3, 2, and 1.3 mm from the Amundsen-Scott South Pole station.
- [WMAP](../entities/wmap.md) — cited for precision measurements of medium- and large-scale primary CMB temperature anisotropy.

## Concepts Covered

- [Sunyaev-Zeldovich Effect](../concepts/sunyaev-zeldovich-effect.md) — primary science target for detecting high-redshift galaxy clusters and measuring secondary CMB anisotropy.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — using a nearly mass-limited SZ cluster sample to measure cluster abundance vs. redshift and constrain structure formation.
- [Dark Energy](../concepts/dark-energy.md) — constraining dark energy density and equation of state through SZ cluster counts and CMB lensing.
- [CMB Lensing](../concepts/cmb-lensing.md) — gravitational lensing of E-mode CMB polarization into B-modes by large-scale structure, probing dark energy, curvature, and neutrino masses.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — follow-up redshift measurements needed to determine the SZ cluster abundance as a function of redshift.
- **CMB B-mode Polarization** (`concepts/b-mode-polarization`, candidate) — inflationary gravitational-wave and lensing polarization signal targeted by the second-generation SPT polarimeter.

## Limitations & Caveats

- Out of 966 fabricated TES bolometers across 6 triangular arrays, readout limitations cap active detectors at 840, and typically $\sim 700$ pass performance cuts in the 2009 receiver configuration.[^raw]
- Thermal cycling of the aluminum 7075-T6 secondary mirror in an initially non-compliant mount introduced internal stress, degrading its surface error from $11\,\mu\mathrm{m}$ rms to $23\,\mu\mathrm{m}$ rms at room temperature and $50\,\mu\mathrm{m}$ rms when cooled.[^raw]
- The fast $F1.3$ Gregory focus and large secondary tilt angle required to cancel aberrations impose a severe receiver-to-beam clearance constraint.[^raw]
- Maintaining constant voltage bias and linearizing the SQUID readout via negative shunt feedback requires short connections between the $4\text{ K}$ SQUIDs and room-temperature electronics, tightly constraining mechanical and thermal receiver design.[^raw]
- South Pole logistics—including $-82^\circ\mathrm{C}$ winter temperatures, $\sim 10\text{ m yr}^{-1}$ ice motion, snow drifting, and a short LC130 summer access window (1 November–14 February, $11{,}500\text{ kg}$ payload limit)—strongly constrain instrument construction and servicing.[^raw]

## Key Figures

- `CarlstromFig1.jpg` — Photograph of the 10 m South Pole Telescope (referenced in Section 3.1 as `TelescopePicture`).[^raw]
- `CarlstromFig2.png` — Optical layout of the offset classical Gregorian telescope (referenced in Section 3.1 as `OpticsLayout`).[^raw]
- `CarlstromFig3.jpg` — Cross-section of the shared-vacuum optics and receiver cryostats (referenced in Section 3.2 as `CryostatSection`).[^raw]
- `CarlstromFig4.jpg` — Optical bench actuator assembly (referenced in Section 3.2 as `BenchPicture`).[^raw]
- `CarlstromFig5.jpg`, `CarlstromFig6.jpg`, `CarlstromFig7a.png`, `CarlstromFig7b.png`, `CarlstromFig10.jpg` — Additional telescope and receiver hardware figures from the paper.[^raw]
- `CarlstromFig11a.png`, `CarlstromFig11b.png`, `CarlstromFig11c.png`, `CarlstromFig12.png`, `CarlstromFig13.jpg`, `CarlstromFig14.png` — Figures showing the triangular bolometer wedge array, detector noise PSDs, frequency-multiplexed SQUID readout diagram and VME crates, and SPT images of the H II region RCW38.[^raw]

[^raw]: Carlstrom, J. E. (2011). "The 10 Meter South Pole Telescope." 2011PASP..123..568C.
