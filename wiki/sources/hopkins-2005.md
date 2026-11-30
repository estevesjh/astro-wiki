---
type: Source
title: "Cluster Alignments and Ellipticities in ΛCDM Cosmology"
description: "Uses a 2-billion-particle ΛCDM light-cone N-body simulation to measure the ellipticities and pairwise alignments of ~10^6 galaxy clusters as functions of mass, radius, and redshift from z=0 to z=3."
tags: ["cluster-cosmology", "intrinsic-alignments", "n-body-simulations"]
aliases: ["2005ApJ...618....1H", "astro-ph/0409652"]
bibcode: "2005ApJ...618....1H"
arxiv: "astro-ph/0409652"
doi: ""
year: 2005
first_author: "Philip F. Hopkins"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2005ApJ...618....1H"
sources:
  - id: "raw"
    resource: "../../raw/2005ApJ...618....1H"
    title: "Cluster Alignments and Ellipticities in ΛCDM Cosmology"
    author: "human:hopkins"
    last_modified: "2005-01-01T00:00:00Z"
---

# Philip F. Hopkins (2005): Cluster Alignments and Ellipticities in ΛCDM Cosmology

## Summary
This paper investigates the shapes (ellipticities) and spatial orientations (alignments) of galaxy clusters and their evolution with redshift from $z=0$ to $z=3$ within a flat $\Lambda$CDM cosmology ($\Omega_m = 0.27$, $\Omega_\Lambda = 0.73$, $h = 0.70$, $n_s = 0.96$, $\sigma_8 = 0.84$).[^raw] Using a Tree-Particle-Mesh (TPM) $N$-body simulation containing $1260^3 \approx 2 \times 10^9$ dark-matter particles in a $1500\,h^{-1}\,{\rm Mpc}$ periodic box, the authors construct a light cone of 670 redshift shells containing $\sim 10^6$ friends-of-friends (FOF, $b=0.2$) halos with $M > 2 \times 10^{13}\,h^{-1}\,M_\odot$ ($\ge 160$ particles).[^raw]

Cluster shapes are quantified in both 3D and projected 2D via the second-moment tensor $I_{ij}$ of dark-matter particle positions within FOF halos as well as within fixed comoving observation radii of $0.5$, $1.0$, and $1.5\,h^{-1}\,{\rm Mpc}$.[^raw] Clusters are found to be significantly elongated ($\langle \epsilon \rangle \sim 0.3\text{--}0.5$), with ellipticity increasing with redshift, cluster mass, and aperture radius.[^raw] Projected 2D ellipticities closely trace 3D ellipticities in both distribution and redshift evolution.[^raw]

Using the fitted cluster ellipsoids, the authors measure pairwise cluster alignments via both pointing-angle and correlation-angle statistics as functions of pair separation, cluster mass, and redshift.[^raw] Clusters exhibit strong alignment out to separations of $\sim 30\,h^{-1}\,{\rm Mpc}$ (correlation angle) and $\lesssim 100\,h^{-1}\,{\rm Mpc}$ (pointing angle), peaking at $r \sim 2\text{--}6\,h^{-1}\,{\rm Mpc}$ depending on mass.[^raw] Both ellipticity and alignment are strongest at high redshift and shortly after cluster formation, reflecting hierarchical assembly along large-scale filamentary superstructures followed by gradual relaxation toward more isotropic configurations at $z \sim 0$.[^raw]

