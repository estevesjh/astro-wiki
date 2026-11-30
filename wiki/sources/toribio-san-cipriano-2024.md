---
type: Source
title: "Dark Energy Survey Deep Field photometric redshift performance and training incompleteness assessment"
description: "Evaluates the impact of spectroscopic training-sample incompleteness on Directional Neighborhood Fitting (DNF) photometric redshifts in the DES Y3 Deep Fields and compares DNF performance against EAzY."
tags: ["photometric-redshifts", "machine-learning", "des-y3"]
aliases: ["2024A&A...686A..38T", "2312.09721"]
bibcode: "2024A&A...686A..38T"
arxiv: "2312.09721"
doi: "10.1051/0004-6361/202348956"
year: 2024
first_author: "Toribio San Cipriano, L."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...686A..38T"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...686A..38T"
    title: "Dark Energy Survey Deep Field photometric redshift performance and training incompleteness assessment"
    author: "human:toribio-san-cipriano"
    last_modified: "2024-01-01T00:00:00Z"
---

# Toribio San Cipriano (2024): Dark Energy Survey Deep Field photometric redshift performance and training incompleteness assessment

## Summary
This work computes photometric redshifts (photo-$z$s) for the [Dark Energy Survey (DES)](../entities/des.md) Year 3 ([DES Year 3](../entities/des-y3.md)) Deep Fields catalogue using the machine learning algorithm [Directional Neighborhood Fitting (DNF)](../entities/dnf.md) and investigates how spectroscopic training-sample incompleteness degrades photo-$z$ accuracy.[^raw] By emulating training incompleteness at brighter magnitudes with a spectroscopic reference sample and applying principal component analysis (PCA), the authors relate colour-magnitude coverage gaps to DNF's internal quality parameter `DNF_ZSIGMA` and test using the single nearest-neighbour estimate `DNF_ZN` as a proxy for $z_{\rm spec}$ when true redshifts are unavailable.[^raw]

Applying these diagnostics to the 8-band ($ugrizJHK_s$) Y3 DES Deep Fields sample ($\sim 1.5$ million galaxies with $\mathrm{mag}(i) < 28$), the study evaluates the trade-off between spectroscopic redshift quality and training-set completeness, showing that relaxing quality cuts from $\mathrm{FLAG\_DES} = 4$ to $\mathrm{FLAG\_DES} \ge 3$ improves photo-$z$ precision at faint magnitudes ($\mathrm{mag}(i) \ge 24$).[^raw] Finally, DNF photo-$z$s are compared against template-fitting estimates from **EAzY** (`entities/eazy`, candidate), demonstrating competitive performance overall and greater stability at $z \ge 1$.[^raw]

## Key Claims & Measurements
- The spectroscopic reference sample (compiled from 34 surveys) comprises $55,601$ galaxies after requiring $\mathrm{FLAG\_DES} \ge 3$ and $\mathrm{mag}(i) < 28$, while the 8-band ($ugrizJHK_s$) Y3 DES Deep Fields catalogue covers $\sim 5.88\ \mathrm{deg}^2$ with $\sim 10\times$ the exposure time per pixel of the main $5000\ \mathrm{deg}^2$ DES survey and yields $\sim 1.5$ million galaxies ($1,473,381$ galaxies in the DNF–EAzY comparison) after requiring 8-band flux measurements and $\mathrm{mag}(i) < 28$.[^raw]
- For incompleteness emulation, the spectroscopic catalogue is split into two equal sub-samples of $27,801$ galaxies each for training and validation.[^raw]
- Principal component analysis (PCA) provides a graphical diagnostic of training completeness, and `DNF_ZSIGMA` reliably separates galaxies whose photo-$z$s are computed in regions with complete training coverage.[^raw]
- Substituting `DNF_ZN` for $z_{\rm spec}$ in $\Delta z$ scatter metrics ($\mathrm{MAD}(\Delta z)$ and $\sigma_{68}^{\rm Norm}$) provides an upper limit on the true scatter when spectroscopic redshifts are unavailable.[^raw]
- For faint galaxies ($\mathrm{mag}(i) \ge 24$), a semi-complete training sample ($\mathrm{FLAG\_DES} \ge 3$) outperforms an incomplete training sample restricted to the highest-quality spectroscopic redshifts ($\mathrm{FLAG\_DES} = 4$), whereas restricting to $\mathrm{FLAG\_DES} = 4$ remains advantageous in brighter regimes covered by the high-quality training PCA space.[^raw]
- On the $55,198$ spectroscopic galaxies in the Y3 Deep Fields with 8-band fluxes and $\mathrm{mag}(i) < 28.0$, DNF achieves a mean bias of $0.0065$ and $\sigma_{68}^{\rm Norm} = 0.0390$, compared to $-0.0148$ and $0.0519$ for **EAzY** (`entities/eazy`, candidate).[^raw]
- Both DNF and **EAzY** (`entities/eazy`, candidate) perform well for $z < 1$, while for $z \ge 1$ EAzY exhibits a bias attributed to missing $Y$-band data leaving the $4000\ \text{\AA}$ break poorly constrained until entering the $J$-band.[^raw]
- In the full $1,473,381$-galaxy Y3 Deep Fields sample, an outlier cloud around $\mathrm{EAzY\_Z} \sim 0.5$ spanning a wide range of $\mathrm{DNF\_Z}$ is removed by applying the quality cut $\mathrm{DNF\_ZSIGMA} < 0.5$.[^raw]

