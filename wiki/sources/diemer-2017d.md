---
type: Source
title: "The Fabric of the Universe: Exploring the Cosmic Web in 3D Prints and Woven Textiles"
description: "Presents an art-and-science collaboration translating dark matter cosmic web structures from N-body simulations into watertight 3D prints and a large-scale 3D woven textile installation."
tags: ["cosmology", "cosmic-web", "visualization"]
aliases: ["2017PASP..129e8013D", "1702.03897"]
bibcode: "2017PASP..129e8013D"
arxiv: "1702.03897"
doi: "10.1088/1538-3873/aa6a46"
year: 2017
first_author: "Diemer, Benedikt"
journal: "PASP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017PASP..129e8013D"
sources:
  - id: "raw"
    resource: "../../raw/2017PASP..129e8013D"
    title: "The Fabric of the Universe: Exploring the Cosmic Web in 3D Prints and Woven Textiles"
    author: "human:diemer"
    last_modified: "2017-01-01T00:00:00Z"
---

# Diemer (2017): The Fabric of the Universe: Exploring the Cosmic Web in 3D Prints and Woven Textiles

## Summary
*The Fabric of the Universe* is an art-and-science collaboration between astrophysicist Benedikt Diemer and textile artist Isaac Facio that explores the three-dimensional structure of the dark matter cosmic web through 3D printing and woven textiles.[^raw] Using the $z = 0$ output of a dissipationless $\Lambda$CDM $N$-body simulation (L0125, $125\,h^{-1}\text{Mpc}$ box), the authors examine both the full cosmological volume and a $50\,h^{-1}\text{Mpc}$ infall region surrounding a massive cluster halo of mass $M_{\rm vir} = 4 \times 10^{14}\,h^{-1}M_\odot$.[^raw]

For 3D printing, the authors compute $128^3$ logarithmic density grids, apply Gaussian smoothing with a kernel width of one cell, enclose the domain in a low-density boundary, and isolate the largest connected structure via a union-find algorithm to obtain watertight iso-density surfaces at $\log_{10}(\rho / \rho_{\rm m}) = 0.1$ ($\rho = 1.26\,\rho_{\rm m}$).[^raw] Inspection of the resulting 3D-printed infall region reveals a prominent wall of infalling dark matter that is missed in conventional two-dimensional projections.[^raw]

To translate the cosmic web into a three-dimensional woven textile, the authors extract topological filaments from a $256^3$-particle version of the simulation using discrete Morse theory, simplify the network into anchor points (halos, end points, branching points, and intermediate points) and a two-dimensional tree diagram, and encode multi-layer woven spheres and thread bundles for an industrial Jacquard loom.[^raw] The resulting $12\text{ m}$ fabric was tensioned inside a $300\text{ cm}$ cubic volume and exhibited at the Non-Fiction Gallery in Savannah, GA in October 2016.[^raw]

## Key Claims & Measurements
- **Simulation setup:** The primary L0125 $N$-body simulation follows $1024^3$ dark matter particles in a $125\,h^{-1}\text{Mpc}$ box initialized at $z = 49$ with a flat $\Lambda$CDM cosmology ($\Omega_{\rm m} = 0.27$, consistent with $WMAP7$ and Bolshoi), while the textile project uses a lower-resolution $256^3$-particle run.[^raw]
- **Infall region target:** The zoomed region is a $50\,h^{-1}\text{Mpc}$ cube centered on a massive cluster halo with $M_{\rm vir} = 4 \times 10^{14}\,h^{-1}M_\odot$ at $z = 0$.[^raw]
- **3D print density grids and meshes:** Density grids of $128^3$ cells correspond to resolutions of $\approx 1\,h^{-1}\text{Mpc}$ per cell for the cosmological volume and $0.4\,h^{-1}\text{Mpc}$ per cell for the infall region; the watertight $\rho = 1.26\,\rho_{\rm m}$ surface meshes contain $266,847$ vertices ($535,103$ faces) for the cosmological volume and $125,623$ vertices ($251,896$ faces) for the infall region.[^raw]
- **Physical 3D print dimensions:** The cosmological volume was printed on a Dimension SST 1200es in opaque plastic with a maximum side length of $25\text{ cm}$, and the infall region was printed on an Objet 30 Pro in transparent plastic with a maximum side length of $\approx 15\text{ cm}$.[^raw]
- **Discovery in 3D vs. 2D:** The 3D print of the infall region reveals a prominent wall of infalling dark matter in its upper section that is not apparent in two-dimensional density projections.[^raw]
- **Filament extraction and simplification:** Topological filaments were extracted at $7\sigma$ significance, restricted to $12\sigma$ for the most prominent structures, smoothed over $10$ neighbor-averaging iterations, and reduced to four anchor types and four discrete halo size bins.[^raw]
- **Textile installation specifications:** The $300\text{ cm}$ cubic installation corresponds to a physical scale of $7 \times 10^{-23}$ (where the Milky Way disk would be $\approx 1\text{ mm}$ wide); the textile was woven on a Dornier Jacquard loom (loom width $\approx 150\text{ cm}$) in $\approx 8\text{ hr}$, producing a $12\text{ m}$ piece with up to $600$ vertically stacked layers in the largest halos and reflective thread in $1$ of every $50$ weft threads, mounted on laser-cut acrylic disks and $\approx 30$ vertical aluminum stands.[^raw]

