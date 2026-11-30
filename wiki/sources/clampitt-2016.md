---
type: Source
title: "Lensing measurements of the ellipticity of luminous red galaxies dark matter haloes"
description: "Quadrupole weak-lensing measurement of SDSS LRG and redMaPPer cluster dark matter halo ellipticity using a monopole-nulling Cartesian shear estimator."
tags: ["weak-lensing", "halo-ellipticity", "quadrupole", "author-selection"]
author_selection: true
aliases: ["Clampitt2016", "2016MNRAS.457.4135C", "1506.03536"]
bibcode: "2016MNRAS.457.4135C"
arxiv: "1506.03536"
doi: ""
year: 2016
first_author: "Joseph Clampitt"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.457.4135C"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.457.4135C"
    title: "Lensing measurements of the ellipticity of luminous red galaxies dark matter haloes"
    author: "human:clampitt"
    last_modified: "2016-01-01T00:00:00Z"
---

# Joseph Clampitt (2016): Lensing measurements of the ellipticity of luminous red galaxies dark matter haloes

## Summary

This paper measures the quadrupole weak-lensing signal from the elliptical dark matter halos of 69,286 Luminous Red Galaxies (LRGs) at $0.16 < z < 0.47$ in the Sloan Digital Sky Survey (SDSS), using a catalog of 34.5 million background source galaxies.[^raw] To isolate the anisotropic halo signal from the much larger isotropic monopole shear, the authors introduce four Cartesian shear estimators ($\Delta\Sigma_1^{(-)}$, $\Delta\Sigma_1^{(+)}$, $\Delta\Sigma_2^{(-)}$, and $\Delta\Sigma_2^{(+)}$) aligned with each LRG's optical major axis that automatically null purely tangential monopole shear by 90-degree symmetry.[^raw]

A key advantage of this Cartesian decomposition is its resilience to the dominant systematic error in stacked halo-shape measurements: spurious alignment between lens and source ellipticities caused by imperfect point-spread function (PSF) modeling.[^raw] While this systematic contaminates the $\Delta\Sigma_1^{(+/-)}$ components and is modeled and marginalized over with a $1/R$ profile, the $\Delta\Sigma_2^{(+/-)}$ components vanish under systematic alignment by symmetry, enabling a clean measurement of the halo quadrupole.[^raw]

Fitting an elliptical NFW multipole model to the LRG sample yields a surface mass density ellipticity of $\epsilon = 0.24 \pm 0.06$ (axis ratio $q = 0.78$), ruling out circular halos at $4\sigma$ and $\epsilon < 0.12$ at $2\sigma$.[^raw] The authors show that this measurement is consistent with cold dark matter (CDM) simulations once galaxy-halo misalignment ($\sigma \approx 35^\circ$) is included, obtain a $3\sigma$ ellipticity detection for a smaller sample of redMaPPer clusters, and discuss implications for modified gravity (MOND-like) and self-interacting dark matter models.[^raw]

## Key Claims & Measurements

- **LRG sample:** 69,286 SDSS DR7-Full LRGs ($0.16 < z < 0.47$) matched to a shear catalog of 34.5 million background sources peaking at $z \sim 0.35$.[^raw]
- **Best-fit LRG halo ellipticity:** $\epsilon = 0.24 \pm 0.06$ for the surface mass density, corresponding to a projected axis ratio $q = 0.78$.[^raw]
- **Detection significance:** Rules out zero ellipticity ($\epsilon = 0$) at the $4\sigma$ confidence level and $\epsilon < 0.12$ ($q > 0.89$) at the $2\sigma$ confidence level.[^raw]
- **Radial sensitivity:** Measurements span $R \sim 0.1\,h^{-1}\mathrm{Mpc}$ to $2\,h^{-1}\mathrm{Mpc}$, with the highest signal-to-noise around $R \sim 0.5\,h^{-1}\mathrm{Mpc}$ (while visible baryons are confined within $\sim 0.05\,h^{-1}\mathrm{Mpc}$).[^raw]
- **Fiducial halo parameters & mass sensitivity:** Assumes an NFW monopole with $M = 4 \times 10^{13}\,M_\odot/h$ and $c = 5$; a $10\%$ higher true halo mass shifts the best-fit ellipticity to $\epsilon = 0.22$ (an $\sim 8\%$ overestimate in the fiducial value).[^raw]
- **Galaxy-halo misalignment:** A Gaussian distribution of misalignment angles with $\sigma = 35^\circ$ brings the measured ellipticity into agreement with CDM simulation predictions.[^raw]
- **Satellite LRG test:** Removing the $\sim 10\%$ of LRGs in multiple systems shifts the best-fit ellipticity upward by approximately $0.5\sigma$.[^raw]
- **redMaPPer cluster measurement:** Applying the same Cartesian estimator to redMaPPer clusters yields a $3\sigma$ detection of cluster halo ellipticity consistent with the LRG result.[^raw]

