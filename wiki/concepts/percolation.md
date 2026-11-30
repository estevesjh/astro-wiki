---
type: Concept
title: "Cluster Finder Percolation"
description: "The iterative cluster-detection, galaxy-membership masking, and candidate-deblending procedure used by optical cluster finders to prevent double-counting, splitting, or blending of nearby and line-of-sight galaxy clusters."
tags: ["method", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:38:44Z }
sources:
  - id: "abbott-2020"
    resource: "../sources/abbott-2020.md"
    title: "Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing"
    author: "human:abbott-t-m-c"
    last_modified: 2020-01-01T00:00:00Z
  - id: "abbott-2025"
    resource: "../sources/abbott-2025.md"
    title: "Dark energy survey year 3 results: Cosmological constraints from cluster abundances, weak lensing, and galaxy clustering"
    author: "human:abbott-t-m-c"
    last_modified: 2025-01-01T00:00:00Z
  - id: "bellagamba-2018"
    resource: "../sources/bellagamba-2018.md"
    title: "AMICO: optimized detection of galaxy clusters in photometric surveys"
    author: "human:bellagamba-fabio"
    last_modified: 2018-01-01T00:00:00Z
  - id: "cao-2025"
    resource: "../sources/cao-2025.md"
    title: "Association between optically identified galaxy clusters and the underlying dark matter halos"
    author: "human:cao-shulei"
    last_modified: 2025-01-01T00:00:00Z
  - id: "costanzi-2019a"
    resource: "../sources/costanzi-2019a.md"
    title: "Methods for cluster cosmology and application to the SDSS in preparation for DES Year 1 release"
    author: "human:costanzi-m"
    last_modified: 2019-01-01T00:00:00Z
  - id: "costanzi-2026"
    resource: "../sources/costanzi-2026.md"
    title: "Forward analytical model for the optical selection bias on galaxy cluster lensing profiles"
    author: "human:costanzi-m"
    last_modified: 2026-01-01T00:00:00Z
  - id: "fumagalli-2024"
    resource: "../sources/fumagalli-2024.md"
    title: "Cosmological constraints from the abundance, weak lensing, and clustering of galaxy clusters: Application to the SDSS"
    author: "human:fumagalli-a"
    last_modified: 2024-01-01T00:00:00Z
  - id: "giles-2022"
    resource: "../sources/giles-2022.md"
    title: "The XMM Cluster Survey analysis of the SDSS DR8 redMaPPer catalogue: implications for scatter, selection bias, and isotropy in cluster scaling relations"
    author: "human:giles-p-a"
    last_modified: 2022-01-01T00:00:00Z
  - id: "giles-2026"
    resource: "../sources/giles-2026.md"
    title: "A census of Dark Energy Survey Year 3 redMaPPer galaxy clusters in a high exposure eROSITA All Sky Survey region"
    author: "human:giles-p-a"
    last_modified: 2026-01-01T00:00:00Z
  - id: "grandis-2021a"
    resource: "../sources/grandis-2021a.md"
    title: "Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters"
    author: "human:grandis-s"
    last_modified: 2021-01-01T00:00:00Z
  - id: "hollowood-2019"
    resource: "../sources/hollowood-2019.md"
    title: "Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline"
    author: "human:hollowood-devon-l"
    last_modified: 2019-01-01T00:00:00Z
  - id: "kelly-2024"
    resource: "../sources/kelly-2024.md"
    title: "Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters"
    author: "human:kelly-p-m"
    last_modified: 2024-01-01T00:00:00Z
  - id: "kluge-2024"
    resource: "../sources/kluge-2024.md"
    title: "The SRG/eROSITA All-Sky Survey. Optical identification and properties of galaxy clusters and groups in the western galactic hemisphere"
    author: "human:kluge-m"
    last_modified: 2024-01-01T00:00:00Z
  - id: "lee-2025"
    resource: "../sources/lee-2025.md"
    title: "Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters"
    author: "human:lee-andy"
    last_modified: 2025-01-01T00:00:00Z
  - id: "myles-2021a"
    resource: "../sources/myles-2021a.md"
    title: "Spectroscopic quantification of projection effects in the SDSS redMaPPer galaxy cluster catalogue"
    author: "human:myles-j"
    last_modified: 2021-01-01T00:00:00Z
  - id: "pereira-2018"
    resource: "../sources/pereira-2018.md"
    title: "Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82"
    author: "human:pereira-maria-e-s"
    last_modified: 2018-01-01T00:00:00Z
  - id: "rozo-2014"
    resource: "../sources/rozo-2014.md"
    title: "redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog"
    author: "human:rozo-e"
    last_modified: 2014-01-01T00:00:00Z
  - id: "rykoff-2014"
    resource: "../sources/rykoff-2014.md"
    title: "redMaPPer. I. Algorithm and SDSS DR8 Catalog"
    author: "human:rykoff-e-s"
    last_modified: 2014-01-01T00:00:00Z
  - id: "rykoff-2016"
    resource: "../sources/rykoff-2016.md"
    title: "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data"
    author: "human:rykoff-e-s"
    last_modified: 2016-01-01T00:00:00Z
  - id: "salcedo-2024"
    resource: "../sources/salcedo-2024.md"
    title: "Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck"
    author: "human:salcedo-andres-n"
    last_modified: 2024-01-01T00:00:00Z
  - id: "salcedo-2025"
    resource: "../sources/salcedo-2025.md"
    title: "Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling"
    author: "human:salcedo-andres-n"
    last_modified: 2025-01-01T00:00:00Z
  - id: "saro-2015"
    resource: "../sources/saro-2015.md"
    title: "Constraints on the richness-mass relation and the optical-SZE positional offset distribution for SZE-selected clusters"
    author: "human:saro-a"
    last_modified: 2015-01-01T00:00:00Z
  - id: "saro-2017"
    resource: "../sources/saro-2017.md"
    title: "Optical-SZE scaling relations for DES optically selected clusters within the SPT-SZ Survey"
    author: "human:saro-a"
    last_modified: 2017-01-01T00:00:00Z
  - id: "sunayama-2020"
    resource: "../sources/sunayama-2020.md"
    title: "The impact of projection effects on cluster observables: stacked lensing and projected clustering"
    author: "human:sunayama-tomomi"
    last_modified: 2020-01-01T00:00:00Z
  - id: "sunayama-2023"
    resource: "../sources/sunayama-2023.md"
    title: "Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters"
    author: "human:sunayama-tomomi"
    last_modified: 2023-01-01T00:00:00Z
  - id: "werner-2023"
    resource: "../sources/werner-2023.md"
    title: "S-PLUS DR1 galaxy clusters and groups catalogue using PzWav"
    author: "human:werner-s-v"
    last_modified: 2023-01-01T00:00:00Z
  - id: "wetzell-2022"
    resource: "../sources/wetzell-2022.md"
    title: "Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue"
    author: "human:wetzell-v"
    last_modified: 2022-01-01T00:00:00Z
  - id: "wu-2022"
    resource: "../sources/wu-2022.md"
    title: "Optical selection bias and projection effects in stacked galaxy cluster weak lensing"
    author: "human:wu-hao-yi"
    last_modified: 2022-01-01T00:00:00Z
  - id: "zeng-2023"
    resource: "../sources/zeng-2023.md"
    title: "Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations"
    author: "human:zeng-chenxiao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "zhang-2019"
    resource: "../sources/zhang-2019.md"
    title: "Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues"
    author: "human:zhang-y"
    last_modified: 2019-01-01T00:00:00Z
  - id: "zu-2017"
    resource: "../sources/zu-2017.md"
    title: "On the level of cluster assembly bias in SDSS"
    author: "human:zu-ying"
    last_modified: 2017-01-01T00:00:00Z
