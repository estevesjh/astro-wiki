---
type: Source
title: "The Observed Evolution of the Stellar Mass-Halo Mass Relation for Brightest Central Galaxies"
description: "Quantifies the redshift evolution of the cluster-scale stellar mass-halo mass relation for 2323 brightest central galaxies over 0.03 <= z <= 0.60 using SDSS and DES Y3 data, finding evolution driven by the magnitude gap M14 and late-time intracluster light growth."
tags: ["cluster-cosmology", "brightest-cluster-galaxies", "stellar-mass-halo-mass-relation"]
aliases: ["2022ApJ...928...28G", "2107.02197"]
bibcode: "2022ApJ...928...28G"
arxiv: "2107.02197"
doi: "10.48550/arXiv.2107.02197"
year: 2022
first_author: "Golden-Marx, Jesse B."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:11:29Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022ApJ...928...28G"
sources:
  - id: "raw"
    resource: "../../raw/2022ApJ...928...28G"
    title: "The Observed Evolution of the Stellar Mass - Halo Mass Relation for Brightest Central Galaxies"
    author: "human:golden-marx"
    last_modified: "2022-01-01T00:00:00Z"
---

# Golden-Marx (2022): The Observed Evolution of the Stellar Mass - Halo Mass Relation for Brightest Central Galaxies

## Summary

Golden-Marx et al. (2022) measure the redshift evolution of the cluster-scale stellar mass-halo mass (SMHM) relation for brightest central galaxies (BCGs) across $0.03 \le z \le 0.60$ using a combined sample of 2323 galaxy clusters ($\log_{10}(M_{\mathrm{halo}} / (M_\odot/h)) \ge 14.0$) from the Sloan Digital Sky Survey (SDSS DR12) C4 and redMaPPer catalogs and the Dark Energy Survey Year 3 (DESY3) redMaPPer catalog.[^raw] To tighten constraints on the SMHM parameters, the authors incorporate the $r$-band magnitude gap ($\mathrm{m}_{\mathrm{gap}}$) between the BCG and the fourth brightest cluster member within $0.5\,R_{200}$ (denoted M14) as a third linear stretch parameter ($\gamma$), which reduces the intrinsic scatter ($\sigma_{\mathrm{int}}$) at fixed halo mass.[^raw]

Using a hierarchical Bayesian MCMC model and parameterizing redshift evolution with a Pareto function, the authors detect statistically significant evolution in the SMHM slope ($\beta$), stretch ($\gamma$), and offset ($\alpha$) parameters, while finding no evolution in $\sigma_{\mathrm{int}}$.[^raw] Because the BCG stellar mass measured within a $50\,\mathrm{kpc}$ aperture does not grow over $0.03 \le z \le 0.60$ in the overlapping halo mass range ($14.4 < \log_{10}(M_{\mathrm{halo}} / (M_\odot/h)) < 14.7$), they conclude that the observed SMHM evolution is driven by changes in the $\mathrm{m}_{\mathrm{gap}}$ distribution—implying that late-time hierarchical mergers deposit stellar mass beyond $50\,\mathrm{kpc}$ into the surrounding intracluster light (ICL).[^raw] Comparison with the Illustris TNG300-1 cosmological hydrodynamic simulation reveals modest qualitative agreement in the stellar mass–$\mathrm{m}_{\mathrm{gap}}$ correlation, but the simulated clusters lack the observed redshift evolution in $\alpha$, $\beta$, and $\gamma$.[^raw]

## Key Claims & Measurements

