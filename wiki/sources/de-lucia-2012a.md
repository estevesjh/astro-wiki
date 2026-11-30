---
type: Source
title: "What determines the fraction of elliptical galaxies in clusters?"
description: "Compares two semi-analytic galaxy formation models (DLB07 and MORGANA) to show that cluster elliptical fractions are nearly independent of halo mass, exhibit a bimodal stellar mass distribution, and correlate weakly with cluster assembly history unless galaxy merger timescales are long."
tags: ["galaxy-evolution", "cluster-galaxies", "morphology-density-relation"]
aliases: ["2012MNRAS.419.1324D", "1109.2599"]
bibcode: "2012MNRAS.419.1324D"
arxiv: "1109.2599"
doi: "10.1111/j.1365-2966.2011.19789.x"
year: 2012
first_author: "De Lucia, Gabriella"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:07Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012MNRAS.419.1324D"
sources:
  - id: "raw"
    resource: "../../raw/2012MNRAS.419.1324D"
    title: "What determines the fraction of elliptical galaxies in clusters?"
    author: "human:de-lucia"
    last_modified: "2012-01-01T00:00:00Z"
---

# De Lucia (2012): What determines the fraction of elliptical galaxies in clusters?

## Summary
This paper investigates the physical origin of the elliptical galaxy fraction in $z = 0$ galaxy clusters and its relationship to the dark matter halo assembly history using two independently developed semi-analytic models of galaxy formation: the Munich model of De Lucia & Blaizot (2007; DLB07) applied to the [Millennium Simulation](../entities/millennium.md) (WMAP1 cosmology), and the **MORGANA** (`entities/morgana`, candidate) model adapted to a WMAP3 cosmology using **PINOCCHIO** (`entities/pinocchio`, candidate) halo trees.[^raw] Both models form galaxy bulges through galaxy-galaxy mergers (major and minor) and disk instabilities, assuming a Chabrier Initial Mass Function, and define elliptical galaxies as systems with a stellar bulge-to-total mass ratio larger than $0.9$.[^raw]

Across 100 simulated clusters spanning $\log(M / {\rm M}_\odot) = 14 - 14.8$, both the total number of cluster members and the number of elliptical galaxies increase with cluster mass such that the resulting elliptical fraction remains approximately constant with halo mass.[^raw] However, the stellar mass distribution of cluster ellipticals is markedly bimodal with a dip around $\sim 10^{10}\,{\rm M}_\odot$, arising from the convolution of a steeply declining galaxy stellar mass function and a major-merger probability that rises with stellar mass.[^raw]

Tracing the main progenitor branches of the clusters shows that elliptical galaxies tend to be accreted while residing in more massive haloes than the overall cluster galaxy population.[^raw] Nevertheless, the correlation between a cluster's $z=0$ elliptical fraction and its halo accretion history is weak in standard **MORGANA** (`entities/morgana`, candidate) and modest in DLB07; adopting longer dynamical friction merger timescales in **MORGANA** (`entities/morgana`, candidate) strengthens this correlation because preserving pre-existing elliptical satellites from merging with central galaxies outweighs the reduced rate of new bulge production.[^raw]

