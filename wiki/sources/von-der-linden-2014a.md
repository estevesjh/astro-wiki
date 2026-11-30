---
type: Source
title: "Weighing the Giants - I. Weak-lensing masses for 51 massive galaxy clusters: project overview, data analysis methods and cluster images"
description: "Overview, data reduction, shear calibration, and miscentering analysis for blind weak-lensing mass measurements of 51 X-ray-luminous galaxy clusters at 0.15 <= z <= 0.7 using Subaru Suprime-Cam and CFHT MegaPrime."
tags: ["cluster-cosmology", "weak-lensing", "mass-calibration"]
aliases: ["2014MNRAS.439....2V", "1208.0597"]
bibcode: "2014MNRAS.439....2V"
arxiv: "1208.0597"
doi: "10.1093/mnras/stt1945"
year: 2014
first_author: "von der Linden, Anja"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.439....2V"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.439....2V"
    title: "Weighing the Giants - I. Weak-lensing masses for 51 massive galaxy clusters: project overview, data analysis methods and cluster images"
    author: "human:von-der-linden"
    last_modified: "2014-01-01T00:00:00Z"
---

# von der Linden (2014): Weighing the Giants - I. Weak-lensing masses for 51 massive galaxy clusters: project overview, data analysis methods and cluster images

## Summary
This paper introduces the *Weighing the Giants* project, which measures weak-lensing masses for 51 of the most X-ray-luminous galaxy clusters known over the redshift range $0.15 \lesssim z_{\rm Cl} \lesssim 0.7$ (with half of the sample at $z > 0.4$) in order to provide an absolute mass calibration for X-ray and other cluster mass proxies in cosmological cluster count experiments.[^raw] Target clusters are drawn from X-ray catalogs based on the ROSAT All-Sky Survey (MACS, BCS, and REFLEX) and observed with wide-field optical imaging from Subaru Suprime-Cam and CFHT MegaPrime in at least three bands per cluster, with at least five bands for a subset of 27 clusters to enable photometric redshift estimation for individual background galaxies.[^raw]

To guard against confirmation bias, the lensing mass analysis was conducted blindly with respect to X-ray and other independent mass proxies by multiplying non-lensing mass estimates by a random unrevealed factor during intermediate comparisons; unblinding occurred only for literature lensing masses after internal review of Papers I–III, while X-ray and other mass proxies remained blinded at the completion of this paper.[^raw] The authors detail the Suprime-Cam data reduction, object detection, KSB-based shear measurement with STEP2 simulation calibration (accounting for signal-to-noise, object size, and correlated noise), multi-wavelength cluster maps, and an explicit test of cluster centering using X-ray centroids versus Brightest Cluster Galaxies (BCGs).[^raw]

## Key Claims & Measurements
- **Sample size and redshift coverage:** The sample comprises 51 X-ray-luminous clusters spanning $0.15 \lesssim z_{\rm Cl} \lesssim 0.7$, with half at $z > 0.4$, representing the largest homogeneous weak-lensing cluster mass dataset to date at the time of publication.[^raw]
- **Multi-band imaging and photo-$z$ subset:** All 51 clusters have wide-field Subaru and CFHT imaging in at least 3 filters, and 27 clusters have imaging in at least 5 filters to support individual galaxy photometric redshifts.[^raw]
- **Statistical and systematic precision:** While intrinsic 3D weak-lensing mass scatter from projection and triaxiality is $\sim 25\text{--}30\%$, a sample of $\sim 50$ clusters reduces the statistical uncertainty on the mean cluster mass (or mass-proxy ratio) to $\sim 5\%$; combined with Paper III's Bayesian mass estimator (tested on COSMOS to $\le 2\%$ mean bias), the final systematic-plus-statistical precision on the mean cluster mass is $7\%$.[^raw]
- **BCG vs. X-ray centroid offsets:** The median projected offset between the X-ray flux centroid and the BCG across the sample is $20\text{ kpc}$, with manual BCG identification corrections required in 4 out of 51 clusters.[^raw]
- **Impact of miscentering on lensing mass:** Fitting tangential shear profiles between $0.75\text{ Mpc}$ and $3\text{ Mpc}$, weak-lensing masses centered on the BCG versus the X-ray centroid have a mean mass ratio of $0.999 \pm 0.002$; for offsets $\lesssim 100\text{ kpc}$, the two mass estimates typically agree within $5\%$.[^raw]
- **KSB shear calibration:** Shear bias in the KSB method is found to be a strong function of both signal-to-noise ratio and object size even after rejecting low-S/N galaxies, requiring object-by-object shear calibration.[^raw]

## Key Equations & Formalism
- **X-ray thermal energy proxy:**
  $$Y_{\rm X} = M_{\rm gas} T_{\rm X}$$
  where $M_{\rm gas}$ is the intracluster gas mass and $T_{\rm X}$ is the X-ray temperature of the intracluster medium, used as a low-scatter mass proxy requiring absolute weak-lensing calibration.[^raw]