## Key Equations & Formalism
- Mean photometric redshift bias:
  $$\overline{\Delta z} = \frac{1}{N}\sum_{i=1}^N (\Delta z_i)$$
  where $\Delta z = z_{\rm spec} - z_{\rm phot}$ and $N$ is the number of objects in the sample.[^raw]
- Mean Absolute Deviation (MAD):
  $$\mathrm{MAD}(\Delta z) = \frac{1}{N}\sum_{i=1}^N |\Delta z_i|$$
  measuring the average absolute residual between spectroscopic and photometric redshifts.[^raw]
- Central 68% half-width scatter and its redshift-normalized form:
  $$\sigma_{68}(\Delta z) = \frac{1}{2}(P_{84} - P_{16}), \qquad \sigma_{68}^{\rm Norm} = \sigma_{68}\left(\frac{|\Delta z|}{1 + z_{\rm spec}}\right)$$
  where $P_{16}$ and $P_{84}$ are the 16th and 84th percentiles of the cumulative $\Delta z$ distribution.[^raw]
- Outlier fraction:
  $$f = \frac{N_{\rm out}}{N}$$
  where $N_{\rm out}$ is the number of objects satisfying $|\Delta z| \ge 3\sigma$, with $\sigma$ denoting the standard deviation of the $\Delta z$ distribution.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm spec}$ | Spectroscopic redshift | dimensionless |
