---
type: Source
title: "The distribution of active galactic nuclei in a large sample of galaxy clusters"
description: "Statistical analysis of X-ray point sources in 182 Chandra galaxy cluster images and 44 blank fields, finding an average excess of ~1.5 sources per cluster within 1 Mpc."
tags: ["galaxy-clusters", "x-ray-agn", "chandra"]
aliases: ["2009MNRAS.392.1509G", "0901.2810"]
bibcode: "2009MNRAS.392.1509G"
arxiv: "0901.2810"
doi: "10.1111/j.1365-2966.2008.14161.x"
year: 2009
first_author: "Gilmour, R."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009MNRAS.392.1509G"
sources:
  - id: "raw"
    resource: "../../raw/2009MNRAS.392.1509G"
    title: "The distribution of active galactic nuclei in a large sample of galaxy clusters"
    author: "human:gilmour"
    last_modified: "2009-01-01T00:00:00Z"
---

# Gilmour (2009): The distribution of active galactic nuclei in a large sample of galaxy clusters

## Summary
This paper investigates the X-ray point source population in a large sample of 182 *Chandra* X-ray images of galaxy clusters at $z > 0.1$ with exposure times $>10\;\mathrm{ksec}$, compared against 44 non-cluster ("blank") fields.[^raw] An automated pipeline reduces the archival observations uniformly in the $0.5\text{--}8\;\mathrm{keV}$ band, constructs spatial flux-limit maps accounting for detector response, point spread function (PSF) variation, and extended intra-cluster medium (ICM) emission, and corrects predicted background $\log N(>S)\text{--}\log S$ and radial distributions for gravitational lensing by the clusters.[^raw]

Across a clean subsample of 148 isolated galaxy clusters at $0.1 < z < 0.9$, the author detects a statistically significant ($>3\sigma$) excess of 230 X-ray point sources in total, corresponding to an average of $\sim 1.5$ excess sources per cluster.[^raw] Based on their fluxes, more than half of these excess sources have luminosities $L_X > 10^{42}\;\mathrm{erg\,s^{-1}}$ and are likely active galactic nuclei (AGN).[^raw] Radially, the excess sources are distributed fairly evenly across the central $1\;\mathrm{Mpc}$ (falling to zero beyond $\sim 1.25\;\mathrm{Mpc}$) and are not dominated by central Brightest Cluster Galaxy (BCG) AGN.[^raw]

While the pipeline reproduces the results of earlier, smaller cluster studies when restricted to overlapping clusters, it demonstrates that their general conclusion—that cluster AGN are strongly concentrated within the central $0.5\;\mathrm{Mpc}$—does not hold for the broader 148-cluster sample, which instead exhibits more sources in the $0.5\text{--}1\;\mathrm{Mpc}$ annulus than within $<0.5\;\mathrm{Mpc}$.[^raw] The paper also publishes a catalogue of over 9500 X-ray point sources in cluster fields and establishes the basic X-ray properties of the cluster sample for follow-up studies.[^raw]

## Key Claims & Measurements
- **Total and per-cluster source excess:** In 148 isolated clusters ($0.1 < z < 0.9$), there is a total excess of 230 X-ray point sources ($>3\sigma$ significance), or $\sim 1.5$ sources per cluster on average.[^raw]
- **AGN luminosity fraction:** Over half of the excess sources have fluxes corresponding to $L_X > 10^{42}\;\mathrm{erg\,s^{-1}}$, indicating they are likely AGN rather than starburst galaxies.[^raw]
- **Radial distribution:** Excluding central sources, the projected density of excess sources is flat or slightly falling out to $\sim 1.25\;\mathrm{Mpc}$ and drops to zero beyond this radius, with more sources in the $0.5\text{--}1\;\mathrm{Mpc}$ annulus than within $<0.5\;\mathrm{Mpc}$.[^raw]
- **Central BCG / cD sources:** Among 166 clusters at $0.1 < z < 1$ without central chip boundaries, 12 clusters (including 3C 295, which hosts two) contain X-ray point sources within $25\;\mathrm{kpc}$ of the X-ray centre, compared to only 1 expected randomly.[^raw]
- **Central AGN detection fractions ($0.5\text{--}8\;\mathrm{keV}$ $k$-corrected):** Neglecting the second source in 3C 295, the fraction of clusters hosting a central AGN above $L_X$ rises from $2.4^{+1.9}_{-1.2}$ per cent at $L_X = 10^{44}\;\mathrm{erg\,s^{-1}}$ to $4.9^{+2.5}_{-1.7}$ per cent at $10^{43}\;\mathrm{erg\,s^{-1}}$ and $7.5^{+4.5}_{-3.7}$ per cent at $10^{42}\;\mathrm{erg\,s^{-1}}$.[^raw]
- **Brightest cluster AGN ($F_X > 10^{-12.5}\;\mathrm{erg\,cm^{-2}\,s^{-1}}$):** Thirteen very bright sources possibly associated with the clusters lie primarily within $1.25\;\mathrm{Mpc}$ (clustered near the centre and around $\sim 1\;\mathrm{Mpc}$), inconsistent with a random spatial distribution at $>99.93$ per cent probability (98.5 per cent when excluding the central four AGN via a K-S test).[^raw]
- **Cosmic variance threshold:** Samples of fewer than five fields suffer strongly from cosmic variance in the background source distribution.[^raw]
- **Point source catalogue:** Over 9500 X-ray point sources in the cluster fields are compiled in an accompanying online catalogue.[^raw]

