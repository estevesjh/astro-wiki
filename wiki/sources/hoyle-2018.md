---
type: Source
title: "Dark Energy Survey Year 1 Results: redshift distributions of the weak-lensing source galaxies"
description: "Derives and validates the photometric redshift distributions and mean-redshift shift priors for four tomographic weak-lensing source bins in DES Year 1 using BPZ, 30-band COSMOS2015 photometry, and clustering cross-correlations."
tags: ["weak-lensing", "photometric-redshifts", "des-y1"]
aliases: ["2018MNRAS.478..592H", "1708.01532"]
bibcode: "2018MNRAS.478..592H"
arxiv: "1708.01532"
doi: "10.1093/mnras/sty957"
year: 2018
first_author: "Hoyle, B."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:14:22Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.478..592H"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.478..592H"
    title: "Dark Energy Survey Year 1 Results: redshift distributions of the weak-lensing source galaxies"
    author: "human:hoyle"
    last_modified: "2018-01-01T00:00:00Z"
---

# Hoyle (2018): Dark Energy Survey Year 1 Results: redshift distributions of the weak-lensing source galaxies

## Summary
This paper presents the construction and validation of the redshift distributions $n^i(z)$ and their uncertainties for the 26 million weak-lensing source galaxies in the [DES Year 1](../entities/des-y1.md) (Y1) cosmological analyses covering $1321~\mathrm{deg}^2$.[^raw] Using $griz$ broadband photometry, the [BPZ](../entities/bpz.md) algorithm assigns source galaxies to four tomographic redshift bins between $z \approx 0.2$ and $z \approx 1.3$ and provides baseline lensing-weighted distributions $n^i_{\rm PZ}(z) \propto \mathrm{d}n^i/\mathrm{d}z$.[^raw] To account for shear-dependent selection biases in [METACALIBRATION](../entities/metacalibration.md), photo-$z$'s are computed on both multi-object fitting (MOF) fluxes and on observed and artificially sheared Metacal fluxes ($\gamma_{1,2} = \pm 0.01$).[^raw]

Because direct spectroscopic validation is incomplete at the faint end of the DES Y1 source catalog, the mean redshifts of the four bins are calibrated via a shift parameter $\Delta z^i$ in $n^i(z) = n^i_{\rm PZ}(z - \Delta z^i)$ using 30-band [COSMOS](../entities/cosmos.md)2015 photometric redshifts from **LePhare** (`entities/lephare`, candidate) matched to DES galaxies in $griz$ flux, pre-seeing size, and lensing weight, and rescaled against spectroscopic redshifts via the Probability Integral Transform (PIT).[^raw] Combined with independent angular cross-correlation (WZ) constraints around 650,000 [redMaGiC](../entities/redmagic.md) galaxies ($0.15 < z < 0.9$) in the first three bins, the resulting $\Delta z^i$ uncertainties are subdominant to the DES Y1 cosmological error budget, and substituting [DNF](../entities/dnf.md) or the resampled COSMOS $n^i(z)$ shapes shifts inferred cosmological parameters by less than $10\%$ of the Y1 uncertainty.[^raw]

## Key Claims & Measurements
- **Sample sizes and footprint:** The DES Y1 weak-lensing source catalog contains $26~\text{million}$ galaxies over $1321~\mathrm{deg}^2$, calibrated alongside $650{,}000$ [redMaGiC](../entities/redmagic.md) lens galaxies at $0.15 < z < 0.9$.[^raw]
- **Combined mean-redshift uncertainties:** Combining COSMOS2015 resampling and clustering (WZ) constraints yields 68% CL uncertainties on the bin shifts of $\sigma_{\Delta z^i} = 0.015, 0.013, 0.011,$ and $0.022$ across the four tomographic bins ($\pm 0.011\text{--}0.022$).[^raw]
- **COSMOS2015 cross-matching:** Matching the DES `Y1A1 D04` catalog ($\approx 1~\mathrm{mag}$ deeper than typical DES Y1 data) to COSMOS2015 within a $1\farcs5$ radius leaves only $0.3\%$ unmatched and $0.4\%$ without $p^{\rm C30}(z)$, yielding $128{,}563$ galaxies with good DES Gold MOF photometry.[^raw]
- **COSMOS2015 PDF precision:** Typical 30-band $p^{\rm C30}(z)$ widths for DES source galaxies are $\approx 0.01(1+z)$, far narrower than DES $griz$ BPZ posteriors.[^raw]
- **Photometric calibration:** Stellar locus regression (SLR) zeropoint adjustments are $< 0.03~\mathrm{mag}$ for most of the data, with Galactic extinction adjustments of order $0.05~\mathrm{mag}$.[^raw]
- **Shape-insensitivity of $n^i(z)$:** Fitting a noiseless theoretical data vector generated from $n^i_{\rm COSMOS}(z)$ with the shifted-BPZ model $n^i_{\rm PZ}(z - \Delta z^i)$ shifts best-fit cosmological parameters by less than $10\%$ of the DES Y1 uncertainty.[^raw]
- **Alternative photo-$z$ consistency:** Repeating the pipeline with [DNF](../entities/dnf.md) instead of [BPZ](../entities/bpz.md) produces no discernible difference in cosmological parameter inferences.[^raw]

