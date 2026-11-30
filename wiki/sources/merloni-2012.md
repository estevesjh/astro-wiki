---
type: Source
title: "eROSITA Science Book: Mapping the Structure of the Energetic Universe"
description: "Pre-launch technical specification, mission strategy, and science case for the eROSITA X-ray telescope array on Spektrum-Roentgen-Gamma, designed to detect ~10^5 galaxy clusters and ~3 million AGN in an all-sky survey."
tags: ["x-ray-astronomy", "cluster-cosmology", "dark-energy", "instrumentation"]
aliases: ["2012arXiv1209.3114M", "1209.3114"]
bibcode: "2012arXiv1209.3114M"
arxiv: "1209.3114"
doi: "10.48550/arXiv.1209.3114"
year: 2012
first_author: "Merloni, A."
journal: "arXiv"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012arXiv1209.3114M"
sources:
  - id: "raw"
    resource: "../../raw/2012arXiv1209.3114M"
    title: "eROSITA Science Book: Mapping the Structure of the Energetic Universe"
    author: "human:merloni"
    last_modified: "2012-01-01T00:00:00Z"
---

# Merloni (2012): eROSITA Science Book: Mapping the Structure of the Energetic Universe

## Summary
The eROSITA (extended ROentgen Survey with an Imaging Telescope Array) Science Book presents the historical background, instrument design, observing strategy, and primary scientific objectives of the eROSITA X-ray telescope, the primary instrument aboard the Russian Spektrum-Roentgen-Gamma (SRG) mission.[^raw] Scheduled for launch in 2014 into an L2 orbit alongside the Russian hard X-ray telescope ART-XC, eROSITA is planned to execute a four-year all-sky survey (eight 6-month scans) followed by an estimated 3.5 years of open-access pointed observations.[^raw] In the soft X-ray band (0.5–2 keV), the survey is designed to be roughly 20 times more sensitive than the [ROSAT](../entities/rosat.md) all-sky survey, while in the hard band (2–10 keV) it will deliver the first true imaging all-sky survey.[^raw]

The primary design-driving science goal of [eROSITA](../entities/erosita.md) is the detection of approximately $10^5$ galaxy clusters out to redshifts $z > 1$ to map large-scale structure and constrain cosmological models including [Dark Energy](../concepts/dark-energy.md), positioning it as a Stage IV Dark Energy probe under the [Dark Energy Task Force (DETF)](../entities/detf.md) framework.[^raw] Beyond [Cluster Cosmology](../concepts/cluster-cosmology.md), the survey is expected to detect around 3 million Active Galactic Nuclei (both obscured and unobscured), as well as Galactic compact objects, active stars, diffuse emission (supernova remnants, superbubbles, and hot ISM), solar-system charge-exchange X-ray emission, and transient or variable sources on timescales from tens of seconds to years.[^raw]

Technically, the provided text details the telescope's seven co-aligned Wolter-1 mirror modules—each comprising 54 electroformed gold-coated nickel shells with a 1.6 m focal length—and seven dedicated frame-store pn-CCD cameras developed from [XMM-Newton](../entities/xmm-newton.md) heritage.[^raw] Laboratory and PANTER X-ray facility tests of the flight mirror module and engineering-model detectors demonstrate an on-axis Half Energy Width (HEW) of ~13.1 arcsec at 1.5 keV, an energy resolution of ~132 eV FWHM at 5.9 keV, and a mean detector read noise of 2.6 electrons ENC rms.[^raw]

