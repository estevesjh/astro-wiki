---
type: Source
title: "Weak gravitational lensing"
description: "Comprehensive review of the theory, cosmological background, measurement techniques, and astrophysical applications of weak gravitational lensing."
tags: ["weak-lensing", "cosmology", "large-scale-structure"]
aliases: ["2001PhR...340..291B", "astro-ph/9912508"]
bibcode: "2001PhR...340..291B"
arxiv: "astro-ph/9912508"
doi: "10.48550/arXiv.astro-ph/9912508"
year: 2001
first_author: "Bartelmann, M."
journal: "Phys. Rep."
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:40Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001PhR...340..291B"
sources:
  - id: "raw"
    resource: "../../raw/2001PhR...340..291B"
    title: "Weak gravitational lensing"
    author: "human:bartelmann"
    last_modified: "2001-01-01T00:00:00Z"
---

# Bartelmann (2001): Weak gravitational lensing

## Summary
Bartelmann & Schneider review the theoretical foundations and observational applications of weak gravitational lensing within the framework of Friedmann-Lemaître-Robertson-Walker cosmology.[^raw] Unlike strong lensing—which produces multiple images, Einstein rings, or giant luminous arcs in individual systems—weak lensing manifests statistically across ensembles of background sources through coherent shape distortions (polarisation of galaxy images), size changes, and flux magnification.[^raw] Because gravitational light deflection is governed by the total stress-energy tensor and leaves surface brightness unchanged, lensing probes the projected total matter distribution (both baryonic and dark matter) without requiring assumptions about the dynamical state or symmetry of the deflector.[^raw]