---

# Cluster Finder Percolation

## Definition
Cluster finder percolation is the iterative candidate-ranking, member-masking, and deblending stage used by optical galaxy cluster finders—most notably the **red**-sequence **Ma**tched-filter **P**robabilistic **Per**colation (**redMaPPer cluster finder** (`entities/redmapper`, candidate)) algorithm—to partition galaxies among detected overdensities and prevent single halos from being fragmented or adjacent halos from being double-counted.[^rykoff-2016][^grandis-2021a] In probabilistic implementations and simulation-based forward models, percolation sequentially extracts ranked cluster candidates (by richness, likelihood, or host halo mass), assigns or subtracts member galaxy weights, and masks or suppresses overlapping regions in angular and redshift space.[^bellagamba-2018][^lee-2025] Because photometric redshift uncertainties limit line-of-sight resolution, percolation interacts directly with **Projection Effects** (`concepts/projection-effects`, candidate), **Cluster Miscentering** (`concepts/miscentering`, candidate), and survey masking, making it a critical systematic for **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate).[^grandis-2021a][^hollowood-2019][^kelly-2024]

## Mathematical Formulation
Across optical cluster finders and mock-catalog pipelines, percolation and deblending are formalized through probabilistic galaxy-membership book-keeping, halo-level membership summation, and cylindrical richness-projection models:

