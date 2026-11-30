---
type: Source
title: "3D-Matched-Filter galaxy cluster finder - I. Selection functions and CFHTLS Deep clusters"
description: "Introduces the 3D-Matched-Filter (3D-MF) optical cluster finder with redshift slicing and mask handling, characterizes its selection functions on Millennium Simulation mocks, and presents a CFHTLS Deep cluster catalog."
tags: ["cluster-cosmology", "cluster-finder", "selection-function"]
aliases: ["2010MNRAS.406..673M", "0912.0739"]
bibcode: "2010MNRAS.406..673M"
arxiv: "0912.0739"
doi: "10.1111/j.1365-2966.2010.16720.x"
year: 2010
first_author: "Milkeraitis, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:59Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010MNRAS.406..673M"
sources:
  - id: "raw"
    resource: "../../raw/2010MNRAS.406..673M"
    title: "3D-Matched-Filter galaxy cluster finder - I. Selection functions and CFHTLS Deep clusters"
    author: "human:milkeraitis"
    last_modified: "2010-01-01T00:00:00Z"
---

# Milkeraitis (2010): 3D-Matched-Filter galaxy cluster finder - I. Selection functions and CFHTLS Deep clusters

## Summary
Milkeraitis et al. (2010) present 3D-Matched-Filter (3D-MF), an automated optical galaxy cluster finding algorithm that identifies clusters by simultaneously matching a modified Schechter luminosity function and a truncated Hubble radial profile to galaxy catalogs.[^raw] Building on the matched-filter framework of Postman et al. (1996), 3D-MF introduces overlapping redshift slicing using photometric redshifts, mask-handling for survey edges and bright stars, data-dependent background galaxy modeling, and a revised peak-detection pipeline to suppress line-of-sight projections and false positives.[^raw]

Because 3D-MF relies on galaxy luminosities and radial profiles rather than red-sequence colors, it can be tested directly against semi-analytic mock lightcones from the [Millennium Simulation](../entities/millennium.md) (Kitzbichler & White 2007) without hand-tuning color-redshift relations.[^raw] Using six $1.4 \times 1.4\ \mathrm{deg}^2$ mock fields with realistic photometric redshift errors over $0.2 \le z \le 1.0$, the authors quantify 3D-MF completeness, multiple-detection rates, and false-detection rates as a function of halo mass $M_{200}$.[^raw]

Applying 3D-MF to the $i'$-band [CFHTLS](../entities/cfhtls.md) Deep fields (D1–D4), the authors detect $\sim 170$ galaxy clusters per square degree (673 clusters total) at $0.2 \le z \le 1.0$, recovering 97\% of the 2D-matched [CFHTLS](../entities/cfhtls.md) Deep clusters from Olsen et al. (2007) while finding 528 additional clusters with improved redshift accuracy.[^raw]

## Key Claims & Measurements
- Assuming a $\Lambda$CDM cosmology ($H_0 = 73\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_M = 0.25$, $\Omega_\Lambda = 0.75$), 3D-MF is tested on six $1.4 \times 1.4\ \mathrm{deg}^2$ Kitzbichler & White (2007) mock lightcones over $0.2 \le z \le 1.0$, where true clusters are defined as friends-of-friends parent halos with $\ge 5$ galaxy members.[^raw]
- With realistic photometric redshift errors included in the mocks ($0.2 \le z \le 1.0$), 3D-MF achieves 100\% completeness for $M_{200} \ge 3.0 \times 10^{14}\,M_\odot$, 97\% for $M_{200} \ge 2.5 \times 10^{14}\,M_\odot$, 88\% for $M_{200} \ge 1.0 \times 10^{14}\,M_\odot$, and 72\% for $M_{200} \ge 5.0 \times 10^{13}\,M_\odot$.[^raw]
- The multiple-detection rate is 36\% for cluster masses $M_{200} \ge 1.5 \times 10^{13}\,M_\odot$.[^raw]
- The false-detection rate is 15.6\% (reported as 16\% in the abstract) of total cluster detections for $M_{200} \gtrsim 5 \times 10^{13}\,M_\odot$, concentrated at low significance, low richness ($\lesssim 50$ galaxies), and lower masses ($M_{200} < 1 \times 10^{14}\,M_\odot$), potentially rising up to $\sim 24\%$ with noise for $M_{200} \lesssim 5 \times 10^{13}\,M_\odot$.[^raw]
- Across the four [CFHTLS](../entities/cfhtls.md) Deep fields in $0.2 \le z \le 1.0$, 3D-MF detects 673 clusters ($\sim 170\ \mathrm{deg}^{-2}$): 161 in D1, 162 in D2, 190 in D3, and 160 in D4.[^raw]
- Compared to the 149 [CFHTLS](../entities/cfhtls.md) Deep clusters ($\sim 40\ \mathrm{deg}^{-2}$) of Olsen et al. (2007; O3, $3.5\sigma$ cut), 3D-MF recovers 145/149 (97\%) within a $0.044^\circ$ 2D matching radius and finds 528 additional clusters (over 400\% more).[^raw]
- When matching in 3D (position and redshift), 111/149 O3 clusters match 3D-MF detections, indicating that 34 O3 clusters (23\%) were assigned incorrect redshifts by the 2D matched-filter method.[^raw]

