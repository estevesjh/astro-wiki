---
type: Source
title: "The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses"
description: "Revisits the weak lensing mass calibration of 50 massive galaxy clusters in the Canadian Cluster Comparison Project with image-simulation shape calibration and 29-band COSMOS/UltraVISTA source redshifts, finding a Planck hydrostatic mass bias of 1 - b = 0.76 +/- 0.05 (stat) +/- 0.06 (syst)."
tags: ["cluster-cosmology", "weak-lensing", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["2015MNRAS.449..685H", "1502.01883"]
bibcode: "2015MNRAS.449..685H"
arxiv: "1502.01883"
doi: "10.1093/mnras/stv275"
year: 2015
first_author: "Hoekstra, Henk"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:14:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.449..685H"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.449..685H"
    title: "The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses"
    author: "human:hoekstra"
    last_modified: "2015-01-01T00:00:00Z"
---

# Hoekstra (2015): The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses

## Summary

This paper revisits the weak gravitational lensing mass measurements of 50 massive galaxy clusters ($0.15 < z < 0.55$) from the Canadian Cluster Comparison Project (CCCP), originally analyzed in Hoekstra et al. (2012), to resolve a $\sim 20\%$ discrepancy relative to Weighing the Giants (WtG) mass estimates and to quantify key systematic uncertainties.[^raw] Using extensive image simulations populated with single-Sérsic galaxy profiles from GEMS $F606W$ imaging and a truncated Rayleigh ellipticity distribution, the authors calibrate the KSB shape measurement pipeline empirically as a function of signal-to-noise ratio and size, demonstrating that omitting faint unresolved galaxies ($>1.5\text{ mag}$ below the source magnitude limit $22 < m_r < 25$) causes multiplicative shear bias to be underestimated.[^raw]

The source redshift distribution is updated using 29-band photometric redshift catalogs in the COSMOS field incorporating deep near-infrared observations from UltraVISTA, which increases the mean source redshift and lowers the inferred cluster masses by $\sim 4\%$ relative to the earlier analysis.[^raw] Photometric redshift uncertainty remains the dominant systematic error budget, exceeding the $\le 2\%$ residual shape-measurement uncertainty and the $2\%$ profile-assumption uncertainty on deprojected $M_{500}$ masses.[^raw] Cross-checking 37 clusters overlapping with the *Planck* Sunyaev-Zel'dovich (SZ) catalog yields a hydrostatic mass bias $1 - b = 0.76 \pm 0.05\,\mathrm{(stat)} \pm 0.06\,\mathrm{(syst)}$ and a self-similar $M_{500}^{\rm WL}\text{--}Y_{500}$ scaling relation, indicating that hydrostatic mass bias alone does not resolve the tension between *Planck* cluster counts and primary CMB cosmology.[^raw]

## Key Claims & Measurements

- **Shape measurement systematic uncertainty:** Empirical KSB calibration from image simulations reduces the residual systematic uncertainty from shape measurements to at most $2\%$, provided simulated galaxy counts extend at least $1.5\text{ mag}$ fainter than the source limit ($22 < m_r < 25$).[^raw]
- **Source redshift impact & total systematic error:** Updating the source $n(z)$ with 29-band COSMOS + UltraVISTA NIR photometry lowers CCCP cluster masses by $\sim 4\%$; total systematic uncertainty on projected aperture masses is $4.2\%$ at $z = 0.2$, rising to $8.5\%$ at $z = 0.55$, while deprojection to $M_{500}$ adds a $2\%$ density-profile systematic uncertainty.[^raw]
- **Comparison with Weighing the Giants (WtG):** Across 18 overlapping clusters fit with an NFW profile ($c = 4$, $0.75\text{--}3\,h_{70}^{-1}\,\mathrm{Mpc}$), CCCP masses are $8 \pm 4\%$ lower than WtG ($6\%$ when matched to the WtG source redshift distribution), while direct comparison of tangential reduced shear catalogs yields $\langle g_T^{\rm CCCP} / g_T^{\rm WtG} \rangle = 0.991 \pm 0.018$.[^raw]
- **Cross-telescope consistency:** Analysis of Subaru imaging for Abell 1758 and 6 clusters in common with Umetsu et al. (2014) agrees with the CFHT-based CCCP mass estimates.[^raw]
- ***Planck* hydrostatic mass bias:** For 37 overlapping *Planck* SZ clusters, $1 - b = 0.76 \pm 0.05\,\mathrm{(stat)} \pm 0.06\,\mathrm{(syst)}$ with $(28 \pm 6)\%$ intrinsic scatter ($1 - b = 0.78 \pm 0.07$ for $\mathrm{SNR} > 7$ and $1 - b = 0.69 \pm 0.05$ for $\mathrm{SNR} < 7$); refitting WtG yields $1 - b = 0.62 \pm 0.04$ with $(26 \pm 5)\%$ scatter.[^raw]
- **Mass-dependent hydrostatic bias:** Power-law fitting across the 37 overlapping clusters gives $M_{\it Planck}/(10^{15}\,h_{70}^{-1}\,M_\odot) = (0.76 \pm 0.04)\,(M_{\rm CCCP}/10^{15}\,h_{70}^{-1}\,M_\odot)^{0.64 \pm 0.17}$ with $(21 \pm 4)\%$ intrinsic scatter.[^raw]
- **Weak-lensing mass–SZ scaling relation:** Fitting $M_{500}^{\rm WL}$ against *Planck* $Y_{500}$ yields a normalization of $1.01 \pm 0.06$, slope $0.53 \pm 0.13$, and $(27 \pm 6)\%$ intrinsic scatter using independent apertures, and $0.98 \pm 0.05$, slope $0.64 \pm 0.12$, and $(22 \pm 7)\%$ intrinsic scatter when $Y$ is evaluated within $r_{500}^{\rm WL}$ (consistent with the self-similar slope of $0.6$).[^raw]

## Key Equations & Formalism

- **Linear shear bias parameterization:**
  $$\gamma_i^{\rm obs} = (1 + \mu)\gamma_i^{\rm true} + c$$
  where $\mu$ is the multiplicative shear bias from PSF size/noise effects and $c$ is the additive bias from residual PSF anisotropy.[^raw]

- **Weighted ensemble shear estimator (KSB):**
  $$\langle\gamma_i\rangle = \frac{\sum w_i e_i / \tilde{P}^\gamma}{\sum w_i}, \quad w_i = \frac{1}{\langle \epsilon^2 \rangle + \left(\sigma_e / \tilde{P}^\gamma\right)^2}$$
  where $e_i$ are the PSF-corrected galaxy polarizations, $\tilde{P}^\gamma$ is the shear polarizability, $\sigma_e \propto 1/\nu$ is the polarization measurement uncertainty, and $\langle\epsilon^2\rangle^{1/2} = 0.25$ is the adopted intrinsic ellipticity dispersion.[^raw]

- **Input ellipticity distribution for image simulations:**
  $$P(\epsilon, \epsilon_0) = \frac{\epsilon}{\epsilon_0^2} e^{-\epsilon^2 / (2\epsilon_0^2)} \quad (\text{truncated at } \epsilon > 0.9)$$
  where $\epsilon = (a-b)/(a+b)$ is the galaxy ellipticity and $\epsilon_0 = 0.35$ is the fiducial scale parameter matching GEMS at moderate ellipticities.[^raw]

- **Power-law $M_{500}^{\rm WL}\text{--}Y(r_{500}^{\rm WL})$ scaling relation:**
  $$\frac{M_{500}^{\rm WL}}{10^{15}\,h_{70}^{-1}\,{\rm M}_\odot} = (0.98 \pm 0.05) \times \left(\frac{10^4 D_{\rm ang}^2 Y(r_{500}^{\rm WL})}{E(z)^{2/3}\,{\rm Mpc}^2}\right)^{0.64 \pm 0.12}$$
  where $D_{\rm ang}$ is the angular diameter distance, $E(z) = H(z)/H_0$, and $Y(r_{500}^{\rm WL})$ is the integrated SZ signal within the weak-lensing aperture $r_{500}^{\rm WL}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\gamma_i^{\rm obs}, \gamma_i^{\rm true}$ | Observed and true shear components | dimensionless |
| $\mu$ | Multiplicative shear bias | dimensionless |
| $c$ | Additive shear bias | dimensionless |
| $e_1, e_2$ | Galaxy polarization components from quadrupole moments $I_{ij}$ | dimensionless |
| $\tilde{P}^\gamma$ | Shear polarizability | dimensionless |
| $\nu$ | Object detection signal-to-noise ratio (SNR) | dimensionless |
| $\epsilon, \epsilon_0$ | Galaxy ellipticity $(a-b)/(a+b)$ and Rayleigh scale parameter | dimensionless |
| $g_T$ | Azimuthally averaged tangential reduced shear | dimensionless |
| $M_{500}^{\rm WL}$ | Deprojected weak lensing mass within $r_{500}^{\rm WL}$ | $10^{15}\,h_{70}^{-1}\,M_\odot$ |
| $1 - b$ | Ratio of *Planck* hydrostatic mass to weak lensing mass ($M_{\it Planck}/M_{\rm WL}$) | dimensionless |
| $Y_{500}$ | Integrated Compton-$y$ SZ signal within $r_{500}$ | $\mathrm{Mpc}^2$ (via $D_{\rm ang}^2 Y_{500}$) |
| $E(z)$ | Normalized Hubble parameter $H(z)/H_0$ | dimensionless ($\Omega_m=0.3, \Omega_\Lambda=0.7$) |

## Data, Mocks & Tools Used

- **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate) — primary sample of 50 clusters ($0.15 < z < 0.55$, 20 archival + 30 CFHT) analyzed for weak lensing masses.[^raw]
- [Canada-France-Hawaii Telescope (CFHT)](../entities/cfht.md) — $r'$-band imaging (1-hour total integration) for the CCCP cluster sample.[^raw]
- [Subaru Telescope](../entities/subaru.md) — archival SuprimeCam imaging of Abell 1758 and 6 clusters overlapping with Umetsu et al. (2014) used for cross-telescope pipeline validation.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — GEMS $F606W$ single-Sérsic galaxy catalog (`galfit`) providing joint size, magnitude, and Sérsic index distributions for the image simulations, plus COSMOS morphology reference.[^raw]
- [COSMOS / UltraVISTA](../entities/cosmos.md) — 29-band photometric redshift catalog including 5 deep UltraVISTA NIR bands used to determine the source redshift distribution.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — 2013 *Planck* SZ cluster catalog (`PlanckXXIX`) providing 37 overlapping clusters for $1 - b$ and $M_{500}^{\rm WL}\text{--}Y_{500}$ calibration.[^raw]
- **Weighing the Giants (WtG)** (`entities/wtg`, candidate) — external weak lensing cluster catalog (18 overlapping clusters) and tangential shear catalogs used for direct shear and mass cross-checks.[^raw]
- **KSB** (`entities/ksb`, candidate) — moment-based shape measurement algorithm (Kaiser, Squires & Broadhurst 1995; Luppino & Kaiser 1997; Hoekstra et al. 1998, 2000) calibrated on custom image simulations.[^raw]

