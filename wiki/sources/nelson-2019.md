---
type: Source
title: "The IllustrisTNG simulations: public data release"
description: "Presents the full public data release (~1.1 PB) of the TNG50, TNG100, and TNG300 gravo-magnetohydrodynamical cosmological simulations, including snapshots, halo/subhalo catalogs, merger trees, a web-based API, and a containerized JupyterLab remote-compute platform."
tags: ["simulations", "galaxy-formation", "data-release"]
aliases: ["2019ComAC...6....2N", "1812.05609"]
bibcode: "2019ComAC...6....2N"
arxiv: "1812.05609"
doi: "10.48550/arXiv.1812.05609"
year: 2019
first_author: "Nelson, Dylan"
journal: "ComAC"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:15:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ComAC...6....2N"
sources:
  - id: "raw"
    resource: "../../raw/2019ComAC...6....2N"
    title: "The IllustrisTNG simulations: public data release"
    author: "human:nelson"
    last_modified: "2019-01-01T00:00:00Z"
---

# Nelson (2019): The IllustrisTNG simulations: public data release

## Summary
This paper presents the full public data release of the [IllustrisTNG](../entities/illustristng.md) (TNG) project, comprising all three flagship cosmological, gravo-magnetohydrodynamical simulation volumes: TNG50, TNG100, and TNG300.[^raw] Run with the moving-mesh code [AREPO](../entities/arepo.md), each simulation follows the coupled evolution of dark matter, cosmic gas, luminous stars, supermassive black holes, and cosmic magnetic fields from $z = 127$ to $z = 0$ under a unified galaxy formation physics model.[^raw] The release encompasses all 100 snapshots per run, friends-of-friends (FoF) halo and [Subfind](../entities/subfind.md) subhalo catalogs, two distinct merger trees (including `SubLink`), lower-resolution realizations, matched dark-matter-only analogs, and high time-resolution subboxes.[^raw]

Building upon the infrastructure of the original [Illustris](../entities/illustris.md) data release, the TNG release provides $\sim 1.1\text{ PB}$ of data online at `www.tng-project.org/data`, including 2,000 full-volume snapshots and $\sim 115{,}000$ subbox snapshots.[^raw] Alongside direct file downloads and a RESTful web-based API (supporting catalog searches, particle cutouts, merger-tree extraction, and on-demand visualization and plotting, with examples in IDL, Python, and Matlab), TNG introduces a containerized JupyterHub/JupyterLab service enabling "remote data, remote computation" with read-only mounts to the simulation filesystems.[^raw]

