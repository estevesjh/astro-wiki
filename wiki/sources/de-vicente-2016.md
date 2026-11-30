---
type: Source
title: "DNF - Galaxy photometric redshift by Directional Neighbourhood Fitting"
description: "Introduces the Directional Neighbourhood Fitting (DNF) photometric redshift algorithm, combining a directional distance metric with local hyperplane fitting and PDF/error estimation."
tags: ["photometric-redshifts", "machine-learning", "survey-methods"]
aliases: ["2016MNRAS.459.3078D", "1511.07623"]
bibcode: "2016MNRAS.459.3078D"
arxiv: "1511.07623"
doi: "10.1093/mnras/stw857"
year: 2016
first_author: "De Vicente, J."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:03:28Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.459.3078D"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.459.3078D"
    title: "DNF - Galaxy photometric redshift by Directional Neighbourhood Fitting"
    author: "human:de-vicente"
    last_modified: "2016-01-01T00:00:00Z"
---

# De Vicente (2016): DNF - Galaxy photometric redshift by Directional Neighbourhood Fitting

## Summary

Directional Neighbourhood Fitting (DNF) is a training-based photometric redshift estimation algorithm developed for wide-field cosmological surveys such as the Dark Energy Survey (DES).[^raw] Standard $k$-nearest neighbour (kNN) photo-$z$ estimators rely on Euclidean distance in multi-magnitude space, which treats all directions equally and fails to group galaxies with similar colours (relative multi-magnitude content) that differ in overall apparent magnitude.[^raw] To address this, the paper introduces two new neighbourhood metrics—the angular neighbourhood, based on the normalized inner product (NIP), and the directional neighbourhood ($DN$), defined as the product of squared Euclidean distance and $\sin^2\alpha$—and pairs them with local hyperplane fitting (Neighbourhood Fitting, NF) rather than simple inverse-distance averaging.[^raw]

In addition to point estimates, DNF produces individual photo-$z$ probability density functions (PDFs) whose stacking reproduces both binned and global spectroscopic redshift distributions $N(z_{\rm spec})$, and uses the residuals of the local hyperplane fit to provide photo-$z$ error estimates $\Delta z_e$.[^raw] The algorithm is benchmarked against Euclidean and angular kNN, NF variants, and established empirical codes such as ANNz across three datasets: SDSS DR10 ($0.1 < z < 0.7$), VVDS-F1400+05 ($0 < z < 1$), and the Photo-z Accuracy Testing (PHAT0 and PHAT1) benchmarks.[^raw] Across these tests, DNF achieves low bias, reduced scatter, and reliable error and PDF estimates, ranking among the top-performing empirical photo-$z$ methods.[^raw]

## Key Claims & Measurements

