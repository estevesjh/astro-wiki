---
type: Source
title: "HEALPix: A Framework for High-Resolution Discretization and Fast Analysis of Data Distributed on the Sphere"
description: "Presents the Hierarchical Equal Area iso-Latitude Pixelization (HEALPix) framework for spherical discretization, dual ring/nested indexing, and fast spherical harmonic transforms."
tags: ["cosmology", "cmb", "spherical-pixelization"]
aliases: ["2005ApJ...622..759G", "astro-ph/0409513"]
bibcode: "2005ApJ...622..759G"
arxiv: "astro-ph/0409513"
doi: "10.48550/arXiv.astro-ph/0409513"
year: 2005
first_author: "Górski, K. M."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:51:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2005ApJ...622..759G"
sources:
  - id: "raw"
    resource: "../../raw/2005ApJ...622..759G"
    title: "HEALPix: A Framework for High-Resolution Discretization and Fast Analysis of Data Distributed on the Sphere"
    author: "human:gorski"
    last_modified: "2005-01-01T00:00:00Z"
---

# Górski (2005): HEALPix: A Framework for High-Resolution Discretization and Fast Analysis of Data Distributed on the Sphere

## Summary

[HEALPix](../entities/healpix.md) (Hierarchical Equal Area iso-Latitude Pixelization) is a spherical tessellation data structure, algorithmic library, and visualization framework designed for fast analysis and synthesis of full-sky astronomical data sets.[^raw] Driven by the rapid growth of cosmic microwave background (CMB) observations—from COBE-DMR ($6144$ pixels) to [WMAP](../entities/wmap.md) ($\sim 3 \times 10^6$ pixels) and [Planck](../entities/planck.md) ($\sim 50 \times 10^6$ pixels)—the framework addresses three simultaneous requirements for spherical discretization: (1) a hierarchical quadrilateral tree database for fast nearest-neighbor and wavelet operations, (2) equal-area pixels so instrument white noise integrates uniformly into pixel space without regional weighting bias, and (3) an iso-latitude distribution of pixel centers to enable fast discrete spherical harmonic transforms.[^raw]

Constructed from a base-resolution tessellation of $12$ curvilinear quadrilateral pixels ($N_\theta = 3$ latitudinal layers and $N_\phi = 4$ meridional cuts), [HEALPix](../entities/healpix.md) refines each base pixel by $N_{\rm side} \times N_{\rm side}$ into $N_{\rm pix} = 12 N_{\rm side}^2$ pixels of identical solid angle $\Omega_{\rm pix} = \pi / (3 N_{\rm side}^2)$ arranged on $4 N_{\rm side} - 1$ iso-latitude rings.[^raw] The geometry supports two exact indexing schemes—`RING` (ordered from North to South pole along iso-latitude rings for harmonic transforms) and `NESTED` (binary-tree bit-interleaved $(x, y)$ indexing within each base face for local neighborhood searches and Haar wavelets)—with simple non-geodesic pixel boundaries that permit analytical verification of equal pixel area and $\mathcal{O}(N_{\rm pix}^{3/2})$ spherical harmonic transform scaling.[^raw]

## Key Claims & Measurements

- **Three mathematical requirements:** Existing spherical grids (QuadCube, Equidistant Cylindrical Projection, icosahedral/hexagonal grids, igloo, and GLESP) each fail at least one of the three criteria (hierarchical tree structure, equal pixel area, iso-latitude rings), whereas the $N_\theta = 3$, $N_\phi = 4$ [HEALPix](../entities/healpix.md) tessellation satisfies all three simultaneously.[^raw]
- **Grid scaling and resolution:** A [HEALPix](../entities/healpix.md) map with resolution parameter $N_{\rm side}$ has $N_{\rm pix} = 12 N_{\rm side}^2$ pixels, constant pixel area $\Omega_{\rm pix} = \pi / (3 N_{\rm side}^2)$, and $4 N_{\rm side} - 1$ iso-latitude rings.[^raw]
- **Equatorial vs. polar cap geometry:** Equatorial-zone rings ($-2/3 < \cos\theta_\star < 2/3$) each contain $N_{\rm eq} = 4 N_{\rm side}$ pixels, while polar-cap rings ($|\cos\theta_\star| > 2/3$) increase by one pixel per quadrant with each ring away from the poles.[^raw]
- **Spherical harmonic transform complexity:** Iso-latitude ring placement reduces the evaluation of associated Legendre polynomials via slow recursions to once per ring, yielding $\tilde{N}_{\rm pix}^{3/2}$ computational scaling compared to $\sim N_{\rm pix}^2$ for non-iso-latitude tessellations.[^raw]
- **Benchmark data volumes:** Whole-sky CMB surveys at $\sim 10'$ FWHM resolution require at least $N_{\rm pix} \sim \text{a few} \times 1.5 \times 10^6$ pixels per map, multiplied across frequency bands or individual observing channels ($74$ channels for [Planck](../entities/planck.md)).[^raw]