## Key Equations & Formalism

- **Elliptical surface mass density multipole expansion:**
  $$\Sigma(R, \theta) \propto R^{\eta_0} \left[1 + \epsilon (-\eta_0/2) \cos{2\theta} + \mathcal{O}(\epsilon^2)\right] \equiv \Sigma_0(R) + \Sigma_2(R) \cos{2\theta} + \dots$$
  where $\eta_0(R) = \mathrm{d}\log\Sigma_0 / \mathrm{d}\log R < 0$, $\Sigma_0(R)$ is the monopole, $\Sigma_2(R)$ is the quadrupole, and $\epsilon = (1 - q^2)/(1 + q^2) \approx -2\Sigma_2(R)/[\eta_0(R)\Sigma_0(R)]$.[^raw]

- **Quadrupole tangential and cross shear:**
  $$\Sigma_{\rm crit}\gamma_+ = \frac{\epsilon}{2}\left[\Sigma_0(R)\eta_0(R) - I_1(R) - I_2(R)\right]\cos{2\theta}, \qquad \Sigma_{\rm crit}\gamma_\times = \frac{\epsilon}{2}\left[-I_1(R) + I_2(R)\right]\sin{2\theta}$$
  where $I_1(R) \equiv \frac{3}{R^4}\int_0^R R'^3 \Sigma_0(R')\eta_0(R')\,\mathrm{d}R'$ and $I_2(R) \equiv \int_R^\infty \frac{\Sigma_0(R')\eta_0(R')}{R'}\,\mathrm{d}R'$.[^raw]

- **Cartesian shear components aligned with the LRG major axis:**
  $$\Sigma_{\rm crit}\gamma_1(R,\theta) = \frac{\epsilon}{4}\left[\left(2I_1(R) - \Sigma_0(R)\eta_0(R)\right)\cos{4\theta} + 2I_2(R) - \Sigma_0(R)\eta_0(R)\right]$$
  $$\Sigma_{\rm crit}\gamma_2(R,\theta) = \frac{\epsilon}{4}\left[2I_1(R) - \Sigma_0(R)\eta_0(R)\right]\sin{4\theta}$$
  showing that $\gamma_1$ and $\gamma_2$ alternate sign every $\pi/4$ in azimuth, with $\gamma_1$ also containing a $\theta$-independent external-quadrupole term.[^raw]

- **Monopole-nulling angular-averaged estimators and data estimator:**
  $$\Delta\Sigma_1^{(-)}(R) \equiv \frac{4}{\pi}\int_{-\pi/8}^{\pi/8} \Sigma_{\rm crit}\gamma_1(R,\theta)\,\mathrm{d}\theta, \qquad \Delta\Sigma_2^{(-)}(R) \equiv \frac{4}{\pi}\int_{0}^{\pi/4} \Sigma_{\rm crit}\gamma_2(R,\theta)\,\mathrm{d}\theta$$
  (with $\Delta\Sigma_1^{(+)}$ integrated over $[\pi/8, 3\pi/8]$ and $\Delta\Sigma_2^{(+)}$ over $[\pi/4, \pi/2]$), measured from source weights $w_j$ via
  $$\widehat{\Delta\Sigma}_k^{(s)}(R) = \frac{\sum_j \left[w_j \left(\langle\Sigma_{\rm crit}^{-1}\rangle_j(z_l)\right)^{-1} \hat{\gamma}_{k,j}(R)\right]}{\sum_j w_j}$$
  for $k \in \{1, 2\}$ and sign $s \in \{+, -\}$.[^raw]

- **Systematic shear parameterization:**
  $$\Delta\Sigma^{\rm syst} \propto \frac{1}{R}$$
  added to $\Delta\Sigma_1^{(+/-)}$ and marginalized over a positive amplitude.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Sigma_0(R)$ | Azimuthally averaged (monopole) surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\Sigma_2(R)$ | Quadrupole moment of the surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\eta_0(R)$ | Logarithmic slope of the monopole profile, $\mathrm{d}\log\Sigma_0/\mathrm{d}\log R$ | dimensionless ($< 0$) |
| $\epsilon$ | Halo surface mass density ellipticity, $(1 - q^2)/(1 + q^2)$ | dimensionless ($\in [0, 1]$) |
| $q$ | Projected minor-to-major axis ratio of the mass distribution | dimensionless |
| $R$ | Projected radial distance from the lens halo center | $h^{-1}\,\mathrm{Mpc}$ |
| $\theta$ | Azimuthal angle relative to the lens galaxy major axis | radians |
| $\gamma_+, \gamma_\times$ | Tangential and cross shear components from the quadrupole | dimensionless |
| $\gamma_1, \gamma_2$ | Cartesian shear components in the lens-aligned coordinate frame | dimensionless |
| $\Sigma_{\rm crit}$ | Critical surface mass density lensing weight | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\Delta\Sigma_k^{(s)}(R)$ | Angularly averaged Cartesian quadrupole excess surface density | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $M, c$ | Fiducial NFW halo mass and concentration parameter | $M_\odot/h$, dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of the DR7-Full LRG lens catalog (69,286 LRGs) and the 34.5-million-galaxy shear and photometric redshift catalogs.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster catalog used to extend the Cartesian quadrupole ellipticity measurement to galaxy clusters ($3\sigma$ detection).[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary survey providing lens and source catalogs.[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster sample used for the cluster-scale ellipticity measurement.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Ongoing weak-lensing survey noted for future high-S/N halo ellipticity studies.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future survey expected to enable three-point lensing ellipticity constraints immune to misalignment.[^raw]
- [Kilo Degree Survey (KiDS)](../entities/kids.md) — Ongoing weak-lensing survey referenced for future applications.[^raw]
- [Subaru Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Ongoing weak-lensing survey referenced for future applications.[^raw]
- [Euclid](../entities/euclid.md) — Future space survey expected to provide strong three-point halo ellipticity detections.[^raw]
- [Canada-France-Hawaii Telescope Legacy Survey (CFHTLS)](../entities/cfhtls.md) — Prior survey used in earlier halo ellipticity searches.[^raw]
- **Red-sequence Cluster Survey 2 (RCS2)** (`entities/rcs2`, candidate) — Prior survey used in earlier halo ellipticity searches.[^raw]

## Concepts Covered

- [Stacked Cluster Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Extended to angularly averaged Cartesian quadrupole estimators $\Delta\Sigma_{1,2}^{(+/-)}(R)$ that null the monopole.[^raw]
- [Halo Model](../concepts/halo-model.md) — Elliptical NFW halo density profile modeled via monopole-quadrupole multipole expansion.[^raw]
- [PSF, Brighter-Fatter Effect, and Focal-Plane Sensor Systematics](../concepts/psf-and-sensor-effects.md) — SDSS PSF modeling errors (notably in r-band camcol 2) induce spurious lens-source alignment in $\Delta\Sigma_1^{(+/-)}$ while leaving $\Delta\Sigma_2^{(+/-)}$ unaffected.[^raw]
- **Halo Ellipticity** (`concepts/halo-ellipticity`, candidate) — Core observable ($\epsilon$, $q$) constrained across $0.1$–$2\,h^{-1}\mathrm{Mpc}$ to test CDM, self-interacting dark matter, and modified gravity.[^raw]
- **Galaxy-Halo Misalignment** (`concepts/galaxy-halo-misalignment`, candidate) — Misalignment between the stellar light major axis and the dark matter halo major axis ($\sigma \approx 35^\circ$) dilutes the stacked lensing quadrupole.[^raw]

## Limitations & Caveats

- **Galaxy-halo misalignment:** Stacking along the LRG optical major axis dilutes the measured quadrupole whenever dark matter and stellar light are misaligned ($\sigma \approx 35^\circ$).[^raw]
- **Fixed mass and concentration:** The fiducial model fixes $M = 4 \times 10^{13}\,M_\odot/h$ and $c = 5$ rather than jointly fitting and marginalizing over halo mass; a $10\%$ mass uncertainty corresponds to an $\sim 8\%$ shift in inferred $\epsilon$.[^raw]
- **Systematic shear and cosmic shear in $\Delta\Sigma_1$:** Spurious lens-source alignment from PSF systematics and cosmic shear ($\xi_+ > 0$) contaminate $\Delta\Sigma_1^{(+/-)}$ with an approximate $1/R$ dependence, requiring marginalization.[^raw]
- **No 2-halo LSS quadrupole:** Because the analysis focuses on small scales ($R \lesssim 1$–$2\,h^{-1}\mathrm{Mpc}$), any quadrupole from correlated large-scale structure is omitted from the model.[^raw]
- **Satellite contamination:** Roughly $10\%$ of the LRG sample resides in multiple systems where light-mass alignment may be weaker, shifting $\epsilon$ by $\sim 0.5\sigma$ when removed.[^raw]

## Key Figures

- `shear_diagram.pdf` — Schematic of the quadrupole shear pattern $(\gamma_1, \gamma_2)$ around an elliptical dark matter halo aligned with the $x$-axis, illustrating the $\pi/4$ sign flips and sign convention.[^raw]
- `ellip_four_LRG.pdf` — Measured $\Delta\Sigma_1^{(-)}, \Delta\Sigma_2^{(-)}$ (left) and $\Delta\Sigma_1^{(+)}, \Delta\Sigma_2^{(+)}$ (right) profiles for SDSS LRGs compared against the best-fit $\epsilon = 0.24$ elliptical halo model.[^raw]
- `ellip_four_foreground.pdf` — Foreground systematic shear test confirming that $\Delta\Sigma_2^{(+/-)}$ has no contribution from the spurious lens-source alignment systematic.[^raw]
- `ellip_four_redmap.pdf` — Measured Cartesian quadrupole shear profiles for the redMaPPer galaxy cluster sample.[^raw]
- `ellip_cos_LRG.pdf` — Comparison measurement for SDSS LRGs using alternative $\cos(2\theta)/\sin(2\theta)$-type estimators from the literature.[^raw]
- `eps-constraint_four_LRG_nR6.pdf` — Posterior constraints on the LRG halo ellipticity $\epsilon$ from the Cartesian quadrupole measurement.[^raw]
- `eps-constraint_four_redmap_nR5.pdf` — Posterior constraints on the redMaPPer cluster halo ellipticity $\epsilon$.[^raw]
- `ellip_diagram.pdf` — Schematic comparing the dark matter halo ellipticity across $0.1$–$2\,h^{-1}\mathrm{Mpc}$ to the visible baryonic distribution confined within $0.05\,h^{-1}\mathrm{Mpc}$.[^raw]

[^raw]: Joseph Clampitt (2016). "Lensing measurements of the ellipticity of luminous red galaxies dark matter haloes." 2016MNRAS.457.4135C.