- **Iterative optimal-filter deblending (**AMICO** (`entities/amico`, candidate)):** Modeling the galaxy density field as the sum of a cluster template $M_c$ with unknown amplitude $A$ and a field background $N$, the linear, unbiased, minimum-variance matched filter on a 3D coordinate-redshift grid is:
  $$\Psi_c = \frac{M_c}{N}$$
  After identifying the highest-likelihood pixel above a signal-to-noise threshold, the algorithm assigns each surrounding galaxy $i$ a probabilistic membership $P(i \in j)$ to cluster $j$ and updates the galaxy's remaining field probability $P_{f,i}$ to subtract the cluster's imprint before searching for subsequent detections.[^bellagamba-2018]
- **Membership-weighted halo attribution:** In lightcone simulations such as **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate), the contribution of each underlying dark matter halo $h$ to an identified **redMaPPer cluster finder** (`entities/redmapper`, candidate) cluster is quantified by summing member probabilities:
  $$\lambda_{\mathrm{h}} = \sum_i p_{\mathrm{mem},i}$$
  allowing halos contributing to a single optical cluster to be ranked into a top-ranked main halo and secondary projected halos (with clean clusters defined by main-halo richness fraction $f_{\mathrm{h,top}} \geq 50\%$).[^cao-2025]
- **Projected richness boost:** When line-of-sight percolation and photometric redshift windows admit galaxies from neighboring or unassociated halos, the observed **Cluster Richness** (`concepts/cluster-richness`, candidate) $\lambda^{\rm ob}$ exceeds the true richness $\lambda^{\rm tr}$ by a projection boost:
  $$\Delta^{\rm prj} = \lambda^{\rm ob} - \lambda^{\rm tr}$$
  which in forward analytical models is expressed as a line-of-sight integral over the cluster–halo cross-correlation and in $N$-body mocks is emulated via counts-in-cylinders richness $N_{\rm cyl}$ with percolation.[^costanzi-2026][^salcedo-2024][^lee-2025]

## How It Works
Optical cluster finders construct candidate catalogs by searching photometric galaxy distributions for localized overdensities, either via red-sequence matched filtering (**redMaPPer cluster finder** (`entities/redmapper`, candidate), **eROMaPPer** (`entities/erompper`, candidate)), optimal 3D density filtering (**AMICO** (`entities/amico`, candidate)), or geometrical $P(z)$-weighted wavelet filtering (**PzWav** (`entities/pzwav`, candidate)).[^rykoff-2016][^kluge-2024][^bellagamba-2018][^werner-2023] Without a percolation or deblending step, massive halos can be shredded into multiple sub-candidates around bright satellite galaxies, while nearby or line-of-sight aligned systems can share member galaxies and inflate abundances.[^pereira-2018][^bellagamba-2018]

1. **Probabilistic Percolation in **redMaPPer cluster finder** (`entities/redmapper`, candidate):** Candidates are processed sequentially so that galaxies assigned high membership probability in a higher-ranked cluster are down-weighted or masked before evaluating lower-ranked detections, while local $10\sigma$ depth maps and survey geometry masks track unmasked effective area and update random-point catalogs accordingly.[^rykoff-2016] Mis-percolation can nevertheless occur when two neighboring clusters are improperly split or merged, or when survey masking and bright stars remove the true central galaxy from the member catalog.[^hollowood-2019][^kelly-2024][^giles-2026]
2. **Iterative Field-Probability Cleaning in **AMICO** (`entities/amico`, candidate):** Rather than applying a hard spatial or membership cut to exclude centers, **AMICO** (`entities/amico`, candidate) iteratively extracts the highest-likelihood peak, computes $P(i \in j)$, and reduces each galaxy's remaining field probability $P_{f,i}$, separating overlapping or line-of-sight aligned pairs in $>50\%$ of cases while integrating filter normalizations strictly over unmasked survey area.[^bellagamba-2018]
3. **Defragmentation in Voronoi Tessellation Finders:** Density-based cluster finders without native probabilistic percolation require post-processing defragmentation; in **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) Stripe 82, a dedicated defragmentation step removed split candidates accounting for $\sim 16\%$ of Voronoi Tessellation clusters prior to weak-lensing mass calibration.[^pereira-2018]
4. **Counts-in-Cylinders Percolation in $N$-body Mocks:** To reproduce optical selection and blending in cosmological forward models without running the full photometric red-sequence pipeline, simulations populate Halo Occupation Distribution (HOD) galaxies and run iterative counts-in-cylinders with halo-mass-ranked percolation around host halos using a characteristic line-of-sight depth and projection kernel (uniform, Gaussian, or quadratic).[^sunayama-2020][^zeng-2023][^salcedo-2024][^salcedo-2025][^lee-2025]

