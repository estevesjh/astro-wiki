---
type: Source
title: "PRIMUS: One- and Two-halo Galactic Conformity at 0.2 &lt; z &lt; 1"
description: "Spectroscopic measurement of one-halo (5.3%, 3.6σ) and two-halo (1.1%, 2.5σ) galactic conformity at 0.2 < z < 1.0 using ~60,000 galaxies across five PRIMUS fields."
tags: ["galaxy-evolution", "galactic-conformity", "assembly-bias"]
aliases: ["2017ApJ...834...87B", "1608.05084"]
bibcode: "2017ApJ...834...87B"
arxiv: "1608.05084"
doi: "10.48550/arXiv.1608.05084"
year: 2017
first_author: "Berti, Angela M."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...834...87B"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...834...87B"
    title: "PRIMUS: One- and Two-halo Galactic Conformity at 0.2 &lt; z &lt; 1"
    author: "human:berti"
    last_modified: "2017-01-01T00:00:00Z"
---

# Berti (2017): PRIMUS: One- and Two-halo Galactic Conformity at 0.2 &lt; z &lt; 1

## Summary

Berti et al. (2017) present the first spectroscopic measurement of both one-halo and two-halo galactic conformity at intermediate redshift ($0.2 < z < 1.0$) out to a projected separation of $5~\mathrm{Mpc}$, using $60,071$ galaxies with robust redshifts ($Q \ge 3$) from the PRIsm MUlti-object Survey (**PRIMUS**, `entities/primus`, candidate) across five fields (CDFS, COSMOS, ES1, XMM-CFHTLS, and XMM-SXDS) totaling $\sim 5.5~\mathrm{deg}^2$.[^raw] By selecting star-forming and quiescent "isolated primary" (central) galaxies via isolation criteria and specific star formation rate (sSFR) cuts—and matching the two samples in both redshift and stellar mass—the authors control for correlations between quenched fraction, redshift, and stellar mass.[^raw]

The study detects a significant ($3.6\sigma$) one-halo conformity signal of $5.3\%$ (an excess of star-forming neighbors around star-forming central galaxies) on scales of $0$–$1~\mathrm{Mpc}$ and a $2.5\sigma$ two-halo conformity signal of $1.1\%$ on scales of $1$–$3~\mathrm{Mpc}$.[^raw] These signals are substantially weaker than those measured at $z < 0.2$ in [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), consistent with theoretical expectations in which galactic conformity arises from large-scale tidal fields and reflects [Assembly Bias](../concepts/assembly-bias.md).[^raw]

To probe the physical driver of two-halo conformity more directly, the authors also measure the star-forming fraction of isolated primary galaxies at fixed stellar mass ($10.1 < \log(M_*/M_\odot) < 11.0$) as a function of large-scale environment.[^raw] They find that central galaxies are more likely to be quenched in overdense environments independent of stellar mass, whereas the star formation efficiency (median sSFR) of star-forming central galaxies does not decline significantly with environment.[^raw] Finally, field-by-field comparisons demonstrate that cosmic variance dominates the error budget at intermediate redshift, underscoring the need for large, multi-field spectroscopic surveys at $z > 0.2$.[^raw]

## Key Claims & Measurements