## Key Equations & Formalism
No explicit display equations appear in the provided text excerpt; the statistical methodology is formulated around the following relations:[^raw]
- **Cumulative source-count distribution:**
  $$\log N(>S) \text{ vs. } \log S$$
  where $N(>S)$ is the number of X-ray point sources brighter than flux $S$ normalized by the sensitive sky area from the flux-limit map.[^raw]
- **Predicted radial distribution:** Constructed by combining the blank-field $\log N(>S)\text{--}\log S$ relation with each cluster observation's spatial flux-limit map and correcting for gravitational lensing by the cluster mass (estimated from X-ray luminosity).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $N(>S)$ | Cumulative number of X-ray point sources above flux $S$ | counts |
| $S$ | X-ray point-source flux in $\log N(>S)\text{--}\log S$ | $\mathrm{erg\,cm^{-2}\,s^{-1}}$ |
| $F_X$ | X-ray point-source flux threshold | $\mathrm{erg\,cm^{-2}\,s^{-1}}$ |
| $L_X$ | $k$-corrected X-ray luminosity ($0.5\text{--}8\;\mathrm{keV}$) | $\mathrm{erg\,s^{-1}}$ |
| $M_R$ | Absolute $R$-band magnitude of host galaxies (cited benchmark) | mag |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival ACIS-I and ACIS-S imaging of 182 galaxy clusters ($z > 0.1$, $>10\;\mathrm{ksec}$) and 44 blank fields.[^raw]
- [CIAO](../entities/ciao.md) — `CIAO 3.0.1` and `CALDB 2.26` used in the automated level 1 to level 2 reduction pipeline (astrometry via `fix_batch`, CTI, QE, GTI, destreaking, $0.5\text{--}8\;\mathrm{keV}$ filtering).[^raw]
- **wavdetect** (`entities/wavdetect`, candidate) — Source detection tool used to identify X-ray point sources.[^raw]
- [NASA/IPAC Extragalactic Database (NED)](../entities/ned.md) — Used to obtain cluster redshifts ($z > 0.1$ within $5\arcmin$ of aim-point) and cross-identify bright sources.[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory providing all cluster and blank-field observations.[^raw]
- [CIAO](../entities/ciao.md) — Data reduction software suite (`CIAO 3.0.1` / `CALDB 2.26`).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Cited for optical star-formation–density and AGN environment studies.[^raw]
- **Chandra Multiwavelength Project (ChaMP)** (`entities/champ`, candidate) — Prior *Chandra* survey whose null excess result at $z > 0.3$ is compared against targeted cluster studies.[^raw]
- [NASA/IPAC Extragalactic Database (NED)](../entities/ned.md) — External database for cluster redshifts and bright-source identification.[^raw]

## Concepts Covered
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Evaluated for central ($<25\;\mathrm{kpc}$) X-ray AGN occupancy; found not to dominate the overall cluster AGN excess.[^raw]
- [Galaxy Morphology-Density Relation](../concepts/morphology-density-relation.md) — Cited as foundational evidence of environmental galaxy transformation in clusters.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Off-axis PSF degradation, chip selection, and detector sensitivity modelled via flux-limit maps.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Discussed as a source of observer selection bias toward relaxed clusters in the *Chandra* archive.[^raw]
- **Gravitational Lensing** (`concepts/gravitational-lensing`, candidate) — Background X-ray source counts are corrected for lensing magnification by cluster masses estimated from X-ray luminosity.[^raw]

## Limitations & Caveats
- **Lack of optical spectroscopy/imaging:** Without optical membership confirmation for most clusters, individual cluster AGN cannot be separated from background sources, preventing direct measurement of the fraction of cluster galaxies hosting AGN.[^raw]
- **Archival selection bias:** The *Chandra* archive is biased toward relaxed clusters (targeted for cosmology) and disturbed/merging systems, while clusters targeted specifically for lensing background QSOs had to be manually excluded.[^raw]
- **Subjective visual morphology:** Cluster reality, centres (peak of smoothed X-ray emission), and morphological classes (`0`, `1`–`4`, `1c`–`3c`) rely on visual inspection of $0.5\text{--}8\;\mathrm{keV}$ and smoothed background images.[^raw]
- **ICM obscuration at cluster centres:** Bright extended X-ray emission in cluster cores raises the flux detection threshold, limiting AGN statistics below $L_X \sim 10^{42}\;\mathrm{erg\,s^{-1}}$ in the central $25\;\mathrm{kpc}$.[^raw]
- **Cosmic variance:** Background AGN clustering introduces significant field-to-field variance, requiring at least five fields per subsample to suppress statistical fluctuations.[^raw]

## Key Figures
- `figure2.eps` — Extracted figure in raw directory (caption not included in the provided text excerpt).[^raw]

[^raw]: Gilmour, R. (2009). "The distribution of active galactic nuclei in a large sample of galaxy clusters." 2009MNRAS.392.1509G.
