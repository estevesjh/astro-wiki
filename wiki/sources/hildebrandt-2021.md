---
type: Source
title: "KiDS-1000 catalogue: Redshift distributions and their calibration"
description: "Presents and calibrates the tomographic redshift distributions for the KiDS-1000 weak lensing source catalogue using self-organising maps and clustering redshifts."
tags: ["weak-lensing", "photometric-redshifts", "kids-1000"]
aliases: ["2021A&A...647A.124H", "2007.15635"]
bibcode: "2021A&A...647A.124H"
arxiv: "2007.15635"
doi: "10.1051/0004-6361/202039018"
year: 2021
first_author: "Hildebrandt, H."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:34Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021A&A...647A.124H"
sources:
  - id: "raw"
    resource: "../../raw/2021A&A...647A.124H"
    title: "KiDS-1000 catalogue: Redshift distributions and their calibration"
    author: "human:hildebrandt"
    last_modified: "2021-01-01T00:00:00Z"
---

# Hildebrandt (2021): KiDS-1000 catalogue: Redshift distributions and their calibration

## Summary
This paper presents the redshift distribution ($n(z)$) estimates and calibration for weak gravitational lensing source galaxies in the fourth data release of the Kilo-Degree Survey (KiDS-DR4, or KiDS-1000), covering $\sim 1000\,\mathrm{deg}^2$ with nine-band $ugriZYJHK_\mathrm{s}$ photometry from KiDS and VIKING.[^raw] Individual point photometric redshifts ($z_\mathrm{B}$) from BPZ are used to divide the source sample into five tomographic bins over $0.1 < z_\mathrm{B} \le 1.2$, while the ensemble redshift distributions are calibrated primarily by re-weighting deep spectroscopic reference catalogues with a self-organising map (SOM).[^raw] A "gold" selection restricts the KiDS-1000 sources to the volume of nine-dimensional magnitude space covered by the spectroscopic reference samples.[^raw]

To independently validate the SOM redshift distributions, the authors perform a clustering-redshift (CZ) analysis using angular cross-correlations against wide-area spectroscopic surveys (GAMA, BOSS, 2dFLenS, and WiggleZ) at low redshift ($0.1 < z_\mathrm{B} \le 0.7$) and deep pencil-beam surveys (zCOSMOS, DEEP2, and VVDS-Deep) at high redshift ($0.7 < z_\mathrm{B} \le 1.2$).[^raw] Both the SOM and CZ pipelines are tested on MICE mock catalogues to quantify residual biases, systematic errors (such as evolving galaxy bias and model bias), and inter-bin mean-redshift error covariances across 100 lines of sight.[^raw] No significant bias is found between the SOM $n(z)$ and the CZ measurements, and the SOM distributions re-calibrated by CZ provide an alternative $n(z)$ set for KiDS-1000 cosmological analyses.[^raw]

