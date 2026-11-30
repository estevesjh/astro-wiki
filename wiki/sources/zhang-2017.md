---
type: Source
title: "Galaxies in X-ray Selected Clusters and Groups in Dark Energy Survey Data II: Hierarchical Bayesian Modeling of the Red-Sequence Galaxy Luminosity Function"
description: "Constrains the conditional red-sequence galaxy luminosity function across $0.1 < z < 1.05$ and $13.5 \le \\log_{10}(M_{200\\mathrm{crit}}/M_\\odot) \\lesssim 15.0$ using 93 X-ray selected XCS-SV clusters in Dark Energy Survey Science Verification data and a hierarchical Bayesian Schechter model."
tags: ["cluster-astrophysics", "luminosity-function", "red-sequence"]
aliases: ["2017arXiv171005908Z", "1710.05908"]
bibcode: "2017arXiv171005908Z"
arxiv: "1710.05908"
doi: "10.48550/arXiv.1710.05908"
year: 2017
first_author: "Zhang, Y."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:29Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017arXiv171005908Z"
sources:
  - id: "raw"
    resource: "../../raw/2017arXiv171005908Z"
    title: "Galaxies in X-ray Selected Clusters and Groups in Dark Energy Survey Data II: Hierarchical Bayesian Modeling of the Red-Sequence Galaxy Luminosity Function"
    author: "human:zhang"
    last_modified: "2017-01-01T00:00:00Z"
---

# Zhang (2017): Galaxies in X-ray Selected Clusters and Groups in Dark Energy Survey Data II: Hierarchical Bayesian Modeling of the Red-Sequence Galaxy Luminosity Function

## Summary
This paper constrains the conditional red-sequence galaxy luminosity function (RSLF) in galaxy clusters and groups using an X-ray selected sample of 93 systems from the *XMM* Cluster Survey (XCS-SV) detected in Dark Energy Survey Science Verification (DES-SV) imaging.[^raw] Because the sample is X-ray selected rather than optically selected, the RSLF measurement avoids red-sequence selection biases while spanning a wide baseline in both redshift ($0.1 < z < 1.05$) and cluster mass ($13.5 \le \log_{10}(M_{200\mathrm{crit}}/M_\odot) \lesssim 15.0$, or $3 \times 10^{13}\,M_\odot$ to $2 \times 10^{15}\,M_\odot$).[^raw]

To overcome the low galaxy counts in individual low-mass groups and avoid the limitations of traditional stacking or binning, the authors develop a hierarchical Bayesian model that fits a single Schechter function—parameterized by characteristic magnitude $m^*$, faint-end slope $\alpha$, and amplitude—simultaneously as a function of cluster mass and redshift.[^raw] Cluster red-sequence candidates are selected within $0.6\,R_{200}$ using K-corrected $g-r$, $r-i$, and $i-z$ color cuts anchored to a single-burst stellar population template, with central galaxies removed and statistical background subtraction performed using annular field regions at $3$–$8\,R_{200}$.[^raw]

The analysis finds weak and statistically insignificant ($\sim 1.9\sigma$) redshift evolution in the faint-end slope $\alpha$ and no dependence of $\alpha$ or $m^*$ on X-ray inferred cluster mass, while constraining the RSLF amplitude as a function of cluster mass to $\sim 20\%$ precision.[^raw] As a by-product, the correlation between the luminosity function amplitude and cluster mass yields improved individual cluster mass estimates and constrains the scatter in true mass given X-ray inferred masses.[^raw]