## Key Points
- **Systematic interplay with masking and miscentering:** Optical cluster finders such as **redMaPPer cluster finder** (`entities/redmapper`, candidate) are simultaneously affected by **Projection Effects** (`concepts/projection-effects`, candidate), **Cluster Miscentering** (`concepts/miscentering`, candidate), survey masking, and percolation.[^grandis-2021a] Archival X-ray inspections reveal failure modes including mispercolated halo pairs and chip-edge or mask-induced central loss: in **DES Year 3** (`entities/des-y3`, candidate), $\sim 40\%$ of miscentered clusters lack the true central galaxy in the member catalog primarily due to survey masking or nearby bright objects, and an X-ray census of 57 high-richness ($\lambda_{\rm RM} > 50$) clusters in high-exposure **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) data identified one corrected mis-percolation pair (`RMID 596/591`) alongside one line-of-sight projection (`RMID 3834`).[^hollowood-2019][^kelly-2024][^giles-2026]
- **Percolation cannot eliminate line-of-sight projection blending:** Even with probabilistic percolation, photometric redshift uncertainties ($\Delta z \sim 0.02$ in general photometric surveys, or $\sigma_z \approx 0.006$ corresponding to $\approx 24.5~\mathrm{Mpc}$ at $z \approx 0.1$ in **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate)) admit physically unassociated foreground and background galaxies into the cluster aperture.[^sunayama-2020][^myles-2021a] In **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate) at $z \in [0.2, 0.35)$, the top-ranked halo supplies a median $92\%$ ($91.73^{+4.09}_{-9.70}\%$) of richness for $\lambda > 60$ ($100\%$ clean with $f_{\mathrm{h,top}} \geq 50\%$), dropping to $67\%$ ($66.86^{+20.91}_{-29.25}\%$) for $\lambda \in [20, 30)$ ($73\%$ clean).[^cao-2025]
- **Low-mass group contamination and selection bias:** Blending and projection boost galaxy-group-scale halos ($\sim 3\text{--}5 \times 10^{13}~M_\odot$) above richness thresholds, as confirmed by **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) cross-matching of **DES Year 1** (`entities/des-y1`, candidate) $\hat{\lambda} > 40$ clusters and by **DES Year 3** (`entities/des-y3`, candidate) velocity dispersion measurements where $17\%$ of the sample ($22\%$ at $\lambda < 70$, $55\%$ at $\lambda < 70$ and $z > 0.5$) are high-$\sigma_G$ outliers that are mostly X-ray under-luminous or undetected.[^grandis-2021a][^wetzell-2022]
- **Impact on weak lensing and clustering observables:** Because the same projected filaments along the line of sight boost both $\lambda^{\rm ob}$ and projected surface mass density $\Sigma(R)$, richness-selected samples suffer **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) that boosts **Weak Lensing DeltaSigma** (`concepts/weak-lensing-deltasigma`, candidate) by $\sim 10\text{--}25\%$ and projected clustering $w_{\rm p}(R)$ by up to $\sim 40\%$ on 2-halo scales, while persisting in the 3D cluster–matter correlation function $\xi_{\mathrm{cm}}(r)$ out to $\sim 100~h^{-1}\mathrm{Mpc}$.[^abbott-2020][^sunayama-2020][^wu-2022][^zeng-2023]
- **Spurious membership tails in global backgrounds:** Global background modeling in **redMaPPer cluster finder** (`entities/redmapper`, candidate) assigns low membership probabilities ($p_m$) to unassociated line-of-sight galaxies in crowded environments; imposing a cut of $p^{\mathrm{crit}}_{\mathrm{mem}} = 0.80$ removes this contamination and brings **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) cluster **Halo Assembly Bias** (`concepts/assembly-bias`, candidate) measurements into agreement with $\Lambda\mathrm{CDM}$.[^zu-2017]

