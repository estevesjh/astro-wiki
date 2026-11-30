---
type: Source
title: "The evolution of active galactic nuclei in clusters of galaxies from the Dark Energy Survey"
description: "Measures the X-ray luminous AGN fraction in red-sequence satellite galaxies across 432 DES Science Verification clusters at 0.1 < z < 0.95, finding an ~8x increase with redshift (3.6sigma) and no significant dependence on cluster richness."
tags: ["cluster-galaxies", "agn-evolution", "x-ray-astronomy"]
aliases: ["2017MNRAS.465.2531B", "1606.06775"]
bibcode: "2017MNRAS.465.2531B"
arxiv: "1606.06775"
doi: "10.1093/mnras/stw2824"
year: 2017
first_author: "Bufanda, E."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:48Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.465.2531B"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.465.2531B"
    title: "The evolution of active galactic nuclei in clusters of galaxies from the Dark Energy Survey"
    author: "human:bufanda"
    last_modified: "2017-01-01T00:00:00Z"
---

# Bufanda (2017): The evolution of active galactic nuclei in clusters of galaxies from the Dark Energy Survey

## Summary
This paper investigates how the fraction of cluster galaxies hosting X-ray luminous active galactic nuclei (AGN) evolves with redshift and depends on cluster richness (mass) using Dark Energy Survey (DES) Science Verification (SV) data.[^raw] Clusters and their red-sequence member galaxies are identified over $0.1 < z < 0.95$ using the expanded redMaPPer catalog across $208\ \mathrm{deg}^2$ of SVA1 Gold data, and cross-matched within $2''$ to X-ray point sources detected in 103 archival *Chandra* ACIS-I/ACIS-S observations.[^raw]

After restricting to non-central (satellite) red-sequence galaxies brighter than $0.5\,L_{\ast}$ in the $z$-band and X-ray sources with rest-frame $0.3\text{--}7.9\ \mathrm{keV}$ luminosity $L_X > 10^{43}\ \mathrm{erg\ s^{-1}}$ and signal-to-noise ratio $\ge 3$, the primary sample comprises 33 AGN across 432 clusters (and over 6,000 member galaxies).[^raw] Weighting both AGN and cluster galaxies by their redMaPPer membership probabilities, the authors find a strong positive evolution of the cluster AGN fraction with redshift—increasing by a factor of $\sim 8$ from low to high redshift ($3.6\sigma$ significance) and rising steeply to $\sim 1\%$ at $z > 0.7$—while finding no statistically significant dependence on cluster richness between low-richness ($5 < \lambda < 20$) and high-richness ($\lambda > 20$) systems.[^raw]

## Key Claims & Measurements
- The primary completeness-limited sample contains 33 X-ray AGN ($L_X > 10^{43}\ \mathrm{erg\ s^{-1}}$) in non-central red-sequence host galaxies ($> 0.5\,L_{\ast}$ in $z$-band) drawn from 432 clusters ($0.1 < z < 0.95$) overlapping 103 archival *Chandra* observations.[^raw]
- The cluster AGN fraction increases by a factor of $\sim 8$ from low to high redshift, with the high-redshift fraction exceeding the low-redshift fraction at $3.6\sigma$ significance and reaching $\sim 1\%$ at $z > 0.7$ (with mild to no evolution at lower redshifts).[^raw]
- No statistically significant correlation is found between the AGN fraction and cluster richness/mass across any redshift bin when comparing high-richness ($\lambda > 20$) and low-richness ($5 < \lambda < 20$) clusters.[^raw]
- Extending the low-redshift bin ($0.1 < z < 0.4$) down to $L_X > 10^{42}\ \mathrm{erg\ s^{-1}}$ yields an AGN fraction of $0.0069 \pm 0.0021$ for $\lambda > 20$ (8 AGN, 688 galaxies, 22 clusters) and $0.0096 \pm 0.0042$ for $5 < \lambda < 20$ (9 AGN, 640 galaxies, 94 clusters); the $\sim 40\%$ higher fraction in low-richness systems is not statistically significant.[^raw]
- The measured redshift evolution in red-sequence cluster members is consistent within uncertainties with previous spectroscopic cluster AGN studies and parallels the cosmic increase in the star-forming galaxy fraction in clusters over the same redshift range.[^raw]

## Key Equations & Formalism
- Completeness cuts defining the primary cluster AGN and host galaxy sample:
  $$L_X > 10^{43}\ \mathrm{erg\ s^{-1}}, \qquad L_z > 0.5\,L_{\ast}(z)$$
  where $L_X$ is the rest-frame $0.3\text{--}7.9\ \mathrm{keV}$ X-ray luminosity (assuming a power-law spectrum with photon index $\Gamma = 1.7$ corrected for Galactic absorption) and $L_{\ast}(z)$ is the characteristic $z$-band galaxy luminosity from a Bruzual & Charlot (2003) single-burst model normalized to SDSS redMaPPer $m_{\ast}(z)$ at $z=0.2$.[^raw]
- Cluster member radial aperture scaling relative to overdensity radius:
  $$R_{\lambda} \sim 0.5\text{--}2\,R_{200\mathrm{m}}$$
  where $R_{\lambda}$ is the richness-dependent redMaPPer radial cut and $R_{200\mathrm{m}}$ is the radius enclosing 200 times the mean matter density of the Universe at the cluster redshift.[^raw]
