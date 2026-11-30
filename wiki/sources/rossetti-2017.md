---
type: Source
title: "The cool-core state of Planck SZ-selected clusters versus X-ray-selected samples: evidence for cool-core bias"
description: "Compares the X-ray concentration parameter distribution of Planck SZ-selected clusters with the X-ray-selected ME-MACS sample, demonstrating a significantly lower cool-core fraction in SZ-selected clusters driven largely by X-ray cool-core bias."
tags: ["cluster-cosmology", "intracluster-medium", "cool-core-bias"]
aliases: ["2017MNRAS.468.1917R", "1702.06961"]
bibcode: "2017MNRAS.468.1917R"
arxiv: "1702.06961"
doi: "10.48550/arXiv.1702.06961"
year: 2017
first_author: "Rossetti, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:07Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.468.1917R"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.468.1917R"
    title: "The cool-core state of Planck SZ-selected clusters versus X-ray-selected samples: evidence for cool-core bias"
    author: "human:rossetti"
    last_modified: "2017-01-01T00:00:00Z"
---

# Rossetti (2017): The cool-core state of Planck SZ-selected clusters versus X-ray-selected samples: evidence for cool-core bias

## Summary
This paper investigates the cool-core (CC) state of galaxy clusters detected via the Sunyaev-Zeldovich (SZ) effect in the cosmological subsample of the first [Planck Collaboration / CMB](../entities/planck.md) SZ catalogue (PSZ1-cosmo) and compares it against the X-ray-selected extended MACS sample (ME-MACS). Using [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) archival observations, the authors measure the X-ray surface brightness concentration parameter $c$ for 169 PSZ1-cosmo clusters and 104 ME-MACS clusters, classifying objects with $c > 0.075$ as cool-core and $c < 0.075$ as non-cool-core (NCC).[^raw]

The [Planck Collaboration / CMB](../entities/planck.md) sample exhibits a single-peaked, unimodal lognormal distribution of concentration parameters with a CC fraction of $29 \pm 4\%$, whereas ME-MACS shows a double-peaked distribution with a substantially higher CC fraction of $59 \pm 5\%$. Simulations of X-ray flux and surface-brightness selection demonstrate that the "cool-core bias" accounts for much of this discrepancy, raising an intrinsic $29\%$ CC fraction to $48\%$ in a simulated ME-MACS-like selection and naturally producing a secondary high-$c$ peak.[^raw]

Alternative SZ selection effects—such as radio galaxies in cool cores, merger-induced shocks, beam blending of multiple systems, or outer pressure-profile differences—are found to be insufficient to explain the remaining gap between Planck and ME-MACS. However, a population of 24 Planck clusters expected to meet the ME-MACS luminosity cut but missing from ME-MACS (19 of which are NCC) suggests that X-ray underluminous clusters could contribute to the difference.[^raw]

## Key Claims & Measurements
- The analysed [Planck Collaboration / CMB](../entities/planck.md) PSZ1-cosmo sample comprises 169 clusters (154 observed with [Chandra X-ray Observatory](../entities/chandra.md) at $z > 0.07$, 10 with [XMM-Newton](../entities/xmm-newton.md) at $z > 0.07$, and 5 with [XMM-Newton](../entities/xmm-newton.md) at $z = 0.03\text{--}0.07$), spanning $z = 0.04\text{--}0.87$ (median $z = 0.18$) and $M_{500} = (2\text{--}12) \times 10^{14}\,M_\odot$ (median $M_{500} = 6.2 \times 10^{14}\,M_\odot$).[^raw]
- In the [Planck Collaboration / CMB](../entities/planck.md) sample, the median concentration parameter is $c = 0.0475$ and the CC fraction ($c > 0.075$) is $29 \pm 4\%$, with no significant redshift evolution and only a weak ($1.5\sigma$) indication of a higher CC fraction in more massive systems.[^raw]
- In the X-ray-selected ME-MACS sample (104 of 129 clusters with public [Chandra X-ray Observatory](../entities/chandra.md) data, median $z = 0.35$), the CC fraction is $59 \pm 5\%$; the probability that the Planck and ME-MACS $c$ distributions are drawn from the same underlying population is $1.7 \times 10^{-7}$.[^raw]
- Other X-ray-selected literature samples also show elevated CC fractions in the range $56\text{--}74\%$, whereas the [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) SZ-selected sample is consistent with Planck, having a CC fraction of $29 \pm 7\%$ in the common redshift range.[^raw]
- Simulating the ME-MACS selection on a mock population with an input $29\%$ CC fraction yields an output CC fraction of $48\%$ and reproduces a bimodal distribution, though the joint probability of observing $29\%$ in Planck and $59\%$ in ME-MACS simultaneously is $0.2\%$.[^raw]
- Assuming the best-fit Planck pressure profiles for CC and NCC clusters integrated to $5R_{500}$ yields only a $2\%$ difference in $Y_{5R500}$ (up to $12\%$ if adopting a flatter outer slope $\beta = 3.2$ within the $68\%$ uncertainty).[^raw]
- Selecting [Planck Collaboration / CMB](../entities/planck.md) clusters at $z > 0.15$ within the ME-MACS footprint whose $Y_{500}$-predicted $L_{500}$ exceeds the ME-MACS threshold identifies 24 clusters missing from ME-MACS, of which 19 are classified as NCC.[^raw]