The review covers cosmological models and structure formation, general light propagation in arbitrary space-times, and practical methods for measuring weak-lensing shear and magnification.[^raw] It applies this formalism to mass reconstructions of galaxy clusters, cosmic shear from large-scale structure, magnification-induced QSO-galaxy correlations, galaxy-galaxy lensing, and weak lensing of the Cosmic Microwave Background (CMB).[^raw] The authors also survey upcoming wide-field imaging instruments, space missions, and multiwavelength synergies (such as combining lensing with X-ray, Sunyaev-Zel'dovich, and photometric redshift data) expected to advance weak lensing into a precision cosmological probe.[^raw]

## Key Claims & Measurements
- General Relativity predicts a light deflection angle of $1.75\,\mathrm{arcsec}$ for a ray grazing the Sun's surface, twice the Newtonian prediction of $0.87\,\mathrm{arcsec}$, confirmed observationally in 1919.[^raw]
- The quadruple-image lens system $2237+0305$ consists of a spiral galaxy at $z_\mathrm{d}=0.039$ and a background quasar at $z_\mathrm{s}=1.69$ with a maximum image separation of $1.8''$.[^raw]
- The radio source MG $1131+0456$ exhibits a closed Einstein ring at $6\,\mathrm{cm}$ with a ring diameter of $2.1''$.[^raw]
- Ground-based weak-lensing observations achieve a useful background galaxy number density of about $30\,\mathrm{arcmin}^{-2}$, whereas the planned Next Generation Space Telescope (NGST; $D \sim 8\,\mathrm{m}$, projected 2008 launch) is expected to reach several hundred galaxies per square arcminute.[^raw]
- No fundamental obstacle has been identified that prevents extracting weak-lensing shear at the sub-percent level once instrumental and atmospheric systematics are controlled.[^raw]
- Combining weak lensing with X-ray and Sunyaev-Zel'dovich observations breaks line-of-sight degeneracy by probing cluster depth, and lensing-selected mass concentrations with mass-to-light ratios well in excess of $M/L > 1,000$ in solar units provide key tests of structure formation.[^raw]

## Key Equations & Formalism
- **Robertson-Walker space-time metric** in cosmic time $t$ and comoving spatial line element $\mathrm{d}l$:
  $$\mathrm{d}s^2 = c^2\mathrm{d}t^2 - a^2(t)\mathrm{d}l^2$$
  where $c$ is the speed of light and $a(t)$ is the time-dependent cosmic scale factor.[^raw]
- **Homogeneous and isotropic spatial line element**:
  $$\mathrm{d}l^2 = \mathrm{d}w^2 + f_K^2(w)\left(\mathrm{d}\phi^2+\sin^2\theta\,\mathrm{d}\theta^2\right) \equiv \mathrm{d}w^2 + f_K^2(w)\mathrm{d}\omega^2$$
  where $w$ is the radial comoving coordinate, $(\theta, \phi)$ are angular coordinates on the unit sphere, $\mathrm{d}\omega^2$ is the solid-angle element, and $f_K(w)$ is the radial curvature function.[^raw]
- **Radial curvature function $f_K(w)$** for spatial curvature $K$:
  $$f_K(w) = \left\{ \begin{array}{ll} K^{-1/2}\sin(K^{1/2}w) & (K>0) \\ w & (K=0) \\ (-K)^{-1/2}\sinh[(-K)^{1/2}w] & (K<0) \\ \end{array}\right.$$
  where $|K|^{-1/2}$ has the dimension of length.[^raw]
- **Alternative spatial metric form** with two-sphere radius $r \equiv f_K(w)$:
  $$\mathrm{d}l^2 = \frac{\mathrm{d}r^2}{1-Kr^2} + r^2\mathrm{d}\omega^2$$
  describing flat ($K=0$) or curved ($K \neq 0$) spatial hypersurfaces.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_\mathrm{d}$ | Deflector (lens) redshift | dimensionless |
| $z_\mathrm{s}$ | Source redshift | dimensionless |
| $g_{\alpha\beta}$ | Space-time metric tensor ($\alpha,\beta \in \{0\ldots 3\}$) | dimensionless |
| $a(t)$ | Cosmic scale factor | dimensionless |
| $K$ | Spatial curvature parameter | $\mathrm{length}^{-2}$ |
| $w$ | Radial comoving coordinate | length |
| $f_K(w)$ | Comoving angular-diameter distance function | length |
| $r$ | Radius of spatial two-spheres ($r \equiv f_K(w)$) | length |
| $M_\odot$ | Solar mass | $2\times 10^{33}\,\mathrm{g}$ |
| $\mathrm{Mpc}$ | Megaparsec | $3.1\times 10^{24}\,\mathrm{cm}$ |
| $M/L$ | Mass-to-light ratio | solar units |

## Data, Mocks & Tools Used
- [Hubble Space Telescope (HST)](../entities/hst.md) — WFPC2 imaging of strong-lensing systems ($2237+0305$ and Abell 2218), with the Advanced Camera for Surveys (ACS) planned for 2001 to expand weak-lensing capabilities.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Shallow, wide-area optical survey noted as a potential dataset for weak lensing if instrumental distortion systematics are controlled.[^raw]
- [Subaru](../entities/subaru.md) — 8–10 m class telescope on Mauna Kea equipped with a large-format CCD camera for wide-field weak-lensing imaging.[^raw]
- [Planck](../entities/planck.md) — Planned CMB satellite mission (alongside MAP) expected to detect weak lensing of the CMB by large-scale structure.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based imaging observatory for cluster arcs, multiple-image lenses, and deep weak-lensing fields.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Wide-field optical survey discussed for large-area weak-lensing prospects.[^raw]
- [Subaru](../entities/subaru.md) — Ground-based 8–10 m telescope with wide-field CCD imaging.[^raw]
- [Planck](../entities/planck.md) — CMB space mission targeting high-resolution temperature maps sensitive to CMB lensing.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak gravitational lensing by large-scale matter distributions, used with CMB power spectra to break cosmological parameter degeneracies.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Weak lensing of the Cosmic Microwave Background by intervening large-scale structure.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Multi-colour redshift estimates used to improve shear signal-to-noise and separate multiple lens planes at high source redshift.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Atmospheric seeing, telescope PSF anisotropies, and instrumental image distortions that must be corrected below the sub-percent shear level.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight projection of total matter density and overlapping deflectors along light rays to distant sources.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint analysis of cluster weak lensing with X-ray emission and Sunyaev-Zel'dovich decrements to constrain line-of-sight depth and systematics.[^raw]

## Limitations & Caveats
- Weak-lensing measurements are inherently statistical and subtle, requiring atmospheric and instrumental PSF anisotropies, non-uniform photometry, and obscuration to be controlled well below the sub-percent shear signal.[^raw]
- Lensing measures only the projected mass distribution along the line-of-sight and is insensitive to the line-of-sight extent of a deflector when that extent is small compared to observer-lens and lens-source distances.[^raw]
- Ground-based imaging depth is limited by atmospheric seeing: fainter galaxies are smaller, so images much smaller than the seeing disk cannot yield reliable shape measurements.[^raw]
- At higher source redshifts, the probability of multiple deflectors along the line-of-sight increases, requiring photometric redshifts to separate lens planes rather than reconstructing a full 3D mass distribution.[^raw]
- Constraining cosmological parameters from multiple-image or arc statistics requires knowing the redshift evolution of the lens population.[^raw]

## Key Figures
- `fig101.eps` — HST image of the quadruple-image gravitational lens system $2237+0305$ ($z_\mathrm{d}=0.039$, $z_\mathrm{s}=1.69$, $1.8''$ maximum separation).[^raw]
- `MG1131.eps` — $6\,\mathrm{cm}$ radio map of MG $1131+0456$, showing the first discovered Einstein ring ($2.1''$ diameter).[^raw]
- `fig103.eps` — HST image ($80''\times 160''$) of the central region of Abell 2218 showing tangentially aligned giant arcs.[^raw]
- `bbs2a.eps` — Included in raw directory (caption not in provided excerpt).[^raw]
- `bbs7.eps` — Included in raw directory (caption not in provided excerpt).[^raw]
- `fig201.eps` — Included in raw directory (caption not in provided excerpt).[^raw]
- `fig202.eps` — Included in raw directory (caption not in provided excerpt).[^raw]
- `fig203.eps` — Included in raw directory (caption not in provided excerpt).[^raw]
- `fig204.eps` — Included in raw directory (caption not in provided excerpt).[^raw]
- `fig205.eps` — Included in raw directory (caption not in provided excerpt).[^raw]
- `fig206.eps` — Included in raw directory (caption not in provided excerpt).[^raw]
- `fig207.eps` — Included in raw directory (caption not in provided excerpt).[^raw]
- `fig301new.eps` — Included in raw directory (caption not in provided excerpt).[^raw]
- `fig401.eps` — Included in raw directory (caption not in provided excerpt).[^raw]
- `fig402.eps` — Included in raw directory (caption not in provided excerpt).[^raw]

[^raw]: Bartelmann, M. (2001). "Weak gravitational lensing." 2001PhR...340..291B.