## Entities Mentioned

- [Planck Collaboration / CMB](../entities/planck.md) — primary CMB and SZ cluster count cosmology tension and $Y_{500}$ catalog.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — GEMS and COSMOS high-resolution imaging.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — wide-angle SZ cluster survey context.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — wide-angle SZ cluster survey context.[^raw]
- **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate) — 50-cluster weak lensing sample.[^raw]
- **Weighing the Giants (WtG)** (`entities/wtg`, candidate) — overlapping weak lensing mass and shear catalog.[^raw]
- [Local Cluster Substructure Survey (LoCuSS)](../entities/locuss.md) — Subaru weak lensing cluster survey context.[^raw]
- **STEP (Shear TEsting Programme)** (`entities/step`, candidate) — STEP1/STEP2 blind shear benchmarks compared against the new simulations.[^raw]
- **GREAT (Gravitational Lensing Accuracy Testing)** (`entities/great`, candidate) — GREAT08, GREAT10, and GREAT3 shape-measurement benchmarks.[^raw]

## Concepts Covered

- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — motivation for percent-level mass calibration of cluster scaling relations.[^raw]
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — calibration of *Planck* hydrostatic masses and $M_{500}^{\rm WL}\text{--}Y_{500}$ scaling.[^raw]
- [Mass-observable / richness-mass scaling relation](../concepts/mass-richness-relation.md) — power-law scaling relations and intrinsic scatter ($\sim 21\text{--}28\%$) between lensing mass and SZ observables.[^raw]
- [1-halo + 2-halo + halo-matter correlation model](../concepts/halo-model.md) — NFW profile fitting ($c = 4$) and deprojection to $M_{500}$.[^raw]
- **Weak Lensing Shape Measurement Bias** (`concepts/shape-measurement-bias`, candidate) — SNR- and size-dependent multiplicative bias $\mu$ and sensitivity to simulation input depth.[^raw]
- **Photometric Redshift Systematics** (`concepts/photo-z-systematics`, candidate) — dominant $4.2\%\text{--}8.5\%$ mass systematic from source $n(z)$ uncertainty.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — constraint $1 - b = 0.76 \pm 0.05 \pm 0.06$ for *Planck* clusters.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF size dilution and anisotropy residuals in moment-based shear estimation.[^raw]

