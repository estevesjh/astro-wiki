---
type: Source
title: "The red-sequence of 72 WINGS local galaxy clusters"
description: "An analysis of 72 local X-ray selected WINGS clusters showing that red-sequence properties, blue fractions, and morphological mixes correlate strongly with local galaxy density rather than global cluster mass or structure."
tags: ["galaxy-clusters", "red-sequence", "galaxy-evolution"]
aliases: ["2011A&A...536A..34V", "1109.4011"]
bibcode: "2011A&A...536A..34V"
arxiv: "1109.4011"
doi: "10.48550/arXiv.1109.4011"
year: 2011
first_author: "Valentinuzzi, T."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:10Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011A&A...536A..34V"
sources:
  - id: "raw"
    resource: "../../raw/2011A&A...536A..34V"
    title: "The red-sequence of 72 WINGS local galaxy clusters"
    author: "human:valentinuzzi"
    last_modified: "2011-01-01T00:00:00Z"
---

# Valentinuzzi (2011): The red-sequence of 72 WINGS local galaxy clusters

## Summary

This paper investigates the $(B-V)$ versus $V$ color-magnitude red sequence (RS) and blue galaxy fraction across 72 X-ray selected galaxy clusters at $0.04 < z < 0.07$ from the WIde-field Nearby Galaxy-cluster Survey (WINGS). Using $B$- and $V$-band photometry within $R_{200}/2$ complete down to $M_V = -18$, combined with spectroscopic memberships and 100 Monte Carlo statistical field subtractions against the ELAIS-S1 field catalog, the authors fit the RS via a two-step bi-weight procedure over $-21.5 \le M_V \le -18$. Galaxy morphologies are classified automatically with MORPHOT, and local galaxy densities are quantified using the circular area $A_{10}$ enclosing the 10 nearest projected neighbors brighter than $M_V = -19.5$.[^raw]

The authors find no systematic correlation between any RS property—slope, scatter, luminous-to-faint galaxy ratio, blue fraction, or morphological fractions on the RS—and global cluster properties, including velocity dispersion $\sigma_{\rm clus}$, X-ray luminosity $L_X$, number of substructures, brightest cluster galaxy (BCG) prevalence, or elliptical spatial concentration. By contrast, all of these quantities depend strongly on local galaxy density: denser regions exhibit a tighter RS, a higher luminous-to-faint ratio, a lower blue fraction, and a lower spiral fraction on the RS. These density trends persist even when restricting the sample to ellipticals alone, S0s alone, or early-type galaxies combined, demonstrating that local density rather than host halo mass governs when cluster galaxies quench and settle onto the RS.[^raw]

## Key Claims & Measurements

- **Sample selection:** Out of 78 WINGS clusters with $B$ and $V$ imaging at $0.04 < z < 0.07$, 72 clusters are analyzed within $R_{200}/2$ (6 excluded due to incomplete radial coverage or nearly absent RS), spanning velocity dispersions $\sigma_{\rm clus} \sim 500\text{--}1100\ \mathrm{km\,s^{-1}}$ and X-ray luminosities $L_X \sim 0.2\text{--}5 \times 10^{44}\ \mathrm{erg\,s^{-1}}$.[^raw]
- **Photometric completeness:** WINGS $B$ and $V$ catalogs are 90% complete at $V \sim 21.7$ (down to $M_V = -15.7$ or fainter for cluster distance moduli $36.1\text{--}37.4$), with elliptical-isophote subtraction of large galaxies increasing the detection rate of projected objects by 16%; the RS analysis is restricted to $M_V \le -18$ and $0.5 \le (B-V)_{10.8\,\mathrm{kpc}} \le 1.5$.[^raw]
- **Null global trends:** RS slope, RS scatter, luminous-to-faint ratio, blue fraction, and RS morphological fractions show no correlation with cluster velocity dispersion, X-ray luminosity, substructure count, BCG prevalence, or elliptical concentration.[^raw]
- **Median morphological mix on the RS:** Across the 72 clusters, the median fractions on the RS are $0.35 \pm 0.05$ for ellipticals, $0.46 \pm 0.04$ for S0s, $0.17 \pm 0.04$ for early spirals (Sa to Sbc, $0 < T_{\rm type} \le 4$), and $0.02 \pm 0.02$ for later-type spirals ($4 < T \le 8$).[^raw]
- **Total red late-type fraction:** The $\sim 20\%$ late-type fraction on the local WINGS RS is substantially lower than the $44\%$ reported at $z = 0.45$, supporting morphological transformation of quenched spirals into S0s at $z < 0.4$.[^raw]
- **E/S0 anticorrelation with red spirals:** The elliptical-to-S0 number ratio on the RS is anticorrelated with the RS late-type fraction at 95% probability (Spearman test).[^raw]
- **Local density dependence:** Higher local density regions exhibit lower RS scatter, a monotonically increasing RS luminous-to-faint ratio, a lower blue fraction, a generally steeper RS slope (except in the lowest-density bin), and a lower spiral fraction on the RS ($\sim 10\%$ at the highest densities versus up to $30\%$ at low densities), with all trends in RS slope, scatter, luminous-to-faint ratio, and blue fraction persisting when restricted to ellipticals or S0s alone.[^raw]

