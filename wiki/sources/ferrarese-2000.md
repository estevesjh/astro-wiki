---
type: Source
title: "A Fundamental Relation between Supermassive Black Holes and Their Host Galaxies"
description: "Establishes a tight power-law correlation between supermassive black hole mass and host bulge central stellar velocity dispersion with negligible intrinsic scatter."
tags: ["galaxy-evolution", "supermassive-black-holes", "scaling-relations"]
aliases: ["2000ApJ...539L...9F", "astro-ph/0006053"]
bibcode: "2000ApJ...539L...9F"
arxiv: "astro-ph/0006053"
doi: "10.1086/312838"
year: 2000
first_author: "Ferrarese, Laura"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2000ApJ...539L...9F"
sources:
  - id: "raw"
    resource: "../../raw/2000ApJ...539L...9F"
    title: "A Fundamental Relation between Supermassive Black Holes and Their Host Galaxies"
    author: "human:ferrarese"
    last_modified: "2000-01-01T00:00:00Z"
---

# Ferrarese (2000): A Fundamental Relation between Supermassive Black Holes and Their Host Galaxies

## Summary

Ferrarese & Merritt (2000) investigate the relationship between supermassive black hole (BH) mass $M_{\bullet}$ and the properties of their host elliptical galaxies or spiral bulges, comparing the previously studied correlation with absolute blue bulge luminosity $B_T^0$ against a newly tested correlation with central stellar velocity dispersion $\sigma_c$.[^raw] They compile a clean "Sample A" of 12 galaxies with reliable BH mass determinations—comprising the Milky Way (from stellar proper motions in Sagittarius A*), NGC 4258 (from water maser disk dynamics), and 10 galaxies observed at high spatial resolution with HST (via stellar absorption-line spectra or nuclear dust/gas disk kinematics)—and contrast it with "Sample B," which consists primarily of ground-based stellar-kinematical detections (e.g., Magorrian et al. 1998) plus Arp 102B.[^raw]

Using homogeneous surface brightness fluctuation (SBF) distances and aperture-corrected central velocity dispersions standardized to an aperture of radius $r_e/8$, the authors perform bivariate linear regressions accounting for measurement errors in both variables and intrinsic scatter.[^raw] While the $M_{\bullet}-B_T^0$ relation exhibits large intrinsic scatter even for Sample A, the $M_{\bullet}-\sigma_c$ relation for Sample A follows $M_{\bullet} \propto \sigma_c^{4.80 \pm 0.54}$ with a reduced $\chi^2$ of $0.8$, indicating scatter consistent with measurement errors alone.[^raw] In contrast, Sample B masses lie systematically above the Sample A $M_{\bullet}-\sigma_c$ relation by up to two orders of magnitude, which the authors attribute to unresolved spheres of gravitational influence in ground-based observations.[^raw]

The authors verify that the tight $M_{\bullet}-\sigma_c$ correlation is not merely an artifact of the BH's gravitational influence on nuclear stellar kinematics by showing that substituting the rms stellar velocity $v_{\rm rms}$ measured at $r_e/4$ yields a coincident slope.[^raw] Physically, the $\sigma^5$-like scaling is consistent either with a fundamental link between $M_{\bullet}$ and bulge mass (via $M \sim L^{5/4}$ and $L \sim \sigma^4$) or with quasar outflows regulating BH accretion at the Eddington limit against the gravitational binding energy of the bulge potential well.[^raw]

## Key Claims & Measurements