## Key Claims & Measurements
- **KiDS-1000 source catalogue:** Shapes are measured with *lens*fit for $31\,446\,584$ galaxies over an effective unmasked area of $777.4\,\mathrm{deg}^2$, with a weighted effective number density $n_\mathrm{eff} = 8.43\,\mathrm{arcmin}^{-2}$ and shape dispersion $\sigma_\epsilon = 0.273$.[^raw]
- **Full tomographic sample ($0.1 < z_\mathrm{B} \le 1.2$, bins 1–5):** Contains $27\,803\,720$ galaxies with $n_\mathrm{eff} = 7.66\,\mathrm{arcmin}^{-2}$ and $\sigma_\epsilon = 0.272$; after the SOM gold selection, $21\,262\,011$ galaxies remain with $n_\mathrm{eff,gold} = 6.17\,\mathrm{arcmin}^{-2}$, $\sigma_{\epsilon,\mathrm{gold}} = 0.265$, and retention ratio $n_\mathrm{eff,gold}/n_\mathrm{eff} = 0.80$.[^raw]
- **Per-bin properties (Table 1):**
  - Bin 1 ($0.1 < z_\mathrm{B} \le 0.3$): $N = 2\,814\,395$ ($n_\mathrm{eff} = 0.90\,\mathrm{arcmin}^{-2}$, $\sigma_\epsilon = 0.277$); gold $N_\mathrm{gold} = 1\,792\,136$ ($n_\mathrm{eff,gold} = 0.62\,\mathrm{arcmin}^{-2}$, $\sigma_{\epsilon,\mathrm{gold}} = 0.270$, $n_\mathrm{eff,gold}/n_\mathrm{eff} = 0.69$).[^raw]
  - Bin 2 ($0.3 < z_\mathrm{B} \le 0.5$): $N = 5\,612\,329$ ($n_\mathrm{eff} = 1.62\,\mathrm{arcmin}^{-2}$, $\sigma_\epsilon = 0.268$); gold $N_\mathrm{gold} = 3\,681\,319$ ($n_\mathrm{eff,gold} = 1.18\,\mathrm{arcmin}^{-2}$, $\sigma_{\epsilon,\mathrm{gold}} = 0.258$, $n_\mathrm{eff,gold}/n_\mathrm{eff} = 0.73$).[^raw]
  - Bin 3 ($0.5 < z_\mathrm{B} \le 0.7$): $N = 8\,184\,940$ ($n_\mathrm{eff} = 2.28\,\mathrm{arcmin}^{-2}$, $\sigma_\epsilon = 0.278$); gold $N_\mathrm{gold} = 6\,148\,102$ ($n_\mathrm{eff,gold} = 1.85\,\mathrm{arcmin}^{-2}$, $\sigma_{\epsilon,\mathrm{gold}} = 0.273$, $n_\mathrm{eff,gold}/n_\mathrm{eff} = 0.81$).[^raw]
  - Bin 4 ($0.7 < z_\mathrm{B} \le 0.9$): $N = 5\,797\,140$ ($n_\mathrm{eff} = 1.53\,\mathrm{arcmin}^{-2}$, $\sigma_\epsilon = 0.261$); gold $N_\mathrm{gold} = 4\,544\,395$ ($n_\mathrm{eff,gold} = 1.26\,\mathrm{arcmin}^{-2}$, $\sigma_{\epsilon,\mathrm{gold}} = 0.254$, $n_\mathrm{eff,gold}/n_\mathrm{eff} = 0.82$).[^raw]
  - Bin 5 ($0.9 < z_\mathrm{B} \le 1.2$): $N = 5\,394\,916$ ($n_\mathrm{eff} = 1.37\,\mathrm{arcmin}^{-2}$, $\sigma_\epsilon = 0.272$); gold $N_\mathrm{gold} = 5\,096\,059$ ($n_\mathrm{eff,gold} = 1.31\,\mathrm{arcmin}^{-2}$, $\sigma_{\epsilon,\mathrm{gold}} = 0.270$, $n_\mathrm{eff,gold}/n_\mathrm{eff} = 0.95$).[^raw]
- **SOM calibration accuracy:** Residual biases in the mean redshifts of all five tomographic bins are estimated from mock catalogues to be $\lesssim 0.01$ with uncertainties of $\sim 0.01$, improving by roughly a factor of $\sim 2$ over earlier direct re-weighting ($\sigma_{\langle z \rangle} \sim 0.02$).[^raw]
- **Clustering-$z$ validation:** Using $>300\,000$ spectroscopic reference objects across hundreds of square degrees, the CZ analysis finds no significant bias in the SOM $n(z)$ for any of the five tomographic bins in either the MICE mocks or the KiDS-1000 data, with combined mean-redshift uncertainties of $\sim 0.01\text{--}0.02$ (at most a factor of $\sim 2$ larger than the SOM-only uncertainties).[^raw]

