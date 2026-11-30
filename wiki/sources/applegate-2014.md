---
type: Source
title: "Weighing the Giants - III. Methods and measurements of accurate galaxy cluster weak-lensing masses"
description: "Measures weak-lensing masses for 51 massive X-ray-selected galaxy clusters (0.15 < z < 0.7) using a cross-calibrated color-cut method and a new full photometric redshift posterior P(z) method, controlling systematic uncertainty on the sample mean mass to ~7%."
tags: ["weak-lensing", "cluster-cosmology", "photometric-redshifts"]
aliases: ["2014MNRAS.439...48A", "1208.0605"]
bibcode: "2014MNRAS.439...48A"
arxiv: "1208.0605"
doi: "10.1093/mnras/stt2129"
year: 2014
first_author: "Applegate, Douglas E."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:24Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.439...48A"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.439...48A"
    title: "Weighing the Giants - III. Methods and measurements of accurate galaxy cluster weak-lensing masses"
    author: "human:applegate"
    last_modified: "2014-01-01T00:00:00Z"
---

# Applegate (2014): Weighing the Giants - III. Methods and measurements of accurate galaxy cluster weak-lensing masses

## Summary
This paper, the third in the *Weighing the Giants* series, presents weak-lensing mass measurements for 51 of the most X-ray luminous galaxy clusters known, spanning redshifts $0.15 \lesssim z_{\rm cl} \lesssim 0.7$.[^raw] The sample is drawn largely from the X-ray selected cosmological cluster sample of Mantz et al. (2010) and the relaxed cluster sample of Allen et al. (2008), with optical imaging obtained in at least three broad filters for all 51 clusters and at least five filters for 27 clusters using SuprimeCam at the Subaru Telescope and MegaPrime at the Canada-France-Hawaii Telescope (CFHT).[^raw] All measurements assume a flat $\Lambda$CDM reference cosmology with $\Omega_{\rm m} = 0.3$, $\Omega_{\Lambda} = 0.7$, and $H_0 = 100\,h\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ with $h = 0.7$.[^raw]

To measure cluster masses without relying on single-point photometric redshift estimates—which the authors show introduce redshift-dependent mass biases exceeding 5%—the paper introduces a new "P(z)" framework that incorporates the full individual galaxy photometric redshift posterior probability distributions $P(z)$ for the 27 clusters with five-or-more-filter photometry.[^raw] Using simulations based on the COSMOS-30 catalog, the authors demonstrate that the $P(z)$ method controls systematic biases on the sample mean mass from photometric redshift uncertainties to better than 2%–3% over $0.15 < z < 0.7$.[^raw]

For the full sample of 51 clusters, masses are also measured using an improved "color-cut" method calibrated against the COSMOS-30 deep field.[^raw] By cross-calibrating the color-cut masses against the $P(z)$ masses on the 27-cluster subsample, the authors find a mean mass ratio of $1.00 \pm 0.04$ and constrain the total systematic uncertainty on the mean mass of the full 51-cluster sample to $\approx 7\%$.[^raw] The analysis was conducted blindly with respect to X-ray masses and prior literature lensing masses to prevent observer's bias.[^raw]

## Key Claims & Measurements
- Weak-lensing masses are reported for 51 X-ray luminous clusters ($M_{500} > 10^{15}\,M_{\odot}$) spanning $0.15 \lesssim z_{\rm cl} \lesssim 0.7$, with 27 fields having at least five-filter photometry.[^raw]
- Using COSMOS-30 simulations with $BVRiz$ photometry, the $P(z)$ method controls systematic bias in the sample mean mass due to photometric redshift uncertainties to better than 2% (and better than 3% in abstract-level bounds) over $0.15 < z < 0.7$.[^raw]
- Photometric redshift point estimators from the literature produce systematic mass biases in excess of 5% with significant redshift dependencies over $0.15 < z < 0.7$.[^raw]
- Cross-calibration between the color-cut and $P(z)$ methods yields an excellent mean mass ratio of $1.00 \pm 0.04$ (with an initial pre-fix ratio of $\beta = 0.998^{+0.044}_{-0.042}$ prior to updating MACS1731+22).[^raw]
- The total systematic uncertainty on the mean mass across all 51 clusters is controlled to $\approx 7\%$, which is sufficient to improve cosmological constraints relative to the $\approx 15\%$ mass calibration uncertainty of contemporary ROSAT-based X-ray cluster surveys.[^raw]
- Individual cluster weak-lensing mass measurements carry $\approx 20\%\text{--}25\%$ scatter from triaxiality, correlated structure, and uncorrelated line-of-sight structure, in addition to statistical shape-noise uncertainties ($\approx 30\%$ total precision per cluster).[^raw]
- Updated mass measurement for MACS1731+22 after removing frames with seeing $< 0.45''$ left conclusions unchanged (initial comparison value was $23.9^{+2.3}_{-2.4} \times 10^{14}\,M_{\odot}$).[^raw]
- Literature comparison shows Pedersen & Dahle (2007) masses are on average 10–40% higher than Weighing the Giants masses, attributed to their small field-of-view ($\sim 0.9\text{--}3\text{ arcmin}$) probing inner cluster regions excluded by the 2.5–4 arcmin inner radial cut-off used here, as well as uncalibrated shear bias at large shear.[^raw]

