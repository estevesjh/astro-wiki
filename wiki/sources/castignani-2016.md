---
type: Source
title: "A new method to assign galaxy cluster membership using photometric redshifts"
description: "Introduces a non-parametric Bayesian method using photometric redshifts, galaxy magnitudes, and cluster-centric distances to assign galaxy cluster membership probabilities and estimate richness across z = 0.05–2.58 and halo masses 10^{13.29–14.80} M_sun."
tags: ["cluster-cosmology", "photometric-redshifts", "cluster-membership", "author-selection"]
author_selection: true
aliases: ["2016A&A...595A.111C", "1606.08744"]
bibcode: "2016A&A...595A.111C"
arxiv: "1606.08744"
doi: "10.1051/0004-6361/201528009"
year: 2016
first_author: "Castignani, G."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:14:51Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016A&A...595A.111C"
sources:
  - id: "raw"
    resource: "../../raw/2016A&A...595A.111C"
    title: "A new method to assign galaxy cluster membership using photometric redshifts"
    author: "human:castignani"
    last_modified: "2016-01-01T00:00:00Z"
---

# Castignani (2016): A new method to assign galaxy cluster membership using photometric redshifts

## Summary
This paper presents a new strategy to assign galaxy group and cluster membership probabilities $P_{\rm mem}$ using photometric redshift information, galaxy magnitudes, and projected cluster-centric distances.[^raw] The method models the magnitude distributions of both cluster and field galaxies as well as the radial distribution of galaxies in clusters using a non-parametric formalism (without assuming specific functional models), while incorporating photometric redshift uncertainties through Bayesian inference.[^raw] Relative probabilities of occupying an optimal region in redshift–distance–magnitude parameter space are computed first and then rescaled into absolute probabilities $P_{\rm mem}$ such that $P_{\rm mem} \to 1$ for fiducial members with the highest relative probabilities in the limit of a very rich cluster.[^raw]

The authors validate the method on $1,208$ simulated galaxy clusters (each with at least 10 members brighter than $\sim 0.25\,L_\ast$ within $r_{200}$) drawn from a $20.4~\mathrm{deg}^2$ *Euclid* deep-field light-cone mock catalog generated with the GALFORM semi-analytical model on an N-body $\Lambda$CDM simulation ($\Omega_{\rm m} = 0.272$, $\Omega_\Lambda = 0.728$, $h = 0.704$).[^raw] The halo sample spans redshifts $z = 0.05$–$2.58$ (median $z = 1.00$) and virial masses $10^{13.29}$–$10^{14.80}~M_\odot$ (median $10^{13.87}~M_\odot$), with $1,332,513$ galaxies selected down to ${\sf H}_\ast(z_p) + 1.5$ from a catalog complete to ${\sf H} = 26$.[^raw] For a statistical photometric redshift accuracy $\sigma_0 = 0.03$, the method achieves high completeness and stable purity across mass and redshift, and provides unbiased richness estimates $\lambda = \sum P_{\rm mem}$ suitable for mass–observable calibration and cluster cosmology.[^raw]

