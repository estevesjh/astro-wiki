---
type: Source
title: "The Galaxy Content of SDSS Clusters and Groups"
description: "Statistical background-subtraction measurement of satellite luminosity functions, red fractions, and BCG luminosities in SDSS MaxBCG clusters and groups over 0.1 <= z <= 0.3."
tags: ["galaxy-clusters", "galaxy-evolution", "sdss"]
aliases: ["2009ApJ...699.1333H", "0710.3780"]
bibcode: "2009ApJ...699.1333H"
arxiv: "0710.3780"
doi: "10.1088/0004-637X/699/2/1333"
year: 2009
first_author: "Hansen, Sarah M."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:10Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009ApJ...699.1333H"
sources:
  - id: "raw"
    resource: "../../raw/2009ApJ...699.1333H"
    title: "The Galaxy Content of SDSS Clusters and Groups"
    author: "human:hansen"
    last_modified: "2009-01-01T00:00:00Z"
---

# Hansen (2009): The Galaxy Content of SDSS Clusters and Groups

## Summary

Hansen et al. (2009) use imaging data from the Sloan Digital Sky Survey (SDSS) Data Release 4 and the MaxBCG cluster catalog to characterize the galaxy populations of groups and clusters over $0.1 \le z \le 0.3$. By cross-correlating cluster centers with a volume- and magnitude-limited photometric galaxy sample ($L > 10^{9.5}\,h^{-2}\,L_{\odot}$ in the $i$ band K-corrected to $z = 0.25$) and applying statistical background subtraction, the authors measure mean satellite luminosity functions, satellite red fractions, and Brightest Cluster Galaxy (BCG) properties across bins of richness ($N_{200} \ge 3$), cluster-centric radius, and redshift.[^raw]

For clusters with masses above $3 \times 10^{13}\,M_{\odot}$ within $R_{200}$, the luminosity functions of both red and blue satellites depend only weakly on richness, and the overall satellite luminosity function shape is independent of cluster-centric distance for magnitudes brighter than $M_i = -19$. In contrast, the satellite red fraction ($f_{\mathrm{red}}$) depends on cluster-centric radius, galaxy luminosity, and cluster mass, and increases by $\sim 5\%$ between $z = 0.28$ and $z = 0.2$ independent of richness—supporting strangulation-like quenching over dynamical timescales rather than ram-pressure stripping or harassment as the dominant transformation mechanism.[^raw]

The authors also find that BCG luminosity ($L_{\mathrm{BCG}}$) is tightly correlated with cluster richness and halo mass ($L_{\mathrm{BCG}} \sim M_{200}^{0.3}$), exhibiting a Gaussian distribution at fixed richness with scatter $\sigma_{\log L} \sim 0.17$ for massive clusters. In richer systems, BCGs contribute a smaller fraction of the total cluster light ($L_{\mathrm{BCG}}/L_{200}$) while becoming brighter relative to typical satellite galaxies ($L_{\mathrm{BCG}}/L_*^{\mathrm{sat}}$), consistent with continued central assembly via mergers.[^raw]

## Key Claims & Measurements

- Within $R_{200}$ of clusters with mass above $3 \times 10^{13}\,M_{\odot}$, the luminosity functions of both red and blue satellites depend only weakly on cluster richness.[^raw]
- The shape of the satellite luminosity function does not depend on cluster-centric distance for galaxies brighter than $M_i = -19$.[^raw]
- The satellite red fraction ($f_{\mathrm{red}}$) depends on cluster-centric distance, galaxy luminosity, and cluster mass, and increases by $\sim 5\%$ between $z = 0.28$ and $z = 0.2$ independent of richness.[^raw]
- At fixed $N_{200}$, $f_{\mathrm{red}}$ is essentially independent of galaxy luminosity for galaxies brighter than $L_*$, and the radial trend in $f_{\mathrm{red}}$ is not more pronounced in high-$N_{200}$ systems.[^raw]
- BCG luminosity scales with cluster mass as $L_{\mathrm{BCG}} \sim M_{200}^{0.3}$ and follows a Gaussian distribution at fixed richness with scatter $\sigma_{\log L} \sim 0.17$ for massive clusters.[^raw]
- In richer systems, BCGs contribute a smaller fraction of the total cluster luminosity ($L_{\mathrm{BCG}}/L_{200}$), but are brighter compared to typical satellite galaxies ($L_{\mathrm{BCG}}/L_*^{\mathrm{sat}}$).[^raw]
- The photometric galaxy catalog uses a Bayesian star-galaxy separation probability threshold of $\mathrm{prob} > 0.8$ and is volume- and magnitude-limited for $z \le 0.3$ down to an $i$-band luminosity of $10^{9.5}\,h^{-2}\,L_{\odot}$ (K-corrected to $z = 0.25$), corresponding to $i < 21.3$ at $z = 0.3$ with color cuts $g - r < 2$ and $^{0.25}(r - i) < 1$.[^raw]
- The MaxBCG cluster catalog has photometric redshift scatter $\Delta z \lesssim 0.02$ across the full richness and redshift range ($N_{200} \ge 3$, $0.1 \le z \le 0.3$), and $\Delta z \sim 0.015$ for $N_{200} \ge 10$.[^raw]

