---
type: Source
title: "A new RASS galaxy cluster catalogue with low contamination extending to z ∼ 1 in the DES overlap region"
description: "Applies the Multi-Component Matched Filter (MCMF) optical confirmation algorithm to ~20,000 2RXS X-ray sources across 5,000 deg² of DES Y3 imaging, producing the MARD-Y3 catalog of 1,086–2,171 galaxy clusters out to z ~ 1 with controlled contamination."
tags: ["cluster-cosmology", "x-ray-surveys", "optical-followup", "author-selection"]
author_selection: true
aliases: ["Klein2019", "2019MNRAS.488..739K", "1812.09956"]
bibcode: "2019MNRAS.488..739K"
arxiv: "1812.09956"
doi: "10.48550/arXiv.1812.09956"
year: 2019
first_author: "Klein, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.488..739K"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.488..739K"
    title: "A new RASS galaxy cluster catalogue with low contamination extending to z ∼ 1 in the DES overlap region"
    author: "human:klein"
    last_modified: "2019-01-01T00:00:00Z"
---

# Klein (2019): A new RASS galaxy cluster catalogue with low contamination extending to z ∼ 1 in the DES overlap region

## Summary

Klein et al. (2019) construct the MARD-Y3 galaxy cluster catalog by performing automated optical follow-up of $\sim 20,000$ ($20,152$) X-ray source candidates from the Second ROSAT All-Sky Survey source catalog (2RXS) that fall within the $5,000\,\mathrm{deg}^2$ Dark Energy Survey Year 3 (DES Y3A2 GOLD) footprint.[^raw] Because 2RXS is dominated by active galactic nuclei (AGN), coronal stars, and $\sim 30\%$ spurious noise detections—with clusters comprising $\le 10\%$ of raw detections and RASS's $\sim 4\arcmin$ survey PSF preventing reliable extent cuts for faint sources—traditional RASS cluster catalogs discarded $>80\text{--}90\%$ of true clusters and were limited to $z \lesssim 0.3$.[^raw]

To overcome this, the authors apply the Multi-Component Matched Filter (MCMF) algorithm using DES Y3A2 GOLD $g, r, i, z$ Single-Object Fitting (`SOF`) photometry.[^raw] For each 2RXS source, MCMF estimates an X-ray luminosity $L_\mathrm{X}$ from the $0.1\text{--}2.4\,\mathrm{keV}$ count rate within a $5\arcmin$ aperture using an `APEC` plasma model ($k_B T = 5.0\,\mathrm{keV}$, $Z = 0.4\,Z_\odot$), converts it to $M_{500}$ and $r_{500}$ via the Bulbul et al. (2019) $L_X$–mass scaling relation, and measures the background-subtracted red-sequence galaxy richness $\lambda_{\rm MCMF}(z)$ along the line of sight within $r_{500}(z)$ using a projected NFW radial filter ($R_s = R_{500}/6$, core cutoff $0.15\,\mathrm{Mpc}$) and a three-color ($g-r$, $r-i$, $i-z$) Gaussian color-magnitude filter calibrated on $\sim 2,500$ spectroscopic clusters.[^raw]

By comparing the observed richness distribution $f_{\rm obs}(\lambda \mid z)$ toward 2RXS sources against random lines of sight $f_{\rm rand}(\lambda \mid z)$, MCMF assigns every peak a redshift-independent contamination probability $f_{\rm cont}$.[^raw] The resulting MARD-Y3 catalog contains between $1,086$ ($f_{\rm cont} \le 0.05$, residual contamination $2.6\%$) and $2,171$ ($f_{\rm cont} \le 0.20$, residual contamination $9.6\%$) clusters spanning $0.02 < z < 1.1$, including $>100$ clusters at $z > 0.5$, with $52\%\text{--}65\%$ being new discoveries.[^raw] The observed MARD-Y3 X-ray luminosity function agrees well with predictions from a fiducial flat $\Lambda$CDM cosmology ($\Omega_M = 0.3$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) out to $z \sim 0.9$, confirming that MARD-Y3 can be modeled as a two-step X-ray plus optical selection on the halo mass function.[^raw]