## Key Claims & Measurements
- **Simulation & halo sample:** The primary TPM simulation uses $1260^3 \approx 2 \times 10^9$ particles in a $1500\,h^{-1}\,{\rm Mpc}$ box with particle mass $1.264 \times 10^{11}\,h^{-1}\,M_\odot$ and spline softening $\epsilon = 17\,h^{-1}\,{\rm kpc}$, yielding $\sim 10^6$ FOF ($b=0.2$) clusters with $M > 2 \times 10^{13}\,h^{-1}\,M_\odot$ across 670 light-cone redshift shells from $z=0$ to $z=3$.[^raw]
- **Cluster ellipticities:** Clusters are triaxial ellipsoids with mean ellipticities $\langle \epsilon \rangle \equiv \langle 1 - a_2/a_1 \rangle \sim 0.3\text{--}0.5$, peaking in the range $0.3 \lesssim \epsilon \lesssim 0.5$ ($1/2 \lesssim a_2/a_1 \lesssim 2/3$); secondary ellipticities $\epsilon_{\rm sec} = 1 - a_3/a_2$ are well approximated by a Gaussian with $\langle \epsilon_{\rm sec} \rangle = 0.2$ and $\sigma_{\epsilon_{\rm sec}} = 0.12$.[^raw]
- **Redshift evolution of ellipticity:** Mean 3D ellipticity rises linearly from $\langle \epsilon \rangle \sim 0.33$ at $z=0$ to $\sim 0.5$ at $z=3$, fit by $\langle \epsilon \rangle = 0.3276(\pm 0.0003) + 0.0513(\pm 0.0003)\,z$ ($\mathrm{rms} = 0.0048$); projected 2D ellipticity follows $\langle \epsilon_{2d} \rangle = 0.3317(\pm 0.0003) + 0.0490(\pm 0.0003)\,z$ ($\mathrm{rms} = 0.0048$), summarized as $\langle \epsilon \rangle = 0.33 + 0.05\,z$.[^raw]
- **Mass and radius dependence of ellipticity:** Higher-mass clusters ($M > 10^{14}\,h^{-1}\,M_\odot$) are more elliptical than medium- ($5\times 10^{13} < M < 10^{14}\,h^{-1}\,M_\odot$) and low-mass ($2\times 10^{13} < M < 5\times 10^{13}\,h^{-1}\,M_\odot$) clusters at all redshifts.[^raw] Ellipticity decreases toward cluster cores, dropping by $\sim 0.1\text{--}0.2$ at $R_{0.5} = 0.5\,h^{-1}\,{\rm Mpc}$ compared to $R_{1.5}$ or $R_{\rm FOF}$, with a shallower redshift slope $d\langle \epsilon \rangle/dz \sim 0.025$ at $R_{0.5}$ versus $\sim 0.05$ at $r \ge 1\,h^{-1}\,{\rm Mpc}$.[^raw]
- **Resolution convergence test:** A higher-resolution $1024^3$ run in a $320\,h^{-1}\,{\rm Mpc}$ box (particle mass $2.54 \times 10^9\,h^{-1}\,M_\odot$, softening $3.2\,h^{-1}\,{\rm kpc}$, $\ge 7960$ particles per cluster) leaves high- and medium-mass results unchanged and steepens the low-mass slope to $d\langle \epsilon \rangle/dz \sim 0.06\text{--}0.07$ (increasing high-$z$ low-mass ellipticities by $\sim 5\text{--}8\%$).[^raw]
- **Pairwise alignment scale and mass dependence:** Cluster alignment is detected at $1\sigma\text{--}2\sigma$ out to $\sim 100\,h^{-1}\,{\rm Mpc}$ with the pointing-angle measure (and $\sim 30\,h^{-1}\,{\rm Mpc}$ with the correlation-angle measure), peaking at $r \sim 2\,h^{-1}\,{\rm Mpc}$ (L-L pairs), $\sim 3\,h^{-1}\,{\rm Mpc}$ (M-M pairs), and $\sim 6\,h^{-1}\,{\rm Mpc}$ (H-H pairs).[^raw]
- **Redshift evolution of alignment:** Alignment increases with redshift across all separations and masses; peak correlation-angle alignment decreases from $\sim 0.55$ at $z \sim 3$ to $\sim 0.4$ at $z \sim 0$.[^raw] At $1.0 < z < 1.5$, maximum pointing-angle alignment reaches $\sim 0.56$ (L-L) and $\sim 0.65$ (H-H), rising at $2.0 < z < 2.5$ to $\sim 0.6$ (L-L) and $\sim 0.7$ (M-M).[^raw]
- **Formation-epoch alignment & filament connection:** Clusters of all masses exhibit similar strong alignment shortly after formation (where $d\log n/dz \sim 10$) before declining over $\Delta z \sim 0.5\text{--}1$.[^raw] For pairs within $r < 50\,h^{-1}\,{\rm Mpc}$, the cluster number overdensity $\delta_{\rm lin}/\bar{n}$ inside a $1.5\,h^{-1}\,{\rm Mpc}$-radius connecting cylinder increases by a factor of $\sim 5$ as pointing-angle alignment increases from $0$ to $1$.[^raw]

