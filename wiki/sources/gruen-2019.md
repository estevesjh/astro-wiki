---
type: Source
title: "Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing"
description: "Quantifies the bias in weak lensing cluster mass estimates caused by diffuse intracluster light contaminating the photometry and photometric redshifts of background source galaxies."
tags: ["weak-lensing", "intracluster-light", "photometric-redshifts", "author-selection"]
author_selection: true
aliases: ["2019MNRAS.488.4389G", "1809.04599"]
bibcode: "2019MNRAS.488.4389G"
arxiv: "1809.04599"
doi: "10.1093/mnras/stz2036"
year: 2019
first_author: "Gruen, D."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.488.4389G"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.488.4389G"
    title: "Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing"
    author: "human:gruen"
    last_modified: "2019-01-01T00:00:00Z"
---

# Gruen (2019): Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing

## Summary
This paper investigates how diffuse intracluster light (ICL) in galaxy clusters contaminates the measured fluxes and colors of background lensing source galaxies, thereby biasing their photometric redshift (photo-$z$) estimates and the inferred critical surface mass density (via the lensing distance ratio $\beta = D_{ds}/D_s$).[^raw] Adding passive-galaxy-like ICL flux introduces a mild cluster rest-frame D4000 break to the observed spectral energy distribution of source galaxies—particularly affecting star-forming galaxies with weak intrinsic breaks—which shifts estimated source redshift distributions and biases weak lensing cluster mass measurements.[^raw]

The authors construct a conservative two-component surface brightness model for diffuse cluster light as a function of cluster mass $M_{200m}$, cluster redshift $z_d$, projected physical radius $r$, and survey detection/deblending limit $m^{\rm lim}$.[^raw] The first component, *pure* ICL from unbound stars, is based on [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) stacked measurements and rescaled in mass and redshift assuming self-similarity ($r/r_{200m}$), fixed physical stellar mass density, and passive stellar evolution.[^raw] The second component models light from undetected cluster member galaxies fainter than $m^{\rm lim}$ by fitting a power law to detected [redMaPPer](../entities/redmapper.md) member fluxes and extrapolating with a Schechter luminosity function ($\alpha = -1$).[^raw]