## Key Equations & Formalism
- No explicit display equations appear in the provided text excerpt (Sections 3 and 4, which present the SOM re-weighting and clustering-$z$ formalism, are truncated in the input).[^raw]
- **Tomographic bin selection:** Source galaxies are binned by their BPZ peak photometric redshift $z_\mathrm{B}$ into four bins of width $\Delta z_\mathrm{B} = 0.2$ over $0.1 < z_\mathrm{B} \le 0.9$ and a fifth bin over $0.9 < z_\mathrm{B} \le 1.2$.[^raw]
- **Calibration target precision:** Stage-III weak lensing surveys require mean-redshift uncertainties of $\sigma_{\langle z \rangle} \sim 0.01$ per tomographic bin, whereas Stage-IV surveys (Euclid, LSST, RST) will require $\sigma_{\langle z \rangle} \sim 0.001\text{--}0.002$ along with accurate higher-order distribution shapes.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_\mathrm{B}$ | BPZ peak photometric redshift point estimate | dimensionless |
| $\Delta z_\mathrm{B}$ | Width of tomographic photo-$z$ bin | dimensionless ($\Delta z_\mathrm{B} = 0.2$ for bins 1–4) |
| $n(z)$ | Ensemble source redshift distribution | probability density in $z$ |
| $\sigma_{\langle z \rangle}$ | Uncertainty on the mean redshift of a tomographic bin | dimensionless |
| $N$ | Raw number of source galaxies in a bin | count |
| $N_\mathrm{gold}$ | Number of source galaxies passing SOM gold selection | count |
| $n_\mathrm{eff}$ | Weighted effective galaxy number density | $\mathrm{arcmin}^{-2}$ |
| $n_\mathrm{eff,gold}$ | Weighted effective number density of gold-selected galaxies | $\mathrm{arcmin}^{-2}$ |
| $\sigma_\epsilon$ | Galaxy ellipticity dispersion | dimensionless |
| $\sigma_{\epsilon,\mathrm{gold}}$ | Ellipticity dispersion of gold-selected galaxies | dimensionless |

## Data, Mocks & Tools Used
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — KiDS-DR4 (KiDS-1000) optical imaging and shear catalogue over $777.4\,\mathrm{deg}^2$ effective unmasked area.[^raw]
- [VIKING](../entities/viking.md) — Overlapping near-infrared $ZYJHK_\mathrm{s}$ imaging combined with KiDS optical $ugri$ bands.[^raw]
- [BPZ](../entities/bpz.md) — Template-based Bayesian photometric redshift code providing $z_\mathrm{B}$ for tomographic binning.[^raw]
- ***lens*fit** (`entities/lensfit`, candidate) — Shape measurement software producing source ellipticities and weights.[^raw]
- [COSMOS](../entities/cosmos.md) — Deep calibration field (zCOSMOS spectroscopy and CFHT $z$-band photometry substituting for VISTA $Z$-band).[^raw]
- [GAMA](../entities/gama.md) — GAMA-DR3 wide-area spectroscopy for low-$z$ CZ and G15Deep spectroscopy for SOM calibration.[^raw]
- [SDSS](../entities/sdss.md) / [BOSS](../entities/boss.md) — SDSS-DR12 BOSS spectroscopy used for wide-area CZ calibration (excluding SDSS-MGS and SDSS-QSO).[^raw]
- [2dFLenS](../entities/2dflens.md) — Wide-area Southern Hemisphere spectroscopy for CZ calibration.[^raw]
- **WiggleZ** (`entities/wigglez`, candidate) — Wide-area spectroscopy for CZ calibration.[^raw]
- **VVDS-Deep** (`entities/vvds-deep`, candidate), [DEEP2](../entities/deep2.md), and **CDFS** (`entities/cdfs`, candidate) — Deep spectroscopic samples for SOM colour calibration and high-$z$ CZ calibration.[^raw]
- **MICE** (`entities/mice`, candidate) — Mock galaxy catalogues (100 lines of sight, $z < 1.4$) used to validate SOM and CZ biases and estimate inter-bin error covariances.[^raw]