## Key Claims & Measurements
- **Cluster sample:** 100 galaxy clusters at $z = 0$ with masses in the range $\log(M / {\rm M}_\odot) = 14 - 14.8$ are analyzed in both **MORGANA** (`entities/morgana`, candidate) and DLB07.[^raw]
- **Cluster richness vs. halo mass:** At a cluster mass of $2.5 \times 10^{14}\,{\rm M}_\odot$, the average number of member galaxies with $M_{\rm star} > 10^{10}\,{\rm M}_\odot$ is $\sim 50$ in DLB07 and $\sim 60$ in **MORGANA** (`entities/morgana`, candidate); lowering the threshold to $M_{\rm star} > 10^9\,{\rm M}_\odot$ increases the average member count to $\sim 190$ in DLB07 and $\sim 260$ in **MORGANA** (`entities/morgana`, candidate).[^raw]
- **Mass-independent elliptical fraction:** The predicted elliptical fraction is approximately independent of cluster mass over $M_{200} \gtrsim 10^{14}\,{\rm M}_\odot$, averaging $\sim 10\%$ for galaxies with $M_{\rm star} > 10^9\,{\rm M}_\odot$ in both models.[^raw]
- **Mean elliptical fraction at $M_{\rm star} > 10^{10}\,{\rm M}_\odot$:** The mean elliptical fraction is $0.22$ in DLB07 and $0.24$ in **MORGANA** (`entities/morgana`, candidate), lower than the $\sim 0.32$ measured in **WINGS** (`entities/wings`, candidate) within $0.6\,R_{200}$ using V-band morphological classifications.[^raw]
- **Bimodal elliptical stellar mass distribution:** Both models predict a bimodal stellar mass distribution for cluster ellipticals with a pronounced dip at $M_{\rm star} \sim 10^{10}\,{\rm M}_\odot$; lowering the bulge-to-total classification threshold from $0.9$ to $\sim 0.7$ reduces the bimodality and leaves a single peak at $\log(M_{\rm star} / {\rm M}_\odot) \sim 10.5$ in DLB07.[^raw]
- **Effect of merger timescales on assembly memory:** Galaxy merger timescales in standard **MORGANA** (`entities/morgana`, candidate) are up to an order of magnitude shorter than in DLB07, washing out the difference in halo accretion histories between the lowest-10th-percentile and highest-90th-percentile elliptical-fraction clusters.[^raw] When **MORGANA** (`entities/morgana`, candidate) adopts the longer DLB07 dynamical friction timescale, clusters in the top 10% of elliptical fraction show a clear excess of accreted haloes above $\sim 10^{11}\,{\rm M}_\odot$ and a lower contribution from diffuse accretion, matching the trend seen in DLB07.[^raw]

## Key Equations & Formalism
- **Elliptical galaxy selection criterion:**
  $$B/T > 0.9$$
  where $B/T$ is the stellar bulge-to-total mass ratio (a relaxed threshold $B/T > 0.7$ is also tested).[^raw]
- **Major vs. minor merger classification:**
  $$\mu_{\rm bar} = \frac{M_{\rm bar, 2}}{M_{\rm bar, 1}} > 0.3 \quad (\text{major merger}), \qquad \mu_{\rm bar} < 0.3 \quad (\text{minor merger})$$
  where $\mu_{\rm bar}$ is the baryonic (gas plus stars) mass ratio of the merging galaxies; major mergers destroy both disks and form a spheroidal remnant, whereas minor mergers add the secondary's stars to the primary bulge.[^raw]
- **Cluster halo mass and galaxy stellar mass cuts:**
  $$14 \le \log_{10}(M / {\rm M}_\odot) \le 14.8, \qquad M_{\rm star} > 10^9\,{\rm M}_\odot \text{ or } 10^{10}\,{\rm M}_\odot$$
  where $M$ is $M_{200}$ (mass within $R_{200}$ at 200 times the critical density) in DLB07 and the sum of **PINOCCHIO** (`entities/pinocchio`, candidate) halo particle masses in **MORGANA** (`entities/morgana`, candidate).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift | dimensionless |
| $M_{200}$ | Halo mass within $R_{200}$ at $200\rho_{\rm crit}$ | ${\rm M}_\odot$ |
| $R_{200}$ | Cluster virial radius enclosing $200\rho_{\rm crit}$ | ${\rm Mpc}$ |
| $M_{\rm star}$ | Galaxy stellar mass | ${\rm M}_\odot$ |
| $B/T$ | Stellar bulge-to-total mass ratio | dimensionless |
| $\mu_{\rm bar}$ | Baryonic (gas + stars) merger mass ratio | dimensionless |
| $\sigma_8$ | Amplitude of matter fluctuations on $8\,h^{-1}\,{\rm Mpc}$ scales | dimensionless |
| $h$ | Dimensionless Hubble parameter | dimensionless |