## Limitations & Caveats

- **Faint-galaxy completeness in image simulations:** GEMS input counts become incomplete above $m_r > 25.5$; omitting galaxies fainter than the $22 < m_r < 25$ source limit biases the inferred multiplicative shear correction low.[^raw]
- **Parametric galaxy morphologies and ellipticity:** Image simulations adopt single-Sérsic profiles and a truncated Rayleigh ellipticity distribution ($\epsilon_0 = 0.35$, independent of galaxy type) rather than full postage-stamp morphologies, though sensitivity to Sérsic index is found to be small.[^raw]
- **Lack of field-by-field source photo-$z$s:** Applying a single COSMOS/UltraVISTA source redshift distribution rather than cluster-field multi-band photometric redshifts leaves $n(z)$ uncertainty as the dominant systematic ($4.2\%$ at $z = 0.2$ to $8.5\%$ at $z = 0.55$).[^raw]
- **Malmquist and selection bias on SZ scaling relations:** Low-significance *Planck* SZ detections combined with $(21\text{--}28)\%$ intrinsic scatter bias the observed average SZ signal high; no selection correction is applied to the $M_{500}^{\rm WL}\text{--}Y_{500}$ fits because CCCP is not a strictly flux-limited sample.[^raw]

## Key Figures

- `alpha_eps.eps`, `bnu_eps.eps`, `bnu_nu.eps` — image-simulation shear bias diagnostics as a function of ellipticity and detection SNR $\nu$ (available in `raw/`).[^raw]
- `bias_cor.eps`, `bias_cor_profile.eps`, `bias_cor_seeing.eps` — empirically corrected multiplicative shear bias across profile and seeing parameters (available in `raw/`).[^raw]
- `bias_edist.eps`, `bias_m.eps`, `bias_mlim_pl.eps`, `bias_profile.eps`, `bias_psfan.eps`, `bias_rh_nu.eps`, `bias_seeing.eps`, `bias_starden.eps` — sensitivity of KSB shear bias to input ellipticity distribution, magnitude, limiting magnitude, Sérsic profile, PSF anisotropy, size/SNR, seeing, and stellar density (available in `raw/`).[^raw]
- `beta_mag.eps` — lensing efficiency $\beta$ as a function of magnitude from the updated source redshift distribution (available in `raw/`).[^raw]

[^raw]: Hoekstra, Henk (2015). "The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses." 2015MNRAS.449..685H.