## Measurement & Model Evolution
- **2026 (Analytic selection-bias & eRASS1 census):** A free-parameter-free forward analytical framework reproduces the bell-shaped lensing selection bias peaking near $R \sim 1~h^{-1}\mathrm{Mpc}$ in **DES Year 3** (`entities/des-y3`, candidate)-like **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate) by integrating off-axis miscentered halo profiles along the line of sight.[^costanzi-2026] Independently, an **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) high-exposure census ($\approx 500~\mathrm{s}$) of 57 **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters ($\lambda_{\rm RM} > 50$) confirms 45 X-ray matches and diagnoses one corrected mis-percolation pair (`RMID 596/591`) and one line-of-sight projection (`RMID 3834`).[^giles-2026]
- **2025 (Cosmology-dependent forward percolation, quadratic kernel, and DES-Y3 likelihood):** **DES Year 1** (`entities/des-y1`, candidate) cluster abundances and lensing are forward-modeled down to $\lambda \geq 10$ ($24,616$ clusters, $0.2~h^{-1}\,\mathrm{Mpc}$ minimum lensing scale) using a cosmology-dependent counts-in-cylinders percolation algorithm across 53 **AbacusSummit** (`entities/abacussummit`, candidate) simulations ($\chi^2/\mathrm{dof} = 190.51/188$, $\Omega_m = 0.254^{+0.026}_{-0.020}$), *superseding* the fixed-*Planck*-cosmology abundance-matching forward model of 2024.[^salcedo-2025][^salcedo-2024] Simultaneously, **Uchuu** (`entities/uchuu`, candidate) mocks with halo-mass-ranked cylindrical percolation establish that SDSS $\mathcal{P}(z)$ and $\lambda(z)$ data favor a quadratic projection kernel with depth $q_{\rm proj} \approx 180~h^{-1}\mathrm{Mpc}$ (matching the effective volume of a $100~h^{-1}\mathrm{Mpc}$ uniform or $110~h^{-1}\mathrm{Mpc}$ Gaussian kernel) and rule out uniform kernels, *superseding* fixed-depth cylindrical percolation approximations.[^lee-2025][^sunayama-2020][^zeng-2023] Separately, the **DES Year 3** (`entities/des-y3`, candidate) `CL+3x2pt` analysis ($16,491$ clusters over $4,143~\mathrm{deg}^2$) avoids small-scale optical selection and projection biases by discarding lensing at $R < 2~h^{-1}\mathrm{Mpc}$, yielding $S_8 = 0.811^{+0.022}_{-0.020}$ (within $0.85\sigma$ of **Planck Collaboration / CMB** (`entities/planck`, candidate)) and *superseding* the **DES Year 1** (`entities/des-y1`, candidate) baseline result ($S_8 = 0.650 \pm 0.037$, $4.0\sigma$ tension with *Planck*).[^abbott-2025][^abbott-2020]
- **2024 (X-ray centering/masking calibration, fixed-cosmology forward mocks, and eROMaPPer):** Archival **Chandra X-ray Observatory** (`entities/chandra`, candidate) and **XMM-Newton** (`entities/xmm-newton`, candidate) calibration of 239 high-S/N **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters ($21,092$ total catalog clusters) finds $f_{\mathrm{cen}} = 0.81 \pm 0.05$ with $\sim 40\%$ of miscentered systems missing their true central due to survey masking or bright objects, *superseding* earlier **DES Year 1** (`entities/des-y1`, candidate) and **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) centering calibrations ($\sim 75 \pm 8\%$ and $68.3 \pm 6.5\%$ well-centered, the latter explicitly flagging mispercolated halos).[^kelly-2024][^zhang-2019][^hollowood-2019] Fixed-*Planck*-cosmology counts-in-cylinders percolation on 6 **AbacusSummit** (`entities/abacussummit`, candidate) **CompaSO** (`entities/compaso`, candidate) realizations fits 6,504 **DES Year 1** (`entities/des-y1`, candidate) clusters ($\chi^2/\mathrm{d.o.f.} = 145.66/129$, $p = 0.150$).[^salcedo-2024] **eROMaPPer** (`entities/erompper`, candidate) optically identifies 12,000 **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) X-ray clusters across $13,116~\mathrm{deg}^2$ of DESI Legacy Surveys imaging.[^kluge-2024]
- **2020–2023 (Cylindrical percolation mocks and multiwavelength contamination tests):** A `redMaPPer`-like cylindrical percolation finder ($d_{\rm cyl}^{\max} = 60~h^{-1}\mathrm{Mpc}$) on $N$-body mocks isolates a $\sim 30\%$ heavily projected subsample driving $\sim 20\%$ lensing and $\sim 40\%$ clustering 2-halo boosts relative to **Dark Emulator** (`entities/dark-emulator`, candidate) isotropic predictions, while $\pm 30~h^{-1}\mathrm{Mpc}$ counts-in-cylinders mocks on **Abacus Cosmos** (`entities/abacus-cosmos`, candidate) show that selection bias persists out to $\sim 100~h^{-1}\mathrm{Mpc}$ and can be self-calibrated via $w_{p,\mathrm{cm}}$, $w_{p,\mathrm{cg}}$, and $w_{p,\mathrm{gg}}$.[^sunayama-2020][^zeng-2023] Cross-matching **DES Year 1** (`entities/des-y1`, candidate) against **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) empirically demonstrates richness-dependent low-mass contamination, while **DES Year 1** (`entities/des-y1`, candidate) unblinding reveals a $\approx 10\text{--}25\%$ lensing profile boost in **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate) ($\pm 20\text{--}60~h^{-1}\mathrm{Mpc}$ LOS structure in subsequent Buzzard analysis).[^grandis-2021a][^abbott-2020][^wu-2022]
- **2016–2019 (Algorithmic masking, AMICO deblending, and SDSS benchmarks):** **redMaPPer cluster finder** (`entities/redmapper`, candidate) v6.3 introduces $10\sigma$ local depth maps and updated random-point generation for **DES** (`entities/des`, candidate) SV ($786$ clusters) and **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 ($26,311$ clusters).[^rykoff-2016] **AMICO** (`entities/amico`, candidate) introduces iterative probabilistic field cleaning ($P_{f,i}$ updates) without hard exclusion thresholds, and a Voronoi Tessellation defragmentation algorithm removes $\sim 16\%$ split candidates in Stripe 82.[^bellagamba-2018][^pereira-2018]