## Key Equations & Formalism

- **Cluster virial radius approximation ($R_{200}$):**
  $$R_{200} = 1.73 \, \frac{\sigma}{1000 \, \mathrm{km \, s^{-1}}} \, \frac{1}{\sqrt{\Omega_{\Lambda} + \Omega_{0}(1+z)^3}} \, h^{-1} \, \mathrm{Mpc}$$
  where $\sigma$ is the cluster velocity dispersion and $(H_0, \Omega_m, \Omega_\Lambda) = (70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}, 0.3, 0.7)$.[^raw]
- **BCG prevalence:**
  $$\mathrm{BCGprev} = \frac{V_{\mathrm{rank2}} + V_{\mathrm{rank3}}}{2} - V_{\mathrm{rank1}}$$
  where $V_{\mathrm{rank1}}$, $V_{\mathrm{rank2}}$, and $V_{\mathrm{rank3}}$ are the $V$-band magnitudes of the BCG and the second- and third-brightest cluster galaxies.[^raw]
- **Statistical interloper probability with spectroscopic priors:**
  $$P_{\mathrm{int}} \equiv \frac{N_{\mathrm{F}}(\mathrm{col},\mathrm{mag}) - N_{\mathrm{NO}}(\mathrm{col},\mathrm{mag})}{N_{\mathrm{W}}(\mathrm{col},\mathrm{mag}) - N_{\mathrm{NO}}(\mathrm{col},\mathrm{mag}) - N_{\mathrm{YES}}(\mathrm{col},\mathrm{mag})}$$
  where $N_{\mathrm{F}}$ and $N_{\mathrm{W}}$ are the rescaled field and WINGS galaxy counts in a color-magnitude bin, and $N_{\mathrm{YES}}$ and $N_{\mathrm{NO}}$ are spectroscopically confirmed members and non-members.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\sigma_{\rm clus}$ | Cluster central velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $L_X$ | Total cluster X-ray luminosity | $\mathrm{erg\,s^{-1}}$ |
| $R_{200}$ | Radius enclosing mean interior density $200\rho_{\rm crit}(z)$ | $h^{-1}\,\mathrm{Mpc}$ |
| $M_V$ | Rest-frame $V$-band absolute magnitude | $\mathrm{mag}$ |
| $(B-V)_{10.8\,\mathrm{kpc}}$ | Rest-frame $B-V$ color within a $10.8\,\mathrm{kpc}$ aperture | $\mathrm{mag}$ |
| $A_{10}$ | Circular area enclosing 10 nearest projected neighbors ($M_V \le -19.5$) | projected area |
| $P_{\mathrm{int}}$ | Probability of a galaxy being a field interloper | dimensionless |
| $\mathrm{BCGprev}$ | Magnitude gap between BCG and mean of 2nd and 3rd ranked galaxies | $\mathrm{mag}$ |
| $\mathrm{EsConc}$ | Modified Gini concentration of elliptical galaxies | dimensionless |
| $d_{\rm red}$ | Median distance of galaxies from first-step RS bi-weight fit | $\mathrm{mag}$ |
| $T_{\rm type}$ | Numerical morphological type index | dimensionless |

## Data, Mocks & Tools Used