- **Sample size and footprint:** The analysis uses $60,071$ galaxies ($M_* \gtrsim 10^{9.3}~M_\odot$) with robust redshifts ($Q \ge 3$, precision $\sigma_z / (1 + z) \sim 0.005$) at $0.2 < z < 1.0$ across five PRIMUS fields covering $\sim 5.5~\mathrm{deg}^2$ (from the full $9.1~\mathrm{deg}^2$, $\sim 120,000$-object survey).[^raw]
- **One-halo conformity detection:** An excess of star-forming neighbors around star-forming central galaxies of $5.3\%$ ($\sim 5\%$) is detected at $3.6\sigma$ ($>3\sigma$) on projected scales of $0$–$1~\mathrm{Mpc}$.[^raw]
- **Two-halo conformity detection:** An excess of star-forming neighbors around star-forming central galaxies of $1.1\%$ ($\sim 1\%$) is detected at $2.5\sigma$ on projected scales of $1$–$3~\mathrm{Mpc}$, representing the only detection of two-halo conformity at $z > 0.2$ at the time of publication.[^raw]
- **Comparison with SDSS:** Both the one-halo and two-halo conformity amplitudes at $0.2 < z < 1.0$ are weaker than those observed in [SDSS](../entities/sdss.md) at low redshift, consistent with models in which conformity is driven by large-scale tidal fields and decreases in strength with increasing redshift.[^raw]
- **Environmental quenching of centrals:** Across $10.1 < \log(M_*/M_\odot) < 11.0$, central galaxies are more likely to be quenched in overdense environments independent of stellar mass; roughly $8\%$ of isolated primaries reside in very overdense environments ($> 30$ neighbors within $\sim 4$ projected $\mathrm{Mpc}$), both in clusters and along large-scale filaments.[^raw]
- **Star formation efficiency of star-forming centrals:** As long as a central galaxy remains star-forming, its star formation efficiency does not significantly decline in high-density environments.[^raw]
- **Cosmic variance:** Cosmic variance across the five PRIMUS fields dominates the uncertainty on the conformity signal, limiting a $\sim 5.5~\mathrm{deg}^2$ survey to a $2.5\sigma$ two-halo detection and demonstrating that larger deep spectroscopic volumes (such as future Subaru PFS) are needed to constrain mass and redshift evolution at $z \sim 1$–$2$.[^raw]

## Key Equations & Formalism

*(Note: The detailed definitions of the isolated primary selection criteria, sSFR cuts, and conformity estimator equations reside in the middle sections of the source manuscript not included in the provided text excerpt; only relations explicitly present in the provided text are listed below.)*

- **PRIMUS spectroscopic redshift precision** (for quality $Q \ge 3$ spectra at spectral resolution $\lambda / \Delta\lambda \sim 40$):
  $$\frac{\sigma_z}{1 + z} \sim 0.005$$
  where $\sigma_z$ is the redshift uncertainty and $z$ is the galaxy redshift.[^raw]
- **Fiducial flat $\Lambda$CDM cosmology** assumed throughout the analysis:
  $$\Omega_{\mathrm{m}} = 0.3, \quad \Omega_{\Lambda} = 0.7$$
  with Hubble constant $H_0$, where $\Omega_{\mathrm{m}}$ is the matter density parameter and $\Omega_{\Lambda}$ is the dark energy density parameter.[^raw]
- **Stellar mass bins** used for environment and conformity comparisons:
  $$10.1 < \log(M_*/M_\odot) < 11.0 \quad (\text{environment analysis}), \qquad 9.5 < \log(M_*/M_\odot) < 10.8 \quad (\text{low-mass}), \qquad 10.8 < \log(M_*/M_\odot) < 12 \quad (\text{high-mass})$$
  where $M_*$ is the SED-derived galaxy stellar mass.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Galaxy redshift | dimensionless |
| $\sigma_z$ | Redshift uncertainty ($\sigma_z / (1+z) \sim 0.005$ in PRIMUS) | dimensionless |
| $Q$ | PRIMUS redshift quality flag ($Q \ge 3$ for robust redshifts) | dimensionless |
| $M_*$ | Galaxy stellar mass from SED fitting | $M_\odot$ |
| $\mathrm{SFR}$ | Galaxy star formation rate | $M_\odot\,\mathrm{yr}^{-1}$ |
| $\mathrm{sSFR}$ | Specific star formation rate ($\mathrm{SFR} / M_*$) | $\mathrm{yr}^{-1}$ |
| $R$ | Projected physical separation from an isolated primary galaxy | $\mathrm{Mpc}$ |
| $\Omega_{\mathrm{m}}$ | Present-day matter density parameter ($\Omega_{\mathrm{m}} = 0.3$) | dimensionless |
| $\Omega_{\Lambda}$ | Present-day dark energy density parameter ($\Omega_{\Lambda} = 0.7$) | dimensionless |
| $H_0$ | Present-day Hubble parameter | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used