## Key Claims & Measurements
- **Sample size and coverage:** 93 X-ray selected XCS-SV clusters and groups with X-ray temperature mass uncertainties $< 0.4\text{ dex}$, spanning $0.1 < z < 1.05$ and $13.5 \le \log_{10}(M_{200\mathrm{crit}}/M_\odot) \lesssim 15.0$ ($3 \times 10^{13}\,M_\odot$ to $2 \times 10^{15}\,M_\odot$).[^raw]
- **Faint-end slope evolution:** Weak and statistically insignificant ($\sim 1.9\sigma$) evolution in the Schechter faint-end slope $\alpha$ with redshift.[^raw]
- **Mass independence of shape parameters:** No dependence of either $\alpha$ or the characteristic break magnitude $m^*$ on X-ray inferred cluster mass.[^raw]
- **Luminosity function amplitude:** The amplitude of the RSLF as a function of cluster mass is constrained to $\sim 20\%$ precision.[^raw]
- **Mass calibration by-product:** Utilizing the correlation between the RSLF and cluster mass provides improved individual cluster mass estimates and constraints on the scatter in true mass at fixed X-ray inferred mass.[^raw]
- **Completeness:** Above the analysis limit $m_\mathrm{lim} = m_{50} - 2\sqrt{2w}$ (roughly $\sim 0.5\text{ mag}$ brighter than the $10\sigma$ depth), $> 5\sigma$ DES $z$-band objects (`magerr_auto_z < 0.218 mag`) are $> 99.8\%$ complete in field regions ($> 99\%$ even accounting for a potential $\sim 0.1\text{ mag}$ blending shift in cluster cores seen in BALROG tests).[^raw]
- **Background and stellar contamination:** Background objects constitute on average $50\%$ of cluster-region ($< 0.6\,R_{200}$) galaxies brighter than $m^* + 2\text{ mag}$, and stars make up $\sim 10\%$ of objects above $z = 21\text{ mag}$; both are removed via local annular ($3$–$8\,R_{200}$) background subtraction.[^raw]

## Key Equations & Formalism
- **Red-sequence color selection criteria** (K-corrected to reference redshifts $z = 0.25$, $0.55$, and $0.90$ for $z < 0.375$, $0.375 \le z < 0.775$, and $0.775 \le z < 1.1$, respectively):
  $$| (g-r)_{z=0.25} - (g-r)_\text{model at $z$=0.25} | < \sqrt{ \delta^2_{g-r} +\Delta_{g-r}^2}$$
  $$| (r-i)_{z=0.55} - (r-i)_\text{model at $z$=0.55} | < \sqrt{ \delta^2_{r-i} +\Delta_{r-i}^2}$$
  $$| (i-z)_{z=0.9} - (i-z)_\text{model at $z$=0.9} | < \sqrt{ \delta^2_{i-z} +\Delta_{i-z}^2}$$
  where $\delta$ denotes photometric color uncertainty and $\Delta_{g-r} = 0.2\text{ mag}$, $\Delta_{r-i} = 0.15\text{ mag}$, and $\Delta_{i-z} = 0.12\text{ mag}$ are the selection window half-widths.[^raw]
- **Hierarchical Bayesian posterior:**
  $$P(\Omega | \{x\} ) \propto P(\{x\} | \Omega) P(\Omega)$$
  where $\Omega$ is the set of Schechter luminosity function and mass/redshift-evolution parameters, $\{x\}$ are the observed galaxy magnitudes, $P(\{x\}|\Omega)$ is the likelihood, and $P(\Omega)$ is the prior.[^raw]
- **Completeness magnitude limit:**
  $$m_\mathrm{lim} = m_{50} - 2\sqrt{2w}$$
  where $m_{50}$ is the $50\%$ completeness magnitude and $w$ is the completeness function width parameter, ensuring $> 99.8\%$ detection completeness.[^raw]
- **2MASS bright-star masking radius:**
  $$R_\mathrm{mask} = 150 - 10 J$$
  in arcseconds (capped at $120\text{ arcsec}$, with stars having nominal $R_\mathrm{mask} < 30\text{ arcsec}$ left unmasked).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200\mathrm{crit}}$ | Cluster mass within $R_{200}$ | $M_\odot$ (log-mass range $13.5$–$15.0$) |