## Key Equations & Formalism

- BCG luminosity scaling with cluster mass $M_{200}$:
  $$L_{\mathrm{BCG}} \propto M_{200}^{0.3}$$
  where $L_{\mathrm{BCG}}$ is the $i$-band BCG luminosity and $M_{200}$ is the cluster mass calibrated from weak-lensing measurements of the MaxBCG mass-richness relation, with Gaussian scatter $\sigma_{\log L} \sim 0.17$ at fixed richness for massive clusters.[^raw]

- Volume- and magnitude-limited galaxy sample threshold (K-corrected to $z = 0.25$):
  $$L_i > 10^{9.5}\,h^{-2}\,L_{\odot} \quad (i < 21.3 \text{ at } z = 0.3)$$
  with model-magnitude color limits $g - r < 2$ and $^{0.25}(r - i) < 1$.[^raw]

- MaxBCG cluster richness definition:
  $$N_{200} = N_{\mathrm{red}}(L > 0.4\,L_*)$$
  where $N_{200}$ counts red-sequence galaxies brighter than $0.4\,L_*$ within an aperture scaling with $R_{200}$, whereas $L_{200}$ in this work denotes the total excess $i$-band luminosity from galaxies of all colors above the luminosity threshold within measured $R_{200}$.[^raw]

- Assumed flat $\Lambda$CDM background cosmology:
  $$H_0 = 100\,h\;\mathrm{km\,s^{-1}\,Mpc^{-1}}, \quad h = 0.7, \quad \Omega_m = 0.3$$
  used where required for distance computations.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift | dimensionless ($0.1 \le z \le 0.3$) |