## Applications
- **Wide-field optical cluster catalogs:** Probabilistic percolation and local depth masking underpin volume-limited catalogs in **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 ($26,311$ clusters in v6.3; $6,964$ at $\lambda \ge 20$, $z \in [0.1, 0.3]$ where $99\%$ map unambiguously to individual halos), **DES Year 1** (`entities/des-y1`, candidate) ($6,464$ clusters at $\lambda \ge 20$; $24,616$ down to $\lambda \ge 10$), **DES Year 3** (`entities/des-y3`, candidate) ($16,491$ cosmological / $21,092$ v6.4.22+2 clusters), and **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) optical follow-up with **eROMaPPer** (`entities/erompper`, candidate).[^rykoff-2016][^fumagalli-2024][^abbott-2020][^salcedo-2025][^abbott-2025][^kelly-2024][^kluge-2024]
- **Simulation-based forward modeling for **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate):** Counts-in-cylinders percolation on **AbacusSummit** (`entities/abacussummit`, candidate) and **Uchuu** (`entities/uchuu`, candidate) mocks enables joint likelihood inference of $\Omega_m$ and $S_8$ down to $\lambda \geq 10$ and small lensing scales ($0.2~h^{-1}\,\mathrm{Mpc}$) without separate analytical selection-bias parameterizations.[^salcedo-2024][^salcedo-2025][^lee-2025]
- **Multiwavelength cross-calibration:** Identifying mis-percolated pairs, mask-induced miscentering, and chance line-of-sight superpositions when cross-matching optical catalogs against **Chandra X-ray Observatory** (`entities/chandra`, candidate), **XMM-Newton** (`entities/xmm-newton`, candidate), **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate), and **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate).[^saro-2015][^hollowood-2019][^kelly-2024][^giles-2026]

## Related Concepts
- **Projection Effects** (`concepts/projection-effects`, candidate) — Line-of-sight interlopers and correlated structure that evade redshift-window percolation and inflate richness ([Projection Effects Biases Cluster Richness](../relationships/projection-effects-biases-cluster-richness.md), [Projection Effects Biases Optical Selection Bias](../relationships/projection-effects-biases-optical-selection-bias.md), [Projection Effects Biases Weak Lensing DeltaSigma](../relationships/projection-effects-biases-weak-lensing-deltasigma.md)).
- **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) — Scale-dependent lensing and clustering excess induced by cylindrical percolation preferentially selecting halos aligned along cosmic filaments.
- **Cluster Miscentering** (`concepts/miscentering`, candidate) — Central-galaxy misidentification driven by survey masking, bright stars, and mis-percolation ([Miscentering Biases Cluster Richness](../relationships/miscentering-biases-cluster-richness.md)).
- **Cluster Richness** (`concepts/cluster-richness`, candidate) — Membership-probability-summed optical mass proxy directly shaped by percolation masking and deblending.
- **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) — Scaling relation $P(\lambda \mid M, z)$ whose low-richness scatter and contamination tail reflect percolation and projection systematics.
- **Multiwavelength Calibration** (`concepts/multiwavelength-calibration`, candidate) — Use of X-ray and SZ observables to diagnose mis-percolation, centering failures, and low-mass optical contaminants ([Multiwavelength Calibration Calibrates redMaPPer](../relationships/multiwavelength-calibration-calibrates-redmapper.md), [DES Y1 vs SPT-SZ](../relationships/des-y1-vs-spt-sz.md)).
- **eROMaPPer** (`entities/erompper`, candidate) and **redMaPPer cluster finder** (`entities/redmapper`, candidate) — Red-sequence matched-filter cluster finders sharing probabilistic percolation architecture (**eROMaPPer Extends redMaPPer**).