| $R_{200}$ | Cluster radius enclosing $200\rho_{\mathrm{crit}}$ | Derived from $M_{200}$ via $T_X - M$ |
| $z$ | Cluster or galaxy redshift | dimensionless ($0.1 < z < 1.05$) |
| $m^*$ | Schechter characteristic magnitude | mag (DES $z$-band) |
| $\alpha$ | Schechter faint-end power-law slope | dimensionless |
| $m_\mathrm{lim}$ | Completeness magnitude limit | mag ($> 99.8\%$ complete) |
| $m_{50}$ | 50% completeness magnitude | mag |
| $w$ | Completeness function width parameter | $\mathrm{mag}^2$ |
| $\Delta_{g-r}, \Delta_{r-i}, \Delta_{i-z}$ | Red-sequence color-cut half-widths | mag ($0.2, 0.15, 0.12$) |
| $\delta_{g-r}, \delta_{r-i}, \delta_{i-z}$ | Photometric color uncertainties | mag |
| $R_\mathrm{mask}$ | Bright-star masking radius | arcsec |
| $\Omega$ | Hierarchical Bayesian model parameter vector | model-dependent |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — DES Science Verification (DES-SV, $\sim 400\text{ deg}^2$ total; $\sim 200\text{ deg}^2$ full-depth $grizY$ and $30\text{ deg}^2$ deep SN $griz$) SVA1 "gold" photometric catalog.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Instrument used to acquire DES-SV imaging ($0.263''$ pixel scale).[^raw]
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — Source of the 93 X-ray selected XCS-SV clusters and groups with $T_X$-derived masses.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Archival X-ray observations used by XCS to detect extended cluster emission and measure $T_X$.[^raw]
- [SExtractor](../entities/sextractor.md) — Dual-mode object detection (`r+i+z` coadd, `DETECT_THRESH = 1.5`, `DETECT_MINAREA = 6`) and Kron (`mag_auto`) photometry.[^raw]
- [2MASS](../entities/2mass.md) — Bright star catalog used for $J$-band magnitude-dependent masking in the DES-SV "gold" footprint.[^raw]
- [BALROG](../entities/balrog.md) — Simulated galaxy injection into DES-SV [redMaPPer](../entities/redmapper.md) clusters to test cluster-core blending effects on $m_{50}$.[^raw]
- [redMaPPer](../entities/redmapper.md) — DES-SV optical cluster catalog used to cross-check red-sequence color models and host BALROG blending tests.[^raw]
- **EZGal** (`entities/ezgal`, candidate) — Used to compute model red-sequence colors from a Bruzual & Charlot (2003) SSP template ($Z=0.008$, starburst at $z=3.0$).[^raw]
- [HEALPix](../entities/healpix.md) — Survey footprint pixelization at $N=4096$.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary optical survey providing DES-SV photometry and cluster confirmation.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Wide-field optical imager for DES-SV.[^raw]
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — X-ray cluster catalog provider (XCS-SV).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing archival data for XCS-SV.[^raw]
- [SExtractor](../entities/sextractor.md) — Photometry and object detection software.[^raw]
- [2MASS](../entities/2mass.md) — Reference catalog for bright-star masking.[^raw]
- [BALROG](../entities/balrog.md) — Image-level galaxy injection simulation for completeness testing.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical red-sequence cluster finder used for color-model comparison.[^raw]
- [SDSS](../entities/sdss.md) — Prior wide-field survey for cluster luminosity function studies at $z < 0.5$.[^raw]
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — Cited as an analogous SZ-selected cluster survey for future RSLF studies.[^raw]
- **EZGal** (`entities/ezgal`, candidate) — Stellar population synthesis color-modeling tool.[^raw]
- [HEALPix](../entities/healpix.md) — Sky-footprint map representation.[^raw]

