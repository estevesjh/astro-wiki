---
type: Source
title: "Euclid Definition Study Report"
description: "Phase A Definition Study Report (Red Book) for ESA's Euclid mission, defining the 1.2 m Korsch telescope, VIS and NISP payload, 15,000 deg^2 wide and 40 deg^2 deep surveys, and cosmological requirements for weak lensing and BAO."
tags: ["cosmology", "euclid", "weak-lensing", "baryon-acoustic-oscillations", "author-selection"]
author_selection: true
aliases: ["2011arXiv1110.3193L", "1110.3193"]
bibcode: "2011arXiv1110.3193L"
arxiv: "1110.3193"
doi: "10.48550/arXiv.1110.3193"
year: 2011
first_author: "Laureijs, R."
journal: "arXiv"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:13:34Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011arXiv1110.3193L"
sources:
  - id: "raw"
    resource: "../../raw/2011arXiv1110.3193L"
    title: "Euclid Definition Study Report"
    author: "human:laureijs"
    last_modified: "2011-01-01T00:00:00Z"
---

# Laureijs (2011): Euclid Definition Study Report

## Summary
The Euclid Definition Study Report (the Euclid Red Book, ESA/SRE(2011)12) presents the Phase A mission design and science case for Euclid, a Medium Class mission in the ESA Cosmic Vision 2015–2025 programme aimed at understanding the origin of the accelerating expansion of the Universe, dark energy, dark matter, and gravity.[^raw] Euclid maps the geometry and growth of large-scale structure over the last 10 billion years (more than 75% of the age of the Universe) using two primary, independent cosmological probes—Weak Gravitational Lensing (WL) and Baryonic Acoustic Oscillations (BAO)—within the same cosmic volume, complemented by galaxy clusters, redshift-space distortions, and the integrated Sachs–Wolfe effect.[^raw]

To meet programmatic mass and detector-procurement constraints for a Soyuz ST-2.1B launch to the Sun–Earth L2 point, the Phase A optimisation merged near-infrared photometry ($Y$, $J$, $H$) and slitless spectroscopy ($1.1$–$2.0\,\mu\mathrm{m}$) into a single NISP instrument with 16 HgCdTe detectors operating sequentially behind a dichroic alongside a 36-CCD visible imager (VIS) over a common $\sim 0.54\,\mathrm{deg}^2$ field of view.[^raw] Over a 6-year nominal survey (7-year spacecraft lifetime), Euclid conducts a $15,000\,\mathrm{deg}^2$ wide survey (goal $20,000\,\mathrm{deg}^2$) and a $40\,\mathrm{deg}^2$ deep survey two magnitudes deeper, measuring shapes of over a billion galaxies and spectroscopic redshifts of tens of millions of $\mathrm{H}\alpha$ emission-line galaxies while maintaining stringent space-based PSF and thermal stability.[^raw]

