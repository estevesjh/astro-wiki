---
type: Source
title: "Galaxies in X-Ray Selected Clusters and Groups in Dark Energy Survey Data. I. Stellar Mass Growth of Bright Central Galaxies since z~1.2"
description: "Measures the redshift evolution of bright central galaxy (BCG) stellar mass since z~1.2 using 106 X-ray selected DES-XCS clusters and groups, finding slower growth than Millennium semi-analytical predictions that can be explained by late-time intracluster light buildup."
tags: ["cluster-astrophysics", "brightest-cluster-galaxies", "intracluster-light"]
aliases: ["2016ApJ...816...98Z", "1504.02983"]
bibcode: "2016ApJ...816...98Z"
arxiv: "1504.02983"
doi: "10.3847/0004-637X/816/2/98"
year: 2016
first_author: "Zhang, Y."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:20:54Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016ApJ...816...98Z"
sources:
  - id: "raw"
    resource: "../../raw/2016ApJ...816...98Z"
    title: "Galaxies in X-Ray Selected Clusters and Groups in Dark Energy Survey Data. I. Stellar Mass Growth of Bright Central Galaxies since z~1.2"
    author: "human:zhang"
    last_modified: "2016-01-01T00:00:00Z"
---

# Zhang (2016): Galaxies in X-Ray Selected Clusters and Groups in Dark Energy Survey Data. I. Stellar Mass Growth of Bright Central Galaxies since z~1.2

## Summary
Using $200\,\mathrm{deg}^2$ of Dark Energy Survey Science Verification (DES SV) optical imaging paired with a sample of 106 X-ray selected clusters and groups from the DES *XMM* Cluster Survey (DES-XCS), this paper investigates the stellar mass growth of Bright Central Galaxies (BCGs) across $0 < z < 1.2$ and halo masses $3\times10^{13}\,M_{\odot} \lesssim M_{200} \lesssim 2\times10^{15}\,M_{\odot}$.[^raw] Using an X-ray selected sample mitigates optical selection biases on BCG properties, while deep uniform DES SV imaging provides consistent photometry across the full redshift baseline.[^raw]

The authors incorporate measurement uncertainties on cluster mass, redshift, and BCG stellar mass into a likelihood analysis of the redshift-dependent BCG–cluster mass relation and compare both directly matched and modeled BCG growth against semi-analytical model (SAM) expectations from De Lucia & Blaizot (2007, DL07) applied to the Millennium Simulation.[^raw] Observed BCGs become increasingly under-massive and under-luminous relative to DL07 predictions toward low redshift, showing a $\sim 2.5\sigma$ tension in stellar mass growth since $z=1.0$.[^raw] Incorporating late-time stellar mass loss into intracluster light (ICL) at $20\text{--}40\,M_{\odot}\,\mathrm{yr}^{-1}$ after $z=1.0$ reconciles the observed growth rate with hierarchical assembly models.[^raw]