## Key Claims & Measurements
- **Survey sensitivity and sky coverage:** In the 0.5–2 keV soft band, the 4-year all-sky survey will be ~20 times more sensitive than the [ROSAT](../entities/rosat.md) all-sky survey, and in the 2–10 keV hard band it will provide the first imaging all-sky survey.[^raw]
- **Galaxy cluster and AGN yields:** eROSITA is designed to detect $\sim 10^5$ galaxy clusters out to $z > 1$ and $\sim 3 \times 10^6$ Active Galactic Nuclei (obscured and unobscured) across the full sky.[^raw]
- **Mirror array specifications:** The telescope comprises 7 co-aligned mirror modules, each with 54 gold-coated (>50 nm Au) nickel shells, 300 mm shell length, 76 mm inner diameter, 358 mm outer diameter, 1.6 m focal length, and grazing angles $20' < \alpha < 96'$, operating over ~0.2–10 keV.[^raw]
- **Angular resolution (HEW):** On-axis HEW at 1.5 keV is <15 arcsec (measured at ~13.1 arcsec in PANTER tests of Flight Mirror Module FM1 with 15 inner shells); when averaged over the field of view in scanning mode, the effective survey PSF HEW is ~28 arcsec in the soft band and ~40 arcsec in the hard band.[^raw]
- **Camera and detector performance:** Each focal-plane pn-CCD has $384 \times 384$ pixels ($75\,\mu\mathrm{m}$ pixel size, $28.8 \times 28.8\,\mathrm{mm}^2$ image area, $1.03^\circ$ diameter FoV) on $450\,\mu\mathrm{m}$ thick 6-inch silicon wafers, read out by three CAMEX-ASICs with a 50 ms nominal integration time, $130\,\mu\mathrm{s}$ frame-store shift, and ~10 ms readout.[^raw]
- **Spectral resolution and noise:** Engineering-model CCD tests yield a Mn-K$\alpha$ (5.9 keV) FWHM of ~132 eV for single-pixel events, a read noise of 2.6 electrons ENC rms (twice as good as the [XMM-Newton](../entities/xmm-newton.md) pn-CCD), and a charge transfer inefficiency (CTI) of $\sim 1.1 \times 10^{-5}$.[^raw]
- **Sub-pixel reconstruction:** Applying a sub-pixel reconstruction algorithm to PANTER measurements can improve spatial resolution from the native 9.6 arcsec pixel size to ~2 arcsec under specific conditions.[^raw]
- **Telemetry and thermal/mass budgets:** The total telescope mass is specified at $\le 800\text{ kg}$ (dimensions 1.9 m diameter $\times$ 3.1 m height in launch configuration), with mirrors held at $20 \pm 2\,^\circ\mathrm{C}$, CCDs passively cooled to $-90\,^\circ\mathrm{C}$ ($\pm 0.5\text{ K}$ stability), and an average extragalactic sky data rate of ~3.6 kbit/s (<10 kbit/s with overhead, rising to 100 kbit/s for bright sources like Cyg X-2).[^raw]

## Key Equations & Formalism
*(Note: The provided text covers the Executive Summary, Sections 1–2.3, and the opening lines of Section 3, focusing on historical motivation and hardware specifications rather than the cosmological likelihood formalism of Section 5.)*

- **Flat Universe energy-density closure relation** (cited from CMB and Type Ia supernova concordance cosmology):
  $$\Omega_{\Lambda} + \Omega_{\mathrm{M}} = 1$$
  where $\Omega_{\Lambda}$ is the vacuum energy (cosmological constant) density parameter ($\Omega_{\Lambda} \sim 0.7$) and $\Omega_{\mathrm{M}}$ is the matter density parameter ($\Omega_{\mathrm{M}} < 1$).[^raw]
- **Wolter-1 mirror grazing-angle range** (Table 2.1.1):
  $$20' < \alpha < 96'$$
  where $\alpha$ is the grazing incidence angle across the 54 concentric mirror shells per module.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cosmological redshift | dimensionless |