- **SDSS DR10 benchmark sample:** 1,000,000 galaxies with *ugriz* photometry and spectroscopic redshifts in $0.1 < z < 0.7$ were selected (excluding a few dozen objects with `magerr=9999`), split into 5,000 training galaxies and the remainder as the photometric test sample.[^raw]
- **Optimal kNN neighbour count:** On a 50,000-galaxy SDSS subsample, directional kNN (d-kNN) achieves low and stable dispersion beyond $k = 20$ neighbours, whereas Euclidean kNN (e-kNN) and angular kNN (a-kNN) reach dispersion minima around $k = 15$ and $k = 20$ neighbours, respectively, with a-kNN bias growing as $k$ increases.[^raw]
- **VVDS higher-redshift test:** Using 3,598 galaxies from VVDS-F1400+05 in $0 < z < 1$ (split into 2,000 training and 1,598 validation objects), DNF achieves accuracy and precision close to ANNz in the central redshift range and outperforms kNN.[^raw]
- **PHAT0 simulated benchmark:** With a ~500-object training set, DNF-e achieves a bias of $0.000$, scatter of $0.011$, and outlier fraction ($|\Delta z| > 0.1$) of $0.026\%$, matching ANNz (AN-e: bias $0.000$, scatter $0.011$, outlier $0.018\%$) and outperforming regression trees (RT-e: scatter $0.013$), nearest neighbour fit (PN-e: scatter $0.017$), boosted decision trees (DT-e: scatter $0.019$), polynomial fit (PO-e: scatter $0.019$), and neural network SN-e (scatter $0.049$).[^raw]
- **PHAT1 GOODS 18-band benchmark:** On ~2,000 spectroscopic galaxies from GOODS (~500 training objects), DNF-e achieves a bias of $0.004$, scatter of $0.063$, and outlier fraction ($|\Delta z'| > 0.15$) of $21.0\%$, placing it among the top-scoring empirical codes alongside PO-e (bias $-0.007$, scatter $0.051$, outlier $13.0\%$) and EC-e (bias $-0.002$, scatter $0.066$, outlier $16.7\%$), and achieving lower scatter and fewer outliers than AN-e (scatter $0.078$, outlier $38.5\%$) and RT-e (scatter $0.067$, outlier $24.2\%$).[^raw]
- **Error estimation and quality cuts:** Fit residuals in DNF yield pull distributions ($\Delta z / \Delta z_e$) close to the ideal unit Gaussian ($\mu = 0$, $\sigma = 1$), and selecting the $80\%$ of galaxies per $\Delta z = 0.05$ bin with the smallest $\Delta z_e$ removes a large fraction of catastrophic outliers.[^raw]

## Key Equations & Formalism

- **Euclidean neighbourhood distance:**
  $$D = \sqrt{\sum_{i=1}^n (m^t_i - m^p_i)^2}$$
  where $m^t$ and $m^p$ are the multi-magnitude vectors of the training and photometric galaxies, respectively, and $n$ is the number of photometric bands.[^raw]

- **Normalized inner product (angular neighbourhood):**
  $$\mathrm{NIP} \equiv \cos\alpha = \frac{\sum_{i=1}^n m^t_i \cdot m^p_i}{\sum_{i=1}^n (m^t_i)^2 \cdot \sum_{i=1}^n (m^p_i)^2}$$
  where $\alpha$ is the angle between the two multi-magnitude vectors in observable space.[^raw]

- **Directional neighbourhood metric:**
  $$DN = D^2 \sin^2\alpha$$
  combining the Euclidean distance $D$ and angular separation $\alpha$ so that neighbours share both absolute magnitude proximity and relative colour proportionality.[^raw]

- **Inverse-distance weighted kNN photo-$z$ estimator:**
  $$z_{\rm phot} = \alpha \sum_{i=1}^k \frac{z_i}{d_i}, \qquad \alpha = \frac{1}{\sum_{i=1}^k 1/d_i}$$
  where $z_i$ and $d_i$ are the spectroscopic redshift and metric distance of the $i$-th nearest neighbour among $k$ neighbours, and $\alpha$ is the normalization constant.[^raw]

- **68-quantile precision metric:**
  $$\sigma_{68} = \frac{1}{2}(P_{84} - P_{16})$$
  where $P_{16}$ and $P_{84}$ are the 16th and 84th percentiles of the cumulative $\Delta z = z_{\rm phot} - z_{\rm spec}$ distribution.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $m^t_i, m^p_i$ | Magnitude of training ($t$) and photometric ($p$) galaxy in band $i$ | mag |
| $n$ | Number of photometric bands | dimensionless |
| $D$ | Euclidean distance in multi-magnitude space | mag |
| $\alpha$ | Angle between multi-magnitude vectors (also normalization in kNN sum) | rad / dimensionless |
| $\mathrm{NIP}$ | Normalized inner product ($\cos\alpha$) | dimensionless |
| $DN$ | Directional neighbourhood distance metric ($D^2 \sin^2\alpha$) | $\mathrm{mag}^2$ |
| $k$ | Number of nearest neighbours | dimensionless |
| $z_{\rm spec}, z_{\rm phot}$ | Spectroscopic and photometric redshift | dimensionless |
| $\Delta z$ | Individual photo-$z$ bias ($z_{\rm phot} - z_{\rm spec}$) | dimensionless |
| $\Delta z_e$ | Estimated photo-$z$ uncertainty | dimensionless |
| $\mu$ | Mean photo-$z$ bias across sample | dimensionless |
| $\sigma, \sigma_{68}$ | Photo-$z$ RMS dispersion and half-width 68% quantile precision | dimensionless |
| $f_{2\sigma}, f_{3\sigma}$ | Fraction of outliers beyond $2\sigma$ and $3\sigma$ | dimensionless |
| $N_{\rm Poisson}, \mathrm{KS}$ | Poisson-normalized $N(z)$ residual and Kolmogorov-Smirnov statistic | dimensionless |

## Data, Mocks & Tools Used

- [DNF](../entities/dnf.md) — Directional Neighbourhood Fitting photo-$z$ algorithm introduced and benchmarked in this work.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR10 *ugriz* photometric and spectroscopic sample ($10^6$ galaxies, $0.1 < z < 0.7$) used as the primary testbench.[^raw]
- **VIMOS VLT Deep Survey (VVDS)** (`entities/vvds`, candidate) — VVDS-F1400+05 spectroscopic sample (3,598 objects, $0 < z < 1$) used to test higher-redshift performance.[^raw]
- **Photo-z Accuracy Testing (PHAT)** (`entities/phat`, candidate) — PHAT0 (simulated) and PHAT1 (GOODS 18-band, ~2,000 spectroscopic redshifts) benchmark datasets.[^raw]
- **GOODS** (`entities/goods`, candidate) — 18-band imaging and spectroscopic dataset underlying PHAT1.[^raw]
- **ANNz** (`entities/annz`, candidate) — Artificial neural network photo-$z$ code used as the primary empirical reference.[^raw]

## Entities Mentioned

- [DNF](../entities/dnf.md) — Primary algorithm introduced in the paper.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary low-to-intermediate redshift testbench (DR10 and earlier releases cited).[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Target survey motivating and adopting DNF as a photo-$z$ estimator.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide-field survey cited as relying on photometric redshifts.[^raw]
- **VIMOS VLT Deep Survey (VVDS)** (`entities/vvds`, candidate) — Deep spectroscopic survey providing the $0 < z < 1$ validation sample.[^raw]
- **Photo-z Accuracy Testing (PHAT)** (`entities/phat`, candidate) — Community photo-$z$ benchmarking initiative (PHAT0 and PHAT1).[^raw]
- **GOODS** (`entities/goods`, candidate) — Deep multi-band survey providing the PHAT1 test data.[^raw]
- **ANNz** (`entities/annz`, candidate) — Empirical neural-network photo-$z$ code compared against DNF.[^raw]

## Concepts Covered

- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Core subject: neighbourhood metrics (Euclidean, angular, directional), local hyperplane fitting, PDF stacking for $N(z)$ reconstruction, and residual-based error estimation.[^raw]

## Limitations & Caveats

- **Training-set representativeness:** As a training-based method, DNF requires the spectroscopic training sample to span the magnitude and redshift space of the photometric sample; performance degrades at redshift extremes (as seen in VVDS near $z \approx 0$ and $z \approx 1$) where training galaxies are scarce.[^raw]
- **Degradation of pure angular metric at large $k$:** The angular neighbourhood (a-kNN) diverges from the target point as more neighbours are included, causing bias to grow with $k$ and motivating the hybrid $DN$ metric.[^raw]
- **Local linearity assumption:** Neighbourhood fitting approximates the local redshift hypersurface in multi-magnitude space as a linear hyperplane, assuming smoothness within the directional neighbourhood.[^raw]

## Key Figures

- `figure1a.png` — Two-dimensional illustration of the Euclidean distance map relative to $(20, 20)$ in observable space.[^raw]
- `figure10a.png` — Pull distribution ($\Delta z / \Delta z_e$) for e-kNN compared with the ideal unit Gaussian ($\mu = 0, \sigma = 1$).[^raw]
- `figure10b.png` — Pull distribution ($\Delta z / \Delta z_e$) for DNF compared with the ideal unit Gaussian ($\mu = 0, \sigma = 1$).[^raw]
- `figure10c.png` — Additional panel in the figure 10 pull-distribution series present in the raw archive.[^raw]
- `figure11a.png` — $z_{\rm photo}$ versus $z_{\rm spec}$ scatter plot for e-kNN after an $80\%$ quality cut on estimated photo-$z$ error per $\Delta z = 0.05$ bin.[^raw]
- `figure11b.png` — $z_{\rm photo}$ versus $z_{\rm spec}$ scatter plot for DNF after an $80\%$ quality cut on estimated photo-$z$ error per $\Delta z = 0.05$ bin.[^raw]
- `figure11c.png` — $z_{\rm photo}$ versus $z_{\rm spec}$ scatter plot for ANNz after an $80\%$ quality cut on estimated photo-$z$ error per $\Delta z = 0.05$ bin.[^raw]
- `figure12a.png` — VVDS $N(z_{\rm spec})$ redshift distribution compared to the SDSS sample.[^raw]
- `figure12b.png` — Redshift dependence of photo-$z$ performance metrics on VVDS for kNN, DNF, and ANNz.[^raw]
- `figure12c.png` — Redshift dependence of photo-$z$ performance metrics on VVDS for kNN, DNF, and ANNz.[^raw]
- `figure12d.png` — Redshift dependence of photo-$z$ performance metrics on VVDS for kNN, DNF, and ANNz.[^raw]
- `figure13a.png` — Bias versus $\sigma$ comparison among kNN, DNF, and ANNz on the VVDS sample up to $z = 1$.[^raw]
- `figure13b.png` — Bias versus $\sigma_{68}$ comparison among kNN, DNF, and ANNz on the VVDS sample up to $z = 1$.[^raw]
- `figure13c.png` — $f_{2\sigma}$ versus $f_{3\sigma}$ outlier comparison among kNN, DNF, and ANNz on the VVDS sample up to $z = 1$.[^raw]
- `figure13d.png` — $N_{\rm Poisson}$ versus KS comparison among kNN, DNF, and ANNz on the VVDS sample up to $z = 1$.[^raw]

[^raw]: De Vicente, J. (2016). "DNF - Galaxy photometric redshift by Directional Neighbourhood Fitting." 2016MNRAS.459.3078D.