## Key Equations & Formalism
- **Shift parameterization of the tomographic redshift distribution:**
  $$n^i(z) = n^i_{\rm PZ}(z - \Delta z^i)$$
  where $n^i_{\rm PZ}(z)$ is the normalized distribution returned by the $griz$ photometric redshift code in bin $i$, and $\Delta z^i$ is a free shift parameter constrained by COSMOS and WZ validation.[^raw]
- **PIT-based rescaling of 30-band COSMOS2015 PDFs:**
  $$p^{\rm C30}(z) \rightarrow A \cdot p^{\rm C30}(z) \otimes \mathcal{N}(\mu,\sigma) + \frac{1-A}{\pi \gamma \left[ 1 + \left(\frac{z-(z_0+\mu)}{\gamma}\right)^2\right]}$$
  where $p^{\rm C30}(z)$ is convolved with a Gaussian of center $\mu$ and width $\sigma$ and mixed with a Cauchy tail of scale $\gamma$ around the original median $z_0$, with $\{A, \mu, \sigma, \gamma\}$ fit in six $i$-band `MAG_AUTO` bins ($\approx 4000$ spectra each) by minimizing the Kullback-Leibler divergence of the PIT histogram from uniformity.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift | dimensionless |
| $n^i(z)$ | Normalized redshift distribution of source galaxies in tomographic bin $i$ | dimensionless |
| $n^i_{\rm PZ}(z)$ | Initial lensing-weighted redshift distribution from $griz$ photo-$z$ code in bin $i$ | dimensionless |
| $\Delta z^i$ | Mean redshift shift parameter for tomographic bin $i$ | dimensionless |
| $\sigma_{\Delta z^i}$ | 68% CL uncertainty on $\Delta z^i$ | dimensionless |
| $p^{\rm PZ}(z)$ | Posterior redshift PDF for an individual galaxy from DES $griz$ photometry | dimensionless |
| $p^{\rm C30}(z)$ | 30-band photometric redshift PDF from COSMOS2015 | dimensionless |
| $c(z)$ | Cumulative distribution function (CDF) of $p^{\rm C30}(z)$, evaluated at $z_{\rm spec}$ as the PIT | dimensionless |
| $\gamma_{1,2}$ | Weak-lensing shear components ($\pm 0.01$ in Metacal artificial shearing) | dimensionless |
| $g, r, i, z$ | DECam broadband photometric filters | AB mag |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — Source of the $1321~\mathrm{deg}^2$ Y1 Gold catalog, `Y1A1 D04` COSMOS-field observations, and $26~\text{million}$ weak-lensing source galaxies.[^raw]
- [DECam](../entities/decam.md) — Instrument used for DES and community $griz$ imaging of the Y1 footprint and COSMOS field.[^raw]
- [COSMOS](../entities/cosmos.md) — COSMOS2015 30-band photometric redshift catalog ($128{,}563$ matched DES-detected galaxies) used for direct calibration.[^raw]
- [zCOSMOS](../entities/zcosmos.md) — Spectroscopic redshift subsample (including DR3 over $1.7~\mathrm{deg}^2$ to $z < 1.2$) used for PIT rescaling and validation.[^raw]
- [redMaGiC](../entities/redmagic.md) — Luminous red galaxy sample ($650{,}000$ galaxies at $0.15 < z < 0.9$) used as the reference sample for WZ clustering validation.[^raw]
- [BPZ](../entities/bpz.md) — Primary template-fitting photometric redshift code used for tomographic binning and $n^i_{\rm PZ}(z)$.[^raw]
- [DNF](../entities/dnf.md) — Alternative empirical photometric redshift algorithm used to verify insensitivity of cosmological inferences.[^raw]
- [METACALIBRATION](../entities/metacalibration.md) — Primary weak-lensing shear catalog and artificial-shearing pipeline ($\gamma_{1,2} = \pm 0.01$) requiring sheared photo-$z$ runs.[^raw]
- **imshape** (`entities/imshape`, candidate) — Secondary weak-lensing shear catalog used as a cross-check.[^raw]
- [ngmix](../entities/ngmix.md) — Multi-epoch, multi-band, multi-object fitting (MOF) software used to measure galaxy fluxes and sizes.[^raw]
- [SExtractor](../entities/sextractor.md) — Detection and initial photometry (`MAG_AUTO`) on coadded $r+i+z$ DES images.[^raw]
- **LePhare** (`entities/lephare`, candidate) — Template-fitting code used to produce the COSMOS2015 30-band $p^{\rm C30}(z)$ distributions.[^raw]
- [Buzzard](../entities/buzzard.md) — Simulated galaxy catalogs used to assess COSMOS sample-variance uncertainties (as shown in `buzzard_resampling.pdf`).[^raw]