## Key Equations & Formalism
- **SDSS-to-MegaCam $i'$-band magnitude conversion**:
  $$i_{\mathrm{MegaCam}} = i_{\mathrm{SDSS}} - 0.085\,(r_{\mathrm{SDSS}} - i_{\mathrm{SDSS}})$$
  converting Kitzbichler & White (2007) [SDSS](../entities/sdss.md) mock magnitudes to the **MegaCam** (`entities/megacam`, candidate) $i'$-band filter.[^raw]
- **Modified Schechter luminosity function**:
  $$\Phi(M) = 0.4\,\ln(10)\,\Phi^*\,10^{0.4(\alpha + 1)(M^* - M)} \exp\left[-10^{0.4(M^* - M)}\right]$$
  where $\Phi^*$ is the galaxy density normalization, $M$ is absolute magnitude, $M^*$ is the characteristic absolute magnitude, and $\alpha$ is the faint-end slope.[^raw]
- **Projected truncated Hubble radial profile**:
  $$P\left(\frac{r}{r_c}\right) = \frac{1}{\sqrt{1 + (r/r_c)^2}} - \frac{1}{\sqrt{1 + (r_{co}/r_c)^2}}$$
  where $r$ is the projected radius from the cluster center, $r_c$ is the core radius, and $r_{co}$ is the cutoff radius.[^raw]
- **Matched-filter log-likelihood**:
  $$\ln \mathcal{L} \propto \int P\left(\frac{r}{r_c}\right) \frac{\Phi(m - m^*)}{b(m)} D(r, m)\,\mathrm{d}^2 r\,\mathrm{d}m$$
  where $m$ is apparent magnitude, $m^*$ is the apparent magnitude corresponding to $M^*$ (including a redshift-dependent $k$-correction), $b(m)$ is the background galaxy count, and $D(r, m)$ is the galaxy number density at radius $r$ and magnitude $m$.[^raw]
- **Cluster detection significance**:
  $$\sigma = \frac{S_p - S_{bg}}{\sigma_{bg}}$$
  where $S_p$ is the peak likelihood signal, $S_{bg}$ is the mode of the binned likelihood map distribution, and $\sigma_{bg} = 0.741 \times (Q_3 - Q_1)$ is the interquartile-based background dispersion.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Halo mass within $r_{200}$ ($200\rho_c(z)$) | $M_\odot$ |