- **Fiducial cosmological model:**
  $$\Omega_{\rm m} = 0.3, \quad H_0 = 100\,h\,\mathrm{km\,s^{-1}\,Mpc^{-1}} \quad (h = 0.7)$$
  in a flat $\Lambda$CDM cosmology adopted throughout the paper for distance and physical scale calculations (detailed shear-calibration and Bayesian mass-fitting equations are presented in the full text and Paper III).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm Cl}$ | Cluster redshift | dimensionless |
| $\sigma_8$ | Amplitude of matter fluctuations | dimensionless |
| $\Omega_{\rm m}$ | Mean matter density parameter | dimensionless; fiducial $0.3$ |
| $\Omega_{\rm DE}$ | Dark energy density parameter | dimensionless |
| $w$ | Dark energy equation of state parameter | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$; $100\,h$ with $h=0.7$ |
| $T_{\rm X}$ | Intracluster medium X-ray temperature | keV |
| $M_{\rm gas}$ | Cluster gas mass | $M_\odot$ |
| $Y_{\rm X}$ | X-ray thermal energy proxy ($M_{\rm gas} T_{\rm X}$) | $M_\odot\,\mathrm{keV}$ |
| $r_{500}$, $r_{2500}$ | Overdensity radii enclosing 500 or 2500 times critical density | Mpc |

## Data, Mocks & Tools Used
- [Subaru Telescope](../entities/subaru.md) — primary wide-field optical imaging (via Suprime-Cam) for weak-lensing shape measurements and multi-band photometry.[^raw]
- **CFHT MegaPrime / MegaCam** (`entities/cfht-megaprime`, candidate) — wide-field optical imaging complementing Subaru observations across the 51-cluster sample.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — parent X-ray all-sky survey catalogs (**MACS**, **BCS**, **REFLEX**) from which the 51 target clusters are selected.[^raw]
- [Chandra](../entities/chandra.md) — X-ray imaging providing X-ray centroids and emission maps for comparison with optical light and weak-lensing mass maps.[^raw]
- [COSMOS](../entities/cosmos.md) — reference field with deep photometry used to test the Bayesian weak-lensing mass estimation method.[^raw]
- [SDSS](../entities/sdss.md) — external photometry used for position-dependent flux zero-point calibration when available.[^raw]
- **STEP2** (`entities/step2`, candidate) — weak-lensing image simulation suite used to calibrate the KSB shear estimator as a function of S/N, object size, and correlated noise.[^raw]

## Entities Mentioned
- [Subaru Telescope](../entities/subaru.md) — primary optical imaging facility for the cluster sample.[^raw]
- [ROSAT](../entities/rosat.md) — X-ray observatory underlying the target selection catalogs.[^raw]
- [RASS](../entities/rass.md) — ROSAT All-Sky Survey basis for MACS, BCS, and REFLEX.[^raw]
- [Chandra](../entities/chandra.md) — X-ray observatory providing cluster centroids and emission maps.[^raw]
- [HST](../entities/hst.md) — referenced for prior high-redshift and moderate-luminosity cluster weak-lensing studies and archival support.[^raw]
- [COSMOS](../entities/cosmos.md) — survey field used for weak-lensing mass method validation and cited for group centering studies.[^raw]
- [SDSS](../entities/sdss.md) — survey used for photometric zero-point calibration.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — SZ cluster survey motivating high-redshift weak-lensing mass calibration.[^raw]
- [ACT](../entities/act.md) — millimeter SZ cluster survey motivating mass calibration.[^raw]
- [Planck](../entities/planck.md) — CMB/SZ cluster survey motivating mass calibration.[^raw]
- [DES](../entities/des.md) — upcoming optical cluster survey motivating mass calibration.[^raw]
- [eROSITA](../entities/erosita.md) — upcoming X-ray cluster survey motivating mass calibration.[^raw]
- **MACS / BCS / REFLEX** (`entities/macs`, candidate) — X-ray cluster catalogs supplying the 51-cluster sample.[^raw]
- [LoCuSS](../entities/locuss.md) — earlier wide-field weak-lensing cluster comparison project cited in the introduction.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — primary scientific motivation: using cluster counts and mass-observable scaling relations to constrain $\sigma_8$, $\Omega_{\rm m}$, $\Omega_{\rm DE}$, and $w$.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — calibrating X-ray ($T_{\rm X}$, $M_{\rm gas}$, $Y_{\rm X}$) and SZ mass proxies with absolute weak-lensing masses.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — $5\text{--}10\%$ bias at $r_{2500}$ and $20\text{--}30\%$ at $r \gtrsim r_{500}$ in X-ray hydrostatic masses due to non-thermal pressure support.[^raw]
- [Miscentering](../concepts/miscentering.md) — explicit comparison of BCG vs. X-ray centroids ($20\text{ kpc}$ median offset; $0.999 \pm 0.002$ mean mass ratio).[^raw]
- [Projection Effects](../concepts/projection-effects.md) — $\sim 25\text{--}30\%$ intrinsic scatter in individual 3D weak-lensing mass estimates from triaxiality and line-of-sight structure.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — multi-band ($5+$ filter) photo-$z$ estimation for background source galaxies at $z_{\rm Cl} \gtrsim 0.4$.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — correction of PSF anisotropy, isotropic smearing, and star-flat/scattered-light effects in wide-field cameras.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — 3D halo mass distribution to which projected 2D lensing masses must be related.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — spherically symmetric density profile fitted to tangential shear profiles to break the mass-sheet degeneracy.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — central galaxy identification, blue cool-core BCGs, and offset distribution relative to X-ray centroids.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — blind analysis protocol and full-$P(z)$ Bayesian weak-lensing mass estimator previewed for Paper III.[^raw]