## Key Claims & Measurements
- **Dark Energy Equation of State:** Combining WL and BAO alone achieves a dark energy Figure of Merit $\mathrm{FoM} > 400$, corresponding to $1\sigma$ uncertainties of $\sigma(w_{\mathrm{p}}) \simeq 0.02$ and $\sigma(w_{\mathrm{a}}) \simeq 0.1$.[^raw]
- **Growth of Structure & Modified Gravity:** Euclid measures the growth-factor exponent $\gamma$ to a $1\sigma$ precision of $< 0.02$, sufficient to distinguish General Relativity from a wide range of modified-gravity theories.[^raw]
- **Neutrino Mass & Initial Conditions:** Euclid constrains the sum of neutrino masses to a $1\sigma$ precision better than $0.03\,\mathrm{eV}$, measures the primordial spectral index $n_{\mathrm{s}}$ to percent accuracy when combined with Planck, and constrains primordial non-Gaussianity $f_{\mathrm{NL}}$ to a $1\sigma$ precision of $\sim 2$.[^raw]
- **Survey Coverage & Depth:** The Wide Survey covers $15,000\,\mathrm{deg}^2$ (goal $20,000\,\mathrm{deg}^2$) via step-and-stare observations with 4 dither pointings per step; the Deep Survey covers $40\,\mathrm{deg}^2$ in at least 2 patches $> 10\,\mathrm{deg}^2$ each, 2 magnitudes deeper than the wide survey.[^raw]
- **Weak Lensing Sample & Photo-$z$ Precision:** VIS reaches $\mathrm{AB\ mag} = 24.5$ ($10\sigma$ extended source) in a broad $R+I+Z$ band ($550$–$900\,\mathrm{nm}$ / $550$–$920\,\mathrm{nm}$) with PSF FWHM $< 0.2\,\mathrm{arcsec}$ ($0.1\,\mathrm{arcsec}$ pixels), yielding $\sim 30$ resolved galaxies per $\mathrm{arcmin}^2$ in $< 4000\,\mathrm{s}$ and photometric redshifts $\sigma_z/(1+z) < 0.05$ when combined with NISP $Y, J, H = 24\,\mathrm{mag}$ ($5\sigma$ point source, $< 6\,\mathrm{min}$ per filter) and ground-based visible photometry.[^raw]
- **PSF Stability Requirements:** VIS PSF reconstruction achieves an ellipticity error $\le 2 \times 10^{-4}$ and dimension variation $< 2 \times 10^{-3}$ across the field of view, calibrated with $\ge 1,800$ suitable stars per field and CCD readout noise $< 4.5\,e^-$.[^raw]
- **Spectroscopic BAO Sample:** NISP slitless spectroscopy ($\lambda/\Delta\lambda \sim 250$, $1100$–$2000\,\mathrm{nm}$, $0.3\,\mathrm{arcsec}$ pixels) reaches a line flux limit of $3 \times 10^{-16}\,\mathrm{erg\,s^{-1}\,cm^{-2}}$ ($3.5\sigma$ at $1.6\,\mu\mathrm{m}$), measuring $> 50$ million galaxy redshifts ($3,000\,\mathrm{redshifts\,deg^{-2}}$) with accuracy $\sigma_z/(1+z) \le 0.001$ and completeness $> 45\%$ (exceeding the $35\%$ requirement).[^raw]
- **Legacy Cluster & Strong-Lensing Yield:** Combined with eROSITA, Planck, and SZ telescopes, Euclid derives the galaxy cluster mass function and identifies over $10^5$ strong gravitational lensing systems, plus thousands of $z > 6$ objects and tens of $z > 8$ candidates in the Deep Survey.[^raw]

## Key Equations & Formalism
- **Dark Energy Figure of Merit and Equation-of-State Precision:**
  $$\mathrm{FoM} > 400, \qquad \sigma(w_{\mathrm{p}}) \simeq 0.02, \qquad \sigma(w_{\mathrm{a}}) \simeq 0.1$$
  where $w_{\mathrm{p}}$ and $w_{\mathrm{a}}$ are the constant (pivot) and time-varying terms of the dark energy equation of state constrained from WL and BAO.[^raw]
- **Structure Growth, Neutrino Mass, and Inflationary Initial Conditions:**
  $$\sigma(\gamma) < 0.02, \qquad \sigma\!\left(\sum m_\nu\right) < 0.03\,\mathrm{eV}, \qquad \sigma(f_{\mathrm{NL}}) \sim 2$$
  where $\gamma$ is the growth-factor exponent and $f_{\mathrm{NL}}$ parameterises primordial non-Gaussianity (jointly with Planck).[^raw]
- **Photometric and Spectroscopic Redshift Precision:**
  $$\frac{\sigma_z}{1+z} < 0.05 \quad (\mathrm{WL\ photometric}), \qquad \frac{\sigma_z}{1+z} \le 0.001 \quad (\mathrm{BAO\ spectroscopic})$$
  where $\sigma_z$ is the redshift error at galaxy redshift $z$.[^raw]
- **PSF Reconstruction and Slitless Spectral Resolution:**
  $$\sigma(e_{\mathrm{PSF}}) \le 2 \times 10^{-4}, \qquad \frac{\Delta R_{\mathrm{PSF}}}{R_{\mathrm{PSF}}} < 2 \times 10^{-3}, \qquad \frac{\lambda}{\Delta\lambda} \sim 250$$
  where $\sigma(e_{\mathrm{PSF}})$ is the PSF ellipticity reconstruction error, $\Delta R_{\mathrm{PSF}}/R_{\mathrm{PSF}}$ is the PSF dimension variation across the field of view, and $\lambda/\Delta\lambda$ is the NISP grism resolving power.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathrm{FoM}$ | Dark energy Figure of Merit from WL and BAO | dimensionless |