## Source History
- [rykoff-2016](../sources/rykoff-2016.md) — Presented **redMaPPer cluster finder** (`entities/redmapper`, candidate) v6.3 with $10\sigma$ local depth maps and updated randoms on DES SV and SDSS DR8.
- [zu-2017](../sources/zu-2017.md) — Showed that global background modeling causes low-$p_m$ line-of-sight contamination in crowded regions and resolved SDSS assembly-bias excess with $p^{\mathrm{crit}}_{\mathrm{mem}} = 0.80$.
- [bellagamba-2018](../sources/bellagamba-2018.md) — Introduced **AMICO** (`entities/amico`, candidate) iterative probabilistic field-probability cleaning for deblending overlapping/aligned clusters without hard exclusion thresholds.
- [pereira-2018](../sources/pereira-2018.md) — Implemented a Voronoi Tessellation defragmentation algorithm removing $\sim 16\%$ split candidates in SDSS Stripe 82.
- [hollowood-2019](../sources/hollowood-2019.md) — Diagnosed mispercolated halos and chip-edge masking failures in SDSS DR8 redMaPPer using Chandra MATCha follow-up.
- [zhang-2019](../sources/zhang-2019.md) — Calibrated redMaPPer miscentering and off-center richness underestimation in SDSS DR8 and DES Y1 using Chandra and XMM-Newton.
- [abbott-2020](../sources/abbott-2020.md) — Reported DES-Y1 redMaPPer cosmology tension with *Planck* and linked it post-unblinding to $\approx 10\text{--}25\%$ selection boosts in Buzzard mocks.
- [sunayama-2020](../sources/sunayama-2020.md) — Used a cylindrical percolation finder ($d_{\rm cyl}^{\max} = 60~h^{-1}\mathrm{Mpc}$) on $N$-body mocks to reveal $\sim 20\%$ lensing and $\sim 40\%$ clustering 2-halo boosts from filament alignment.
- [grandis-2021a](../sources/grandis-2021a.md) — Identified percolation, masking, miscentering, and projection as coupled systematics and detected low-mass DES-Y1 contaminants via SPT-SZ cross-matching.
- [myles-2021a](../sources/myles-2021a.md) — Quantified spectroscopic projection fractions $f_{\mathrm{proj}}$ across $5 \leq \lambda \leq 140$ in SDSS DR8 redMaPPer.
- [wetzell-2022](../sources/wetzell-2022.md) — Identified high-velocity-dispersion projected outliers in DES-Y3 redMaPPer and noted mask-induced miscentering in Abell 209.
- [wu-2022](../sources/wu-2022.md) — Isolated selection bias from miscentering in Buzzard mocks, tracing it to correlated LSS and spurious members within $\pm 20\text{--}60~h^{-1}\mathrm{Mpc}$.
- [zeng-2023](../sources/zeng-2023.md) — Built Abacus Cosmos counts-in-cylinders percolation mocks ($\pm 30~h^{-1}\mathrm{Mpc}$), showing large-scale bias out to $\sim 100~h^{-1}\mathrm{Mpc}$.
- [fumagalli-2024](../sources/fumagalli-2024.md) — Applied SDSS DR8 redMaPPer ($\lambda \ge 20$, $99\%$ unambiguous halo mapping) to joint counts, lensing, and clustering cosmology.
- [kelly-2024](../sources/kelly-2024.md) — Calibrated DES-Y3 redMaPPer miscentering with Chandra/XMM-Newton and traced $\sim 40\%$ of miscentered cases to survey masking or nearby bright objects.
- [kluge-2024](../sources/kluge-2024.md) — Applied **eROMaPPer** (`entities/erompper`, candidate) to identify 12,000 eRASS1 X-ray clusters in DESI Legacy Surveys.
- [salcedo-2024](../sources/salcedo-2024.md) — Demonstrated that weighted counts-in-cylinders percolation forward modeling on AbacusSummit reconciles DES-Y1 clusters with *Planck*.
- [abbott-2025](../sources/abbott-2025.md) — Discarded $R < 2~h^{-1}\mathrm{Mpc}$ lensing in DES-Y3 `CL+3x2pt` to avoid small-scale optical selection/projection biases, achieving consistency with *Planck*.
- [cao-2025](../sources/cao-2025.md) — Quantified membership-weighted halo attribution ($\lambda_{\mathrm{h}} = \sum_i p_{\mathrm{mem},i}$) and clean-cluster fractions for redMaPPer in Cardinal mocks.
- [lee-2025](../sources/lee-2025.md) — Validated halo-mass-ranked counts-in-cylinders percolation on Uchuu mocks against SDSS $\mathcal{P}(z)$ and $\lambda(z)$, favoring a $q_{\rm proj} \approx 180~h^{-1}\mathrm{Mpc}$ quadratic kernel.
- [salcedo-2025](../sources/salcedo-2025.md) — Extended DES-Y1 cosmology down to $\lambda \geq 10$ using cosmology-dependent counts-in-cylinders percolation on 53 AbacusSummit realizations.
- [costanzi-2026](../sources/costanzi-2026.md) — Formulated a free-parameter-free analytical model for the lensing bias generated by projection boosts $\Delta^{\rm prj} = \lambda^{\rm ob} - \lambda^{\rm tr}$.
- [giles-2026](../sources/giles-2026.md) — Audited 57 DES-Y3 redMaPPer clusters in high-exposure eRASS1 data, identifying one corrected mis-percolation pair (`RMID 596/591`) and one line-of-sight projection.

