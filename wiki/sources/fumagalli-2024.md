---
type: Source
title: "Cosmological constraints from the abundance, weak lensing, and clustering of galaxy clusters: Application to the SDSS"
description: "Joint cosmological and scaling-relation analysis of SDSS DR8 redMaPPer clusters combining number counts, weak lensing masses, and the real-space 2-point correlation function to break the Omega_m-sigma_8 degeneracy."
tags: ["cluster-cosmology", "cluster-clustering", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["2024A&A...682A.148F", "2310.09146"]
bibcode: "2024A&A...682A.148F"
arxiv: "2310.09146"
doi: "10.1051/0004-6361/202348296"
year: 2024
first_author: "Fumagalli, A."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:21:40Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...682A.148F"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...682A.148F"
    title: "Cosmological constraints from the abundance, weak lensing, and clustering of galaxy clusters: Application to the SDSS"
    author: "human:fumagalli"
    last_modified: "2024-01-01T00:00:00Z"
---

# Fumagalli (2024): Cosmological constraints from the abundance, weak lensing, and clustering of galaxy clusters: Application to the SDSS

## Summary
This paper extends the cluster abundance and weak lensing mass analysis of Costanzi et al. (2019a) by incorporating the real-space 2-point correlation function of galaxy clusters to constrain cosmological parameters and the richness-mass scaling relation.[^raw] Using 6964 photometrically selected clusters ($\lambda \ge 20$, $z \in [0.1, 0.3]$) from the SDSS DR8 redMaPPer catalog, the authors evaluate all combinations of cluster number counts (NC), weak lensing mean masses ($\overline{M}_{\rm WL}$), and cluster clustering (CL) within a flat $\Lambda$CDM cosmology with massive neutrinos.[^raw]

The authors find no internal tension among the three observables and demonstrate that adding cluster clustering breaks the $\Omega_{\rm m}$–$\sigma_8$ degeneracy characteristic of cluster abundance studies.[^raw] Combining all three probes yields $\Omega_{\rm m} = 0.28 \pm 0.03$ and $\sigma_8 = 0.82 \pm 0.05$, representing 33% and 50% improvements over NC+$\overline{M}_{\rm WL}$ alone, alongside an independent constraint on the Hubble parameter $h = 0.64^{+0.03}_{-0.04}$.[^raw] The resulting cosmological and scaling-relation posteriors are consistent with other cluster surveys, DES-Y3 3x2pt, and Planck CMB constraints, while avoiding the low-mass slope tension seen in DES-Y1 NC+WL due to the smaller weak-lensing radial cut ($R \le 3\,h^{-1}\mathrm{Mpc}$) adopted in the SDSS mass calibration.[^raw]

## Key Claims & Measurements
- **Sample definition:** Analyzes 6964 SDSS DR8 redMaPPer clusters over $\sim 10\,000\,\deg^2$ with richness $\lambda \ge 20$ (ensuring 99% unambiguously map to individual dark matter halos) and photometric redshift $z \in [0.1, 0.3]$ (mean redshift $z = 0.22$, typical photo-$z$ uncertainty $\sigma_z / (1+z) \approx 0.01$).[^raw]
- **Data binning:** Number counts and weak lensing masses are measured in five richness bins $\lambda = \{20, 27.9, 37.6, 50.3, 69.3, 140\}$ and a single redshift bin $z_{\rm ob} \in [0.1, 0.3]$; clustering is measured without richness binning up to $130\,h^{-1}\mathrm{Mpc}$ to capture the BAO feature.[^raw]
- **Cosmological constraints (NC+$\overline{M}_{\rm WL}$+CL):** In flat $\Lambda$CDM with massive neutrinos, the three-probe combination yields $\Omega_{\rm m} = 0.28 \pm 0.03$ and $\sigma_8 = 0.82 \pm 0.05$, improving precision by 33% and 50%, respectively, compared to NC+$\overline{M}_{\rm WL}$.[^raw]
- **Hubble parameter constraint:** Including cluster clustering yields $h = 0.64^{+0.03}_{-0.04}$, whereas neutrino mass ($\Omega_\nu h^2 \in [0.0006, 0.01]$) remains prior-dominated across all probe combinations.[^raw]
- **Probe combinations without full counts:** Combining CL+$\overline{M}_{\rm WL}$ constrains $\Omega_{\rm m}$–$\sigma_8$ comparably to the three-probe fit despite weaker constraints on the richness-mass relation, aided by halo mass function information embedded in the cosmology-dependent clustering covariance matrix; conversely, NC+CL without $\overline{M}_{\rm WL}$ yields weak constraints on $\sigma_8$.[^raw]
- **External cosmological consistency:** The NC+$\overline{M}_{\rm WL}$+CL $\sigma_8$–$\Omega_{\rm m}$ contours agree within $1\sigma$ with SPT-SZ, eROSITA eFEDS, DES-Y1+SPT-SZ, and DES-Y1 NC+4x2pt ($0.45\sigma$ on $\Omega_{\rm m}$, $0.47\sigma$ on $\sigma_8$), while showing mild tensions with Planck ($\Omega_{\rm m}$ at $1.22\sigma$), DES-Y3 3x2pt ($1.35\sigma$ on $\Omega_{\rm m}$, $1.30\sigma$ on $\sigma_8$), and DES-Y1 NC+WL ($\Omega_{\rm m}$ at $2.21\sigma$).[^raw]
- **Scaling-relation comparison:** Evolved to $z=0.22$ and rescaled by $0.93$ for the SDSS–DES-Y1 richness offset, the SDSS richness-mass relation agrees with DES-Y1+SPT-SZ and DES-Y1 NC+4x2pt over $M \gtrsim 10^{13.5}\,h^{-1}M_\odot$, whereas DES-Y1 NC+WL exhibits a shallower slope at the $1\sigma$ level at low mass due to optical selection bias on scales $R > 3\,h^{-1}\mathrm{Mpc}$.[^raw]

## Key Equations & Formalism
- **Cluster number counts:**
  $$\langle N(\Delta \lambda_{\rm ob, i}, \Delta z_{\rm ob, j}) \rangle = \int_0^\infty \mathrm{d}z_{\rm tr} \, \Omega_{\rm mask}(z_{\rm tr})\,\frac{\mathrm{d}V}{\mathrm{d}z\,\mathrm{d}\Omega}(z_{\rm tr}) \, \langle n(z_{\rm tr}, \Delta \lambda_{\rm ob, i}) \rangle \int_{\Delta z_{\rm ob, j}} \mathrm{d}z_{\rm ob} \, P(z_{\rm ob} \mid z_{\rm tr}, \Delta \lambda_{\rm ob, i})$$
  where $\Omega_{\rm mask}(z_{\rm tr})$ is the redshift-dependent survey area, $\mathrm{d}V/\mathrm{d}z\,\mathrm{d}\Omega$ is the comoving volume element, $\langle n(z_{\rm tr}, \Delta \lambda_{\rm ob, i}) \rangle$ is the halo number density convolved with $P(\lambda_{\rm ob} \mid M, z_{\rm tr})$, and $P(z_{\rm ob} \mid z_{\rm tr}, \Delta \lambda_{\rm ob, i})$ is a Gaussian photometric redshift scatter kernel.[^raw]
- **Intrinsic richness-mass relation:**
  $$\langle \lambda_{\rm tr} \mid M \rangle = \left(\frac{M - M_{\rm min}}{M_1 - M_{\rm min}}\right)^\alpha, \qquad \sigma^2_{\ln \lambda_{\rm tr}} = \sigma_{\rm intr}^2 + \frac{\langle \lambda_{\rm tr} \mid M \rangle - 1}{\langle \lambda_{\rm tr} \mid M \rangle^2}$$
  modeled as a skew-normal distribution $P(\lambda_{\rm tr} \mid M, z_{\rm tr})$ with minimum central-galaxy halo mass $M_{\rm min}$, characteristic one-satellite mass $M_1$, slope $\alpha$, and intrinsic scatter $\sigma_{\rm intr}$ plus a Poisson term.[^raw]
- **Mean weak lensing cluster mass:**
  $$\overline{M}(\Delta \lambda_{\rm ob, i}, \Delta z_{\rm ob, j}) = \frac{\langle M^{\rm tot}(\Delta \lambda_{\rm ob, i}, \Delta z_{\rm ob, j}) \rangle}{\langle N(\Delta \lambda_{\rm ob, i}, \Delta z_{\rm ob, j}) \rangle}$$
  where $\langle M^{\rm tot} \rangle$ integrates $M \, (\mathrm{d}n/\mathrm{d}M) \, P(\lambda_{\rm ob} \mid M, z_{\rm tr})$ over mass, volume, and redshift scatter.[^raw]
- **Real-space 2-point correlation function and photo-$z$ damping:**
  $$\langle \xi(\Delta r_a, \Delta z_{\rm ob, j}) \rangle = \int \frac{\mathrm{d}k \, k^2}{2\pi^2} \left\langle \overline{b}\sqrt{P_{\rm m}(k)} \right\rangle_j^2 W_a(k), \qquad P_{\rm m}'(k) = P_{\rm m}(k)\,\frac{\sqrt{\pi}}{2k\sigma}\,\mathrm{erf}(k\sigma)$$
  where $\overline{b}(z_{\rm tr})$ is the effective halo bias above $\lambda_{\rm ob, th}$, $W_a(k)$ is the spherical shell window function, $\sigma = c\sigma_z / H(z)$ accounts for photometric redshift damping, and Alcock-Paczynski geometric distortions enter via $\xi(r) \to \xi(\alpha r)$ with $\alpha = (D_V/r_s)(r_s^{\rm fid}/D_V^{\rm fid})$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda_{\rm ob}, \lambda_{\rm tr}$ | Observed and intrinsic (true) optical cluster richness | dimensionless |
| $z_{\rm ob}, z_{\rm tr}$ | Observed (photometric) and true cluster redshift | dimensionless |
| $\Omega_{\rm m}$ | Present-day mean matter density parameter | dimensionless |
| $\sigma_8$ | RMS amplitude of matter fluctuations in $8\,h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $h$ | Dimensionless Hubble parameter ($H_0 = 100\,h\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | dimensionless |
| $M_{\rm min}$ | Minimum halo mass to form a central galaxy | $M_\odot\,h^{-1}$ |
| $M_1$ | Characteristic halo mass to acquire one satellite galaxy | $M_\odot\,h^{-1}$ |
| $\alpha$ | Power-law index of the intrinsic richness-mass relation | dimensionless |
| $\sigma_{\rm intr}$ | Intrinsic scatter of the richness-mass relation | dimensionless |
| $s, q$ | Slope and amplitude nuisance corrections to the halo mass function | dimensionless |
| $\overline{M}$ | Mean weak lensing cluster mass in a richness-redshift bin | $M_\odot\,h^{-1}$ |
| $\xi(\Delta r_a, \Delta z_{\rm ob, j})$ | Real-space cluster 2-point correlation function in separation bin $a$ and redshift bin $j$ | dimensionless |
| $\overline{b}(z_{\rm tr})$ | Effective linear halo bias for clusters above richness threshold $\lambda_{\rm ob, th}$ | dimensionless |
| $P_{\rm m}(k)$ | Matter power spectrum (damped to $P_{\rm m}'(k)$ by photo-$z$ errors) | $(h^{-1}\mathrm{Mpc})^3$ |

## Data, Mocks & Tools Used
- [SDSS](../entities/sdss.md) — SDSS DR8 photometric cluster catalog (6964 clusters) and weak lensing shear catalog ($\sim 39$ million galaxies over $\sim 9000\,\deg^2$).[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster-finding algorithm used to construct the SDSS DR8 catalog.[^raw]
- **1000 Mock Catalogs** (`entities/mock-catalogs`, candidate) — Used in Appendix A to verify that the cross-covariance between cluster number counts and cluster clustering is negligible for this survey.[^raw]

## Entities Mentioned
- [SDSS](../entities/sdss.md) — Primary dataset analyzed in this work (SDSS DR8).
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder producing the SDSS DR8 catalog and DES-Y1 comparison catalogs.
- [DES](../entities/des.md) / [DES Year 1](../entities/des-y1.md) / [DES Year 3](../entities/des-y3.md) — External cluster and 3x2pt cosmological and scaling-relation benchmarks.
- [Planck](../entities/planck.md) — CMB TT,TE,EE+lowE with free $m_\nu$ cosmological constraints compared in the $\sigma_8$–$\Omega_{\rm m}$ plane.
- [SPT-SZ](../entities/spt-sz.md) — SZ-selected cluster abundance and follow-up constraints compared directly and in combination with DES-Y1.
- [SRG/eROSITA](../entities/erosita.md) — eFEDS X-ray cluster survey cosmological constraints used in external comparisons.
- [HSC Year 3](../entities/hsc-y3.md) — Weak lensing shape catalog used in the compared SDSS+HSC (Sunayama et al. 2023) and eFEDS analyses.
- [Rubin Observatory / LSST](../entities/rubin-lsst.md) — Cited as a forthcoming wide-field survey expected to improve cluster clustering precision.
- [Euclid](../entities/euclid.md) — Cited for analytical covariance/HMF validation and as a forthcoming survey for cluster clustering.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Joint inference of $\Omega_{\rm m}$, $\sigma_8$, and $h$ from abundance, weak lensing masses, and clustering.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used for cluster selection ($\lambda \ge 20$) and binning.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Skew-normal $P(\lambda_{\rm tr} \mid M, z_{\rm tr})$ convolved with Gaussian, exponential, and uniform observational scatter.
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Stacked tangential shear profiles ($0.3$–$3\,h^{-1}\mathrm{Mpc}$) providing mean NFW cluster mass estimates.
- [Halo Mass Function](../concepts/halo-mass-function.md) — $\mathrm{d}n/\mathrm{d}M$ with Gaussian-prior slope ($s$) and amplitude ($q$) corrections.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Identified as the systematic driving the DES-Y1 NC+WL low-mass slope tension at $R > 3\,h^{-1}\mathrm{Mpc}$.
- [Projection Effects](../concepts/projection-effects.md) — Modeled as an exponential component in $P(\lambda_{\rm ob} \mid \lambda_{\rm tr}, z_{\rm tr})$ and included in weak lensing mass uncertainties.
- [Percolation](../concepts/percolation.md) — Modeled as a uniform component in $P(\lambda_{\rm ob} \mid \lambda_{\rm tr}, z_{\rm tr})$ from redMaPPer masking.
- [Miscentering](../concepts/miscentering.md) — Accounted for in the analytical number-counts covariance and weak lensing mass error budget.
- [S8 Tension](../concepts/s8-tension.md) — Comparison of SDSS $\sigma_8$–$\Omega_{\rm m}$ constraints against Planck CMB and DES-Y3 3x2pt.
- **Cluster Clustering (2PCF)** (`concepts/cluster-clustering`, candidate) — Real-space 2-point correlation function $\xi(r)$ up to $130\,h^{-1}\mathrm{Mpc}$ including BAO and photo-$z$ damping.

## Limitations & Caveats
- Limited sample size and narrow redshift coverage ($z \in [0.1, 0.3]$) prevent binning the clustering measurement by richness and restrict stand-alone clustering constraining power.[^raw]
- Massive neutrino density ($\Omega_\nu h^2$) is not constrained beyond its uniform prior $[0.0006, 0.01]$ in any probe combination.[^raw]
- The real-space 2-point correlation function model omits redshift-space distortions and Infrared Resummation, assuming photometric redshift damping ($\sigma_z / (1+z) \approx 0.01$) is the dominant smoothing effect at current statistical precision.[^raw]
- The joint likelihood assumes the three observables (NC, $\overline{M}_{\rm WL}$, CL) are mutually independent and uses a fixed-cosmology covariance for weak lensing log-masses rather than modeling stacked shear profiles directly.[^raw]

## Key Figures
- `results_comparison_2panels_new.png` — Two-panel comparison of the SDSS NC+$\overline{M}_{\rm WL}$+CL $\sigma_8$–$\Omega_{\rm m}$ contours against external probes (SPT-SZ, eROSITA eFEDS, DES-Y3 3x2pt, Planck, and DES-Y1 analyses).[^raw]
- `lob_M_relations_SDSS2pCF.pdf` — Comparison of the SDSS NC+$\overline{M}_{\rm WL}$+CL mean richness-mass relation against DES-Y1 relations evolved to $z=0.22$ and rescaled by $0.93$, with a lower-panel ratio plot.[^raw]
- `SDSS_scales_cl_all.png` — Effect of clustering separation scale cuts (including $r \in [20, 60]\,h^{-1}\mathrm{Mpc}$ vs. full range up to $130\,h^{-1}\mathrm{Mpc}$) on cosmological posteriors.[^raw]
- `SDSS_DES18_comparison.png` — Comparison of SDSS posteriors with the baseline Costanzi et al. (2019a) analysis.[^raw]
- `SDSS_hmf_MCL_comparison.png` — Comparison of halo mass function and clustering/lensing parameter constraints.[^raw]
- `SDSS_probes_comparison_new.png` — Posterior comparison across different combinations of NC, $\overline{M}_{\rm WL}$, and CL.[^raw]
- `bestfit_all.png` — Best-fit model predictions compared against the SDSS observables.[^raw]
- `corr_tot_SDSS.png` — Correlation matrix across the SDSS observables.[^raw]
- `cosmo_fix_cov_ax.png` — Impact of fixed versus cosmology-dependent covariance on parameter posteriors.[^raw]
- `post_h.png` — Posterior distribution for the Hubble parameter $h$.[^raw]

[^raw]: Fumagalli, A. (2024). "Cosmological constraints from the abundance, weak lensing, and clustering of galaxy clusters: Application to the SDSS." 2024A&A...682A.148F.