## Key Claims & Measurements
- **Baseline purity and completeness:** For galaxies brighter than $0.25\,L_\ast$ within $r_{200}$ and $\sigma((z_s - z_p)/(1 + z_s)) = 0.03$, median purity and completeness are $(55^{+17}_{-15})\%$ and $(95^{+5}_{-10})\%$, respectively, with consistent mean values $\overline{\mathsf{p}} = 56\%$ and $\overline{\mathsf{c}} = 93\%$ (sub-percent uncertainties).[^raw]
- **Sample statistics:** Membership probabilities are assigned to $22,906$ galaxies across $1,208$ halos, of which $2,236$ ($9.8\%$) are true cluster members identified from the simulation halo merger history.[^raw]
- **Trends with galaxy and halo properties:** Mean purity and completeness vary by only a few percent across halo mass, richness, and cluster redshift accuracy, with the largest purity drops ($\Delta \mathsf{p} \simeq 20\%$ at most) occurring for distant halos ($z \gtrsim 1.5$), faint galaxies ($\sim 0.25\,L_\ast$), and cluster outskirts ($\sim r_{200}$).[^raw] Restricting to the $27$ clusters with true richness $N_{\rm true} \ge 40$ increases purity by $\Delta \mathsf{p} \gtrsim 10\%$.[^raw]
- **Absolute probability calibration:** Comparing $P_{\rm mem}$ against the true member fraction $f_{\rm true}$ yields $\langle f_{\rm true} - P_{\rm mem} \rangle = (-4.1 \pm 5.6)\%$ ($\chi^2/{\rm d.o.f.} = 24.5/10 = 2.5$); removing correlated structures ($\gtrsim 10^{13}~M_\odot$) from cluster and background fields removes the bias ($\langle f_{\rm true} - P_{\rm mem} \rangle = (-0.87 \pm 9.1)\%$) at the cost of higher shot noise ($\chi^2/{\rm d.o.f.} = 47.8/10$).[^raw]
- **Unbiased richness estimation:** Across the full sample, $\log(\sum P_{\rm mem} / N_{\rm true}) = -0.0051 \pm 0.15$ (whereas thresholding at $P_{\rm mem} > P_{\rm thr} = 20\%$ gives $\langle \log(N_{\rm estimated}/N_{\rm true}) \rangle \approx 0.19$–$0.33$ across redshift bins).[^raw]
- **Richness–mass scatter:** The rms dispersion of $\log(M_{\rm halo} / \sum P_{\rm mem})$ is $0.20$~dex across all halos and decreases to $0.10$~dex for massive halos $\ge 10^{14.5}~M_\odot$ (Table 2 reports $\sigma(\log(M_{\rm halo}/\sum P_{\rm mem})) = 0.10$ for $10^{14.5}$–$10^{14.8}~M_\odot$).[^raw]

## Key Equations & Formalism
- **Photometric redshift error model:** Simulated photometric redshifts $z_p$ are drawn from a Gaussian centered at the spectroscopic redshift $z_s$ with standard deviation:
  $$\sigma(z_s) = \sigma_0(1 + z_s)$$
  where $\sigma_0 \in \{0.02, 0.03, 0.05\}$ (with $\sigma_0 = 0.03$ as the fiducial case) and $\Delta z = z_p - z_s$.[^raw]
- **Luminosity-cut selection:** Galaxies are selected brighter than the apparent ${\sf H}$-band threshold:
  $${\sf H} < {\sf H}_\ast(z_p) + 1.5$$
  where ${\sf H}_\ast(z)$ is the apparent ${\sf H}$-band magnitude of an $L_\ast$ elliptical galaxy at redshift $z$, corresponding to a luminosity threshold of $\sim 0.25\,L_\ast$.[^raw]
- **Probability-summed vs. thresholded richness estimators:**
  $$\lambda_1 = N_{\rm estimated} \quad (P_{\rm mem} > P_{\rm thr} = 20\%), \qquad \lambda_2 = \lambda = \sum P_{\rm mem}$$
  where $P_{\rm mem}$ is the rescaled absolute cluster membership probability.[^raw]
- **Richness–mass scatter scaling:** The total scatter between halo mass and summed membership richness approximately scales with the intrinsic halo occupation distribution scatter as:
  $$\sigma\!\left(\log\!\left(\frac{M_{\rm halo}}{\sum P_{\rm mem}}\right)\right) \simeq \sqrt{2}\,\sigma\!\left(\log\!\left(\frac{M_{\rm halo}}{N_{\rm true}}\right)\right)$$
  where $N_{\rm true}$ is the true halo occupation number above the luminosity cut.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P_{\rm mem}$ | Absolute galaxy cluster membership probability | dimensionless, $[0, 1]$ |