[^abbott-2020]: Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing. Abbott, T. M. C. 2020.
[^abbott-2025]: Dark energy survey year 3 results: Cosmological constraints from cluster abundances, weak lensing, and galaxy clustering. Abbott, T. M. C. 2025.
[^bellagamba-2018]: AMICO: optimized detection of galaxy clusters in photometric surveys. Bellagamba, Fabio. 2018.
[^cao-2025]: Association between optically identified galaxy clusters and the underlying dark matter halos. Cao, Shulei. 2025.
[^costanzi-2026]: Forward analytical model for the optical selection bias on galaxy cluster lensing profiles. Costanzi, M. 2026.
[^fumagalli-2024]: Cosmological constraints from the abundance, weak lensing, and clustering of galaxy clusters: Application to the SDSS. Fumagalli, A. 2024.
[^giles-2026]: A census of Dark Energy Survey Year 3 redMaPPer galaxy clusters in a high exposure eROSITA All Sky Survey region. Giles, P. A. 2026.
[^grandis-2021a]: Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters. Grandis, S. 2021.
[^hollowood-2019]: Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline. Hollowood, Devon L. 2019.
[^kelly-2024]: Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters. Kelly, P. M. 2024.
[^kluge-2024]: The SRG/eROSITA All-Sky Survey. Optical identification and properties of galaxy clusters and groups in the western galactic hemisphere. Kluge, M. 2024.
[^lee-2025]: Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters. Lee, Andy. 2025.
[^myles-2021a]: Spectroscopic quantification of projection effects in the SDSS redMaPPer galaxy cluster catalogue. Myles, J. 2021.
[^pereira-2018]: Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82. Pereira, Maria E. S. 2018.
[^rykoff-2016]: The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data. Rykoff, E. S. 2016.
[^salcedo-2024]: Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck. Salcedo, Andres N. 2024.
[^salcedo-2025]: Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling. Salcedo, Andres N. 2025.
[^saro-2015]: Constraints on the richness-mass relation and the optical-SZE positional offset distribution for SZE-selected clusters. Saro, A. 2015.
[^sunayama-2020]: The impact of projection effects on cluster observables: stacked lensing and projected clustering. Sunayama, Tomomi. 2020.
[^werner-2023]: S-PLUS DR1 galaxy clusters and groups catalogue using PzWav. Werner, S. V. 2023.
[^wetzell-2022]: Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue. Wetzell, V. 2022.
[^wu-2022]: Optical selection bias and projection effects in stacked galaxy cluster weak lensing. Wu, Hao-Yi. 2022.
[^zeng-2023]: Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations. Zeng, Chenxiao. 2023.
[^zhang-2019]: Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues. Zhang, Y. 2019.
[^zu-2017]: On the level of cluster assembly bias in SDSS. Zu, Ying. 2017.