## Key Claims & Measurements
- **Cluster sample:** 106 X-ray selected DES-XCS clusters and groups with $M_{200} > 3.0 \times 10^{13}\,M_{\odot}$ spanning $0 < z < 1.2$ and $3\times10^{13}\,M_{\odot}$ to $2\times10^{15}\,M_{\odot}$ over $200\,\mathrm{deg}^2$ of DES SV imaging (about 5% of the nominal $5{,}000\,\mathrm{deg}^2$ DES footprint).[^raw]
- **BCG–X-ray centering:** Half of the visually selected BCGs lie within $0.07\,\mathrm{Mpc}$ (transverse comoving distance) of the X-ray emission center, while separations $>0.4\,\mathrm{Mpc}$ occur in unrelaxed systems or clusters with possible foreground/background X-ray contamination.[^raw]
- **BCG–cluster mass scaling:** Joint likelihood fitting yields $m_{*} \propto \left(\frac{M_{200}}{1.5\times 10^{14}\,M_{\odot}}\right)^{0.24\pm 0.08}(1+z)^{-0.19\pm0.34}$.[^raw]
- **BCG stellar mass growth since $z=1.0$:** For clusters of mass $M_{200,z} = 10^{13.8}\,M_{\odot}$ at $z=1.0$, $m_{*,\mathrm{BCG}}$ grows by $0.13 \pm 0.11\,\mathrm{dex}$ to $z=0$, in $\sim 2.5\sigma$ tension with the $0.40\,\mathrm{dex}$ growth expected in the DL07 semi-analytical model.[^raw]
- **Sensitivity to mass cuts and photometry:** Excluding the lowest-mass systems ($\log M_{200} < 13.85$, $\sim 10\%$ of the sample) shifts the inferred growth to $0.29 \pm 0.11\,\mathrm{dex}$ ($\sim 1\sigma$), excluding the highest-mass systems ($\log M_{200} > 14.7$, $\sim 10\%$ of the sample) gives $0.07 \pm 0.12\,\mathrm{dex}$, and using SExtractor Kron magnitudes biases the inferred growth higher by $\sim 1\sigma$.[^raw]
- **Intracluster light (ICL) reconciliation:** Adding an extra constant stellar mass loss (ICL production) of $20\text{--}40\,M_{\odot}\,\mathrm{yr}^{-1}$ after $z=1.0$ to the DL07 simulation yields $z=0$ BCG masses of $2.0\text{--}3.5\times10^{11}\,M_{\odot}$ and $(1.5\text{--}3)\times10^{11}\,M_{\odot}$ of ICL ($30\%\text{--}60\%$ of total BCG+ICL stellar mass), matching both the DES-XCS measurements and the Contini et al. (2014) ICL-updated SAM.[^raw]
- **Future DES/XCS forecast:** The full DES/XCS sample is expected to be $\sim 10\times$ larger ($\sim 1{,}000$ clusters), improving the BCG growth measurement uncertainty by a factor of $\sim 3$.[^raw]

## Key Equations & Formalism
- **Redshift-dependent BCG stellar mass–cluster mass relation:**
  $$m_{*} \propto \left(\frac{M_{200}}{1.5\times 10^{14}\,M_{\odot}}\right)^{0.24\pm 0.08}(1+z)^{-0.19\pm0.34}$$
  where $m_*$ is the BCG stellar mass and $M_{200}$ is the cluster mass within an aperture enclosing a mean density 200 times the critical density at redshift $z$.[^raw]
- **Precipitation-regulated cooling threshold for AGN feedback (discussed in background):**
  $$\frac{t_{\rm cool}}{t_{\rm dyn}} < 10$$
  where $t_{\rm cool}$ is the intracluster gas cooling timescale and $t_{\rm dyn}$ is the dynamical timescale, below which cold gas feeds black hole accretion and episodic star formation before AGN feedback shuts down cooling.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $m_*$, $m_{*,\mathrm{BCG}}$ | BCG stellar mass | $M_\odot$ |
| $M_{200}$ | Cluster mass within 3D sphere of mean density $200\rho_{\rm crit}$ | $M_\odot$ |
| $M_{200,z}$ | Cluster $M_{200}$ evaluated at redshift $z$ | $M_\odot$ |
| $z$ | Cluster / BCG redshift | dimensionless |
| $M-T$ | Lensing-calibrated cluster mass–X-ray temperature relation | — |
| $t_{\rm cool} / t_{\rm dyn}$ | Ratio of gas cooling timescale to dynamical timescale | dimensionless |
| $\Omega_m$ | Cosmic matter density parameter (fiducial $0.3$) | dimensionless |
| $\Omega_\Lambda$ | Dark energy density parameter (fiducial $0.7$) | dimensionless |
| $h$ | Dimensionless Hubble parameter (fiducial $0.7$) | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — $200\,\mathrm{deg}^2$ DES Science Verification (SV) optical imaging taken in 2012B with [DECam](../entities/decam.md) on the 4m Blanco telescope.[^raw]
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — serendipitous X-ray cluster and group catalog from the [XMM-Newton](../entities/xmm-newton.md) archive, yielding 106 DES-XCS systems with $M_{200} > 3.0\times10^{13}\,M_{\odot}$.[^raw]
- [Millennium Simulation](../entities/millennium.md) — N-body dark matter simulation hosting the De Lucia & Blaizot (2007) and Contini et al. (2014) semi-analytical galaxy formation models used as theoretical benchmarks.[^raw]
- [SExtractor](../entities/sextractor.md) — source extraction software whose Kron magnitude convention is tested and shown to bias BCG growth estimates.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — optical imaging survey providing SV data.
- [DECam](../entities/decam.md) — wide-field camera on the 4m Blanco telescope used for DES SV observations.
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — archival X-ray cluster survey supplying the DES-XCS sample.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory whose archive underpins XCS detections, temperatures, and luminosities.
- [SExtractor](../entities/sextractor.md) — photometry tool evaluated for Kron magnitude systematics.
- [Hubble Space Telescope (HST)](../entities/hst.md) — referenced via CLASH BCG ultraviolet morphology and star-formation studies.
- [Millennium Simulation](../entities/millennium.md) — underlying simulation for semi-analytical BCG and ICL model comparisons.