## Key Claims & Measurements

- **Catalog size and purity:** MARD-Y3 yields $1,086$ clusters at a residual contamination of $2.6\%$ and up to $2,171$ clusters at a residual contamination of $9.6\%$, with $52\%\text{--}65\%$ representing newly discovered clusters.[^raw]
- **Redshift range and high-$z$ yield:** Confirmed clusters span $0.02 < z < 1.1$, including more than $100$ massive clusters at $z > 0.5$, expanding the RASS cluster yield by $8\times$ over REFLEX and $4\times$ over REFLEX II in the shared footprint.[^raw]
- **Photometric redshift precision:** Calibrated against $242$ spectroscopic clusters, MCMF achieves $\sigma_{\Delta z / (1+z_{\rm spec})} = 0.0046$ ($0.46\%$) with mean bias $\mu_{\rm bias} = 0.0006$ and an outlier rate $< 1.5\%$.[^raw]
- **Multi-peak deblending and AGN boosting:** About $2\%$ of MARD-Y3 clusters have multiple possible optical counterparts along the line of sight, $\sim 1\%$ show evidence of X-ray luminosity boosting from cluster AGN, and MCMF can deblend clusters separated by $\Delta z = 0.15$ even at angular separations of $50\arcsec$.[^raw]
- **Mass and radius accuracy:** External comparisons show that the simplified $L_\mathrm{X}$-based $M_{500}$ estimates are offset by only $\sim 12\%$, corresponding to a $\sim 4\%$ offset in the $r_{500}$ follow-up aperture.[^raw]
- **DES Y3A2 GOLD depth and photometry:** DES Y3A2 GOLD covers $\sim 5,000\,\mathrm{deg}^2$ with $95\%$ point-source completeness limits of $g = 23.72$, $r = 23.34$, $i = 22.78$, and $z = 22.25\,\mathrm{mag}$; `SOF` is adopted over `DETMODEL` and `MOF` because it avoids coadd PSF discontinuities and reduces fit failures.[^raw]
- **Dynamical state vs. redshift:** The combined optical merger estimator $\gamma$ shows no compelling evolution with redshift, consistent with X-ray studies of SZE-selected clusters, though extreme mergers (e.g., A514, verified with XMM-Newton) are more prominent at lower redshifts.[^raw]
- **X-ray luminosity function consistency:** The completeness-corrected MARD-Y3 X-ray luminosity function agrees with a fiducial cosmology ($\Omega_M = 0.3$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) and externally calibrated luminosity–mass and richness–mass relations out to $z \sim 0.9$.[^raw]

## Key Equations & Formalism

- **X-ray luminosity–mass scaling relation** (adopted from Bulbul et al. 2019 to map $L_\mathrm{X}$ to $M_{500}$ and $r_{500}$):
  $$L_{500,0.5-2.0\ \mathrm{keV}} = A_\mathrm{X} \left( \frac{M_{500}}{M_\mathrm{piv}} \right)^{B_\mathrm{X}} \left(\frac{E(z)}{E(z_\mathrm{piv})}\right)^2 \left( \frac{1+z}{1+z_\mathrm{piv}} \right)^{\gamma_\mathrm{X}}$$
  where $A_\mathrm{X} = 4.15 \times 10^{44}\,\mathrm{erg\,s^{-1}}$, $B_\mathrm{X} = 1.91$, $\gamma_\mathrm{X} = 0.252$, $M_\mathrm{piv} = 6.35 \times 10^{14}\,M_\odot$, and $z_\mathrm{piv} = 0.45$.[^raw]