## Key Claims & Measurements
- **Total released data volume:** $\sim 1.1\text{ PB}$ directly accessible online, encompassing 2,000 full-volume snapshots and $\sim 115{,}000$ high time-resolution subbox snapshots (up to 8,000 snapshots per subbox with time spacing down to $1\text{ Myr}$).[^raw]
- **Simulation suite coverage:** Three cubic volumes with box side-lengths $L_{\rm box} = 35$, $75$, and $205\text{ cMpc}/h$ (volumes $51.7^3$, $106.5^3$, and $302.6^3\text{ cMpc}^3$ for TNG50, TNG100, and TNG300, respectively), evolved from $z = 127$ to $z = 0$ across 100 snapshots each.[^raw]
- **Resolution levels:** Four resolution levels for TNG50 (`TNG50-1` to `TNG50-4`) and three each for TNG100 (`TNG100-1` to `TNG100-3`) and TNG300 (`TNG300-1` to `TNG300-3`), stepping by factors of 8 in mass resolution (2 in spatial resolution), each paired with a matched dark-matter-only (`-Dark`) counterpart.[^raw]
- **Flagship particle/cell counts:** `TNG50-1` uses $N_{\rm GAS,DM} = 2160^3$ ($2 \times 2160^3$ total initial elements), `TNG100-1` uses $N_{\rm GAS,DM} = 1820^3$ ($2 \times 1820^3$), and `TNG300-1` uses $N_{\rm GAS,DM} = 2500^3$ ($2 \times 2500^3$).[^raw]
- **Flagship mass resolution:** Target baryon and dark-matter particle masses are $m_{\rm baryon} = 5.7 \times 10^4\,\mathrm{M}_\odot/h$ ($0.08 \times 10^6\,\mathrm{M}_\odot$) and $m_{\rm DM} = 3.1 \times 10^5\,\mathrm{M}_\odot/h$ ($0.45 \times 10^6\,\mathrm{M}_\odot$) in `TNG50-1`; $9.4 \times 10^5\,\mathrm{M}_\odot/h$ ($1.4 \times 10^6\,\mathrm{M}_\odot$) and $5.1 \times 10^6\,\mathrm{M}_\odot/h$ ($7.5 \times 10^6\,\mathrm{M}_\odot$) in `TNG100-1`; and $7.6 \times 10^6\,\mathrm{M}_\odot/h$ ($11 \times 10^6\,\mathrm{M}_\odot$) and $4.0 \times 10^7\,\mathrm{M}_\odot/h$ ($59 \times 10^6\,\mathrm{M}_\odot$) in `TNG300-1`.[^raw]
- **TNG50-1 spatial resolution at $z = 0$:** Collisionless gravitational softening $\epsilon_{\rm DM,\star}^{z=0} = 0.29\text{ kpc}$, minimum adaptive gas softening $\epsilon_{\rm gas,min} = 0.05\text{ ckpc}/h$, minimum physical Voronoi gas cell radius $r_{\rm cell,min} = 8\text{ pc}$, median cell radius $\bar{r}_{\rm cell} = 5.8\text{ kpc}$, mean star-forming cell radius $\bar{r}_{\rm cell,SF} = 138\text{ pc}$, mean star-forming hydrogen number density $\bar{n}_{\rm H,SF} = 0.8\text{ cm}^{-3}$, and maximum hydrogen density $n_{\rm H,max} = 650\text{ cm}^{-3}$.[^raw]
- **Galaxy and structure statistics:** `TNG300-1` contains more than ten million gravitationally bound structures, and `TNG100-1` contains $\sim 20{,}000$ well-resolved galaxies at $z = 0$ with stellar mass $M_\star > 10^9\,\mathrm{M}_\odot$.[^raw]
- **Original Illustris usage metrics (benchmark):** Over 3.5 years since launch, Illustris recorded 2,122 registered users, 269 million API requests, 2.7 million mock FITS downloads, $\simeq 2.15\text{ PB}$ total data transfer for `Illustris-1` (1,390 full snapshots, 6,650 group catalogs, 180 merger trees, 26 million subhalo cutouts, 3.1 million `SubLink` trees), $\sim 100\text{--}120$ monthly active users, and 163 resulting publications.[^raw]

## Key Equations & Formalism
This data-release overview paper does not present numbered display equations in the provided text; instead, it specifies the physical and numerical simulation parameters in Table 1 (`table_sims`) and describes the moving-mesh gravo-magnetohydrodynamical framework implemented in [AREPO](../entities/arepo.md).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L_{\rm box}$ | Simulation cubic box side-length | $\mathrm{cMpc}/h$ |
| $N_{\rm GAS,DM}$ | Initial number of gas cells and dark matter particles | dimensionless |
| $N_{\rm TRACER}$ | Number of Monte Carlo tracer particles | dimensionless |
| $m_{\rm baryon}$ | Target baryon (gas cell / stellar particle) mass | $\mathrm{M}_\odot/h$ or $10^6\,\mathrm{M}_\odot$ |
| $m_{\rm DM}$ | Dark matter particle mass | $\mathrm{M}_\odot/h$ or $10^6\,\mathrm{M}_\odot$ |
| $\epsilon_{\rm DM,\star}^{z=0}$ | $z=0$ Plummer-equivalent gravitational softening of collisionless components | $\mathrm{kpc}$ |
| $\epsilon_{\rm DM,\star}$ | Comoving Plummer-equivalent gravitational softening of collisionless components | $\mathrm{ckpc}/h$ |
| $\epsilon_{\rm gas,min}$ | Minimum comoving adaptive Voronoi gas gravitational softening | $\mathrm{ckpc}/h$ |
| $r_{\rm cell,min}$ | Minimum physical Voronoi gas cell radius at $z=0$ | $\mathrm{pc}$ |
| $\bar{r}_{\rm cell}$ | Median Voronoi gas cell radius at $z=0$ | $\mathrm{kpc}$ |
| $\bar{r}_{\rm cell,SF}$ | Mean radius of star-forming ($\mathrm{SFR} > 0$) gas cells at $z=0$ | $\mathrm{pc}$ |
| $\bar{n}_{\rm H,SF}$ | Mean hydrogen number density of star-forming gas cells at $z=0$ | $\mathrm{cm}^{-3}$ |
| $n_{\rm H,max}$ | Maximum hydrogen number density at $z=0$ | $\mathrm{cm}^{-3}$ |
| $M_\star$ | Galaxy stellar mass | $\mathrm{M}_\odot$ |
| $z$ | Cosmological redshift | dimensionless |