| $N_{200}$ | MaxBCG cluster richness (red-sequence galaxies with $L > 0.4\,L_*$ in aperture) | dimensionless ($N_{200} \ge 3$) |
| $L_{200}$ | Total excess $i$-band luminosity of all-color galaxies within measured $R_{200}$ | $h^{-2}\,L_{\odot}$ |
| $R_{200}$ | Cluster radius enclosing mean overdensity 200 times critical/mean density | $\mathrm{Mpc}$ (projected) |
| $R$, $r$ | Projected (2D) and deprojected (3D) cluster-centric radius | $\mathrm{Mpc}$ |
| $M_{200}$ | Cluster mass within $R_{200}$ | $M_{\odot}$ |
| $L_{\mathrm{BCG}}$ | Brightest Cluster Galaxy $i$-band luminosity | $h^{-2}\,L_{\odot}$ |
| $\sigma_{\log L}$ | Scatter in $\log L_{\mathrm{BCG}}$ at fixed richness | dex |
| $L_*$, $L_*^{\mathrm{sat}}$ | Characteristic galaxy / satellite luminosity | $h^{-2}\,L_{\odot}$ |
| $M_i$ | Absolute $i$-band magnitude | mag |
| $f_{\mathrm{red}}$ | Satellite red galaxy fraction | dimensionless |
| $H_0$, $h$, $\Omega_m$ | Hubble constant ($100\,h\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$), dimensionless Hubble parameter ($0.7$), matter density ($0.3$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$, dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Data Release 4 photometric imaging in $ugriz$ bands ($r < 22.5$), with Bayesian star-galaxy separation ($\mathrm{prob} > 0.8$).[^raw]
- [MaxBCG](../entities/maxbcg.md) — Cluster catalog ($N_{200} \ge 3$, $0.1 \le z \le 0.3$) providing BCG positions, richnesses, and photometric redshifts ($\Delta z \lesssim 0.02$).[^raw]
- Mock galaxy catalogs — Used to test and validate the statistical background-subtraction algorithm for recovering 3D cluster properties.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary photometric survey dataset (DR4) and earlier EDR/DR2 studies.[^raw]
- [MaxBCG](../entities/maxbcg.md) — Cluster-finding algorithm and catalog used to define the cluster sample.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Cited for previous cluster luminosity function and type-fraction studies.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Future multi-band imaging survey where the background-subtraction method is applicable.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future imaging survey where the photometric stacking method is applicable.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Future imaging survey where the photometric stacking method is applicable.[^raw]

## Concepts Covered

- [Cluster Richness](../concepts/cluster-richness.md) — Uses $N_{200}$ as a mass proxy and defines $L_{200}$ for all-color galaxies within $R_{200}$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Converts $N_{200}$ to $M_{200}$ using weak-lensing calibrations.[^raw]
- [Weak Lensing Mass Calibration](../concepts/weak-lensing-deltasigma.md) — External weak-lensing measurements provide the $M_{200}$–$N_{200}$ calibration.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Quantifies $L_{\mathrm{BCG}}$ scaling with $M_{200}$, scatter $\sigma_{\log L}$, and ratios to $L_{200}$ and $L_*^{\mathrm{sat}}$.[^raw]
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — Discussed in relation to BCG outer light profiles and satellite accretion.[^raw]
- [Galaxy Stellar Mass & Luminosity Function](../concepts/stellar-mass-function.md) — Measures red, blue, and total satellite conditional luminosity functions vs. richness and radius.[^raw]
- [Environmental and Satellite Galaxy Quenching](../concepts/galaxy-quenching.md) — Constrains quenching mechanisms and timescales via $f_{\mathrm{red}}(R, M, L, z)$.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Disfavored as dominant mechanism given luminosity-independent $f_{\mathrm{red}}$ above $L_*$ and weak richness dependence of radial trends.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Background context for environmental color/morphology bimodality.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Compared qualitatively against central/satellite luminosity trends.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — MaxBCG cluster photo-$z$ accuracy ($\Delta z \lesssim 0.02$).[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates understanding cluster selection and mass-observable relations.[^raw]

## Limitations & Caveats

- The MaxBCG selection function is less well quantified for low-richness systems with $N_{200} < 10$, which may be less complete and pure and could bias the observed LF shape and $f_{\mathrm{red}}$ drop-off at low richness.[^raw]
- MaxBCG places priors on observed $g-r$, $r-i$, and $i$-band magnitude when assigning BCG likelihoods, requiring assessment of whether priors constrain the resulting BCG population.[^raw]
- The cluster sample is restricted to $0.1 \le z \le 0.3$, serving primarily as a low-redshift baseline for higher-redshift surveys.[^raw]
- Statistical background subtraction recovers ensemble mean properties in bins rather than individual cluster memberships.[^raw]

## Key Figures

- `example_col_lum.eps` — Joint distribution of $g - r$ color and $^{0.25}i$-band luminosity density as a function of projected separation from cluster centers for $12 \le N_{200} \le 17$.[^raw]
- `bcgcontrib_ngals.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `bcglum_ngals.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `bkgtest_new.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `cm_inner.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `cm_outer.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `col_radial_incolor.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `example_lfs.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `example_usedarea.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `lf_radial_ngals.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `lfr200_colsplit.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `lstar_ngals_sig.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `r200_alsobecker.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `rfrac_r200_zbins.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]
- `rfrac_rad_mag_incolor.eps` — Figure in raw directory (caption not in provided excerpt).[^raw]

[^raw]: Hansen, Sarah M. (2009). "The Galaxy Content of SDSS Clusters and Groups." 2009ApJ...699.1333H.