- **Projected NFW radial filter** (with $R_s = R_{500}/6$ and constant weight below $0.15\,\mathrm{Mpc}$):
  $$\Sigma(R) \propto \frac{1}{(R/R_s)^2-1}f(R/R_s), \qquad n_i(z) = C_{\mathrm{rad}}(z)\, 2\pi R_i \Sigma(R_i)$$
  where $C_{\mathrm{rad}}(z)$ normalizes $\int_0^{R_{500}(z)} dR\, 2\pi R \Sigma(R) = 1$, and $f(x)$ is the standard Bartelmann (1996) NFW projection factor.[^raw]

- **Three-color Gaussian color-magnitude filter**:
  $$w_i(z) = \frac{\prod_{j=1}^{3} G\left(c_{i,j} - \langle c(f,z)\rangle_j, \sigma_{c_{i,j}}(f,z)\right)}{N(\sigma_{c_{i,1}}(f,z), \sigma_{c_{i,2}}(f,z), \sigma_{c_{i,3}}(f,z))}$$
  where $c_j \in \{g-r, r-i, i-z\}$, $f$ is the $i$-band magnitude, and $\sigma_{c_{i,j}}(f,z) = \sqrt{\sigma_\mathrm{mcor}^2(f,z) + \sigma_\mathrm{meas,i}^2}$ combines the measurement-error-corrected intrinsic red-sequence width $\sigma_{\rm mcor}$ with individual galaxy color uncertainties.[^raw]

- **Redshift-independent contamination estimator**:
  $$f_{\rm cont}(\lambda_i, z) = \frac{\int_{\lambda_i}^\infty f_{\rm rand}(\lambda \mid z)\,d\lambda}{\int_{\lambda_i}^\infty f_{\rm obs}(\lambda \mid z)\,d\lambda}$$
  where $f_{\rm rand}(\lambda \mid z)$ is the richness distribution along random sightlines excluding 2RXS detections and $f_{\rm obs}(\lambda \mid z)$ is the distribution toward 2RXS sources.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda_{\rm MCMF}$ | MCMF background-subtracted optical richness within $r_{500}$ | dimensionless |