- **Sample & Redshift Coverage:** Joint analysis of 2323 clusters and BCGs over $0.03 \le z \le 0.60$ ($\log_{10}(M_{\mathrm{halo}} / (M_\odot/h)) \ge 14.0$), combining fewer than 200 low-$z$ ($z < 0.1$) SDSS clusters with $\sim 1300$ high-$z$ DES clusters.[^raw]
- **Cross-Survey Consistency:** No systematic differences are detected in BCG stellar mass, $\mathrm{m}_{\mathrm{gap}}$, or cluster halo mass (inferred from richness $\lambda$) between the SDSS and DES datasets.[^raw]
- **Slope Evolution ($\beta$):** Negative redshift evolution in the SMHM slope is detected at $3.5\sigma$ significance, occurring predominantly over $0.0 < z < 0.15$ (confirming and extending the $0.03 < z < 0.30$ finding of a $\approx 0.20\,\mathrm{dex}$ or $40\%$ decrease in slope).[^raw]
- **Stretch Evolution ($\gamma$):** Negative redshift evolution in the stretch parameter $\gamma$ is detected at $4.0\sigma$ significance, corresponding to larger stratification between high- and low-$\mathrm{m}_{\mathrm{gap}}$ clusters at lower redshift.[^raw]
- **Offset Evolution ($\alpha$):** Positive redshift evolution in the offset parameter $\alpha$ is detected at $5.8\sigma$ significance.[^raw]
- **Constant Intrinsic Scatter ($\sigma_{\mathrm{int}}$):** No evolution is detected in the intrinsic scatter $\sigma_{\mathrm{int}}$ at fixed halo mass and $\mathrm{m}_{\mathrm{gap}}$ across $0.03 \le z \le 0.60$ (previously constrained to $< 0.1\,\mathrm{dex}$ in GM&M18).[^raw]
- **Absence of Inner BCG Growth ($< 50\,\mathrm{kpc}$):** In the overlapping halo mass regime $14.4 < \log_{10}(M_{\mathrm{halo}} / (M_\odot/h)) < 14.7$, the BCG stellar mass distribution within $50\,\mathrm{kpc}$ remains unchanged between low- and high-$z$ samples, consistent with a constant value of $\alpha + \gamma \times \mathrm{M14}$.[^raw]
- **ICL Growth Interpretation:** Because the $50\,\mathrm{kpc}$ BCG stellar mass does not grow while $\gamma$ and $\beta$ evolve, late-time hierarchical mergers with bright satellites must deposit stellar material beyond $50\,\mathrm{kpc}$ into the ICL.[^raw]
- **Illustris TNG300-1 Comparison:** TNG300-1 reproduces the existence of a stellar mass–$\mathrm{m}_{\mathrm{gap}}$ trend, but exhibits no redshift evolution in $\alpha$, $\beta$, or $\gamma$, and has larger $\mathrm{m}_{\mathrm{gap}}$ values than observations, suggesting earlier assembly and an over-efficient merger process that depletes fainter satellites.[^raw]

## Key Equations & Formalism

- **Cluster Halo Mass Threshold:** The analysis restricts the sample to galaxy clusters satisfying:
  $$\log_{10}\left(\frac{M_{\mathrm{halo}}}{M_\odot / h}\right) \ge 14.0$$
  where $M_{\mathrm{halo}}$ is the total cluster halo mass inferred from optical richness $\lambda$.[^raw]
- **Offset–Stretch Balance at Fixed Inner Stellar Mass:** Across the redshift range probed, the combination of offset and stretch parameters remains constant at fixed $50\,\mathrm{kpc}$ BCG stellar mass:
  $$\alpha + \gamma \times \mathrm{M14} \approx \mathrm{const.}$$
  where $\alpha$ is the SMHM offset, $\gamma$ is the stretch parameter, and $\mathrm{M14}$ is the $r$-band magnitude gap between the BCG and the 4th brightest cluster member within $0.5\,R_{200}$.[^raw]