- **Power-law $M_{\bullet}-\sigma_c$ relation:** For the 12 reliable galaxies in Sample A, bivariate linear regression yields $\log M_{\bullet} = 4.80 (\pm 0.54) \log \sigma_c - 2.9 (\pm 1.3)$ (with $M_{\bullet}$ in $M_{\odot}$ and $\sigma_c$ in $\mathrm{km\,s^{-1}}$), or $M_{\bullet} \propto \sigma^{\alpha}$ with $\alpha = 4.8 \pm 0.5$.[^raw]
- **Negligible intrinsic scatter:** The reduced $\chi^2$ of the $M_{\bullet}-\sigma_c$ fit to Sample A is $0.8$, indicating that the observed scatter derives entirely from measurement errors and that $M_{\bullet}$ can be predicted to $\sim 30\%$ or better from a single low-resolution velocity dispersion measurement.[^raw]
- **Robustness to sample endpoints:** Excluding the two lowest-$\sigma_c$ galaxies (the Milky Way and M32) leaves the slope unaltered, albeit with larger uncertainty.[^raw]
- **Comparison with $M_{\bullet}-B_T^0$:** The $M_{\bullet}-B_T^0$ fit has a slope near $-0.4$ (expected for proportionality between $M_{\bullet}$ and bulge mass), but exhibits intrinsic scatter significantly exceeding measurement errors for both Sample A and Sample B across all Hubble types and measurement methods.[^raw]
- **Systematic overestimate in Magorrian et al. (1998):** Ground-based Sample B BH masses lie systematically above the Sample A $M_{\bullet}-\sigma_c$ relation, some by factors of $\sim 10^2$ (e.g., for NGC 4874, the relation predicts $M_{\bullet} \sim 2.8 \times 10^8\,M_{\odot}$ with a sphere of influence of $\sim 24\ \mathrm{pc} \sim 0\farcs05$, two orders of magnitude smaller than the Magorrian et al. estimate).[^raw]
- **High-mass Sample A ceiling:** The largest BH mass in Sample A is $3.6 \times 10^9\,M_{\odot}$ in NGC 4486; nine galaxies in Magorrian et al. (1998) exceed this value, six of which are more distant than $50\ \mathrm{Mpc}$.[^raw]
- **Aperture corrections:** Transforming central velocity dispersions to an aperture of radius $r_e/8$ via Jorgensen, Franx & Kjaergaard (1995) introduces corrections rarely exceeding $5\%$ (accurate to within $1\%$) and introduces no bias in slope or intercept.[^raw]
- **Outer kinematics consistency:** Substituting $v_{\rm rms}$ measured at $r_e/4$ for $\sigma_c$ produces coincident linear regression slopes for Sample A.[^raw]

## Key Equations & Formalism

- **Best-fit $M_{\bullet}-\sigma_c$ relation (Sample A):**
  $$\log M_{\bullet} = 4.80 (\pm 0.54) \log \sigma_c - 2.9 (\pm 1.3)$$
  where $M_{\bullet}$ is the black hole mass in $M_{\odot}$ and $\sigma_c$ is the aperture-corrected central stellar velocity dispersion in $\mathrm{km\,s^{-1}}$.[^raw]

- **Power-law scaling form:**
  $$M_{\bullet} \propto \sigma^{\alpha}, \quad \alpha = 4.8 \pm 0.5$$
  where $\alpha$ is the power-law index relating black hole mass to host bulge velocity dispersion.[^raw]

- **RMS stellar velocity at $r_e/4$:**
  $$v_{\rm rms} = \sqrt{\left(\sigma^{2} + \frac{v_r^{2}}{\sin^2 i}\right)_{r_e/4}}$$
  where $\sigma$ is the stellar velocity dispersion, $v_r$ is the mean line-of-sight velocity evaluated at $r_e/4$, and $i$ is the inclination angle between the rotation axis and the line of sight.[^raw]

- **Bulge mass–velocity dispersion scaling (Faber-Jackson / fundamental plane):**
  $$M \sim L^{5/4}, \quad L \sim \sigma^4 \implies M \sim \sigma^5$$
  relating early-type galaxy mass $M$, luminosity $L$, and velocity dispersion $\sigma$, consistent with either constant BH-to-bulge mass fraction or Eddington-limited quasar outflow feedback.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\bullet}$ | Supermassive black hole mass | $M_{\odot}$ (written as `\mh` in paper) |
| $\sigma_c$ | Central stellar velocity dispersion corrected to aperture radius $r_e/8$ | $\mathrm{km\,s^{-1}}$ |
| $\sigma$ | Observed stellar velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $\alpha$ | Power-law slope of the $M_{\bullet}-\sigma$ relation | dimensionless ($4.8 \pm 0.5$) |
| $B_T^0$ | Extinction-corrected absolute blue magnitude of host elliptical or bulge | mag |
| $m_B$ | Total apparent blue magnitude uncorrected for Galactic absorption | mag |
| $r_e$ | Galaxy or bulge effective radius | arcsec or kpc |
| $v_{\rm rms}$ | RMS stellar velocity measured at $r_e/4$ | $\mathrm{km\,s^{-1}}$ |
| $v_r$ | Mean line-of-sight stellar velocity at $r_e/4$ | $\mathrm{km\,s^{-1}}$ |
| $i$ | Inclination angle between rotation axis and line of sight | deg or rad |
| $\chi^2_r$ | Reduced chi-square of the bivariate linear regression fit | dimensionless |