| $f_{\rm cont}$ | Probability that a richness peak is a random superposition | dimensionless |
| $L_\mathrm{X}$ | Unabsorbed $0.1\text{--}2.4\,\mathrm{keV}$ X-ray luminosity from 2RXS $5\arcmin$ count rate | $\mathrm{erg\,s^{-1}}$ |
| $L_{500,0.5-2.0\ \mathrm{keV}}$ | Soft-band X-ray luminosity within $r_{500}$ | $\mathrm{erg\,s^{-1}}$ |
| $M_{500}$ | Cluster mass within $r_{500}$ (500 times critical density) | $M_\odot$ |
| $r_{500}$ | Cluster radius enclosing mean density $500\,\rho_{\rm crit}(z)$ | $\mathrm{Mpc}$ |
| $R_s$ | NFW radial filter scale radius ($R_{500}/6$) | $\mathrm{Mpc}$ |
| $n_i(z)$ | Normalized radial weight for galaxy $i$ at trial redshift $z$ | dimensionless |
| $w_i(z)$ | Three-color ($g-r$, $r-i$, $i-z$) Gaussian weight for galaxy $i$ | dimensionless |
| $\sigma_\mathrm{mcor}$ | Measurement-error-corrected intrinsic red-sequence color width | $\mathrm{mag}$ |
| $\gamma$ | Combined optical dynamical/merger state estimator | dimensionless |
| $\sigma_{\Delta z/(1+z)}$ | Fractional photometric redshift scatter | dimensionless |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — DES Y3A2 GOLD $g, r, i, z$ `SOF` photometry over $\sim 5,000\,\mathrm{deg}^2$ used for optical confirmation and photo-$z$ estimation.[^raw]
- **2RXS** (`entities/2rxs`, candidate) — Second ROSAT All-Sky Survey source catalog providing $20,152$ X-ray candidates in the DES footprint.[^raw]
- [MCMF](../entities/mcmf.md) — Multi-Component Matched Filter algorithm used to identify optical counterparts, compute $\lambda_{\rm MCMF}$, and assign $f_{\rm cont}$.[^raw]
- **MARD-Y3** (`entities/mard-y3`, candidate) — The resulting confirmed RASS-DES cluster catalog ($1,086$–$2,171$ clusters).[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Used for red-sequence calibration and cross-comparison of redshifts, masses, and missing systems.[^raw]
- [redMaPPer](../entities/redmapper.md) — DES Y1 catalog used in initial red-sequence calibration and richness/centering cross-comparisons.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Pointed X-ray observations (e.g., of A514) used to independently verify dynamical state and compare $L_\mathrm{X}$.[^raw]
- [Planck](../entities/planck.md) — External cluster catalog cross-matched to test mass and redshift consistency.[^raw]
- [MCXC](../entities/mcxc.md) — Meta-Catalog of X-ray Detected Clusters used for spectroscopic red-sequence calibration and luminosity comparisons.[^raw]
- **NWAY** (`entities/nway`, candidate) — Cross-matching tool used to identify infrared counterparts in the catalog.[^raw]

## Entities Mentioned

- [DES](../entities/des.md) — Parent imaging survey providing DECam optical data.
- [DES Year 3](../entities/des-y3.md) — Y3A2 GOLD optical catalog.
- [DES Year 1](../entities/des-y1.md) — Y1A1 GOLD reference for masking/calibration and RM Y1 catalog.
- **2RXS / RASS** (`entities/2rxs`, candidate) — ROSAT All-Sky Survey X-ray candidate source catalog.
- [MCMF](../entities/mcmf.md) — Optical confirmation and richness-estimation pipeline.
- **MARD-Y3** (`entities/mard-y3`, candidate) — Final confirmed X-ray + optical cluster catalog.
- [SPT-SZ](../entities/spt-sz.md) — SZE cluster survey used for calibration and comparison.
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder compared for centering and richness.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory used for A514 merger verification and $L_\mathrm{X}$ reference.
- [Chandra](../entities/chandra.md) — Referenced for pointed X-ray luminosity aperture comparisons.
- [Planck](../entities/planck.md) — All-sky SZE cluster catalog used for consistency checks.
- [SRG/eROSITA](../entities/erosita.md) — Future X-ray survey motivating automated MCMF confirmation.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future optical survey for MCMF follow-up.
- [Euclid](../entities/euclid.md) — Future optical/NIR survey for MCMF follow-up.
- [SPT-3G](../entities/spt-3g.md) — Next-generation SZE survey for MCMF follow-up.
- [MCXC](../entities/mcxc.md) — X-ray cluster meta-catalog used for calibration and comparison.

## Concepts Covered

- [Optical richness estimator](../concepts/cluster-richness.md) — Defines and measures $\lambda_{\rm MCMF}$ within X-ray-informed $r_{500}(z)$.
- [Mass-richness scaling relation](../concepts/mass-richness-relation.md) — Uses Bulbul et al. (2019) $L_\mathrm{X}$–$M_{500}$ scaling and compares $\lambda_{\rm MCMF}$–mass consistency.
- [Multiwavelength calibration](../concepts/multiwavelength-calibration.md) — Combines X-ray detection with optical matched-filter confirmation and cross-checks against SZE catalogs.
- [Line-of-sight projection effects](../concepts/projection-effects.md) — Quantifies and suppresses random superpositions via $f_{\rm cont}$ and deblends multi-peak lines of sight ($\sim 2\%$ of clusters).
- [Cluster miscentering](../concepts/miscentering.md) — Evaluates optical vs. X-ray/SZE centering offsets as a function of redshift and $f_{\rm cont}$.
- [Halo mass function](../concepts/halo-mass-function.md) — Tests the observed MARD-Y3 X-ray luminosity function against a fiducial $\Lambda$CDM HMF.
- [Cluster cosmology](../concepts/cluster-cosmology.md) — Establishes a two-step X-ray + optical selection function for cosmological XLF and cluster-count studies.
- **Selection function** (`concepts/selection-function`, candidate) — Models MARD-Y3 selection as an X-ray significance cut followed by an optical richness ($f_{\rm cont}$) cut.
- **Red sequence** (`concepts/red-sequence`, candidate) — Uses multi-band ($g-r$, $r-i$, $i-z$) red-sequence modeling for confirmation and photo-$z$ estimation.

## Limitations & Caveats

- **Fixed-aperture X-ray luminosity:** Extracting 2RXS count rates in a fixed $5\arcmin$ radius with a fixed $5\,\mathrm{keV}$, $0.4\,Z_\odot$ `APEC` model introduces scatter and systematically underestimates $L_\mathrm{X}$ for low-redshift, massive clusters relative to $L_{500}$, requiring correction when comparing to pointed XMM-Newton or Chandra luminosities.[^raw]
- **Bright-star and faint-magnitude star–galaxy separation:** Star–galaxy separation is only applied down to $i = 22.2\,\mathrm{mag}$ (corresponding to cluster galaxies at $z > 0.66$); at fainter magnitudes, residual stellar contamination is handled statistically via local background subtraction.[^raw]
- **Unresolved RASS PSF and AGN boosting:** Because the RASS survey PSF has $\mathrm{FWHM} \approx 4\arcmin$ and low photon counts, X-ray extent and variability cannot be used to reject point sources, and $\sim 1\%$ of confirmed clusters exhibit X-ray luminosity boosting from cluster AGN.[^raw]
- **Multi-peak ambiguity:** Roughly $2\%$ of MARD-Y3 clusters retain multiple plausible optical counterparts along the line of sight.[^raw]

## Key Figures

- `MARDY3redshifthisto.pdf` — Redshift distribution of the MARD-Y3 cluster catalog spanning $0.02 < z < 1.1$.[^raw]
- `MCMF_photo-z_perf_v4b_doubleplot.pdf` — MCMF photometric redshifts versus spectroscopic redshifts for $242$ clusters and fractional residuals $(z_{\rm spec} - z_{\rm MCMF})/(1+z_{\rm spec})$, highlighting multi-peak systems.[^raw]
- `MCMF_photo-z_perf_v4b_hist.pdf` — Histogram of normalized photometric redshift residuals fit by a Gaussian with $\sigma = 0.0046$ and $\mu = 0.0006$.[^raw]
- `MCMF_lambdazall_v5bp.pdf` — Distribution of MCMF richness $\lambda_{\rm MCMF}$ as a function of redshift $z$ across the sample.[^raw]
- `MARDY3vsALL_newMatched.pdf` — Cross-comparison of MARD-Y3 clusters against external cluster catalogs (MCXC, redMaPPer, SPT-SZ, Planck).[^raw]
- `Centering_fcont01_offset_sptn.pdf` — Optical–SZE centering offset distribution for MARD-Y3 clusters ($f_{\rm cont} \le 0.1$) compared to SPT-SZ.[^raw]
- `Centering_fcont01_offsetbehaviour_z.pdf` — Redshift dependence of centering offsets for $f_{\rm cont} \le 0.1$ clusters.[^raw]
- `Centering_fcont01_offsetbehaviour_z_differentcent_redmap.pdf` — Comparison of centering offset behavior with redshift against redMaPPer centers.[^raw]
- `Dynestimator_vs_z.pdf` — Combined optical dynamical/merger state estimator $\gamma$ as a function of redshift, showing no strong redshift trend.[^raw]
- `A514_XMM.jpg` — XMM-Newton X-ray image of the merging cluster A514, identified as one of the most unrelaxed systems in MARD-Y3.[^raw]
- `A514_grz_fittoxmm.jpg` — DES $g, r, z$ optical image of A514 overlaid with XMM-Newton contours.[^raw]

[^raw]: Klein, M. (2019). "A new RASS galaxy cluster catalogue with low contamination extending to z ∼ 1 in the DES overlap region." 2019MNRAS.488..739K.