## Key Equations & Formalism
- Concentration parameter (measured on background-subtracted, exposure-corrected soft X-ray images centred on the X-ray peak):
  $$c = \frac{F(r < 40\,\mathrm{kpc})}{F(r < 400\,\mathrm{kpc})}$$
  where $F(r < 40\,\mathrm{kpc})$ is the X-ray flux within $40\,\mathrm{kpc}$ of the cluster peak and $F(r < 400\,\mathrm{kpc})$ is the flux within $400\,\mathrm{kpc}$.[^raw]
- Comptonization parameter governing the thermal SZ surface brightness:
  $$y \propto \int P\,\mathrm{d}l$$
  where $P$ is the electron thermal pressure integrated along the line of sight $\mathrm{d}l$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $c$ | X-ray surface brightness concentration parameter | dimensionless |
| $F(r < 40\,\mathrm{kpc})$ | X-ray flux within $40\,\mathrm{kpc}$ of the X-ray peak | $\mathrm{erg\,cm^{-2}\,s^{-1}}$ |
| $F(r < 400\,\mathrm{kpc})$ | X-ray flux within $400\,\mathrm{kpc}$ of the X-ray peak | $\mathrm{erg\,cm^{-2}\,s^{-1}}$ |
| $M_{500}$ | Total cluster mass enclosed within $R_{500}$ | $M_\odot$ |
| $R_{500}$ | Radius enclosing mean overdensity $500\rho_{\mathrm{crit}}$ | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $z$ | Cluster redshift | dimensionless |
| $Y_{500}$ | Integrated SZ Comptonization parameter within $R_{500}$ | SZ flux units |
| $L_{500}$ | Cluster X-ray luminosity within $R_{500}$ | $\mathrm{erg\,s^{-1}}$ |
| $L_{\mathrm{RASS}}$ | X-ray luminosity in the $0.1\text{--}2.4\,\mathrm{keV}$ RASS band | $\mathrm{erg\,s^{-1}}$ |
| $f_{\mathrm{RASS}}$ | X-ray flux in the $0.1\text{--}2.4\,\mathrm{keV}$ RASS band | $\mathrm{erg\,cm^{-2}\,s^{-1}}$ |
| $y$ | Comptonization parameter | dimensionless |
| $D_{X,\mathrm{BCG}}$ | Projected offset between the X-ray peak and the BCG | $\mathrm{kpc}$ or $R_{500}$ |

## Data, Mocks & Tools Used
- [Planck Collaboration / CMB](../entities/planck.md) — PSZ1-cosmo SZ-selected cluster catalogue ($S/N > 7$ over $65\%$ of the sky, 189 clusters, 169 analysed) and PSZ2 $L_{500}\text{--}Y_{500}$ scaling relation.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS-I X-ray imaging ($0.7\text{--}2\,\mathrm{keV}$) for 154 Planck clusters and 104 ME-MACS clusters.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — EPIC X-ray imaging ($0.5\text{--}2.5\,\mathrm{keV}$) for 15 Planck clusters lacking Chandra data or at low redshift ($z = 0.03\text{--}0.07$).[^raw]
- [CIAO](../entities/ciao.md) — Version $4.6$ (CALDB $4.6.1$) used for Chandra reprocessing (`chandra_repro`), point-source detection (`wavdetect`), image generation (`fluximage`), and source filling (`dmfilth`).[^raw]
- **XMM-SAS / ESAS** (`entities/xmm-sas`, candidate) — SAS $14.0$ and Extended Source Analysis Software used for XMM-Newton flare filtering, exposure maps, and EPIC image combination (`comb`).[^raw]
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Bright Source Catalogue parent survey for the ME-MACS X-ray-selected sample ($f_{\mathrm{RASS}}[0.1\text{--}2.4\,\mathrm{keV}] > 10^{-12}\,\mathrm{erg\,cm^{-2}\,s^{-1}}$).[^raw]
- [MCXC](../entities/mcxc.md) — Meta-Catalogue of X-ray Detected Clusters of Galaxies used for $L_{500}$ measurements of missing ME-MACS clusters and high-$z$ cluster counts.[^raw]