## Limitations & Caveats
- **Intrinsic 3D mass scatter:** Projection effects, correlated large-scale structure, and halo triaxiality induce $\sim 25\text{--}30\%$ intrinsic scatter in individual cluster weak-lensing mass estimates, limiting single-cluster precision.[^raw]
- **High-redshift background approximation:** Assuming a single effective source redshift biases mass measurements for clusters at $z_{\rm Cl} \gtrsim 0.4$, necessitating individual photometric redshifts (available for 27 of the 51 clusters with $\ge 5$ bands).[^raw]
- **Bimodal mergers and centering:** While miscentering is negligible for offsets $\lesssim 100\text{ kpc}$, extreme bimodal mergers show larger dispersion between BCG-centered and X-ray-centered mass estimates.[^raw]
- **Selection-function differences:** The X-ray-luminous sample is not directly representative of lower-mass optically selected cluster samples, where automated BCG misidentification rates and $\sim 0.4\text{ Mpc}$ offsets are larger.[^raw]
- **Blinding scope:** In very early exploratory stages prior to the final pipeline, crude mass estimates for $\lesssim 20\%$ of the clusters were examined unblinded; final masses were derived blindly with respect to X-ray proxies.[^raw]

## Key Figures
- `MACS0025-12_W-J-V_good_PshstPsmst_9rm_idl.pdf` — diagnostic plot of stellar size/PSF properties in the `W-J-V` band for MACS0025-12.[^raw]
- `MACS0025-12_psfcorr_pretty.pdf` — PSF anisotropy correction diagnostic for MACS0025-12.[^raw]
- `MACS0025-12_rh_mag_pretty_lores.jpg` — half-light radius versus magnitude diagram for star-galaxy separation in MACS0025-12.[^raw]
- `MACS0647_autocorr.png` — autocorrelation diagnostic plot for MACS0647.[^raw]
- `MACS1621+38_24arcmin_b4_VIz_fig_qr.jpg` — wide-field 24 arcmin three-color (`VIz`) optical image of MACS1621+38.[^raw]
- `MACS1621+38_24arcmin_b4_VIz_lenscon_fig_qr.jpg` — `VIz` optical image of MACS1621+38 overlaid with weak-lensing mass contours.[^raw]
- `MACS1621+38_24arcmin_b4_VIz_lightcon_fig_qr.jpg` — `VIz` optical image of MACS1621+38 overlaid with red-sequence optical light contours.[^raw]
- `MACS1621+38_24arcmin_b4_VIz_xraycon_fig_qr.jpg` — `VIz` optical image of MACS1621+38 overlaid with X-ray emission contours.[^raw]
- `MACS1621+38_mapmax_gtprofile.pdf` — tangential shear profile and mass-map peak comparison for MACS1621+38.[^raw]
- `OCFS_lores.jpg` — wide-field camera image/flat-field diagnostic (`OCFS`).[^raw]
- `OCFS_sub_lores.jpg` — subtracted wide-field image/flat-field diagnostic (`OCFS_sub`).[^raw]
- `OCFSR_sub_lores.jpg` — subtracted wide-field image/flat-field diagnostic (`OCFSR_sub`).[^raw]
- `PshstPsmst_pretty.png` — PSF smear and star-selection diagnostic plot.[^raw]
- `W-C-RC_DOMEFLAT_SET3_SET2.jpg` — comparison of `W-C-RC` dome flats between Suprime-Cam detector sets 3 and 2.[^raw]
- `astrom_offset_early.jpg` — astrometric offset diagnostic for early Suprime-Cam data.[^raw]

[^raw]: von der Linden, Anja (2014). "Weighing the Giants - I. Weak-lensing masses for 51 massive galaxy clusters: project overview, data analysis methods and cluster images." 2014MNRAS.439....2V.