## Entities Mentioned
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Primary survey (KiDS-DR4 / KiDS-1000) and [KiDS-DR3](../entities/kids-dr3.md) (KV450 comparison).
- [DES](../entities/des.md) — Stage-III weak lensing survey comparison.
- [HSC](../entities/hsc.md) — Stage-III weak lensing survey comparison.
- [Euclid](../entities/euclid.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), and [Nancy Grace Roman Space Telescope (RST)](../entities/roman.md) — Stage-IV weak lensing surveys setting future $\sigma_{\langle z \rangle}$ requirements.
- [Planck](../entities/planck.md) — CMB reference for cosmological parameter tension context.
- [DESI](../entities/desi.md), [4MOST](../entities/4most.md), **WEAVE** (`entities/weave`, candidate), **PFS** (`entities/pfs`, candidate), **C3R2** (`entities/c3r2`, candidate), **PAUS** (`entities/paus`, candidate), **J-PAS** (`entities/j-pas`, candidate) — Ongoing/upcoming spectroscopic and narrow-band calibration surveys discussed for future work.

## Concepts Covered
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Individual $z_\mathrm{B}$ estimation via template fitting and ensemble $n(z)$ calibration via empirical/ML re-weighting.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary weak lensing cosmological observable relying on accurate tomographic $n(z)$.
- **Self-Organising Map (SOM)** (`concepts/self-organising-map`, candidate) — Dimensionality-reduction re-weighting of spectroscopic reference samples and gold selection in nine-band magnitude space.
- **Clustering Redshifts (CZ)** (`concepts/clustering-redshifts`, candidate) — Angular cross-correlation redshift calibration independent of colour/magnitude space.
- [Galaxy Bias](../concepts/galaxy-bias.md) — Redshift evolution of reference-sample galaxy bias as the primary systematic nuisance in CZ.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Inter-bin mean-redshift uncertainty correlations estimated from 100 MICE lines of sight.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF-corrected nine-band photometry and PSF ellipticity correlations with photo-$z$ accuracy.
- [Bayesian Inference](../concepts/bayesian-inference.md) — BPZ photo-$z$ estimation and future Bayesian-hierarchical integration of redshift calibration.
- [S8 Tension](../concepts/s8-tension.md) — Sensitivity of Planck vs. weak lensing tension to switching from DIR to SOM calibration.

## Limitations & Caveats
- **MICE mock redshift limit:** Mock galaxy catalogues used to validate SOM and CZ biases only extend to $z < 1.4$.[^raw]
- **Gold selection trade-off:** Enforcing spectroscopic coverage in nine-dimensional magnitude space removes $\sim 20\%$ of the weighted source sample overall ($n_\mathrm{eff,gold}/n_\mathrm{eff} = 0.80$, ranging from $0.69$ in bin 1 to $0.95$ in bin 5).[^raw]
- **CZ systematic uncertainties:** Clustering-$z$ results are sensitive to evolving galaxy bias, combining spectroscopic surveys with heterogeneous redshift ranges, densities, and footprints, and model bias when fitting an imperfect SOM $n(z)$ template.[^raw]
- **COSMOS $Z$-band substitution:** Because COSMOS lacks VISTA $Z$-band imaging, CFHT $z$-band photometry is substituted, and Gaussian noise is added to deeper calibration fields to match KiDS+VIKING depth.[^raw]
- **Spatial homogeneity and higher-order moments:** Spatial variations of $n(z)$ with observing conditions and higher-order moments of $n(z)$ are neglected at Stage-III precision but will be required for Stage-IV surveys.[^raw]

## Key Figures
- `SOM_2row.png` — Figure from the SOM redshift calibration section (details in truncated Sect. 3).
- `CC_K1000_2row.png` — Figure showing clustering-redshift measurements on KiDS-1000 data (details in truncated Sect. 4).
- `CC_MICE_2row.png` — Figure showing clustering-redshift validation on MICE mock catalogues (details in truncated Sect. 4).
- `CC_MICE_gold_idealisedall_crosscorr_global_corr.png` — Figure comparing idealised and realistic cross-correlation calibration on MICE gold samples (details in truncated Sect. 4).
- `cc_toy_model.png` — Figure illustrating the clustering-redshift toy model (details in truncated Sect. 4).
- `parameters_SOM_corr.png` — Figure showing parameter constraints/shifts for SOM calibration (details in truncated sections).
- `parameters_final_corr.png` — Figure showing final calibrated redshift distribution parameters (details in truncated sections).

[^raw]: Hildebrandt, H. (2021). "KiDS-1000 catalogue: Redshift distributions and their calibration." 2021A&A...647A.124H.