## Key Equations & Formalism
- Theoretical reduced shear $\bm{g}(\vec{\theta})$ for a single lens plane and background source at redshift $z_b$:
  $$\bm{g}\left(\vec{\theta}\right) = \frac{\beta_s(z_b)\,\bm{\gamma}_{\infty}\left(\vec{\theta}\right)}{1 - \beta_s(z_b)\,\kappa_{\infty}\left(\vec{\theta}\right)}$$
  where $\bm{\gamma}_{\infty}(\vec{\theta})$ and $\kappa_{\infty}(\vec{\theta})$ are the gravitational shear and convergence evaluated at angular position $\vec{\theta}$ for a source at infinite redshift.[^raw]
- Background-source redshift dependence via the angular diameter distance ratio $\beta_s$:
  $$\beta_s = \frac{D_{LS}}{D_S}\frac{D_{\infty}}{D_{L,\infty}}$$
  where $D_{LS}$ is the angular diameter distance between lens and source, $D_S$ is the distance to the source, and $D_{L,\infty}$ and $D_{\infty}$ are the angular diameter distances from the lens and the observer to a source at infinite redshift, respectively.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm cl}$ | Cluster lens redshift | dimensionless |
| $z_b$ | Background source galaxy redshift | dimensionless |
| $\bm{g}(\vec{\theta})$ | Reduced gravitational shear at position $\vec{\theta}$ | dimensionless |
| $\bm{\gamma}_{\infty}(\vec{\theta})$ | Gravitational shear for a source at infinite redshift | dimensionless |
| $\kappa_{\infty}(\vec{\theta})$ | Convergence for a source at infinite redshift | dimensionless |
| $\beta_s(z_b)$ | Ratio of angular diameter distances scaling lensing strength | dimensionless |
| $D_{LS}, D_S, D_{L,\infty}, D_{\infty}$ | Angular diameter distances (lens-source, observer-source, lens-$\infty$, observer-$\infty$) | Mpc |
| $r_s$ | NFW profile scale radius | Mpc |
| $c_{200}$ | NFW concentration parameter, $r_{200}/r_s$ | dimensionless |
| $M_{500}$ | Spherical overdensity mass within $r_{500}$ | $M_{\odot}$ |
| $r_{\rm h}, r_{\rm h}^{*}$ | Galaxy and stellar median half-light radius | pixels |
| $r_g$ | KSB Gaussian filter scale radius | pixels |
| $P^g$ | Shear susceptibility tensor/scalar | dimensionless |
| $P(z)$ | Photometric redshift posterior probability distribution | dimensionless |

## Data, Mocks & Tools Used
- [Subaru Telescope](../entities/subaru.md) — SuprimeCam optical imaging of the cluster sample in 3 to $\ge 5$ broad filters.[^raw]
- **CFHT MegaPrime** (`entities/cfht-megaprime`, candidate) — Optical imaging for part of the 51-cluster sample.[^raw]
- [THELI](../entities/theli.md) — Modified GaBoDS/Theli pipeline used for raw CCD image reduction.[^raw]
- [SExtractor](../entities/sextractor.md) — Object detection in the reduced optical images.[^raw]
- **analyseldac** (`entities/analyseldac`, candidate) — KSB-based galaxy shape measurement and shear catalog production.[^raw]
- **STEP2** (`entities/step2`, candidate) — Simulations used to calibrate shear measurements.[^raw]
- [BPZ](../entities/bpz.md) — Photometric redshift estimation producing $P(z)$ posteriors and $i^+$ template interpolation.[^raw]
- [COSMOS](../entities/cosmos.md) — COSMOS-30 photometric redshift catalog ($i^+ < 25.0$) used as the reference deep field for color-cut calibration and $P(z)$ simulation tests.[^raw]