## Data, Mocks & Tools Used
- [Millennium Simulation](../entities/millennium.md) — N-body dark matter simulation (WMAP1 cosmology) providing merger trees for the DLB07 semi-analytic model.[^raw]
- **DLB07 (Munich Semi-Analytic Model)** (`entities/dlb07`, candidate) — Semi-analytic galaxy formation model from De Lucia & Blaizot (2007) run on the Millennium Simulation.[^raw]
- **MORGANA** (`entities/morgana`, candidate) — Semi-analytic galaxy formation model adapted to a WMAP3 cosmology.[^raw]
- **PINOCCHIO** (`entities/pinocchio`, candidate) — Lagrangian perturbation code used to generate dark matter halo merger trees and masses for **MORGANA** (`entities/morgana`, candidate).[^raw]
- [WMAP](../entities/wmap.md) — Cosmic microwave background cosmological parameters (WMAP1 for Millennium/DLB07; WMAP3 for **MORGANA** (`entities/morgana`, candidate)).[^raw]

## Entities Mentioned
- [Millennium Simulation](../entities/millennium.md) — Host simulation for the 100 DLB07 cluster haloes.[^raw]
- [WMAP](../entities/wmap.md) — Source of cosmological parameters (WMAP first-year and third-year) for the two semi-analytic setups.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Local Universe observational benchmark compared against DLB07 early-type fractions in prior work.[^raw]
- **WIde-field Nearby Galaxy clusters Survey (WINGS)** (`entities/wings`, candidate) — Local cluster survey measuring an elliptical fraction of $\sim 0.32$ within $0.6\,R_{200}$ for $M_{\rm star} > 10^{10}\,{\rm M}_\odot$.[^raw]
- **ESO Distant Cluster Survey (EDisCS)** (`entities/ediscs`, candidate) — Intermediate-redshift ($z \sim 0.6$) cluster survey referenced for early-type fraction comparisons.[^raw]
- **MORGANA** (`entities/morgana`, candidate) — Semi-analytic model compared against DLB07.[^raw]
- **PINOCCHIO** (`entities/pinocchio`, candidate) — Halo-finder and merger-tree generator for **MORGANA** (`entities/morgana`, candidate).[^raw]

## Concepts Covered
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Core subject: the dependence of cluster elliptical fractions on cluster mass, galaxy stellar mass, and halo assembly history.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Steep decline in galaxy counts with stellar mass combines with rising major-merger probability to create the bimodal elliptical mass distribution.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Total and elliptical cluster member counts as a function of parent halo mass, differing between DLB07 and **MORGANA** (`entities/morgana`, candidate).[^raw]
- [Brightest Cluster Galaxy](../concepts/brightest-cluster-galaxy.md) — Central cluster galaxies that accrete satellite ellipticals via dynamical friction mergers, erasing memory of cluster assembly.[^raw]

## Limitations & Caveats
- **No cluster-specific environmental stripping:** Neither DLB07 nor **MORGANA** (`entities/morgana`, candidate) includes tidal stripping or galaxy harassment of satellite galaxies orbiting inside massive clusters, which can alter satellite morphologies.[^raw]
- **Different halo and member definitions:** DLB07 defines cluster members within $R_{200}$ using $M_{200}$ in a WMAP1 cosmology, whereas **MORGANA** (`entities/morgana`, candidate) uses all galaxies associated with **PINOCCHIO** (`entities/pinocchio`, candidate) haloes in a WMAP3 cosmology without spatial position information inside haloes.[^raw]
- **Overprediction of low-mass galaxies:** Like contemporary semi-analytic models, both models overpredict the number density of low-to-intermediate-mass galaxies, likely inflating the low-mass peak of the bimodal elliptical stellar mass distribution.[^raw]
- **No line-of-sight interloper contamination:** Cluster membership is defined using 3D/dynamical simulation information rather than observational projection cuts, and morphological classification ($B/T > 0.9$) differs from visual/V-band observational definitions.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: De Lucia, Gabriella (2012). "What determines the fraction of elliptical galaxies in clusters?." 2012MNRAS.419.1324D.