## Data, Mocks & Tools Used
- [IllustrisTNG](../entities/illustristng.md) — The primary simulation suite (TNG50, TNG100, TNG300, plus lower-resolution and `-Dark` runs) publicly released in this paper.[^raw]
- [AREPO](../entities/arepo.md) — Moving-mesh gravo-magnetohydrodynamical code used to run all TNG simulations.[^raw]
- [Subfind](../entities/subfind.md) — Subhalo finder used alongside friends-of-friends (FoF) halo identification to construct group catalogs.[^raw]
- **SubLink** (`entities/sublink`, candidate) — Merger tree algorithm providing extractable galaxy/subhalo merger trees via the API.[^raw]
- **SKIRT** (`entities/skirt`, candidate) — Radiative-transfer code integrated for on-demand mock observation requests for specific galaxies/halos.[^raw]
- **MARTINI** (`entities/martini`, candidate) — Tool noted for generating on-demand spectral HI mock datacubes.[^raw]
- **JupyterHub / JupyterLab** (`entities/jupyterlab`, candidate) — Containerized Docker-based remote computation interface providing browser-based local access to TNG data.[^raw]

## Entities Mentioned
- [IllustrisTNG](../entities/illustristng.md) — Subject of the public data release (TNG50, TNG100, TNG300).[^raw]
- [Illustris](../entities/illustris.md) — Predecessor simulation; TNG100 shares its initial condition phases (adjusted for updated cosmology), and its 3.5-year data-release usage statistics benchmark TNG's design.[^raw]
- [AREPO](../entities/arepo.md) — Moving-mesh simulation code used for TNG.[^raw]
- [Subfind](../entities/subfind.md) — Subhalo catalog finder for TNG snapshots.[^raw]
- [SDSS](../entities/sdss.md) — Observational survey and SkyServer SQL-query data-release precedent.[^raw]
- [EAGLE](../entities/eagle.md) — Comparable cosmological hydrodynamical simulation public data release.[^raw]
- [Horizon-AGN](../entities/horizon-agn.md) — Comparable $z=0$ large-volume cosmological hydrodynamical simulation.[^raw]
- [Simba](../entities/simba.md) — Comparable $z=0$ large-volume cosmological hydrodynamical simulation.[^raw]
- [Magneticum](../entities/magneticum.md) — Comparable $z=0$ large-volume cosmological hydrodynamical simulation.[^raw]
- [Millennium](../entities/millennium.md) — Pioneering simulation public data release (relational SQL database precedent, including Millennium-II).[^raw]
- [Bolshoi](../entities/bolshoi.md) — Dark-matter-only simulation public data release (CosmoSim).[^raw]
- [MultiDark](../entities/multidark.md) — Dark-matter-only simulation public data release (CosmoSim).[^raw]

## Concepts Covered
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Cited as a scale limit: TNG300 ($205\text{ cMpc}/h$) remains too small compared to the BAO scale for precision cosmology.[^raw]
- **Cosmological Hydrodynamical Simulations** (`concepts/cosmological-hydrodynamical-simulations`, candidate) — Self-consistent coupled evolution of dark matter, cosmic gas, stars, supermassive black holes, and magnetic fields from $z=127$ to $z=0$.[^raw]
- **Halo & Subhalo Catalogs** (`concepts/halo-subhalo-catalogs`, candidate) — Friends-of-friends halos and `Subfind` gravitationally bound subhalos across 100 snapshots.[^raw]
- **Galaxy Scaling Relations** (`concepts/galaxy-scaling-relations`, candidate) — Supported via on-demand exploratory plotting in the web-based API.[^raw]