## Entities Mentioned
- [Planck Collaboration / CMB](../entities/planck.md) — Source of the PSZ1-cosmo SZ cluster sample and PSZ2 scaling relations.
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory for measuring $c$ in PSZ1-cosmo and ME-MACS.
- [XMM-Newton](../entities/xmm-newton.md) — Secondary X-ray observatory used for 15 PSZ1-cosmo clusters.
- [ROSAT](../entities/rosat.md) / [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Parent survey for ME-MACS, REFLEX, NORAS, HIFLUGCS, REXCESS, and MACS.
- **MACS / ME-MACS** (`entities/macs`, candidate) — X-ray-selected comparison sample ($z > 0.15$, $L_{\mathrm{RASS}} > 5 \times 10^{44}\,\mathrm{erg\,s^{-1}}$).
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Independent SZ cluster survey with consistent CC fraction ($29 \pm 7\%$).
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Cited among large SZ cluster surveys.
- [MCXC](../entities/mcxc.md) — X-ray cluster meta-catalogue used for $L_{500}$ comparisons.
- [CIAO](../entities/ciao.md) — Chandra data reduction software.
- [SDSS](../entities/sdss.md) — Sky region where X-ray underluminous Planck clusters were first highlighted.

## Concepts Covered
- **Cool-Core Bias** (`concepts/cool-core-bias`, candidate) — X-ray selection bias favouring peaked surface-brightness profiles in flux- and surface-brightness-limited surveys.
- **Concentration Parameter** (`concepts/concentration-parameter`, candidate) — Ratio $c = F(r < 40\,\mathrm{kpc}) / F(r < 400\,\mathrm{kpc})$ used to separate CC and NCC clusters.
- [Sunyaev-Zeldovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Redshift-independent cluster detection channel proportional to line-of-sight integrated electron pressure.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Comparison of SZ ($Y_{500}$) and X-ray ($L_{500}$, $M_{500}$) cluster selection and scaling relations.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Context of the PSZ1-cosmo sample used for cluster number-count cosmology.
- **Malmquist Bias** (`concepts/malmquist-bias`, candidate) — Luminosity-dependent selection effect enhancing the detection of brighter CC clusters at fixed mass.
- **X-ray Underluminous Clusters** (`concepts/xray-underluminous-clusters`, candidate) — SZ-detected clusters falling below the expected $L_{500}\text{--}Y_{500}$ scaling relation.

## Limitations & Caveats
- Twenty clusters from the 189-object PSZ1-cosmo sample are excluded due to proprietary/planned Chandra data (8), $z < 0.03$ exceeding the XMM-Newton field of view (4), or $z > 0.35$ where XMM-Newton cannot resolve the $40\,\mathrm{kpc}$ core (4).[^raw]
- Differential K-corrections between the cooler $40\,\mathrm{kpc}$ core and the $400\,\mathrm{kpc}$ aperture could not be computed individually without temperature profiles for all clusters; using the Arnaud et al. (2005) $M\text{--}T$ relation, this lowers $c$ by $\simeq 5\%$ for CC clusters at median $z = 0.25$ (comparable to the $\sim 5\%$ statistical error).[^raw]
- ME-MACS masses are estimated from the Pratt et al. (2009) $L\text{--}M$ relation, and its minimum redshift cut ($z > 0.15$) yields a higher median redshift ($0.35$) than PSZ1-cosmo ($0.18$), requiring a $z > 0.15$ Planck subsample ($103$ clusters, median $z = 0.25$) for matched comparisons.[^raw]
- The CC-bias simulation relies on an $L\text{--}M$ scaling relation that does not account for the X-ray underluminous cluster population.[^raw]

## Key Figures
- `fig1a.pdf` — Redshift distribution of the Planck and ME-MACS cluster samples.[^raw]
- `fig1b.pdf` — Mass ($M_{500}$) distribution of the Planck and ME-MACS cluster samples.[^raw]
- `fig1c.pdf` — Distribution of the Planck and ME-MACS samples in the $M$–$z$ plane.[^raw]
- `fig2.pdf` — Histogram of the concentration parameter $c$ in the Planck sample, with the vertical dashed line marking the $c = 0.075$ threshold between CC and NCC clusters.[^raw]
- `fig9.pdf` — Distribution in the $Y_{500}$–$L_{500}$ plane of the 24 missing ME-MACS clusters relative to the PSZ2 scaling relation and $\pm 2\sigma$ dispersion, coded by CC vs. NCC state.[^raw]
- `fig3a.pdf`, `fig3b.pdf`, `fig4a.pdf`, `fig4b.pdf`, `fig5a.pdf`, `fig5b.pdf`, `fig6.pdf`, `fig7.pdf`, `fig8.pdf`, `fig_app1.pdf` — Additional figures present in the raw directory (captions not included in the provided text excerpt).

[^raw]: Rossetti, M. (2017). "The cool-core state of Planck SZ-selected clusters versus X-ray-selected samples: evidence for cool-core bias." 2017MNRAS.468.1917R.