## Entities Mentioned
- [Subaru Telescope](../entities/subaru.md) — Primary telescope for SuprimeCam cluster imaging.[^raw]
- [Chandra](../entities/chandra.md) — X-ray observatory providing cluster calibrations and funding awards.[^raw]
- [ROSAT](../entities/rosat.md) — X-ray survey source for contemporary cluster cosmology samples.[^raw]
- [REFLEX](../entities/reflex.md) — ROSAT-based X-ray cluster survey referenced for $\sigma_8$ calibration context.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Future optical survey requiring 5% absolute mass calibration.[^raw]
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — Submillimetre cluster survey requiring weak-lensing mass calibration and high-$z$ follow-up.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — Future X-ray cluster survey requiring weak-lensing mass calibration.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide, deep 6-band imaging survey suited to the $P(z)$ method.[^raw]
- [LoCuSS](../entities/locuss.md) — Weak-lensing cluster survey team acknowledged for literature comparison discussions.[^raw]
- [SDSS](../entities/sdss.md) — SDSS-III acknowledged in funding/data acknowledgments.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Programs HST-AR-12654.01-A, HST-GO-12009.02-A, and HST-GO-11100.02-A acknowledged.[^raw]

## Concepts Covered
- [Weak Lensing DeltaSigma / Shear](../concepts/weak-lensing-deltasigma.md) — Reduced shear profile fitting for cluster mass measurements.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Full $P(z)$ posterior distributions vs. point estimators and COSMOS-30 calibration.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Spherical NFW mass model fitted to tangential reduced shear to break the mass-sheet degeneracy.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Average concentration measurement for massive clusters using $c_{200}$.[^raw]
- [Mass-Richness / Observable Scaling Relation](../concepts/mass-richness-relation.md) — Motivation for absolute weak-lensing calibration of X-ray and optical mass proxies.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological parameter ($\sigma_8$, dark energy) dependence on absolute cluster mass calibration.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Non-thermal pressure support in X-ray cluster mass estimates motivating weak-lensing calibration.[^raw]
- [Miscentering](../concepts/miscentering.md) — Noted as a potentially dominant systematic in stacked cluster analyses.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF half-light radius size cuts ($r_{\rm h} \ge 1.15\,r_{\rm h}^*$) and seeing checks.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Suggested as another probe that could benefit from the $P(z)$ statistical approach.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Dark energy equation of state constraints from cluster counts.[^raw]

## Limitations & Caveats
- The color-cut method cannot independently quantify systematic uncertainties without cross-calibration (e.g., against $P(z)$) and can suffer 5–10% shifts in mean mass from deep-field mismatch; its viability at $z \ge 0.7$ at the 2% level is uncertain.[^raw]
- The $1.00 \pm 0.04$ cross-calibration applies specifically to the implemented color-cut pipeline, filter sets, and cluster redshift range ($0.15 < z < 0.7$) of this study.[^raw]
- Catalogs are restricted to $i^+ < 25.0$ to match the COSMOS-30 completeness limit, as fainter objects have large photo-$z$ uncertainties and significant outlier fractions.[^raw]
- Dominant remaining systematic uncertainties on shear calibration and the NFW mass model are limited by available STEP-like and large-volume dark matter simulations rather than data.[^raw]
- Extension of the $P(z)$ method to higher redshifts ($z > 0.5$) requires adding near-infrared filters and larger, well-calibrated multi-band deep fields with spectroscopic validation to push systematics below 2%.[^raw]

## Key Figures
- `MACS0417-11_ncounts.eps` — Number of background galaxies in the MACS0417-11 field as a function of $R_{\rm C}$ magnitude after successive lensing quality cuts ($r_{\rm h} \ge 1.15\,r_{\rm h}^*$, $S/N \ge 3$, KSB/shear cuts, and $i^+ < 25$ completeness cut).[^raw]
- `MACS0417-11_cmds_pretty.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `MACS0417-11_numdens_pretty.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `allclusters_concen.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `aveerr_redshift.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `clustersims_bvriz_contam_compare.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `clustersims_pointest_pz_compare.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `data_bmode_scatter.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `fitstack_pretty.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `imag_split.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `masses_compare_bardeau07.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `masses_compare_hoekstra12_map.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `masses_compare_okabe10.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `masses_compare_pedersen07.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]
- `ml_cc_comp_z.eps` — Additional figure present in the raw corpus (not detailed in the provided text excerpt).[^raw]

[^raw]: Applegate, Douglas E. (2014). "Weighing the Giants - III. Methods and measurements of accurate galaxy cluster weak-lensing masses." 2014MNRAS.439...48A.