## Key Equations & Formalism

- **Equal-area polar-equatorial boundary condition** for general $(N_\theta, N_\phi)$ tessellations (giving $\cos\theta_\star = 2/3$ for $N_\theta = 3$):
  $$2\pi(1 - \cos\theta_\star) = \frac{N_\phi \Omega_{\rm pix}}{2}, \qquad \cos\theta_\star = \frac{N_\theta - 1}{N_\theta}$$
  where $\theta_\star$ is the colatitude at which the lateral vertices of polar and equatorial base pixels meet and $\Omega_{\rm pix} = 4\pi / (N_\theta N_\phi)$ is the base-pixel solid angle.[^raw]

- **North polar cap pixel centers** (ring index $1 \le i < N_{\rm side}$, pixel-in-ring index $1 \le j \le 4i$, $s = 1$):
  $$z = 1 - \frac{i^2}{3 N_{\rm side}^2}, \qquad \phi = \frac{\pi}{2i}\left(j - \frac{s}{2}\right)$$
  where $z \equiv \cos\theta$ is the cosine of colatitude and $\phi \in [0, 2\pi]$ is the eastward longitude in radians.[^raw]

- **North equatorial belt pixel centers** ($N_{\rm side} \le i \le 2 N_{\rm side}$, $1 \le j \le 4 N_{\rm side}$, $s = (i - N_{\rm side} + 1) \bmod 2$):
  $$z = \frac{4}{3} - \frac{2i}{3 N_{\rm side}}, \qquad \phi = \frac{\pi}{2 N_{\rm side}}\left(j - \frac{s}{2}\right)$$
  where Southern hemisphere centers follow by mirror symmetry across $z = 0$, and $|\Delta z \Delta\phi| = \Omega_{\rm pix}$ is constant everywhere.[^raw]

- **Nested-to-ring index mapping** from base-resolution face $f \in \{0, \dots, 11\}$ and binary-interleaved face coordinates $(x, y) \in \{0, \dots, N_{\rm side}-1\}^2$:
  $$i = F_1(f) N_{\rm side} - (x + y) - 1, \qquad j = \frac{F_2(f) N_{\rm side} + (x - y) + s}{2}$$
  where $F_1(f) = I(f / N_\phi) + 2$ and $F_2(f) = 2(f \bmod N_\phi) - (I(f / N_\phi) \bmod 2) + 1$ locate the southernmost vertex of face $f$.[^raw]