## Data, Mocks & Tools Used

- [HST](../entities/hst.md) — Provided high-resolution absorption-line stellar spectra and nuclear dust/gas disk kinematics for 10 of the 12 galaxies in Sample A.[^raw]
- **Third Reference Catalogue of Bright Galaxies (RC3)** (`entities/rc3`, candidate) — Source of revised Hubble types, T-types, and uncorrected apparent blue magnitudes $m_B$ for elliptical galaxies.[^raw]
- **DIRBE/IRAS dust maps** (`entities/dirbe-iras`, candidate) — Used for Galactic extinction corrections following Schlegel, Finkbeiner & Davis (1998) and the Cardelli, Clayton & Mathis (1989) extinction law.[^raw]
- **Akritas & Bershady (1996) bivariate linear regression** (`entities/akritas-bershady-1996`, candidate) — Statistical regression routine used to fit $\log M_{\bullet}$ against $B_T^0$, $\log \sigma_c$, and $\log v_{\rm rms}$ with errors in both variables and intrinsic scatter.[^raw]
- [NASA/IPAC Extragalactic Database (NED)](../entities/ned.md) — Extragalactic database utilized during the compilation of host galaxy properties.[^raw]

## Entities Mentioned

- [HST](../entities/hst.md) — Space telescope delivering nuclear kinematics for 10 Sample A galaxies.[^raw]
- **Third Reference Catalogue of Bright Galaxies (RC3)** (`entities/rc3`, candidate) — Galaxy catalog supplying morphological classifications and $m_B$.[^raw]
- [NASA/IPAC Extragalactic Database (NED)](../entities/ned.md) — Extragalactic data service acknowledged for host galaxy data.[^raw]

## Concepts Covered

- **Black hole mass–velocity dispersion relation** (`concepts/m-sigma-relation`, candidate) — Fundamental scaling $M_{\bullet} \propto \sigma^{4.8\pm0.5}$ with negligible intrinsic scatter.[^raw]
- **Black hole mass–bulge luminosity relation** (`concepts/m-l-relation`, candidate) — Earlier $M_{\bullet}-B_T^0$ correlation shown to suffer from large intrinsic scatter and observational biases.[^raw]
- **Black hole sphere of gravitational influence** (`concepts/bh-sphere-of-influence`, candidate) — Spatial resolution threshold separating reliable Sample A detections from overestimated ground-based Sample B masses.[^raw]
- **Stellar kinematics and dynamical modeling** (`concepts/stellar-kinematics`, candidate) — Central aperture-corrected velocity dispersion $\sigma_c$ and outer rms velocity $v_{\rm rms}$ at $r_e/4$.[^raw]
- **Quasar outflow feedback** (`concepts/quasar-feedback`, candidate) — Theoretical mechanism equating Eddington-limited outflow energy over one dynamical time to bulge binding energy, yielding $M_{\bullet} \propto \sigma^5$.[^raw]

## Limitations & Caveats

- Extrapolating the $M_{\bullet}-\sigma_c$ relation well below the plotted mass range (e.g., to dwarf elliptical galaxies or globular clusters with $M_{\bullet} \lesssim 10^5\,M_{\odot}$) is cautioned against because lower-mass BHs may form by different physical mechanisms.[^raw]
- For lenticular and spiral galaxies ($\text{T-type} \ge -3$), bulge $m_B$ is estimated from an empirical T-type correlation and is accurate only to within $\sim 0.5\ \mathrm{mag}$.[^raw]
- Measurement errors on $M_{\bullet}$ were not homogenized across original studies (aside from adding distance uncertainties in quadrature), even though real systematic uncertainties in ground-based stellar-kinematical models are often much larger.[^raw]
- Using $v_{\rm rms}$ at $r_e/4$ avoids aperture corrections but depends on the poorly constrained inclination angle $i$ (available only for NGC 3115 and NGC 4342 in Sample A); neglecting or misestimating $\sin i$ increases scatter and biases the fitted slope low.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Ferrarese, Laura (2000). "A Fundamental Relation between Supermassive Black Holes and Their Host Galaxies." 2000ApJ...539L...9F.