| $P_{\rm thr}$ | Membership probability threshold for $N_{\rm estimated}$ | dimensionless ($20\%$) |
| $z_s$ | Spectroscopic (observed mock) redshift | dimensionless |
| $z_p$ | Photometric redshift | dimensionless |
| $\sigma_0$ | Fractional photometric redshift scatter $\sigma((z_s-z_p)/(1+z_s))$ | dimensionless ($0.02, 0.03, 0.05$) |
| ${\sf H}_\ast(z)$ | Apparent ${\sf H}$-band magnitude of an $L_\ast$ galaxy at $z$ | AB mag |
| $r_{200}$ | Virial radius enclosing 200 times the critical density | physical/comoving length |
| $M_{\rm halo}$ | Simulated halo virial mass | $M_\odot$ |
| $N_{\rm true}$ | True cluster richness (members $>0.25\,L_\ast$ within $r_{200}$) | dimensionless |
| $\lambda, \sum P_{\rm mem}$ | Probability-summed cluster richness estimator ($\lambda_2$) | dimensionless |
| $N_{\rm estimated}$ | Thresholded cluster richness estimator ($\lambda_1$, $P_{\rm mem} > 20\%$) | dimensionless |
| $\overline{\mathsf{p}}, \overline{\mathsf{c}}$ | Mean purity and completeness of membership assignments | dimensionless (percent) |
| $f_{\rm true}$ | Fraction of true members among galaxies at a given $P_{\rm mem}$ | dimensionless |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — $20.4~\mathrm{deg}^2$ simulated *Euclid* deep-field light-cone mock catalog (`Euclid_v1_LC_DEEP_Gonzalez2014a`) complete to ${\sf H} = 26$, used to test the membership algorithm across $z = 0.05$–$2.58$.[^raw]
- **GALFORM** (`entities/galform`, candidate) — Semi-analytical galaxy formation model (Gonzalez-Perez et al. 2014) populating N-body merger trees with galaxies, star formation histories, and photometry.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Cited as a target wide-field optical survey (`ugriz` bands in mock) and spectroscopic comparison baseline.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Cited as an ongoing optical photometric survey (`grizy` bands in mock) where the method can be applied.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Cited as a forthcoming wide-field photometric survey for future application.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — Primary target mission and source of the simulated deep-field galaxy mock catalog.
- **GALFORM** (`entities/galform`, candidate) — Semi-analytical model used to generate the simulated galaxy catalog.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Present optical survey context and `ugriz` filter set.
- [Dark Energy Survey (DES)](../entities/des.md) — Ongoing optical survey context and `grizy` filter set.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Forthcoming optical survey context.
- [CFHTLS](../entities/cfhtls.md) — Mentioned as a present wide-field photometric survey for potential application.
- [Pan-STARRS](../entities/pan-starrs.md) — Mentioned as a present wide-field photometric survey for potential application.
- [Planck Collaboration / CMB](../entities/planck.md) — Cited in the context of cluster count cosmology.
- [BOSS](../entities/boss.md), [GAMA](../entities/gama.md), **VIPERS** (`entities/vipers`, candidate), [COSMOS](../entities/cosmos.md), **UltraVISTA** (`entities/ultravista`, candidate) — Cited in discussion of spectroscopic coverage ($\sim 1\%$ of photometric datasets) and near-IR photometric redshift calibration.