## Concepts Covered
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — central galaxies whose stellar mass assembly since $z\sim 1.2$ is measured.
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — diffuse stellar component formed by merger stripping after $z=1.0$, proposed to reconcile slow BCG growth.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — X-ray temperature and luminosity proxies calibrated via a lensing $M-T$ relation.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — red-sequence cluster redshifts verified against archival spectroscopy.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — overarching cluster mass and evolution framework.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — suppression of *in situ* BCG star formation via radio-mode AGN feedback.

## Limitations & Caveats
- **Spurious X-ray candidates:** A handful of low-mass systems ($M_{200} < 10^{14}\,M_{\odot}$) lack strong optical galaxy overdensities and may stem from foreground/background X-ray contamination; removing 8 such clusters changes results by $<0.5\sigma$ but is avoided to prevent artificial mass-selection bias.[^raw]
- **Low-mass X-ray scaling relations:** Excluding the lowest-mass $\sim 10\%$ of systems ($\log M_{200} < 13.85$) shifts the inferred BCG growth rate by $\sim 1\sigma$ (to $0.29\pm0.11\,\mathrm{dex}$), reflecting potential inaccuracies in X-ray $M-T$ or $M-L_X$ scaling at group scales.[^raw]
- **Photometric aperture bias:** Using SExtractor Kron magnitudes instead of the paper's BCG photometry biases the inferred BCG growth rate higher by $\sim 1\sigma$.[^raw]
- **Unretrievable DL07 ICL:** The ICL component in the original DL07 simulation is not directly retrievable for comparison, requiring toy-model mass-loss tests and comparison with Contini et al. (2014).[^raw]

## Key Figures
- `mass_lidman.eps` — Mass and redshift distribution of the 106 DES-XCS clusters and groups compared to Lidman et al. (2012).[^raw]
- `distance.eps` — Distribution of transverse comoving distances between selected BCGs and X-ray emission centers.[^raw]
- `rate_icl_sf.eps` — BCG stellar mass growth rates comparing DES-XCS measurements with DL07, toy models adding ICL mass loss or star formation, and Contini et al. (2014).[^raw]
- `aper_auto.eps`, `fc_aper_kron_profile.eps`, `fc_aper_kron_profile2.eps`, `growth_test.eps`, `lt_panels_feb23.eps`, `mass_dist.eps`, `mass_lum_panel_0302.eps`, `mass_panels.eps`, `params_xy_aper.eps`, `rate_32kpcaper.eps`, `smass_err.eps` — Additional extracted figures present in the raw source directory covering aperture/photometry tests, luminosity–temperature and mass–luminosity scaling, stellar mass errors, and growth-rate diagnostics.[^raw]

[^raw]: Zhang, Y. (2016). "Galaxies in X-Ray Selected Clusters and Groups in Dark Energy Survey Data. I. Stellar Mass Growth of Bright Central Galaxies since z~1.2." 2016ApJ...816...98Z.