## Key Equations & Formalism
- **Second-moment (inertia) tensor and ellipsoid axes:**
  $$I_{ij} = \sum x_i x_j m$$
  where the sum runs over all particles in a halo about its center of mass (with uniform particle mass $m=1$), and the sorted eigenvalues $\lambda_1 > \lambda_2 > \lambda_3$ give the principal ellipsoid axis lengths $a_i = \sqrt{5\lambda_i}$.[^raw]
- **Cluster ellipticity:**
  $$\epsilon \equiv 1 - \frac{a_2}{a_1} = 1 - \sqrt{\frac{\lambda_2}{\lambda_1}}$$
  where $a_1$ and $a_2$ are the primary and secondary ellipsoid axis lengths; the projected 2D ellipticity is defined analogously as $\epsilon_{2d} \equiv 1 - a_{2d,2}/a_{2d,1}$.[^raw]
- **Mean ellipticity redshift evolution (3D and 2D linear fits):**
  $$\langle \epsilon \rangle = 0.3276(\pm 0.0003) + 0.0513(\pm 0.0003)\, z$$
  and $\langle \epsilon_{2d} \rangle = 0.3317(\pm 0.0003) + 0.0490(\pm 0.0003)\, z$ (both with $\mathrm{rms} = 0.0048$), approximated across $0 \le z \le 3$ as $\langle \epsilon \rangle = 0.33 + 0.05\,z$.[^raw]
- **Connecting-filament cluster number overdensity:**
  $$\delta_{\rm lin} \equiv \frac{\sum N_{ij}}{\sum V_{ij}}$$
  where $N_{ij}$ is the number of clusters inside a cylinder of radius $1.5\,h^{-1}\,{\rm Mpc}$ and volume $V_{ij}$ connecting a cluster pair separated by $r < 50\,h^{-1}\,{\rm Mpc}$, normalized by the mean cluster number density $\bar{n}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $I_{ij}$ | Second-moment tensor of halo particle positions | $(h^{-1}\,{\rm Mpc})^2$ (with $m=1$) |
| $\lambda_i$ | Sorted eigenvalues of $I_{ij}$ ($\lambda_1 > \lambda_2 > \lambda_3$) | $(h^{-1}\,{\rm Mpc})^2$ |
| $a_i$ | Principal ellipsoid axis lengths ($a_i = \sqrt{5\lambda_i}$) | $h^{-1}\,{\rm Mpc}$ |
| $\epsilon$ | Primary 3D cluster ellipticity ($1 - a_2/a_1$) | dimensionless |
| $\epsilon_{2d}$ | Projected 2D cluster ellipticity ($1 - a_{2d,2}/a_{2d,1}$) | dimensionless |
| $\epsilon_{\rm sec}$ | Secondary 3D cluster ellipticity ($1 - a_3/a_2$) | dimensionless |
| $b$ | Friends-of-friends linking length parameter | fraction of mean interparticle separation |
| $R_{0.5}, R_{1.0}, R_{1.5}$ | Fixed comoving aperture radii ($0.5, 1.0, 1.5\,h^{-1}\,{\rm Mpc}$) | $h^{-1}\,{\rm Mpc}$ |
| $R_{\rm FOF}$ | Friends-of-friends halo radius | $h^{-1}\,{\rm Mpc}$ |
| $\theta_p$ | Pairwise pointing angle | radians / degrees |
| $\delta_{\rm lin}$ | Mean cluster number density in connecting filament cylinders | $(h^{-1}\,{\rm Mpc})^{-3}$ |
| $\bar{n}$ | Mean cluster number density at a given redshift | $(h^{-1}\,{\rm Mpc})^{-3}$ |

## Data, Mocks & Tools Used
- **TPM (Tree-Particle-Mesh) Code** (`entities/tpm`, candidate) — $N$-body solver used to evolve $1260^3 \approx 2 \times 10^9$ particles in a $1500\,h^{-1}\,{\rm Mpc}$ box and a $1024^3$ convergence run in a $320\,h^{-1}\,{\rm Mpc}$ box.[^raw]
- **GRAFIC2 & LINGERS** (`entities/grafic2`, candidate) — public codes used to generate the cosmological initial conditions.[^raw]
- [WMAP](../entities/wmap.md) — CMB fluctuation measurements motivating the flat $\Lambda$CDM cosmological parameters ($\Omega_m=0.27$, $\sigma_8=0.84$).[^raw]
- [ROSAT](../entities/rosat.md) — referenced for prior X-ray cluster alignment observations compared in the introduction.[^raw]