- **Effective angular resolution:**
  $$\theta_{\rm pix} \equiv \sqrt{\Omega_{\rm pix}} = \sqrt{\frac{3}{\pi}} \frac{3600}{1'} \frac{1}{N_{\rm side}}$$
  defining the characteristic angular scale of equal-area pixels whose shapes vary slightly with latitude.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $N_\theta$ | Number of base-resolution pixel layers between poles | dimensionless ($N_\theta = 3$ for HEALPix) |
| $N_\phi$ | Number of meridional cuts / equatorial base pixels | dimensionless ($N_\phi = 4$ for HEALPix) |
| $N_{\rm side}$ | Number of divisions along a base-resolution pixel side | dimensionless |
| $N_{\rm pix}$ | Total number of pixels on the sphere ($12 N_{\rm side}^2$) | dimensionless |
| $\Omega_{\rm pix}$ | Solid angle area of a single pixel ($\pi / 3 N_{\rm side}^2$) | $\mathrm{sr}$ |
| $\theta_{\rm pix}$ | Effective angular pixel resolution ($\sqrt{\Omega_{\rm pix}}$) | $\mathrm{rad}$ or $\mathrm{arcmin}$ |
| $\theta, \phi$ | Colatitude ($\theta \in [0,\pi]$) and eastward longitude ($\phi \in [0,2\pi]$) | $\mathrm{rad}$ |
| $z$ | Cosine of colatitude ($z \equiv \cos\theta$) | dimensionless |
| $\theta_\star$ | Colatitude separating polar caps from equatorial zone | $\mathrm{rad}$ ($\cos\theta_\star = 2/3$) |
| $i, j$ | Iso-latitude ring index and pixel-in-ring azimuthal index | dimensionless |
| $p, p_n$ | Ring-ordered pixel index and nested-ordered pixel index | dimensionless |
| $f$ | Base-resolution pixel (face) index ($f \in \{0, \dots, 11\}$) | dimensionless |
| $x, y$ | Nested pixel coordinates within a base-resolution face | dimensionless ($\{0, \dots, N_{\rm side}-1\}$) |

## Data, Mocks & Tools Used

- [HEALPix](../entities/healpix.md) — Software package (distributed since 1997) implementing the spherical tessellation, dual indexing, spherical harmonic transforms, and visualization tools.[^raw]

## Entities Mentioned

- [HEALPix](../entities/healpix.md) — Core spherical pixelization framework and software library introduced and documented in this paper.
- [WMAP](../entities/wmap.md) — NASA CMB satellite mission ($\sim 14'$ FWHM, $\sim 3 \times 10^6$ pixels, 5 wavelengths) using HEALPix.
- [Planck](../entities/planck.md) — ESA CMB mission ($\sim 5'$ FWHM, $\sim 50 \times 10^6$ pixels, 9 wavelengths, 74 channels) motivating high-resolution HEALPix development.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Wide-area extragalactic survey adopting the HEALPix map format.
- **COBE-DMR** (`entities/cobe-dmr`, candidate) — Early CMB mission ($7^\circ$ FWHM, 6144 pixels, QuadCube data structure) used as historical baseline.
- **BOOMERanG** (`entities/boomerang`, candidate) — Suborbital CMB experiment ($\sim 12'$ FWHM, $\sim 200{,}000$ pixels, 4 wavelengths) using HEALPix.
- **Archeops** (`entities/archeops`, candidate) — Balloon-borne CMB experiment using HEALPix.
- **TopHat** (`entities/tophat`, candidate) — Suborbital CMB experiment using HEALPix.
- [Herschel](../entities/herschel.md) — Future submillimeter/far-infrared mission cited as a target application.
- **SAFIR** (`entities/safir`, candidate) — Future far-infrared mission cited as a target application.

## Concepts Covered

- **Spherical Pixelization** (`concepts/spherical-pixelization`, candidate) — Exhaustive, equal-area, iso-latitude, hierarchical tessellation of the sphere.
- **Spherical Harmonic Transforms** (`concepts/spherical-harmonic-transforms`, candidate) — Fast $\tilde{N}_{\rm pix}^{3/2}$ discrete Fourier analysis and synthesis on iso-latitude rings.
- **Cosmic Microwave Background (CMB) Anisotropies** (`concepts/cmb-anisotropies`, candidate) — Primary motivating domain for full-sky temperature and polarization map analysis.
- **Haar Wavelet Transform** (`concepts/haar-wavelet-transform`, candidate) — Fast hierarchical wavelet decomposition enabled by the nested $2 \times 2$ quadrilateral tree structure.
- **Minkowski Functionals** (`concepts/minkowski-functionals`, candidate) — Topological morphological statistics supported by local neighborhood structure on the grid.

## Limitations & Caveats

- **Non-uniform pixel shapes:** While all pixels have strictly equal solid angle $\Omega_{\rm pix}$, their curvilinear quadrilateral shapes vary with latitude across the sphere; pixels must be chosen sufficiently small relative to the instrument beam to avoid pixel-shape-dependent signal smoothing.[^raw]
- **Non-exact quadrature:** Like all discrete spherical point sets, [HEALPix](../entities/healpix.md) does not allow exact, invertible discrete spherical harmonic decompositions of arbitrary band-limited functions, introducing small global-grid-dependent systematic errors.[^raw]
- **Serial CPU bottleneck:** Global spherical harmonic synthesis/analysis of multimillion-pixel maps requires substantial serial CPU time ($\sim 103\text{ s}$ noted for a multimillion-pixel map), necessitating parallelized implementations for thousands of polarization maps.[^raw]
- **Deferred implementation benchmarks:** Detailed descriptions of the spherical harmonic transform algorithms, accuracy, and timing benchmarks are deferred to a dedicated follow-up publication.[^raw]

## Key Figures

- `new_multi_cyll_1.eps` — Cylindrical equal-area projections of base-level spherical tessellations parameterized by $(N_\theta, N_\phi)$, with the HEALPix $N_\theta = 3, N_\phi = 4$ grid shown in the middle row, right column.[^raw]
- `multi_orth1_small.eps` — Orthographic projections of the same $(N_\theta, N_\phi)$ base-level spherical tessellation family, showing the polar cap and equatorial zone layout of the HEALPix grid.[^raw]

[^raw]: Górski, K. M. (2005). "HEALPix: A Framework for High-Resolution Discretization and Fast Analysis of Data Distributed on the Sphere." 2005ApJ...622..759G.
