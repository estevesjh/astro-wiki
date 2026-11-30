---
type: Source
title: "Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. II. Anisotropic Large-scale Coherence in Hot Gas, Galaxies, and Dark Matter"
description: "Constrained oriented stacking of ACT DR6 Compton-y and DES Y3 galaxy and weak lensing maps detects anisotropic hot gas coherence out to 40 Mpc around superclusters and probes feedback and large-scale tracer bias."
tags: ["cluster-cosmology", "tsz-effect", "large-scale-structure"]
aliases: ["2025ApJ...982..186L", "2409.04535"]
bibcode: "2025ApJ...982..186L"
arxiv: "2409.04535"
doi: "10.3847/1538-4357/adb622"
year: 2025
first_author: "Lokken, M."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025ApJ...982..186L"
sources:
  - id: "raw"
    resource: "../../raw/2025ApJ...982..186L"
    title: "Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. II. Anisotropic Large-scale Coherence in Hot Gas, Galaxies, and Dark Matter"
    author: "human:lokken"
    last_modified: "2025-01-01T00:00:00Z"
---

# Lokken (2025): Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. II. Anisotropic Large-scale Coherence in Hot Gas, Galaxies, and Dark Matter

## Summary

This paper applies *constrained oriented stacking* to measure the anisotropic distribution of hot ionized gas, galaxies, and total matter at distances of $2.5$--$40$~Mpc around galaxy clusters embedded in massive filaments and superclusters over $0.2 < z < 0.92$[^raw]. Using [DES Year 3](../entities/des-y3.md) galaxy data to select clusters in regions of strong superclustering and determine large-scale structure orientation at $\sim 15$~Mpc scales (via a $20$~Mpc FWHM Gaussian filter on projected galaxy overdensity), the authors stack $80 \times 80$~Mpc cutouts from expanded [Atacama Cosmology Telescope (ACT)](../entities/act.md) Data Release 6 (DR6) thermal Sunyaev-Zel'dovich (tSZ) Compton-$y$ maps[^raw]. The $\sim 3,900$~sq.~deg. overlap between ACT DR6 and DES Y3—nearly an order-of-magnitude increase over the $\sim 430$~sq.~deg. ACT DR4 overlap in Paper I—yields a $\sim 3\times$ more significant measurement of extended gas[^raw].

Decomposing the oriented stacks into azimuthal cosine multipoles of order $m$ (with polarity flipping along the Hessian eigenvector gradients to preserve asymmetry), the authors detect strong dipole ($m=1$) and quadrupole ($m=2$) signals as well as higher-order $m=4$ anisotropy indicative of late-time non-Gaussianity[^raw]. They compare the observations against the [Cardinal mock galaxy catalogs](../entities/cardinal.md) and [Buzzard mock galaxy catalogs](../entities/buzzard.md) populated with spherical halo-model gas profiles and no diffuse filament gas, testing whether extended oriented tSZ measurements can distinguish between feedback-mimicking pressure depletion prescriptions in low-mass halos[^raw].

Finally, the authors apply the same oriented stacking pipeline to DES Y3 galaxy number density ($n_\mathrm{g}$) and weak lensing convergence ($\kappa$ / surface mass density $\Sigma$) maps to measure the anisotropic relationships among hot gas, galaxies, and dark matter[^raw]. By taking ratios of non-zero multipole moments after annulus mean-subtraction, they probe the redshift, shape, and radial dependence of the tSZ-to-lensing and tSZ-to-galaxy ratios on large scales[^raw].

## Key Claims & Measurements

- **Overlap and SNR gain:** The ACT DR6 Compton-$y$ map overlaps $\sim 3,900$~sq.~deg. with DES Y3 (up from $\sim 430$~sq.~deg. in Paper I), providing a $\sim 3\times$ improvement in signal-to-noise for extended tSZ gas at $2.5$--$40$~Mpc from supercluster centers[^raw].
- **Supercluster selection ($\xi$):** Selecting galaxy clusters in smoothed galaxy overdensity regions with field excursion $\nu > 2$ and ellipticity $e > 0.3$ isolates $\sim 20\%$ of clusters[^raw].
- **Multipole detections:** Cosine multipole decomposition of the oriented tSZ stacks detects a dipole ($m=1$) and quadrupole ($m=2$) at $8$--$10\sigma$, and finds evidence for an $m=4$ signal at up to $6\sigma$, demonstrating sensitivity to late-time non-Gaussianity[^raw].
- **Feedback / halo-model discrimination:** Comparing to Cardinal simulations with spherical gas models pasted onto dark matter halos, the fiducial tSZ data discriminate between two models that deplete pressure differently in low-mass halos, preferring higher average pressure in extended structures; however, cosmic infrared background (CIB) contamination uncertainty reduces constraining power[^raw].
- **Coherence of gas, galaxies, and dark matter:** In the tSZ-to-lensing ratio averaged on $7.5$~Mpc transverse scales across $0.2 < z < 0.92$, the authors observe dependence on redshift, but no dependence on shape or radial distance, indicating that on large scales the superclustering of gas pressure, galaxies, and total matter is coherent in shape and extent[^raw].
- **Photometric orientation accuracy:** Projecting galaxies in $200$~Mpc comoving slices yields orientation angles matching the true 3D orientation to an average $\Delta\theta \sim 30^\circ$, whereas broader $\Delta z = 0.15$ bins suffer from projection effects that nearly randomize orientations[^raw].