## Concepts Covered
- [Galaxy Stellar Mass and Luminosity Function](../concepts/stellar-mass-function.md) — Core observable (conditional red-sequence luminosity function modeled with a Schechter function).[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Hierarchical Bayesian framework modeling cluster LFs, mass dependence, and redshift evolution simultaneously.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivating application via cluster abundance and galaxy mass proxies.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Clusters as the massive end of the halo mass function.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Closely related framework to the conditional luminosity function (CLF).[^raw]
- [Mass-Richness / Mass-Observable Relation](../concepts/mass-richness-relation.md) — Correlation between RSLF amplitude and cluster mass used to refine individual mass estimates.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Avoided by using an X-ray selected (XCS-SV) rather than red-sequence selected sample.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Cluster redshifts measured from DES-SV photometry (supplemented by archival spectroscopic redshifts).[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Mitigated via local annular ($3$–$8\,R_{200}$) background subtraction to remove cluster-correlated LSS.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Astrophysical motivation for studying faint vs. bright red-sequence galaxy formation.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central galaxies excluded from the Schechter LF fit as statistical outliers.[^raw]

## Limitations & Caveats
- **Truncated text notice:** Detailed results and discussion sections (Sections 3.1–5) were truncated in the extracted source text, limiting verbatim recovery of intermediate fit parameters beyond the abstract and data/appendix sections.[^raw]
- **Cluster-core blending:** BALROG tests indicate $m_{50}$ inside clusters may be $\sim 0.1\text{ mag}$ shallower than in field regions due to blending and larger galaxy sizes; the simulated sample is too small to model or correct this shift, though the $m_\mathrm{lim}$ cut still maintains $> 99\%$ completeness.[^raw]
- **No star-galaxy separation:** Because DES SVA1 star-galaxy classifiers become unstable fainter than $z \sim 22\text{ mag}$, stars ($\sim 10\%$ above $z = 21\text{ mag}$) are not separated individually and are instead removed statistically via local background subtraction.[^raw]
- **High-redshift sample drop-off:** Above $z = 0.7$, the sample size drops steeply and complete clusters are largely restricted to the deeper DES supernova fields; clusters at $z > 1.05$ are excluded because the $4000\text{ \AA}$ break shifts out of the DES $z$-band.[^raw]
- **X-ray mass uncertainty cut:** Clusters with $T_X$-inferred mass uncertainties $\ge 0.4\text{ dex}$ are excluded from the analysis.[^raw]

## Key Figures
- `colormodel.png` — Observer-frame $g-r$, $r-i$, and $i-z$ colors of red-sequence candidates compared with the EZGal stellar population model and DES-SV redMaPPer $2\sigma$ color ranges.[^raw]
- `completeness_cluVSbkg.eps` / `completeness_cluVSbkg.pdf` — Comparison of $50\%$ completeness magnitudes ($m_{50}$) between cluster and field regions of equal depth using BALROG simulations, showing a potential $\sim 0.1\text{ mag}$ shallower limit in clusters.[^raw]
- `redshift_lim.eps` / `redshift_lim.pdf` — Completeness magnitude limit $m_\mathrm{lim}$ versus redshift for XCS-SV clusters relative to $m^*_z + 2\text{ mag}$.[^raw]
- `all_res.png` — Figure from the paper (caption in truncated section).[^raw]
- `completeness_param2.eps` / `completeness_param2.pdf` — Completeness model parameter figure from the paper (caption in truncated section).[^raw]
- `flowchart.png` — Method/workflow flowchart from the paper (caption in truncated section).[^raw]
- `m_hist.png` — Magnitude histogram figure from the paper (caption in truncated section).[^raw]
- `mass_err2.png` — Cluster mass uncertainty/calibration figure from the paper (caption in truncated section).[^raw]
- `phi_mass3.png` — Luminosity function amplitude/mass scaling figure from the paper (caption in truncated section).[^raw]

[^raw]: Zhang, Y. (2017). "Galaxies in X-ray Selected Clusters and Groups in Dark Energy Survey Data II: Hierarchical Bayesian Modeling of the Red-Sequence Galaxy Luminosity Function." 2017arXiv171005908Z.