- [PRIMUS](../entities/primus.md) — Primary spectroscopic redshift survey conducted with the IMACS spectrograph on the [Magellan I Baade 6.5-meter telescope](../entities/magellan.md), providing $60,071$ galaxies at $0.2 < z < 1.0$ with density-dependent, sparse-sampling, and post-targeting completeness weights.[^raw]
- [GALEX](../entities/galex.md) — Deep ultraviolet imaging used in SED fitting for stellar masses and SFRs across the five selected PRIMUS fields.[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — Mid-infrared IRAC imaging combined with UV, optical, and near-IR photometry for SED fitting.[^raw]
- **iSEDfit** (`entities/isedfit`, candidate) — IDL SED-fitting suite used to derive stellar masses and star formation rates from PRIMUS redshifts and multi-wavelength photometry.[^raw]

## Entities Mentioned

- [PRIMUS](../entities/primus.md) — Spectroscopic faint-galaxy redshift survey ($9.1~\mathrm{deg}^2$ total; $5.5~\mathrm{deg}^2$ subset analyzed here) at $0 < z < 1.2$.
- [Magellan I Baade 6.5-meter telescope](../entities/magellan.md) — Telescope at Las Campanas Observatory hosting the IMACS spectrograph used for PRIMUS.
- [GALEX](../entities/galex.md) — UV imaging survey providing multi-wavelength coverage for CDFS, COSMOS, ES1, and XMM-LSS fields.
- [Spitzer Space Telescope](../entities/spitzer.md) — Mid-IR IRAC imaging used for PRIMUS SED fitting.
- [COSMOS](../entities/cosmos.md) — One of the five PRIMUS science fields included in this study.
- [CFHTLS](../entities/cfhtls.md) — Photometric survey underlying the XMM-CFHTLS PRIMUS subfield.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray survey field (XMM-LSS / XMM-SXDS) used as two of the PRIMUS subfields.
- [DEEP2](../entities/deep2.md) — 02hr and 23hr fields in the broader PRIMUS footprint.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Low-redshift ($z < 0.2$) spectroscopic survey where one- and two-halo galactic conformity were previously detected.
- [BOSS](../entities/boss.md) — Spectroscopic survey to $z \sim 0.7$ limited to massive galaxies ($M_* \gtrsim 10^{10.5}~M_\odot$).
- [DESI](../entities/desi.md) — Upcoming wide-field ($14,000~\mathrm{deg}^2$) spectroscopic survey to $z \sim 0.4$ for bright ($r < 19.5$) galaxies.
- [Subaru](../entities/subaru.md) — Telescope hosting the upcoming Prime Focus Spectrograph (PFS) survey ($16~\mathrm{deg}^2$ at $1 < z < 2$), identified as the best candidate for future high-redshift conformity studies.
- [Bolshoi](../entities/bolshoi.md) — Dark matter $N$-body simulation ($250/h~\mathrm{Mpc}$ box, $2048^3$ particles) used in theoretical conformity and halo accretion conformity studies.
- [Illustris](../entities/illustris.md) — Hydrodynamical simulation in which one- and two-halo galactic conformity and halo age conformity were detected.
- **CDFS-SWIRE** (`entities/cdfs-swire`, candidate) — Chandra Deep Field South-SWIRE field included in the five-field PRIMUS sample.
- **ES1** (`entities/es1`, candidate) — European Large Area ISO Survey-South 1 field included in the five-field PRIMUS sample.
- **UKIDSS UDS** (`entities/ukidss-uds`, candidate) — $0.77~\mathrm{deg}^2$ photometric field used in prior intermediate-redshift conformity work (Hartley et al. 2015).

## Concepts Covered

- **Galactic Conformity** (`concepts/galactic-conformity`, candidate) — Correlation between the star-forming/quiescent state of central galaxies and their neighboring galaxies on one-halo ($0$–$1~\mathrm{Mpc}$) and two-halo ($1$–$3~\mathrm{Mpc}$) scales.
- [Assembly Bias](../concepts/assembly-bias.md) — Dependence of halo and galaxy clustering on properties beyond halo mass (such as formation time and large-scale tidal fields), proposed as the physical origin of two-halo conformity.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Shut-off of star formation in central and satellite galaxies; shown here to depend on large-scale environment for centrals at fixed stellar mass.
- [Halo Model](../concepts/halo-model.md) — Framework separating one-halo (central-satellite) and two-halo (inter-halo) correlations.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Mass-only halo occupation models, which are contradicted by galactic conformity at fixed halo mass.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Contrasted with PRIMUS spectroscopic redshifts, noting that photo-$z$ uncertainties and interloper contamination can bias conformity measurements.
- **Specific Star Formation Rate (sSFR)** (`concepts/specific-star-formation-rate`, candidate) — Primary observable used to separate star-forming and quiescent galaxies and to test environmental dependence of star formation efficiency.
- **Subhalo Abundance Matching (SHAM)** (`concepts/subhalo-abundance-matching`, candidate) — Modeling framework (including age matching) used in Bolshoi to connect two-halo conformity to central galaxy assembly bias.

## Limitations & Caveats

- **Cosmic variance:** Even across five spatially distinct fields totaling $\sim 5.5~\mathrm{deg}^2$, cosmic variance dominates the uncertainty and limits the two-halo detection to $2.5\sigma$, preventing definitive conclusions about the redshift or stellar mass evolution of conformity within PRIMUS alone.[^raw]
- **Stellar-mass vs. halo-mass control:** Because halo masses are not directly measured, central and neighbor samples are matched in stellar mass rather than halo mass; scatter in the stellar mass–halo mass relation can allow one-halo conformity to leak onto larger scales when averaging over halo masses.[^raw]
- **Interloper and central misidentification:** Although spectroscopic redshifts ($\sigma_z / (1+z) \sim 0.005$) substantially reduce contamination compared to photometric redshifts, isolation criteria in redshift space remain subject to residual projection and satellite-as-central misclassifications.[^raw]
- **Targeting and redshift incompleteness:** PRIMUS requires density-dependent, sparse-sampling, and post-targeting completeness weights to recover a statistically complete two-point sample, though mock tests in Skibba et al. (2014) indicate no systematic bias on correlation functions when weights are applied.[^raw]

## Key Figures

- `fig01_cone_diagrams.pdf` — Redshift-space cone diagrams of $Q \ge 3$ PRIMUS galaxies showing line-of-sight vs. RA physical distance, with star-forming galaxies in blue and quiescent galaxies in red.[^raw]
- `fig02_SFR_vs_mass.pdf` — Star formation rate versus stellar mass distribution for the PRIMUS sample.[^raw]
- `fig03_IPhist.pdf` — Distribution of isolated primary (central) galaxy properties.[^raw]
- `fig04_IPmatched.pdf` — Redshift- and stellar-mass-matched star-forming and quiescent isolated primary samples.[^raw]
- `fig05_IPcompare.pdf` — Comparison of isolated primary sample properties.[^raw]
- `fig06_SFfraction.pdf` — Neighboring star-forming galaxy fraction as a function of projected separation around star-forming vs. quiescent central galaxies.[^raw]
- `fig07_quartiles.pdf` — Conformity signal split by quartiles.[^raw]
- `fig08_error_comp.pdf` — Comparison of error estimation methods and cosmic variance.[^raw]
- `fig09_1and2halo_fields.pdf` — One-halo and two-halo conformity signals across individual PRIMUS fields.[^raw]
- `fig10_bin_comp.pdf` — Conformity signal comparison across redshift and stellar mass bins.[^raw]
- `fig11_environment1.pdf` — Star-forming fraction of central galaxies at fixed stellar mass as a function of large-scale environment.[^raw]
- `fig12_environment2.pdf` — Star formation efficiency of star-forming central galaxies as a function of large-scale environment.[^raw]

[^raw]: Berti, Angela M. (2017). "PRIMUS: One- and Two-halo Galactic Conformity at 0.2 &lt; z &lt; 1." 2017ApJ...834...87B.