## Entities Mentioned
- [WMAP](../entities/wmap.md) — cosmological parameter baseline for the $\Lambda$CDM simulation.[^raw]
- [ROSAT](../entities/rosat.md) — prior X-ray cluster alignment measurements.[^raw]
- **TPM** (`entities/tpm`, candidate) — Tree-Particle-Mesh $N$-body simulation code.[^raw]
- **GRAFIC2** (`entities/grafic2`, candidate) — initial conditions generator for cosmological simulations.[^raw]
- **LINGERS** (`entities/lingers`, candidate) — linear perturbation transfer-function code for initial conditions.[^raw]
- **Einstein Observatory** (`entities/einstein-observatory`, candidate) — prior X-ray cluster orientation studies.[^raw]
- **Abell Cluster Catalog** (`entities/abell`, candidate) — prior optical cluster alignment studies.[^raw]

## Concepts Covered
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — pairwise cluster major-axis pointing and correlation alignments from $z=0$ to $z=3$ and their link to filaments.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — using cluster ellipticities, alignments, and their redshift evolution as tests of $\Lambda$CDM structure formation.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — FOF halo mass bins and formation-epoch identification via $d\log n/dz$.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — low-density $\Lambda$CDM background ($\Omega_\Lambda = 0.73$) driving reduced late-time merger rates and cluster relaxation.[^raw]
- **Cluster Ellipticity** (`concepts/cluster-ellipticity`, candidate) — 3D and projected 2D halo shape distributions and their dependence on mass, radius, and redshift.[^raw]
- **Friends-of-Friends Halo Finder** (`concepts/friends-of-friends`, candidate) — halo identification on light-cone shells using $b=0.2$ (plus $b=0.16, 0.25$ checks).[^raw]

## Limitations & Caveats
- **Dark-matter-only simulation:** The analysis assumes dark-matter particles trace the galaxy distribution within clusters; baryonic physics (gas cooling, star formation, AGN feedback) is not included.[^raw]
- **Light-cone box repetition:** Because the light cone extends beyond the $1500\,h^{-1}\,{\rm Mpc}$ periodic box (full spherical shells only for $z < 0.265$; a single octant beyond $1500\,h^{-1}\,{\rm Mpc}$), individual clusters can appear more than once at different redshifts.[^raw]
- **Low-mass resolution at high redshift:** Low-mass clusters ($M \ge 2\times 10^{13}\,h^{-1}\,M_\odot$) have as few as 160 particles in the primary run; a $1024^3$ convergence test shows low-mass ellipticities at high $z$ may be underestimated by $\sim 5\text{--}8\%$.[^raw]
- **Small-separation overlap:** At pair separations $r \lesssim 3\,h^{-1}\,{\rm Mpc}$, FOF halos begin to overlap and merge, distorting ellipsoid fits and suppressing measured alignments.[^raw]
- **Aperture mass-cut coupling:** Fixed-radius analyses ($R_{0.5}, R_{1.0}, R_{1.5}$) require higher mass thresholds ($M > 4\times 10^{13}$ and $> 10^{14}\,h^{-1}\,M_\odot$ for $R_{1.0}$ and $R_{1.5}$) to ensure $R_{\rm FOF}$ exceeds the cut-off radius.[^raw]

## Key Figures
- `f1.eps` — EPS figure file in the raw source directory (figure caption/label mapping not included in the provided text excerpt).[^raw]
- `f2.eps` — EPS figure file in the raw source directory.[^raw]
- `f3.eps` — EPS figure file in the raw source directory.[^raw]
- `f4.eps` — EPS figure file in the raw source directory.[^raw]
- `f5.eps` — EPS figure file in the raw source directory.[^raw]
- `f6.eps` — EPS figure file in the raw source directory.[^raw]
- `f7.eps` — EPS figure file in the raw source directory.[^raw]
- `f8.eps` — EPS figure file in the raw source directory.[^raw]
- `f9.eps` — EPS figure file in the raw source directory.[^raw]
- `f10.eps` — EPS figure file in the raw source directory.[^raw]
- `f11.eps` — EPS figure file in the raw source directory.[^raw]
- `f12.eps` — EPS figure file in the raw source directory.[^raw]
- `f13.eps` — EPS figure file in the raw source directory.[^raw]

[^raw]: Philip F. Hopkins (2005). "Cluster Alignments and Ellipticities in ΛCDM Cosmology." 2005ApJ...618....1H.