| $\Omega_{\Lambda}$ | Vacuum energy (Dark Energy) density parameter | dimensionless |
| $\Omega_{\mathrm{M}}$ | Total matter density parameter | dimensionless |
| $M_{\odot}$ | Solar mass | $M_{\odot}$ |
| $\alpha$ | Mirror grazing incidence angle | arcmin ($'$) |
| $\mathrm{HEW}$ | Half Energy Width of the telescope Point-Spread Function | arcsec ($''$) |
| $\mathrm{FWHM}$ | Full Width at Half Maximum spectral resolution | eV |
| $\mathrm{CTI}$ | Charge Transfer Inefficiency of the pn-CCD | dimensionless |
| $\mathrm{ENC}$ | Equivalent Noise Charge (detector read noise) | electrons rms |

## Data, Mocks & Tools Used
- [ROSAT](../entities/rosat.md) — Historical all-sky X-ray survey benchmark (0.1–2.4 keV) and pointed-observation baseline for CXRB resolution and cluster baryon-fraction studies.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Heritage mirror-replication technology and pn-CCD detector architecture adapted for ABRIXAS and [eROSITA](../entities/erosita.md).[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Preceding long-focal-length pointed X-ray observatory contrasted with eROSITA's wide-field survey capability.[^raw]
- [WMAP](../entities/wmap.md) — CMB anisotropy measurements establishing the flat concordance cosmology ($\Omega_{\Lambda} + \Omega_{\mathrm{M}} = 1$).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical survey footprint (~6,000 deg$^2$) referenced in the earlier DUO mission concept for cluster cosmology.[^raw]

## Entities Mentioned
- [eROSITA](../entities/erosita.md) — Primary X-ray telescope array on Spektrum-Roentgen-Gamma described in this Science Book.[^raw]
- [ROSAT](../entities/rosat.md) — Predecessor soft X-ray all-sky survey mission (1990–1999).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — ESA X-ray observatory providing mirror replication and pn-CCD technology heritage.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — NASA pointed X-ray observatory launched in 1999.[^raw]
- [WMAP](../entities/wmap.md) — CMB satellite cited for flat-Universe constraints.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical survey referenced in the historical DUO mission proposal.[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Advisory panel whose Stage IV Dark Energy probe criteria motivated eROSITA's cluster sample size.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Primary science driver aiming for $\sim 10^5$ X-ray-selected galaxy clusters out to $z > 1$ to constrain cosmological parameters.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Cosmic acceleration component ($\Omega_{\Lambda} \sim 0.7$) targeted by eROSITA as a Stage IV probe.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Standard-ruler feature in the cluster power spectrum cited as requiring $\sim 10^5$ clusters rather than $\sim 10^4$.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Off-axis Wolter-1 PSF degradation, vignetting, frame-store out-of-time event reduction, split events, CTI, and read noise characterization.[^raw]

## Limitations & Caveats
- **Pre-launch status (2012):** All survey sensitivities, yields ($\sim 10^5$ clusters, $\sim 3 \times 10^6$ AGN), and observing timelines (2014 launch, 4-year survey + 3.5-year pointed phase) are pre-launch projections during Phase C/D integration and testing.[^raw]
- **Off-axis PSF degradation in survey mode:** While on-axis HEW is $<15\text{ arcsec}$, Wolter-1 off-axis aberration and vignetting broaden the FoV-averaged scanning PSF to ~28 arcsec (soft band) and ~40 arcsec (hard band).[^raw]
- **Radiation damage uncertainty at L2:** Although the pn-CCDs could operate up to $-60\,^\circ\mathrm{C}$, the operating temperature is conservatively set to $-90\,^\circ\mathrm{C}$ due to lack of prior flight experience with radiation damage at L2.[^raw]
- **Stray light and single-reflection contamination:** Requires dedicated optical/X-ray baffles (54 concentric cylindrical shells) and CCD blocking filters (details still to be finalized at time of writing) to limit visible-photon background to $\le 1 \times 10^{-2}\text{ photons s}^{-1}\text{ pixel}^{-1}$.[^raw]
- **Excerpt completeness:** The provided source text ends at the start of Section 3 (Observing strategy); detailed sensitivity calculations (Section 4), cosmological forecasts (Section 5), and multi-wavelength follow-up plans (Section 6) are not included in this excerpt.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Merloni, A. (2012). "eROSITA Science Book: Mapping the Structure of the Energetic Universe." 2012arXiv1209.3114M.