## Key Equations & Formalism
- **Logarithmic density threshold for watertight 3D-print surfaces:**
  $$\log_{10} \left(\frac{\rho}{\rho_{\rm m}}\right) \geq 0.1 \quad \Longleftrightarrow \quad \rho \geq 1.26\,\rho_{\rm m}$$
  where $\rho$ is the local dark matter density and $\rho_{\rm m}$ is the mean matter density of the universe; iso-density surfaces are also inspected at $\log_{10}(\rho / \rho_{\rm m}) = 1$ ($10\,\rho_{\rm m}$) and $2$ ($100\,\rho_{\rm m}$).[^raw]
- **Comoving distance unit conversion:**
  $$1\,h^{-1}\text{Mpc} \equiv 4.66 \times 10^6\text{ light years} = 4.4 \times 10^{19}\text{ km}$$
  used for all simulation box sizes, grid resolutions, and region dimensions.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\rho$ | Dark matter density | $M_\odot\,h^2\,\text{Mpc}^{-3}$ / relative to $\rho_{\rm m}$ |
| $\rho_{\rm m}$ | Mean matter density of the universe | — |
| $\Omega_{\rm m}$ | Cosmic matter density parameter ($\Omega_{\rm m} = 0.27$) | dimensionless |
| $z$ | Cosmological redshift ($z = 49$ initial, $z = 0$ output) | dimensionless |
| $M_{\rm vir}$ | Halo virial mass | $h^{-1}M_\odot$ |
| $h^{-1}\text{Mpc}$ | Comoving distance unit ($4.66 \times 10^6\text{ ly}$ or $4.4 \times 10^{19}\text{ km}$) | length |
| $\sigma$ | Topological filament significance threshold | dimensionless |

## Data, Mocks & Tools Used
- [2LPTic](../entities/2lptic.md) — Generated second-order Lagrangian perturbation theory initial conditions for L0125 at $z = 49$.[^raw]
- [Gadget2](../entities/gadget2.md) — Ran the dissipationless dark matter $N$-body simulations ($1024^3$ and $256^3$ particles).[^raw]
- [Rockstar](../entities/rockstar.md) — Identified dark matter halos and subhalos in phase space at $z = 0$.[^raw]
- [Consistent-Trees](../entities/consistent-trees.md) — Established subhalo relations and assembled merger trees.[^raw]
- **GoTetra** (`entities/gotetra`, candidate) — Computed tetrahedron-based dark matter density projections and $128^3$ density grids.[^raw]
- **Disperse** (`entities/disperse`, candidate) — Applied discrete Morse theory to a Delaunay tessellation density field to identify cosmic web walls, filaments, and halos.[^raw]
- **Mayavi** (`entities/mayavi`, candidate) — Rendered superimposed iso-density surfaces and converted surfaces into wavefront vertex/face meshes.[^raw]
- **Blender** (`entities/blender`, candidate) — Checked and repaired 3D mesh topology (small holes, thin bridges) for `.stl` export and digital rendering.[^raw]