| $w_{\mathrm{p}}$ | Dark energy equation of state at pivot redshift | dimensionless |
| $w_{\mathrm{a}}$ | Time-varying dark energy equation-of-state parameter | dimensionless |
| $\gamma$ | Exponent of the cosmic structure growth factor | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | eV |
| $n_{\mathrm{s}}$ | Spectral index of the primordial power spectrum | dimensionless |
| $f_{\mathrm{NL}}$ | Primordial non-Gaussianity parameter | dimensionless |
| $z$ | Galaxy redshift | dimensionless |
| $\sigma_z / (1+z)$ | Fractional redshift uncertainty | dimensionless |
| $\lambda / \Delta\lambda$ | NISP slitless spectroscopic resolving power | dimensionless |
| $\mathrm{AB\ mag}$ | Apparent AB magnitude in VIS ($R+I+Z$) or NISP ($Y,J,H$) bands | mag |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — $1.2\,\mathrm{m}$ Korsch 3-mirror anastigmat space telescope ($f = 24.5\,\mathrm{m}$) with VIS (36 $4\mathrm{k}\times 4\mathrm{k}$ CCDs) and NISP (16 $2\mathrm{k}\times 2\mathrm{k}$ HgCdTe detectors) instruments, simulated end-to-end to validate PSF knowledge, throughput, and spectroscopic completeness.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Combined with Euclid to constrain $n_{\mathrm{s}}$ to percent accuracy, $f_{\mathrm{NL}}$ to $\sim 2$, and the galaxy cluster mass function.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Synergistic X-ray survey combined with Euclid to derive the galaxy cluster mass function.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Ground-based visible imaging collaboration providing complementary optical photometry for Euclid weak-lensing photometric redshifts.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — ESA Cosmic Vision M-class space mission mapping dark energy and dark matter via WL and BAO.
- [Planck Collaboration / CMB](../entities/planck.md) — CMB mission combined with Euclid for primordial power spectrum, $f_{\mathrm{NL}}$, and cluster mass-function constraints.
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray survey used in combination with Euclid for the galaxy cluster mass function.
- [Dark Energy Survey (DES)](../entities/des.md) — Ground-based optical survey providing complementary visible-band photometry.
- [KiDS](../entities/kids.md) — Ground-based optical survey providing complementary visible-band photometry.
- [Pan-STARRS](../entities/pan-starrs.md) — Ground-based optical survey providing complementary visible-band photometry.
- [Hubble Space Telescope (HST)](../entities/hst.md) — Reference for standard CCD charge-transfer-inefficiency (CTI) correction methods applied to VIS.
- [Gaia](../entities/gaia.md) — Astrometric mission augmented by Euclid infrared colours and spectra for Milky Way stars.
- [JWST](../entities/jwst.md) and **E-ELT** (`entities/e-elt`, candidate) — Follow-up observatories targeting Euclid Deep Survey $z > 6$ and $z > 8$ candidates.

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Complementary cosmological probe via Euclid's galaxy cluster mass function in combination with eROSITA, Planck, and SZ telescopes.
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Derived for galaxy clusters from Euclid data combined with multi-wavelength X-ray and SZ surveys.
- [PSF, brighter-fatter effect, and focal-plane sensor systematics](../concepts/psf-and-sensor-effects.md) — Spatio-temporal PSF reconstruction ($\le 2\times 10^{-4}$ ellipticity error) and CCD charge-transfer-inefficiency (CTI) correction in VIS.

## Limitations & Caveats
- **Sequential NISP Observing Mode:** Merging NISP photometry and spectroscopy onto a single 16-detector focal plane reduces payload mass for Soyuz ST-2.1B, but forces NIR photometry and spectroscopy to be executed sequentially rather than simultaneously, significantly increasing the observing time per field.[^raw]
- **Undersampled NISP Imaging:** The limited number of NIR detectors yields an undersampled $0.3\,\mathrm{arcsec}$ pixel scale in NISP imaging, requiring multiple dither sequences (4 dither frames per step) to compensate.[^raw]
- **Ground-Based Optical Photometry Dependence:** Achieving $\sigma_z/(1+z) < 0.05$ for WL sources requires complementing Euclid's $Y, J, H$ bands with ground-based visible photometry from public data or collaborations such as DES, KiDS, and Pan-STARRS.[^raw]
- **Detector & Thermal Stability Requirements:** Correcting CCD CTI smearing to meet WL PSF requirements requires VIS detector readout noise $< 4.5\,e^-$, and thermal stability requires limiting solar aspect angle variations between fields to $\le 5\,\mathrm{deg}$.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Laureijs, R. (2011). "Euclid Definition Study Report." 2011arXiv1110.3193L.