- **WINGS** (`entities/wings`, candidate) — Core $B$- and $V$-band imaging of 78 nearby clusters ($0.04 < z < 0.07$), spectroscopic follow-up of $\sim 6500$ galaxies in 48 clusters (WYFFOS@WHT, 2dF@AAT), and derived catalogs.[^raw]
- [ROSAT](../entities/rosat.md) — Parent X-ray cluster selection from the ROSAT Brightest Cluster Sample (BCS), its extension, and the X-ray Brightest Abell-type Cluster sample (XBACs).[^raw]
- **MORPHOT** (`entities/morphot`, candidate) — Automated 11-parameter morphological classification tool combining Maximum Likelihood and Neural Network methods calibrated on 1,000 visually classified galaxies.[^raw]
- **ELAIS-S1** (`entities/elais-s1`, candidate) — Cluster-free field galaxy catalog from Berta et al. (2006) used for Monte Carlo statistical background subtraction and local density field correction.[^raw]

## Entities Mentioned

- [ROSAT](../entities/rosat.md) — X-ray survey providing the parent cluster sample and $L_X$ measurements.[^raw]
- **WINGS** (`entities/wings`, candidate) — Primary multiwavelength survey of nearby X-ray selected galaxy clusters.[^raw]
- **MORPHOT** (`entities/morphot`, candidate) — Automated morphological classifier applied to WINGS $V$-band images.[^raw]
- **ELAIS-S1** (`entities/elais-s1`, candidate) — Reference field catalog used for statistical interloper subtraction.[^raw]

## Concepts Covered

- **Red Sequence** (`concepts/red-sequence`, candidate) — Color-magnitude relation of passive cluster galaxies, parameterized by slope, scatter, luminous-to-faint ratio, and morphological composition.[^raw]
- [Environmental and satellite galaxy quenching](../concepts/galaxy-quenching.md) — Passivization of cluster galaxies as a function of local density versus host cluster mass.[^raw]
- [Morphology-density relation](../concepts/morphology-density-relation.md) — Dependence of elliptical, S0, and spiral fractions on local galaxy density, demonstrated to hold even within the red sequence.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Quantified via $\mathrm{BCGprev}$ as a proxy for cluster assembly epoch.[^raw]
- [Ram-pressure stripping](../concepts/ram-pressure-stripping.md) — Cluster environmental mechanism discussed alongside strangulation, harassment, and AGN quenching for removing gas and transforming spirals into S0s.[^raw]

## Limitations & Caveats

- Six of the 78 WINGS clusters were excluded due to incomplete spatial coverage out to $R_{200}/2$ or a nearly absent red sequence.[^raw]
- Statistical field subtraction assumes the ELAIS-S1 field catalog represents the interloper population, mitigated by 100 Monte Carlo realizations and an adaptive grid where $P_{\mathrm{int}} < 0$.[^raw]
- Wider-field imaging is noted as necessary to robustly sample the lowest-density outer cluster regions where the RS slope and elliptical fraction show elevated single-bin values.[^raw]
- The analysis does not directly model the underlying physical quenching mechanisms (e.g., primordial accelerated formation versus late-time environmental gas removal), providing observational constraints rather than a theoretical model.[^raw]

## Key Figures

- `bgsub.eps` — Example Monte Carlo field-subtraction realization (run 37) for Abell 119 showing spectroscopic members/non-members, morphological types, and the extracted RS.[^raw]
- `cmd1.eps` — Sample $(B-V)$ vs. $V$ color-magnitude diagrams from one Monte Carlo realization with best-fit RS parameters and luminous/faint magnitude limits.[^raw]
- `mortot.eps` — Morphological fractions on the RS (ellipticals, S0s, early spirals, late spirals) versus cluster velocity dispersion and X-ray luminosity.[^raw]
- `es0_late.eps` — Elliptical-to-S0 number ratio on the RS versus late-type fraction on the RS, illustrating the 95% Spearman anticorrelation.[^raw]
- `LD_deps1.eps` — RS slope, RS scatter, luminous-to-faint ratio, and blue fraction as a function of local galaxy density.[^raw]
- `LD_deps2.eps` — RS morphological fractions (ellipticals, S0s, early/late spirals) and E/S0 ratio as a function of local galaxy density.[^raw]

[^raw]: Valentinuzzi, T. (2011). "The red-sequence of 72 WINGS local galaxy clusters." 2011A&A...536A..34V.