| $z_{\rm phot}$ | Photometric redshift | dimensionless |
| $\Delta z$ | Redshift residual, $z_{\rm spec} - z_{\rm phot}$ | dimensionless |
| $\overline{\Delta z}$ | Mean photometric redshift bias | dimensionless |
| $\mathrm{MAD}(\Delta z)$ | Mean absolute deviation of $\Delta z$ | dimensionless |
| $\sigma_{68}(\Delta z)$ | Half-width of the central 68% percentile range of $\Delta z$ | dimensionless |
| $\sigma_{68}^{\rm Norm}$ | Normalized $\sigma_{68}$ of $|\Delta z| / (1 + z_{\rm spec})$ | dimensionless |
| $f$ | Outlier fraction ($|\Delta z| \ge 3\sigma$) | dimensionless |
| $\mathrm{mag}(i)$ | Apparent magnitude in the $i$ band | mag |
| $\mathrm{DNF\_Z}$ | Primary DNF photo-$z$ from hyperplane fit in magnitude space | dimensionless |
| $\mathrm{DNF\_ZN}$ | Secondary DNF photo-$z$ from single nearest neighbour | dimensionless |
| $\mathrm{DNF\_ZSIGMA}$ | DNF photo-$z$ error indicator ($-99$ if no neighbour within radius) | dimensionless |
| $\mathrm{FLAG\_DES}$ | Spectroscopic redshift quality flag ($1$–$4$; $4$ = certain) | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — Y3 DES Deep Fields 8-band ($ugrizJHK_s$) photometric catalogue ($\sim 5.88\ \mathrm{deg}^2$, $\sim 1.5$ million galaxies with $\mathrm{mag}(i) < 28$) used as the target sample.[^raw]
- [DECam](../entities/decam.md) — Wide-field camera on the Blanco 4m telescope at CTIO used to acquire the DES imaging.[^raw]
- [Directional Neighborhood Fitting (DNF)](../entities/dnf.md) — Primary machine learning nearest-neighbour photo-$z$ algorithm evaluated and used to populate the Y3 DES Deep Fields catalogue.[^raw]
- **EAzY** (`entities/eazy`, candidate) — Template-fitting photo-$z$ code used as the comparison baseline in the Y3 DES Deep Fields catalogue.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent imaging survey ($5000\ \mathrm{deg}^2$ in $grizY$) within which the Deep Fields are embedded.[^raw]
- [DES Year 3](../entities/des-y3.md) — Data release hosting the Deep Fields catalogue and the DNF photo-$z$s computed in this work.[^raw]
- [DECam](../entities/decam.md) — Instrument used for DES observations.[^raw]
- [Directional Neighborhood Fitting (DNF)](../entities/dnf.md) — Machine learning photo-$z$ estimator studied in this paper.[^raw]
- **EAzY** (`entities/eazy`, candidate) — Template-fitting photo-$z$ algorithm compared against DNF.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Cited as a major photometric galaxy survey.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Cited as a modern spectroscopic survey for galaxy redshifts.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future deep imaging survey (prioritizing DNF among its photo-$z$ methods) with depths comparable to Y3 DES Deep Fields.[^raw]
- [Euclid Mission](../entities/euclid.md) — Future space survey with depths comparable to Y3 DES Deep Fields.[^raw]

## Concepts Covered
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Core topic: machine learning vs. template-fitting photo-$z$ estimation, training-set incompleteness, PCA diagnostics, and quality cuts (`DNF_ZSIGMA`).[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Cited as a cosmological probe requiring accurate photo-$z$s.[^raw]

## Limitations & Caveats
- Machine learning photo-$z$ methods degrade outside the magnitude and colour space covered by the spectroscopic training sample; extrapolating validation-set metrics to deeper target samples can misrepresent true photo-$z$ performance.[^raw]
- Selecting galaxies with $\mathrm{mag}(i) < 28$ and 8-band flux measurements excludes fainter objects whose larger photometric errors render the data unreliable.[^raw]
- Using `DNF_ZN` as a substitute for $z_{\rm spec}$ yields only an upper limit on the true $\mathrm{MAD}(\Delta z)$ and $\sigma_{68}^{\rm Norm}$ scatter rather than an exact measurement.[^raw]
- **EAzY** (`entities/eazy`, candidate) point estimates in the Y3 DES Deep Fields suffer from a bias at $z \ge 1$ linked to the absence of $Y$-band data, which leaves the $4000\ \text{\AA}$ break poorly constrained until it enters the $J$-band (partially mitigated by using full EAzY PDFs).[^raw]

## Key Figures
- `mag_distribution_incomplete.png` — Magnitude distributions for the incomplete training sample and validation sample.[^raw]
- `color_distribution_incomplete.png` — Colour distributions for the incomplete training sample and validation sample.[^raw]
- `complete_scatter_spec.png` — Spectroscopic vs. photometric redshift scatter for the complete training scenario.[^raw]
- `incomplete_scatter_spec.png` — Spectroscopic vs. photometric redshift scatter for the incomplete training scenario.[^raw]
- `deltaZ_Z_deepfield_both.png` — Photo-$z$ bias/residuals across redshift for the Deep Fields training-sample comparison.[^raw]
- `madz_Z.png` — Mean absolute deviation $\mathrm{MAD}(\Delta z)$ as a function of redshift.[^raw]
- `mag_outliers.png` — Outlier behaviour as a function of magnitude.[^raw]
- `dnf_eazy_zsigma05.png` — Scatter comparison of `DNF_Z` vs. `EAzY_Z` in the Y3 DES Deep Fields catalogue after applying the quality cut `DNF_ZSIGMA < 0.5`.[^raw]

[^raw]: Toribio San Cipriano, L. (2024). "Dark Energy Survey Deep Field photometric redshift performance and training incompleteness assessment." 2024A&A...686A..38T.