## Entities Mentioned
- [DES](../entities/des.md) — Dark Energy Survey project and future full-survey ($\sim 4\times$ Y1 area) outlook.
- [DES Year 1](../entities/des-y1.md) — Primary survey dataset analyzed.
- [DECam](../entities/decam.md) — Camera used for $griz$ photometry.
- [COSMOS](../entities/cosmos.md) — External 30-band validation field and COSMOS2015 catalog.
- [zCOSMOS](../entities/zcosmos.md) — Spectroscopic survey in the COSMOS field.
- [redMaGiC](../entities/redmagic.md) — Reference red-galaxy catalog for clustering redshifts.
- [BPZ](../entities/bpz.md) — Primary photo-$z$ code.
- [DNF](../entities/dnf.md) — Secondary photo-$z$ code.
- [METACALIBRATION](../entities/metacalibration.md) — Primary shear catalog.
- **imshape** (`entities/imshape`, candidate) — Secondary shear catalog.
- [ngmix](../entities/ngmix.md) — MOF photometry pipeline.
- [SExtractor](../entities/sextractor.md) — Source detection and `MAG_AUTO` photometry.
- **LePhare** (`entities/lephare`, candidate) — COSMOS2015 photo-$z$ code.
- [Buzzard](../entities/buzzard.md) — Mock catalogs for sample-variance estimation.

## Concepts Covered
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — $griz$ photo-$z$ estimation (BPZ, DNF), tomographic binning, 30-band COSMOS2015 calibration, PIT rescaling, and WZ cross-correlation validation.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing source redshift distributions, shear selection bias correction in Metacal, and propagation of $n^i(z)$ uncertainties to cosmological inference.
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Cross-correlation of source galaxy shapes around redMaGiC lens positions in DES Y1.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF-convolved galaxy model fitting (`ngmix` MOF and Metacal Gaussian models) and pre-seeing galaxy sizes.

## Limitations & Caveats
- **Dominant COSMOS uncertainties:** The total uncertainty on $\Delta z^i$ is dominated by three comparable sources: sample variance from the small COSMOS footprint, sensitivity of lensing source selection to morphological parameters such as galaxy size, and systematic mismatches in the resampling algorithm.[^raw]
- **Subdominant COSMOS uncertainties:** Photometric calibration (SLR) errors in the single COSMOS field realization and finite subsample size from the DES Y1 shear catalogs contribute subdominantly.[^raw]
- **Unvalidated faint regime:** Direct spectroscopic validation of COSMOS2015 photo-$z$'s is not possible for the faintest DES-detected galaxies beyond the spectroscopic regime, requiring reliance on 30-band template coverage (supported by agreement with WZ in bins 1–3).[^raw]
- **Omitted SLR correction on Metacal fluxes:** Failure to apply SLR Galactic extinction adjustments to the Metacal fluxes used in BPZ introduces few-percent spatial fluctuations in depth and color calibration across the footprint, though using the source-weighted mean $n^i(z)$ renders the impact on 2-point correlation functions negligible for Y1.[^raw]
- **Future survey requirements:** For future DES analyses covering $\sim 4\times$ the Y1 area with $>2\times$ smaller uncertainties, the linear-shift approximation $n^i(z) = n^i_{\rm PZ}(z - \Delta z^i)$ will no longer suffice, and $n^i(z)$ uncertainties will become a dominant error source without improved calibration and inhomogeneity modeling.[^raw]

## Key Figures
- `cosmos30_zminchi2.pdf` — PIT histogram of COSMOS2015 $p^{\rm C30}(z)$ evaluated at $z_{\rm spec}$ before (blue) and after (orange) Gaussian+Cauchy rescaling compared against a uniform distribution (red dashed line).[^raw]
- `buzzard_resampling.pdf` — Buzzard mock resampling diagnostic for COSMOS sample variance.[^raw]
- `Deltaz2d.pdf` — Two-dimensional or tomographic $\Delta z$ comparison across redshift bins.[^raw]
- `cv_correlation.pdf` — Cosmic variance correlation diagnostic across redshift bins.[^raw]
- `dnf_sigmaz_z.pdf` — Redshift uncertainty $\sigma_z$ versus $z$ for the DNF photo-$z$ algorithm.[^raw]
- `matching_repetitions.pdf` — Diagnostic of matching repetitions in the COSMOS resampling procedure.[^raw]
- `pz_dndz01.pdf` — Comparison of tomographic $n^i(z)$ distributions.[^raw]
- `pz_dnf_dndz.pdf` — Comparison of BPZ and DNF tomographic $n^i(z)$ distributions.[^raw]
- `sigmaz_z.pdf` — Photo-$z$ scatter $\sigma_z$ as a function of redshift $z$.[^raw]

[^raw]: Hoyle, B. (2018). "Dark Energy Survey Year 1 Results: redshift distributions of the weak-lensing source galaxies." 2018MNRAS.478..592H.