## Entities Mentioned
- [Bolshoi](../entities/bolshoi.md) — Provided the cosmological parameters adopted for the L0125 simulation.[^raw]
- [WMAP](../entities/wmap.md) — $WMAP7$ cosmology ($\Omega_{\rm m} = 0.27$, flat $\Lambda$CDM) matching the L0125 initial conditions.[^raw]
- [2LPTic](../entities/2lptic.md) — Initial conditions generator.[^raw]
- [Gadget2](../entities/gadget2.md) — $N$-body simulation code.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder.[^raw]
- [Consistent-Trees](../entities/consistent-trees.md) — Merger tree builder.[^raw]
- **GoTetra** (`entities/gotetra`, candidate) — Tetrahedron-based density estimator and visualizer.[^raw]
- **Disperse** (`entities/disperse`, candidate) — Cosmic web filament and wall finder.[^raw]

## Concepts Covered
- **Cosmic Web** (`concepts/cosmic-web`, candidate) — Large-scale network of dark matter walls, filaments, and halos explored via 3D prints and woven textiles.[^raw]
- **N-body Simulations** (`concepts/n-body-simulations`, candidate) — Dissipationless dark matter simulations used to generate the density field and halo catalogs.[^raw]
- [Splashback Radius](../concepts/splashback-radius.md) — Referenced via the physical extent of halos ($\approx 2$ virial radii) when filtering filament-overlapping halos.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Underlying flat $\Lambda$CDM cosmological paradigm for structure formation.[^raw]

## Limitations & Caveats
- **Smoothing and topological simplification for 3D printing:** Finite 3D-printer resolution required one-cell Gaussian smoothing, artificial low-density boundary padding, and union-find pruning to a single connected surface, discarding smaller disconnected overdensities.[^raw]
- **Simplifications for 2D-to-3D weaving:** Translating the 3D filament network onto a 2D Jacquard loom required raising the filament threshold to $12\sigma$, breaking closed filament loops, replacing split points with small halos, and binning halo sizes into four discrete categories.[^raw]
- **Spurious tensioning filaments and hardware:** Because every woven halo requires four attached filaments (two warp and two weft sets) to maintain tension, spurious filaments not present in the simulation data had to be mounted alongside intended filaments, and the acrylic disks and $\approx 30$ aluminum stands introduced visual distractions.[^raw]
- **Scope of the paper:** The authors explicitly note that the paper is a description of an ongoing creative and methodological process rather than a rigorous scientific investigation.[^raw]

## Key Figures
- `iso_L0125_1.png`, `iso_L0125_2.png`, `iso_L0125_3.png` — Superimposed dark matter iso-density surfaces ($\log_{10}(\rho/\rho_{\rm m}) = 0.1, 1, 2$) for the $125\,h^{-1}\text{Mpc}$ cosmological volume showing minimal smoothing, one-cell Gaussian smoothing, and the largest connected structure.[^raw]
- `iso_halo_1.png`, `iso_halo_2.png`, `iso_halo_3.png` — Same three processing stages of superimposed iso-density surfaces for the $50\,h^{-1}\text{Mpc}$ infall region around the $M_{\rm vir} = 4 \times 10^{14}\,h^{-1}M_\odot$ cluster halo.[^raw]
- `iso_halo_render.png` — Digital rendering of the infall region iso-density surface created with Blender.[^raw]
- `print1.jpg` — Photograph of the $25\text{ cm}$ opaque-plastic 3D print of the cosmological volume at $\rho = 1.26\,\rho_{\rm m}$.[^raw]
- `fil_sigma07.png`, `fil_sigma12.png`, `fil_anchors.png` — Disperse cosmic web filaments and halos at $7\sigma$ and $12\sigma$ significance, and the simplified anchor-point representation (halos, end points, branching points, intermediate points).[^raw]
- `layout_lr.png` — Large-scale 2D weave draft layout translating the simplified filament tree diagram for the $150\text{ cm}$-wide Jacquard loom.[^raw]
- `fabric1.jpg`, `fabric2.jpg`, `fabric3.jpg` — Photographs of the woven textile installation at the Non-Fiction Gallery in Savannah, GA, including close-ups of individual woven halos.[^raw]

[^raw]: Diemer, Benedikt (2017). "The Fabric of the Universe: Exploring the Cosmic Web in 3D Prints and Woven Textiles." 2017PASP..129e8013D.