Combining the ICL surface brightness model with an empirical photo-$z$ bias prescription calibrated on CFHTLS Deep photometry, the study evaluates the resulting lensing bias for both DES-like and LSST-like surveys.[^raw] For DES-like cluster lensing ($i' \le 23.5$ sources, member deblending to $i' = 22.5$), the photo-$z$ bias from ICL is negligible ($< 1\%$–$2\%$) outside a cluster-centric radius of $200\ \mathrm{kpc}$.[^raw] For deeper LSST-like source catalogs ($i' = 25$), $1\%$ biases extend to roughly twice the radius in massive clusters, indicating that more conservative radial/magnitude cuts or composite SED modeling will be needed for percent-level accuracy.[^raw]

## Key Claims & Measurements
- **Cosmological convention:** Distances and lensing amplitudes are computed in a flat $\Lambda$CDM cosmology with $\Omega_{m,0} = 0.27$ and $H_0 = 70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$.[^raw]
- **ICL stellar mass fraction:** In the [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) sample of $\sim 300$ clusters ($z_{\rm fid} = 0.25$, $M_{200m}^{\rm fid} = 3 \times 10^{14} M_\odot$), pure ICL together with the central galaxy accounts for $\sim 40\%$ of the total cluster stellar mass.[^raw]
- **DECam PSF scattered light:** 97% of the DECam PSF light is contained within a $5''$ radius, and PSF scattering alters the derived ICL profile by less than 5% across the relevant radial and redshift ranges.[^raw]
- **Cluster member flux scaling:** Fitting DES $r'$-band `SExtractor` `AUTO` fluxes of [redMaPPer](../entities/redmapper.md) members across $20 < \lambda < 140$, $0.1 < z < 0.8$, and $20 < r < 1000\ \mathrm{kpc}$ (with pivots $\tilde{r} = 240\ \mathrm{kpc}$, $\tilde{\lambda} = 40$, $\tilde{z}_d = 0.5$) yields $a = 9.95 \pm 0.12\ \mathrm{nJy\ arcsec^{-2}}$, $b_r = 1.205 \pm 0.010$, $b_\lambda = -0.831 \pm 0.037$, and $b_z = 8.96 \pm 0.10$ with reduced $\chi^2 = 1.5$.[^raw]
- **Faint-end luminosity correction:** For a Schechter luminosity function with $\alpha = -1$, $\sim 18\%$ of total cluster member flux resides in galaxies fainter than $0.2 L_\star$, requiring a rescaling factor $I(0.2 L^\star, \infty) / I(0, \infty) = 1.22$ to convert bright [redMaPPer](../entities/redmapper.md) member light to total member light, while $>99\%$ of total flux comes from members brighter than $m^\star + 5$.[^raw]
- **Undetected member contribution:** With a conservative DES Y1 Gold deblending limit of $i' = 22.5$, undetected members contribute 10–40% of total diffuse ICL at lower mass/redshift, but dominate the ICL budget for $M_{200m} = 10^{15} M_\odot$ at $z_d > 0.6$; for LSST, this component is negligible due to deeper completeness.[^raw]
- **Color sensitivity:** Making the ICL $0.1\ \mathrm{mag}$ bluer in the $g$ band (reflecting lower metallicity) reduces the predicted photo-$z$ bias by less than 5% at all studied cluster redshifts.[^raw]
- **DES-like survey lensing bias:** With cluster masses up to $M_{200m} = 10^{15} M_\odot$, member deblending down to $i' = 22.5$, and source galaxies with $i' \le 23.5$, the ICL photo-$z$ bias outside $r \ge 200\ \mathrm{kpc}$ is $< 1\%$ for $M_{200m} \sim 3 \times 10^{14} M_\odot$ and $< 2\%$ for $M_{200m} \sim 10^{15} M_\odot$.[^raw]
- **LSST-like survey lensing bias:** For deeper source catalogs reaching $i' = 25$, $1\%$ lensing bias in massive clusters occurs at approximately twice the cluster-centric radius compared to the DES-like configuration.[^raw]

## Key Equations & Formalism
- **Total diffuse ICL surface brightness:**
  $$f_{\rm ICL}(M_{200m}, z_{d}, r, m^{\rm lim}) = f_{\rm pure\; ICL}(M_{200m}, z_{d}, r) + f_{\rm undetected}(M_{200m}, z_{d}, r, m^{\rm lim})$$
  where $M_{200m}$ is cluster mass, $z_d$ is cluster redshift, $r$ is projected physical radius, and $m^{\rm lim}$ is the survey member-detection magnitude limit.[^raw]
- **Mass, redshift, and band rescaling of pure ICL:**
  $$f_{\rm pure\; ICL}^{i'}(M_{200m}, z_{d}, r) = f_{\rm ICL}^{\rm Zhang}\left(r \left(\frac{M_{200m}}{M_{200m}^{\rm fid}}\right)^{-1/3}\right) \left(\frac{D_{A}(z_d)}{D_{A}(z_{\rm fid})}\right)^2 10^{-0.4\left(m_{i',z_d}-m_{\rm fid}\right)}$$
  where $f_{\rm ICL}^{\rm Zhang}(r)$ is the fiducial DES Y1 profile at $M_{200m}^{\rm fid} = 3 \times 10^{14} M_\odot$ and $z_{\rm fid} = 0.25$, $D_A$ is the angular diameter distance, and $m_{i', z_d} - m_{\rm fid}$ is the passive-evolution magnitude offset between CFHT $i'$ at $z_d$ and DES $r'$ at $z_{\rm fid}$.[^raw]
- **Undetected cluster member surface brightness:**
  $$f_{\rm undetected}(M_{200m}, z_{d}, r, m^{\rm lim}) = f_{\rm members}(M_{200m}, z_{d}, r) \, S(z_d, m^{\rm lim}, \infty)$$
  where $S(z_d, m^{\rm lim}, \infty) = \Gamma(1, 10^{0.4(m^\star - m^{\rm lim})})$ is the fraction of integrated Schechter luminosity ($\alpha = -1$) fainter than $m^{\rm lim}$.[^raw]
- **Power-law model for detected cluster member light:**
  $$f_{\rm members}(\lambda, z_{d}, r) = a \left(\frac{r}{\tilde{r}}\right)^{-b_r} \left(\frac{\lambda}{\tilde{\lambda}}\right)^{-b_\lambda} \left(\frac{1+z_d}{1+\tilde{z}_d}\right)^{-b_z}$$
  where $\lambda$ is optical richness, with pivots $\tilde{r} = 240\ \mathrm{kpc}$, $\tilde{\lambda} = 40$, and $\tilde{z}_d = 0.5$.[^raw]
- **Lensing distance ratio:**
  $$\beta = \frac{D_{ds}}{D_s}$$
  where $D_{ds}$ and $D_s$ are the angular diameter distances between lens and source and from observer to source, respectively.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $f_{\rm ICL}$ | Total diffuse intracluster light surface brightness | $\mathrm{nJy\ arcsec^{-2}}$ ($3.63\ \mathrm{nJy\ arcsec^{-2}} = 30\ \mathrm{mag\ arcsec^{-2}}$) |
| $f_{\rm pure\; ICL}$ | Surface brightness of unbound ICL stars | $\mathrm{nJy\ arcsec^{-2}}$ |
| $f_{\rm undetected}$ | Surface brightness from undetected cluster member galaxies | $\mathrm{nJy\ arcsec^{-2}}$ |
| $f_{\rm members}$ | Total surface brightness of cluster member galaxies | $\mathrm{nJy\ arcsec^{-2}}$ |
| $M_{200m}$ | Cluster mass within $200\times$ mean matter density | $M_\odot$ ($H_0 = 70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$) |
| $z_d, z_s$ | Lens (cluster) and source galaxy redshifts | dimensionless |
| $r$ | Projected physical/comoving distance from cluster center | $\mathrm{kpc}$ |
| $m^{\rm lim}$ | Magnitude limit for cluster member detection/deblending | AB mag |
| $\lambda$ | Optical cluster richness from redMaPPer | dimensionless |
| $D_A(z)$ | Angular diameter distance to redshift $z$ | physical / angular scale |
| $\beta$ | Lensing geometric efficiency ratio $D_{ds}/D_s$ | dimensionless |
| $\alpha$ | Faint-end slope of the Schechter luminosity function | dimensionless ($\alpha = -1$) |
| $m^\star$ | Characteristic apparent magnitude of cluster luminosity function | AB mag |
| $\hat{q}$ | Estimated value of any quantity $q$ | same as $q$ |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — source of the stacked pure ICL profile, redMaPPer member fluxes, and Gold catalog magnitude limit ($i' = 22.5$).[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster and membership-probability catalog ($20 < \lambda < 140$, $0.1 < z < 0.8$) used to fit $f_{\rm members}$ and normalize the mass-richness scaling.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 redMaPPer catalog at $z = 0.2$ used to normalize the characteristic magnitude $m^\star(z_d)$.[^raw]
- [CFHTLS Deep](../entities/cfhtls.md) — $u^\star g' r' i' z'$ photometry and photo-$z$ catalog used to calibrate how diffuse flux biases $\hat{\beta}$.[^raw]
- [SExtractor](../entities/sextractor.md) — `AUTO` and `DETMODEL` photometry algorithms used in DES Y1 flux measurements and leakage calibration.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — primary survey context for ICL modeling and lensing bias assessment.[^raw]
- [DES Year 1](../entities/des-y1.md) — provides the pure ICL measurement, Gold catalog completeness limit, and redMaPPer cluster catalog.[^raw]
- [DES Year 3](../entities/des-y3.md) — target future DES lensing analysis regime discussed for source magnitude cuts.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — future deep survey benchmark ($i' \approx 25$) evaluated for ICL photo-$z$ bias.[^raw]
- [redMaPPer](../entities/redmapper.md) — cluster finder providing cluster centers, richness $\lambda$, and member probabilities.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 catalog used for $m^\star$ normalization.[^raw]
- [HSC](../entities/hsc-y3.md) — mentioned among ongoing wide-field weak lensing surveys.[^raw]
- [KiDS](../entities/kids.md) — mentioned among ongoing weak lensing surveys.[^raw]
- [Euclid](../entities/euclid.md) — mentioned among future weak lensing surveys.[^raw]
- [WFIRST](../entities/wfirst.md) — mentioned among future weak lensing surveys.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — acknowledged for grant support.[^raw]

## Concepts Covered
- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — cluster lensing observable whose amplitude depends on $\beta = D_{ds}/D_s$ and is biased by ICL photo-$z$ contamination.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — overarching science driver requiring percent-level weak lensing mass calibration.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — redMaPPer richness $\lambda$ used to parameterize cluster member surface brightness.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — $\langle \ln \lambda | M_{500c} \rangle$ relation (normalized to $\langle \lambda | M_{200m} = 3\times 10^{14} M_\odot, z=0.25 \rangle = 30$) used to convert $f_{\rm members}(\lambda, z_d, r)$ to $M_{200m}$.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — DECam PSF wings examined as a subdominant ($<5\%$) contaminant to pure ICL measurements.[^raw]
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — diffuse stellar light from unbound stars and unresolved cluster members modeled across mass, redshift, and radius.[^raw]
- **Photometric Redshift Bias** (`concepts/photometric-redshift-bias`, candidate) — systematic shift in $\hat{\beta}$ induced by ICL flux and D4000-break contamination in source galaxy photometry.[^raw]

## Limitations & Caveats
- **Algorithm-dependent photometric leakage:** Flux leakage is matched to `SExtractor` `DETMODEL` behavior; other photometry pipelines, galaxy morphologies, or local background-subtraction schemes could alter or invert the effect and require dedicated image simulations.[^raw]
- **Linearity of $\beta$ bias:** The model assumes $\Delta\hat{\beta}$ scales linearly with mean ICL surface brightness, which may break down in the presence of localized, non-linear blending with undetected cluster members.[^raw]
- **Purely passive cluster population:** Undetected members and ICL are modeled with passive red-sequence colors; bluer star-forming members or lower-metallicity ICL ($0.1\ \mathrm{mag}$ brighter in $g$) slightly reduce the predicted bias ($<5\%$).[^raw]
- **Self-similarity and no ICL growth:** Pure ICL is assumed to scale self-similarly with $r/r_{200m}$ and undergo only passive luminosity evolution without mass assembly since $z > 0.25$, making higher-redshift bias estimates conservative upper limits.[^raw]
- **Conservative DES deblending limit:** Assuming members fainter than $i' = 22.5$ are completely unresolved overestimates the undetected-member ICL in DES Y1, especially at high mass and redshift.[^raw]
- **Faint-end limit for LSST:** Lack of complete spectroscopic/reference redshift-color samples fainter than $i' \approx 25$ prevents reliable modeling of even fainter LSST source galaxies, where the derived bias is likely an underestimate.[^raw]
- **Shape measurement bias excluded:** The study models only photo-$z$ bias on $\hat{\beta}$ and notes that direct ICL contamination of galaxy shape measurements could be larger and must be tested with image simulations.[^raw]

## Key Figures
- `zhang_transform.pdf` — Pure ICL surface brightness profiles measured in DES and rescaled to higher cluster mass and redshift, compared against the additional contribution from undetected cluster members down to $r = 22.5$.[^raw]
- `dbdf_model.pdf` — Empirical model of lensing amplitude bias ($\Delta\hat{\beta}$) as a function of diffuse light flux (extracted from raw directory; detailed caption in truncated middle section).[^raw]
- `flux_bias_griz_24_0.pdf` — Flux-dependent photometric redshift / $\beta$ bias in $griz$ bands (extracted from raw directory; detailed caption in truncated middle section).[^raw]
- `model_des.pdf` — Predicted ICL photo-$z$ bias on weak lensing profiles for a DES-like survey (extracted from raw directory; detailed caption in truncated middle section).[^raw]
- `model_des_15.pdf` — Predicted ICL photo-$z$ bias for $M_{200m} = 10^{15} M_\odot$ clusters in a DES-like survey (extracted from raw directory; detailed caption in truncated middle section).[^raw]
- `model_lsst.pdf` — Predicted ICL photo-$z$ bias on weak lensing profiles for an LSST-like survey (extracted from raw directory; detailed caption in truncated middle section).[^raw]
- `model_lsst_15.pdf` — Predicted ICL photo-$z$ bias for $M_{200m} = 10^{15} M_\odot$ clusters in an LSST-like survey (extracted from raw directory; detailed caption in truncated middle section).[^raw]

[^raw]: Gruen, D. (2019). "Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing." 2019MNRAS.488.4389G.