## Key Equations & Formalism

- **Thermal Sunyaev-Zel'dovich Compton-$y$ parameter:**
  $$y = \int n_\mathrm{e} \frac{k_\mathrm{B} T_\mathrm{e}}{m_\mathrm{e} c^2} \sigma_\mathrm{T}\,\mathrm{d}\ell$$
  where $n_\mathrm{e}$ is the electron number density, $T_\mathrm{e}$ is the electron temperature, $\sigma_\mathrm{T}$ is the Thomson scattering cross section, $m_\mathrm{e} c^2$ is the electron rest mass energy, and $\ell$ is proper distance along the line of sight[^raw].

- **Field excursion ($\nu$) and Hessian ellipticity ($e$):**
  $$\nu = \frac{F_{\mathrm{g},R}}{\sigma_R}, \qquad e = \frac{\lambda_1 - \lambda_2}{2(\lambda_1 + \lambda_2)}$$
  where $F_{\mathrm{g},R}$ is the projected galaxy overdensity $\delta_\mathrm{g}$ smoothed with a Gaussian filter of $20$~Mpc FWHM, $\sigma_R$ is its variance, and $\lambda_1, \lambda_2$ ($|\lambda_1| > |\lambda_2|$) are the eigenvalues of the Hessian $H_{ij} = \partial^2 F_\mathrm{g} / \partial x_i \partial x_j$[^raw].

- **Constrained oriented stack ($S_y$) and tracer ratio ($S_y / S_g$):**
  $$S_y \equiv \langle \Delta y(r, \theta) \rangle |\xi = \frac{1}{N} \sum_{i=1}^{N} \left(\Delta y(r,\theta, z_i \pm \delta z_i)|\boldsymbol{\hat{n}}_i + \tilde{N}_y\right) \approx \Delta y(r, \theta, z_\mathrm{slice} \pm \delta z)|\xi + \tilde{N}_y$$
  $$\frac{S_y}{S_g} = \frac{\Delta y(r,\theta,z_\mathrm{slice} \pm \delta z)|\xi + \tilde{N}_y}{\Delta n_\mathrm{g}(r,\theta,z_\mathrm{slice} \pm \delta z)|\xi + \tilde{N}_g}$$
  where $\xi$ denotes the multi-scale constraints ($\nu > 2$, $e > 0.3$ at cluster positions $\boldsymbol{\hat{n}}_i$), $(r, \theta)$ are polar coordinates in the rotated and polarity-flipped Hessian eigenvector frame, and $\tilde{N}_y, \tilde{N}_g$ are correlated mean-zero noise terms containing uncorrelated foreground/background structure and instrumental noise[^raw].

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $y$ | Compton-$y$ parameter (integrated electron pressure) | dimensionless |
| $n_\mathrm{e}$ | Electron number density | $\mathrm{cm}^{-3}$ |
| $T_\mathrm{e}$ | Electron temperature | $\mathrm{K}$ |
| $\delta_\mathrm{g}$ | Projected galaxy overdensity | dimensionless |
| $F_{\mathrm{g},R}$ | Smoothed projected galaxy overdensity ($20$~Mpc FWHM) | dimensionless |
| $\nu$ | Field excursion ($F_{\mathrm{g},R}/\sigma_R$) | dimensionless |
| $e$ | Ellipticity of the smoothed galaxy field | dimensionless |
| $\lambda_1, \lambda_2$ | Hessian eigenvalues of $F_\mathrm{g}$ ($\|\lambda_1\| > \|\lambda_2\|$) | $\mathrm{Mpc}^{-2}$ |
| $\xi$ | Multi-scale superclustering constraints ($\nu > 2$, $e > 0.3$) | — |
| $r, \theta$ | Polar coordinates in rotated Hessian eigenvector frame | $\mathrm{Mpc}$ (comoving), $\mathrm{rad}$ |
| $m$ | Azimuthal cosine multipole order | dimensionless |
| $n_\mathrm{g}$ | Projected galaxy number density | $\mathrm{Mpc}^{-2}$ (projected) |
| $\kappa, \Sigma$ | Weak lensing convergence and surface mass density | dimensionless / mass per area |