- *(Note: Explicit displayed equations for the 3-parameter hierarchical Bayesian SMHM model and the Pareto redshift-evolution parameterization reside in Sections 3 of the full manuscript, which were truncated in the provided source excerpt.)*

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\mathrm{halo}}$ | Total cluster dark matter halo mass | $M_\odot / h$ ($\ge 10^{14.0}\,M_\odot/h$) |
| $z$ | Cluster redshift | dimensionless ($0.03 \le z \le 0.60$) |
| $\lambda$ | Cluster optical richness | dimensionless |
| $\mathrm{m}_{\mathrm{gap}}$ (M14) | $r$-band magnitude difference between BCG and 4th brightest member within $0.5\,R_{200}$ | mag |
| M12 | $r$-band magnitude difference between BCG and 2nd brightest member | mag |
| $R_{200}$ | Radius enclosing 200 times the critical density of the Universe | physical or comoving distance |
| $\alpha$ | Offset parameter of the 3-parameter SMHM relation | dex |
| $\beta$ | Slope parameter of the 3-parameter SMHM relation | dimensionless |
| $\gamma$ | Stretch parameter multiplying $\mathrm{m}_{\mathrm{gap}}$ in the SMHM relation | $\mathrm{dex\,mag^{-1}}$ |
| $\sigma_{\mathrm{int}}$ | Intrinsic scatter in BCG stellar mass at fixed $M_{\mathrm{halo}}$ and $\mathrm{m}_{\mathrm{gap}}$ | dex ($< 0.1\,\mathrm{dex}$) |
| $\mu_*$ | Sum of cluster member stellar masses weighted by membership probability | $M_\odot$ |
| $\Omega_M, \Omega_\Lambda, h$ | Flat $\Lambda$CDM cosmological parameters | $0.30, 0.70, 0.7$ (obs.); $0.3089, 0.6911, 0.6774$ (TNG300-1) |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — 5,000 $\mathrm{deg}^2$ optical-to-NIR imaging in $griz$ bands taken with [DECam](../entities/decam.md) on the Blanco 4-m telescope at CTIO, complete to $z \approx 0.6$.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR12 photometric survey with overlapping [BOSS](../entities/boss.md) spectroscopy covering 14,055 $\mathrm{deg}^2$, providing low-$z$ ($z < 0.1$) C4 and redMaPPer cluster catalogs.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder applied to both SDSS and DESY3 to identify clusters, BCGs, member galaxies, and richness $\lambda$.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — TNG300-1 cosmological hydrodynamic simulation used to test simulated SMHM parameters and their redshift evolution.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Primary high-redshift optical imaging survey.
- [DES Year 3](../entities/des-y3.md) — Specific DES data release analyzed.
- [DECam](../entities/decam.md) — 3 $\mathrm{deg}^2$ CCD camera on the Blanco 4-m telescope used for DES observations.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Low-redshift optical imaging and spectroscopic survey (DR12) and C4/redMaPPer catalogs.
- [BOSS](../entities/boss.md) — Spectroscopic survey overlapping SDSS DR12.
- [redMaPPer](../entities/redmapper.md) — Cluster-finding algorithm used on both SDSS and DESY3.
- [IllustrisTNG](../entities/illustristng.md) — Cosmological hydrodynamic simulation (TNG300-1) compared against observations.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Mentioned as a deeper survey with a smaller cluster sample than DES.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Mentioned for potential DES–ACT overlap extensions to $z = 1.0$.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Mentioned for potential DES–SPT overlap extensions to $z = 1.0$.

## Concepts Covered

- **Stellar Mass-Halo Mass (SMHM) Relation** (`concepts/stellar-mass-halo-mass-relation`, candidate) — Primary 3-parameter relation connecting BCG stellar mass, cluster halo mass, and $\mathrm{m}_{\mathrm{gap}}$ (M14).
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central elliptical galaxies whose $50\,\mathrm{kpc}$ stellar mass and hierarchical assembly are modeled.
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — Diffuse stellar envelope beyond $50\,\mathrm{kpc}$–$100\,\mathrm{kpc}$ inferred to host late-time BCG merger growth.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used to infer cluster halo mass $M_{\mathrm{halo}}$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Underlying link between richness $\lambda$ and halo mass used to construct homogeneous SDSS/DES halo masses.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Hierarchical Bayesian MCMC modeling used to constrain SMHM parameters and Pareto redshift evolution.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Physical process constrained by the intrinsic scatter $\sigma_{\mathrm{int}}$ of the SMHM relation.

## Limitations & Caveats