## Concepts Covered
- **Cluster Membership Probability** (`concepts/cluster-membership-probability`, candidate) — Core subject: non-parametric Bayesian assignment of $P_{\rm mem}$ using $z_p$, magnitude, and projected radius.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Primary observable driving membership separation and line-of-sight uncertainty modeling.
- [Cluster Richness](../concepts/cluster-richness.md) — Derives $\lambda = \sum P_{\rm mem}$ and compares against $N_{\rm true}$ and thresholded $N_{\rm estimated}$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Evaluates $\sigma(\log(M_{\rm halo}/\sum P_{\rm mem}))$ across mass ($10^{13.3}$–$10^{14.8}~M_\odot$) and redshift ($0 < z < 2.5$).
- [Projection Effects](../concepts/projection-effects.md) — Investigates contamination from foreground/background field galaxies and correlated structures ($\gtrsim 10^{13}~M_\odot$) along the line of sight.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Motivation for using richness estimates to constrain $dn/dM$ and cosmological parameters.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Context for differential cluster counts and mass-observable scaling relations.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Potential use of richness estimates to calibrate weak lensing, SZ, and X-ray cluster masses.
- **Red Sequence** (`concepts/red-sequence`, candidate) — Discussed as a cluster galaxy population feature whose evolution at $z \gtrsim 1$–$1.4$ motivates a redshift-agnostic ${\sf H}$-band selection.

## Limitations & Caveats
- **Idealized photometric redshifts:** Simulated $z_p$ values are drawn from a single Gaussian $\sigma_0(1+z_s)$ without magnitude-dependent scatter, photometric redshift bias, or catastrophic failures.[^raw]
- **Clean catalog assumptions:** The mock catalog excludes stars, quasars, and photometric magnitude uncertainties, all of which degrade real-world $z_p$ accuracy.[^raw]
- **Known cluster centers and redshifts:** Tests assume accurate estimates of cluster center coordinates (re-estimated as the member barycenter) and cluster redshifts; sensitivity to larger center/redshift uncertainties is deferred to future work.[^raw]
- **Requirement on $z_p$ accuracy:** Reliable membership assignments require $\sigma((z_s - z_p)/(1 + z_s)) \lesssim 0.05$.[^raw]
- **Outskirt and high-$z$ purity degradation:** Purity drops by up to $\Delta \mathsf{p} \simeq 20\%$ for galaxies at cluster outskirts ($\sim r_{200}$), faint luminosities ($\sim 0.25\,L_\ast$), and high redshifts ($z \gtrsim 1.5$), due to increased field contamination.[^raw]

## Key Figures
- `Pmem_histo.png` — Distribution of assigned membership probabilities $P_{\rm mem}$.[^raw]
- `Fraction_of_Members_no_r_cut.png` — Comparison of $P_{\rm mem}$ against true member fraction $f_{\rm true}$ without a radial cut.[^raw]
- `Fraction_of_Members_r_in.png` — Comparison of $P_{\rm mem}$ against $f_{\rm true}$ in the inner cluster region.[^raw]
- `Fraction_of_Members_r_out.png` — Comparison of $P_{\rm mem}$ against $f_{\rm true}$ in the outer cluster region ($\sim r_{200}$).[^raw]
- `Fraction_of_members_1.png`, `Fraction_of_members_2.png`, `Fraction_of_members_3.png`, `Fraction_of_members_4.png` — Membership fraction diagnostic comparisons across subsamples or alternative probability definitions.[^raw]
- `cp_curve_no_galaxy_removed.png` — Completeness versus purity curve with no correlated structures removed.[^raw]
- `cp_vs_mag.png` — Completeness and purity as a function of galaxy magnitude.[^raw]
- `cp_vs_mass.png` — Completeness and purity as a function of halo mass.[^raw]
- `cp_vs_radius.png` — Completeness and purity as a function of projected cluster-centric radius.[^raw]
- `cp_vs_redshift.png` — Completeness and purity as a function of cluster redshift.[^raw]
- `cp_vs_richness.png` — Completeness and purity as a function of cluster richness.[^raw]
- `Ntrue_vs_Nobs.png` — Comparison between true richness $N_{\rm true}$ and estimated richness ($\sum P_{\rm mem}$ / $N_{\rm estimated}$).[^raw]

[^raw]: Castignani, G. (2016). "A new method to assign galaxy cluster membership using photometric redshifts." 2016A&A...595A.111C.