## Data, Mocks & Tools Used

- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR6 Compton-$y$ maps covering $\sim 3,900$~sq.~deg. overlapping DES Y3[^raw].
- [DES Year 3](../entities/des-y3.md) — Galaxy catalogs (including [redMaGiC](../entities/redmagic.md) and MagLim) and weak lensing convergence maps over $0.2 < z < 0.92$[^raw].
- [redMaPPer cluster finder](../entities/redmapper.md) — Cluster catalog and mask diagnostics (`redmapper_on_mask_y3.png`)[^raw].
- [Cardinal mock galaxy catalogs](../entities/cardinal.md) & [Buzzard mock galaxy catalogs](../entities/buzzard.md) — N-body-based mock galaxy and halo catalogs pasted with isotropic halo-model gas pressure profiles for comparison with ACT$\times$DES[^raw].
- [Planck Collaboration / CMB](../entities/planck.md) — Flat $\Lambda$CDM cosmology ($\Omega_{\mathrm{M}}=0.3097$, $H_0=67.66\,\mathrm{km}\,\mathrm{s^{-1}}$) implemented via `astropy.cosmology`[^raw].

## Entities Mentioned

- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Source of DR6 tSZ Compton-$y$ maps[^raw].
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — Source of galaxy positions, photometric redshifts, and weak lensing data[^raw].
- [Planck Collaboration / CMB](../entities/planck.md) — Reference cosmology and Paper I tSZ map combination[^raw].
- [Cardinal mock galaxy catalogs](../entities/cardinal.md) — Primary simulation suite for testing spherical gas pressure models[^raw].
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Simulation suite used alongside Cardinal for mock comparisons[^raw].
- [redMaGiC](../entities/redmagic.md) — Photometric galaxy sample referenced in photo-$z$ orientation tests[^raw].
- [redMaPPer cluster finder](../entities/redmapper.md) — Cluster selection and Y3 mask testing[^raw].

## Concepts Covered

- [Halo Model](../concepts/halo-model.md) — Isotropic halo-centric pressure profiles pasted onto simulated dark matter halos[^raw].
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Modeled via pressure depletion in low-mass halos and tested with oriented tSZ stacks[^raw].
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Methodological analogy between galaxy major/minor axes in IA correlation functions and large-scale Hessian eigenvector axes[^raw].
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight mixing of correlated and uncorrelated structures due to photometric redshift uncertainties[^raw].
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Use of $200$~Mpc projected galaxy bins vs. $p(z)$ weighting for orientation estimation[^raw].
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Surface mass density $\Sigma$ and convergence $\kappa$ used in oriented tSZ-to-lensing ratios[^raw].
- [Covariance Estimation](../concepts/covariance-estimation.md) — Propagation of correlated noise covariances across radial bins for tracer ratios $y/n_\mathrm{g}$ and $y/\Sigma$[^raw].

## Limitations & Caveats

- **CIB contamination:** Uncertainty in the level of cosmic infrared background (CIB) contamination in the Compton-$y$ map reduces the constraining power on low-mass halo gas pressure models[^raw].
- **Photometric redshift mixing:** Photo-$z$ uncertainties in DES cluster and galaxy catalogs mix truly correlated structures with uncorrelated line-of-sight structures, limiting the accuracy of interpreting the stacked signal purely as finite-length inter-cluster bridges; $200$~Mpc galaxy bins still carry an average orientation error of $\Delta\theta \sim 30^\circ$[^raw].
- **Annulus mean-subtraction and monopole loss:** Subtracting the stack average in a $30$--$40$~Mpc annulus removes large-scale contamination and enforces mean-zero maps, but also absorbs any very-large-scale ($30$--$40$~Mpc) correlated offset, forcing the ratio analysis to discard the monopole and rely only on $m > 0$ multipoles[^raw].
- **No explicit diffuse filament gas in mocks:** The Cardinal comparison models anisotropy solely from the spatial distribution of halos with isotropic pressure profiles and does not attempt to directly fit or quantify a diffuse IGM filament component[^raw].

## Key Figures

- `Superclustering_II_aniso_coherence.pdf` — Primary manuscript figure from the arXiv source bundle[^raw].
- `redmapper_on_mask_y3.png` — Diagnostic plot of redMaPPer clusters overlaid on the DES Y3 footprint mask[^raw].
- `websky_masking_test.png` — Masking validation test performed on WebSky simulations[^raw].

[^raw]: Lokken, M. (2025). "Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. II. Anisotropic Large-scale Coherence in Hot Gas, Galaxies, and Dark Matter." 2025ApJ...982..186L.