## Limitations & Caveats
- **Volume vs. BAO & massive clusters:** Even the largest volume, TNG300 ($302.6\text{ cMpc}$), is small compared to the scale of [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) for precision cosmology and lacks statistics for the most massive halos at $\sim 10^{15}\,\mathrm{M}_\odot$.[^raw]
- **Small-scale resolution floor:** Even the highest-resolution run, `TNG50-1`, remains too low in resolution to resolve ultra-faint dwarf galaxies with $M_\star \lesssim 10^5\,\mathrm{M}_\odot$, globular clusters, or small-scale galactic features such as nuclear star clusters.[^raw]
- **API database architecture:** Direct user SQL queries against the backend relational database are intentionally disabled; future development targets bitmap indexing over HDF5 (e.g., FastQuery) and GraphQL endpoints.[^raw]
- **Truncated source text note:** Middle sections of the manuscript (Sections 3–6, covering detailed data products, API endpoints, scientific cautions, and community/citation guidelines) are truncated in the provided raw text excerpt.[^raw]

## Key Figures
- `Tng_3boxes_DM_1920white_sm.pdf` — Projected dark matter density across the three IllustrisTNG simulation volumes (TNG50, TNG100, and TNG300), illustrating the trade-off between box volume and mass/spatial resolution.[^raw]
- `TNGSeries_GasCellSizes_099_v3c.pdf` — Distribution of Voronoi gas cell sizes at $z \sim 0$ for TNG50-1, TNG100-1, and TNG300-1, highlighting star-forming gas inside galaxies and its median values.[^raw]
- `groupcat_TNG100-1_histo2d_99_mstar2_log-delta_sfms-mgas2.pdf` — Exploratory 2D histogram from `TNG100-1` ($z=0$, snapshot 99) relating stellar mass, star-forming main-sequence offset, and gas mass.[^raw]
- `groupcat_TNG300-1_histo2d_99_mhalo_200_log-mstar2_mhalo200_ratio-Z_stars.pdf` — Exploratory 2D histogram from `TNG300-1` (snapshot 99) relating halo mass $M_{200}$, stellar-to-halo mass ratio, and stellar metallicity.[^raw]
- `groupcat_TNG300-1_histo2d_99_mstar2_log-size_stars-mhalo_200_log.pdf` — Exploratory 2D histogram from `TNG300-1` (snapshot 99) relating stellar mass, stellar size, and halo mass $M_{200}$.[^raw]
- `groupcat_TNG300-1_histo2d_99_mstar2_log-ssfr.pdf` — Exploratory 2D histogram from `TNG300-1` (snapshot 99) of specific star formation rate versus stellar mass.[^raw]
- `schematic_snapshots_new2.pdf` — Schematic illustration of the TNG snapshot layout.[^raw]
- `tng_fields935-sm.pdf` — Visualization of physical fields in IllustrisTNG.[^raw]
- `vis_TNG100-1_subhalo_99_468590_gas_HI_segmented.pdf` — On-demand visualization of segmented neutral hydrogen ($\mathrm{HI}$) gas for `TNG100-1` subhalo 468590 at snapshot 99.[^raw]
- `vis_TNG100-1_subhalo_99_468590_gas_SN_IaII_ratio_Fe.pdf` — On-demand visualization of SN Ia/II iron abundance ratio in gas for `TNG100-1` subhalo 468590 at snapshot 99.[^raw]
- `vis_TNG100-1_subhalo_99_468590_gas_coldens_msunkpc2.pdf` — On-demand visualization of gas column density ($\mathrm{M}_\odot/\mathrm{kpc}^2$) for `TNG100-1` subhalo 468590 at snapshot 99.[^raw]
- `vis_TNG100-1_subhalo_99_468590_gas_coldens_msunkpc2_edge-on.pdf` — Edge-on gas column density visualization for `TNG100-1` subhalo 468590 at snapshot 99.[^raw]
- `vis_TNG100-1_subhalo_99_468590_gas_metals_Si_edge-on.pdf` — Edge-on silicon metallicity visualization in gas for `TNG100-1` subhalo 468590 at snapshot 99.[^raw]
- `vis_TNG100-1_subhalo_99_468590_gas_vel_los.pdf` — Line-of-sight gas velocity visualization for `TNG100-1` subhalo 468590 at snapshot 99.[^raw]
- `vis_TNG100-1_subhalo_99_468590_stars_coldens_msunkpc2.pdf` — Stellar column density ($\mathrm{M}_\odot/\mathrm{kpc}^2$) visualization for `TNG100-1` subhalo 468590 at snapshot 99.[^raw]

[^raw]: Nelson, Dylan (2019). "The IllustrisTNG simulations: public data release." 2019ComAC...6....2N.