| $r_{200}$ | Cluster radius enclosing $200\rho_c(z)$ | Mpc |
| $\Phi(M)$ | Modified Schechter galaxy luminosity function | $\mathrm{Mpc}^{-3}\,\mathrm{mag}^{-1}$ |
| $\Phi^*$ | Luminosity function normalization | $\mathrm{Mpc}^{-3}$ |
| $M^*, m^*$ | Characteristic absolute and apparent magnitude | mag ($i'$-band) |
| $\alpha$ | Faint-end slope of the luminosity function | dimensionless |
| $P(r/r_c)$ | Projected truncated Hubble radial profile | dimensionless |
| $r_c, r_{co}$ | Cluster core radius and cutoff radius | Mpc |
| $\mathcal{L}$ | Matched-filter cluster likelihood | dimensionless |
| $b(m)$ | Background galaxy counts at apparent magnitude $m$ | $\mathrm{deg}^{-2}\,\mathrm{mag}^{-1}$ |
| $D(r, m)$ | Observed galaxy density at radius $r$ and magnitude $m$ | $\mathrm{Mpc}^{-2}\,\mathrm{mag}^{-1}$ |
| $\sigma$ | Detection signal-to-noise significance | dimensionless |

## Data, Mocks & Tools Used
- [CFHTLS](../entities/cfhtls.md) — $i'$-band Deep fields (D1–D4) used to construct the 673-cluster catalog over $0.2 \le z \le 1.0$.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Six $1.4 \times 1.4\ \mathrm{deg}^2$ Kitzbichler & White (2007) mock lightcones from De Lucia & Blaizot (2007) semi-analytic catalogs used to derive 3D-MF selection functions.[^raw]
- **3D-Matched-Filter (3D-MF)** (`entities/3d-mf`, candidate) — Optimized 3D matched-filter optical cluster finder developed and validated in this work.[^raw]
- **MegaCam** (`entities/megacam`, candidate) — CFHT wide-field imager providing the $i'$-band filter system.[^raw]
- **TERAPIX** (`entities/terapix`, candidate) — Data reduction pipeline for CFHTLS Deep products.[^raw]

## Entities Mentioned
- [CFHTLS](../entities/cfhtls.md) — Deep survey fields D1–D4 analyzed with 3D-MF and compared against Olsen et al. (2007).
- [Millennium Simulation](../entities/millennium.md) — N-body simulation underlying the KW07 semi-analytic mock lightcones.
- [SDSS](../entities/sdss.md) — Filter system from which mock $r, i$ magnitudes are converted to MegaCam $i'$.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide/deep optical survey targeted for 3D-MF application.
- [maxBCG](../entities/maxbcg.md) — Red-sequence/BCG cluster finder noted for requiring hand-tuned color-redshift relations on Millennium mocks.
- **3D-Matched-Filter (3D-MF)** (`entities/3d-mf`, candidate) — Primary cluster-finding algorithm introduced here.
- **JDEM** (`entities/jdem`, candidate) — Future dark energy survey cited as a target for automated 3D-MF cluster finding.
- **ESO Imaging Survey (EIS)** (`entities/eso-imaging-survey`, candidate) — Prior survey using 2D matched-filter cluster finding.
- **Palomar Distant Cluster Survey (PDCS)** (`entities/pdcs`, candidate) — Benchmark survey for Postman et al. (1996) 2D matched-filter false-detection rates.
- **CNOC2** (`entities/cnoc2`, candidate) — Cluster sample used in prior red-sequence false-positive tests.

## Concepts Covered
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Quantification of completeness, multiple detections, and false-detection rates as a function of $M_{200}$ and $z$.
- [Projection Effects](../concepts/projection-effects.md) — Suppression of line-of-sight projections via overlapping photometric-redshift slicing.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Impact of photo-$z$ errors on cluster selection functions and redshift slicing.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for complete, well-characterized cluster samples to probe structure growth.
- [Dark Energy](../concepts/dark-energy.md) — Future dark energy survey applications (LSST, JDEM).
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Planned follow-up weak lensing mass calibration of 3D-MF clusters.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Planned X-ray and SZ cross-calibration.
- **Matched-Filter Cluster Finding** (`concepts/matched-filter-cluster-finding`, candidate) — Likelihood-based cluster detection combining radial and luminosity filters.
- **Galaxy Luminosity Function** (`concepts/galaxy-luminosity-function`, candidate) — Modified Schechter function used as the luminosity filter.
- **Cluster Radial Profile** (`concepts/cluster-radial-profile`, candidate) — Projected truncated Hubble profile used as the spatial filter.

## Limitations & Caveats
- The luminosity-function build-up limits 3D-MF cluster detection at high redshifts ($z \gtrsim 1.2$).[^raw]
- False detections increase at low mass ($M_{200} < 1 \times 10^{14}\,M_\odot$) and low richness ($\lesssim 50$ galaxies), reaching up to $\sim 24\%$ under noise for $M_{200} \lesssim 5 \times 10^{13}\,M_\odot$.[^raw]
- The current implementation uses a single modified Schechter luminosity function and passive $k$-correction rather than a double-Schechter fit or galaxy-type-dependent $k$-corrections.[^raw]
- Cluster mass proxies, richness/membership refinement, and cluster centroiding remain under further development for follow-up weak lensing and multi-wavelength studies.[^raw]

## Key Figures
- `fixFig2.eps` — Redshift distribution of known Millennium Simulation KW07 galaxy clusters up to $z = 1.2$.[^raw]
- `Deepcompall.eps` — Redshift distribution comparing all 3D-MF and Olsen et al. (2007) cluster detections across CFHTLS Deep fields D1–D4.[^raw]
- `Deepcomp2D.eps` — Redshift distribution of 2D-matched clusters found by both 3D-MF and Olsen et al. (2007).[^raw]
- `DeepcompZdiff.eps` — Redshift differences between 3D-MF and Olsen et al. (2007) for 2D-matched CFHTLS Deep clusters.[^raw]
- `Deep3Dmatches.eps` — Redshift distribution of 3D-matched clusters found by both 3D-MF and Olsen et al. (2007).[^raw]

[^raw]: Milkeraitis, M. (2010). "3D-Matched-Filter galaxy cluster finder - I. Selection functions and CFHTLS Deep clusters." 2010MNRAS.406..673M.