- BCG stellar masses in this analysis are measured within a $50\,\mathrm{kpc}$ aperture, which misses stellar mass deposited at larger radii ($> 50\,\mathrm{kpc}$–$100\,\mathrm{kpc}$) in the outer envelope and ICL.[^raw]
- The low-redshift ($z < 0.1$) SDSS sample contains fewer than 200 clusters compared to $\sim 1300$ high-$z$ DES clusters, limiting precision at the lowest redshifts where $\beta$ evolves most strongly ($0.0 < z < 0.15$).[^raw]
- Halo masses are inferred from optical richness $\lambda$ rather than direct weak-lensing or SZ/X-ray mass measurements.[^raw]
- Comparison with Illustris TNG300-1 uses a slightly different background cosmology ($\Omega_M = 0.3089, \Omega_\Lambda = 0.6911, h = 0.6774$) than the observational analysis ($\Omega_M = 0.30, \Omega_\Lambda = 0.70, h = 0.7$), and TNG300-1 exhibits larger $\mathrm{m}_{\mathrm{gap}}$ values and no parameter evolution.[^raw]

## Key Figures

- `DES_high_and_low_z_Scatter_stratification_1plot_Mar06.pdf` — Compares low-$z$ (bins 2–3, unfilled) and high-$z$ (bins 7–8, filled) SMHM distributions in the 10–20% and 80–90% $\mathrm{m}_{\mathrm{gap}}$ regimes with posterior model bands, illustrating steeper $\beta$, larger $\gamma$ stratification at low $z$, unchanged $\sigma_{\mathrm{int}}$, and non-evolving $50\,\mathrm{kpc}$ BCG stellar mass in the $14.4 < \log_{10}(M_{\mathrm{halo}}/(M_\odot/h)) < 14.7$ overlap.[^raw]
- `Alpha_Gamma_Contours_July1.pdf` — Posterior contours in the $\alpha$–$\gamma$ parameter plane.[^raw]
- `Alpha_evolution_DES_8bin_June3_Alpha_TNG.pdf` — Redshift evolution of the offset parameter $\alpha$ across 8 DES redshift bins compared with TNG300-1.[^raw]
- `Beta_evolution_DES_8bin_June3_Alpha_TNG.pdf` — Redshift evolution of the slope parameter $\beta$ across 8 DES redshift bins compared with TNG300-1.[^raw]
- `Gamma_evolution_DES_8bin_June3_Alpha_TNG.pdf` — Redshift evolution of the stretch parameter $\gamma$ across 8 DES redshift bins compared with TNG300-1.[^raw]
- `Sigma_evolution_DES_8bin_June3_alpha_TNG.pdf` — Redshift evolution of the intrinsic scatter $\sigma_{\mathrm{int}}$ across 8 DES redshift bins compared with TNG300-1.[^raw]
- `Bayesian_results_DES_RM_C4_Jan30_pareto_8bin_ALphaTG_2_3sig.pdf` — Hierarchical Bayesian Pareto evolution fits across the DES redMaPPer and SDSS C4/redMaPPer samples.[^raw]
- `SMHM_alldata_binned_all_50ADD_Jan26.pdf` — Binned SMHM relation across the full combined dataset.[^raw]
- `SDSS_DES_redshift_dist_Jan26.pdf` — Redshift distributions of the SDSS and DES cluster samples.[^raw]
- `SDSS_DES_radial_comp.pdf` — Radial aperture comparison between SDSS and DES BCG photometry.[^raw]
- `DES_lightprofile_Mar25.pdf` — DES BCG light profiles.[^raw]
- `DES_overlaid2.pdf` — Overlaid DES cluster/BCG imaging.[^raw]
- `SDSS_overlaidpdf.pdf` — Overlaid SDSS cluster/BCG imaging.[^raw]
- `Galaxies_Within_50Radius_TNG.pdf` — Galaxies within $50\,\mathrm{kpc}$ radius in Illustris TNG300-1.[^raw]
- `TNG300_50kpc_image32halo_Nov25_merged.pdf` — Illustris TNG300-1 $50\,\mathrm{kpc}$ aperture visualization for simulated halos.[^raw]

[^raw]: Golden-Marx, Jesse B. (2022). "The Observed Evolution of the Stellar Mass - Halo Mass Relation for Brightest Central Galaxies." 2022ApJ...928...28G.