- Note: The explicit membership-probability-weighted AGN fraction estimator from Section 4 is omitted in the truncated middle portion of the provided source text.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster photometric redshift from redMaPPer | dimensionless ($0.1 < z < 0.95$) |
| $\lambda$ | Cluster optical richness | dimensionless ($\lambda > 5$; high-richness $\lambda > 20$) |
| $L_X$ | Rest-frame X-ray luminosity ($0.3\text{--}7.9\ \mathrm{keV}$) | $\mathrm{erg\ s^{-1}}$ |
| $L_{\ast}$ | Characteristic $z$-band galaxy luminosity | Bruzual & Charlot (2003) model, normalized at $z=0.2$ |
| $m_{\ast}(z)$ | Characteristic $z$-band apparent magnitude | mag (normalized to SDSS redMaPPer at $z=0.2$) |
| $R_{\lambda}$ | redMaPPer richness-scaled cluster aperture radius | $\sim 0.5\text{--}2\,R_{200\mathrm{m}}$ |
| $R_{200\mathrm{m}}$ | Radius enclosing 200 times mean matter density | Mpc |
| $\Gamma$ | X-ray power-law photon index | dimensionless (assumed $\Gamma = 1.7$) |
| $N_{\textrm{AGN}}$ | Raw number of X-ray AGN in a bin | dimensionless (unweighted) |
| $N_{\textrm{gal}}$ | Raw number of cluster galaxies in a bin | dimensionless (unweighted) |
| $N_{\textrm{clus}}$ | Number of clusters in a bin | dimensionless |
| $\sigma$ | $1\sigma$ uncertainty on the AGN fraction | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — SVA1 Gold optical imaging ($\sim 250\ \mathrm{deg}^2$; $208\ \mathrm{deg}^2$ after quality cuts) in $grizY$ bands.[^raw]
- [DECam](../entities/decam.md) — 570-megapixel camera used to acquire the DES Science Verification observations.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder used to construct the expanded SV cluster catalog ($>16{,}000$ clusters at $\lambda > 5$) and member galaxy catalog ($P_{\textrm{mem}} \ge 1\%$).[^raw]
- [Chandra](../entities/chandra.md) — 103 archival ACIS-I and ACIS-S X-ray observations overlapping DES SV fields for point-source AGN detection.[^raw]
- [CIAO](../entities/ciao.md) — Version 4.7 X-ray reduction software, including `lc_clean` for flare removal and `wavdetect` for $0.3\text{--}7.9\ \mathrm{keV}$ point-source detection.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary optical survey providing the Science Verification cluster and galaxy catalogs.[^raw]
- [DECam](../entities/decam.md) — Instrument used for DES SV imaging.[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster and red-sequence membership algorithm.[^raw]
- [Chandra](../entities/chandra.md) — Archival X-ray observatory used to identify AGN.[^raw]
- [CIAO](../entities/ciao.md) — X-ray data reduction and source-detection suite.[^raw]
- [SDSS](../entities/sdss.md) — Reference catalog used to normalize the $m_{\ast}(z)$ relation at $z=0.2$.[^raw]
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — The SPT-East field forms a $139\ \mathrm{deg}^2$ contiguous region within DES SV.[^raw]
- [eROSITA](../entities/erosita.md) — Future X-ray survey mission whose cluster selection could be affected by high-$z$ cluster AGN contamination.[^raw]

## Concepts Covered
- **Cluster AGN Fraction** (`concepts/cluster-agn-fraction`, candidate) — Primary observable measured as a function of redshift and cluster richness.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used as a cluster mass proxy and to define low/high richness bins.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Referenced to relate redMaPPer aperture $R_{\lambda}$ to $R_{200\mathrm{m}}$ and interpret richness trends in terms of cluster mass.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — redMaPPer cluster photometric redshifts used to compute rest-frame $L_X$ and bin evolution.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental suppression of star formation and cold gas in clusters discussed alongside AGN evolution.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Intracluster medium process cited as hindering cold gas availability in cluster galaxies.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Mentioned regarding potential contamination of SZ cluster selection by radio-loud AGN at high redshift.[^raw]

## Limitations & Caveats
- redMaPPer primarily selects red-sequence cluster members, so the sample excludes AGN hosted by blue cluster galaxies; this may introduce incompleteness particularly for high-luminosity AGN ($L_X \gtrsim 10^{44}\ \mathrm{erg\ s^{-1}}$) whose optical counterparts are more likely to be blue.[^raw]
- Central cluster galaxies are excluded to focus on satellite galaxy evolution and to prevent `wavdetect` from misidentifying diffuse X-ray cluster core emission as a point source.[^raw]
- X-ray luminosities rely on photometric redshifts of the host clusters and an assumed uniform power-law spectrum ($\Gamma = 1.7$) corrected only for Galactic absorption.[^raw]
- DES SV covers only $\sim 4\%$ of the full DES footprint, leaving uncertainties too large to rule out a mild (factor of $\sim 2$) difference in AGN fraction between groups and massive clusters.[^raw]

## Key Figures
- `AGNF_richness_tc3.eps` — Cluster AGN fraction as a function of cluster richness ($\lambda$), comparing low-richness ($5 < \lambda < 20$) and high-richness ($\lambda > 20$) systems.[^raw]
- `AGNfraction_vs_red_richoplot_tc3.eps` — Cluster AGN fraction versus redshift split by cluster richness.[^raw]
- `AGNfraction_z_pm_tc3.eps` — Evolution of the cluster AGN fraction with redshift in DES SV compared with previous studies.[^raw]

[^raw]: Bufanda, E. (2017). "The evolution of active galactic nuclei in clusters of galaxies from the Dark Energy Survey." 2017MNRAS.465.2531B.
