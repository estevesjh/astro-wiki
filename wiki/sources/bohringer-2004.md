---
type: Source
title: "The ROSAT-ESO Flux Limited X-ray (REFLEX) Galaxy cluster survey. V. The cluster catalogue"
description: "Presents the statistically complete, X-ray flux-limited REFLEX catalogue of 447 southern galaxy clusters from the ROSAT All-Sky Survey, together with its full three-dimensional selection function and X-ray conversion tables."
tags: ["cluster-cosmology", "x-ray-surveys", "cluster-catalog"]
aliases: ["2004A&A...425..367B", "astro-ph/0405546"]
bibcode: "2004A&A...425..367B"
arxiv: "astro-ph/0405546"
doi: "10.48550/arXiv.astro-ph/0405546"
year: 2004
first_author: "Böhringer, H."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:57:13Z }
resource: "https://ui.adsabs.harvard.edu/abs/2004A&A...425..367B"
sources:
  - id: "raw"
    resource: "../../raw/2004A&A...425..367B"
    title: "The ROSAT-ESO Flux Limited X-ray (REFLEX) Galaxy cluster survey. V. The cluster catalogue"
    author: "human:bohringer"
    last_modified: "2004-01-01T00:00:00Z"
---

# Böhringer (2004): The ROSAT-ESO Flux Limited X-ray (REFLEX) Galaxy cluster survey. V. The cluster catalogue

## Summary
This paper presents the galaxy cluster catalogue of the ROSAT-ESO Flux Limited X-ray (REFLEX) survey, comprising 447 clusters above a nominal X-ray flux limit of $3 \times 10^{-12}\ \mathrm{erg\,s^{-1}\,cm^{-2}}$ in the $0.1$–$2.4\ \mathrm{keV}$ band over $4.24\ \mathrm{sr}$ ($13\,924\ \mathrm{deg}^2$) of the southern sky ($\delta \le +2.5^\circ$, excluding $|b_{II}| \le 20^\circ$ and the Magellanic Clouds).[^raw] Cluster candidates were drawn from 54,076 X-ray sources in the second processing of the [ROSAT](../entities/rosat.md) All-Sky Survey ([RASS](../entities/rass.md) II), reanalyzed with the growth curve analysis (GCA) method to accurately measure extended-source fluxes, cross-correlated with galaxy density enhancements in the COSMOS optical database, and spectroscopically confirmed through an ESO key programme at La Silla.[^raw]

In addition to the main catalogue (tabulated for a fiducial $\Lambda$CDM cosmology with $H_0 = 70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, as well as an Einstein–de Sitter comparison in electronic tables), the paper provides count-rate-to-flux conversion factors, $K$-correction tables, band-conversion factors, and the full three-dimensional survey selection function.[^raw] Completeness exceeds $90\%$, with an upper limit of $9\%$ on clusters having a dominant X-ray contamination from AGN, making REFLEX the largest statistically complete X-ray cluster sample at the time of publication for large-scale structure and cosmological studies.[^raw]

## Key Claims & Measurements
- **Sample size and sky coverage:** 447 galaxy clusters above a nominal flux limit of $F_n \ge 3 \times 10^{-12}\ \mathrm{erg\,s^{-1}\,cm^{-2}}$ ($0.1$–$2.4\ \mathrm{keV}$) across $13\,924\ \mathrm{deg}^2$ ($4.24\ \mathrm{sr}$) in the southern sky ($\delta \le +2.5^\circ$, $|b_{II}| > 20^\circ$, excluding Magellanic Clouds).[^raw]
- **Completeness and AGN contamination:** Detection and identification completeness exceeds $90\%$ relative to the GCA flux-limited RASS sample, with a conservative upper limit of $9\%$ on clusters with dominant X-ray emission from AGN.[^raw]
- **X-ray data quality:** The median number of detected source photons per REFLEX cluster is $79$ photons, yielding flux measurements with typical accuracy of $10$–$20\%$, with $\sim 80\%$ of sources characterized as extended in X-rays.[^raw]
- **Selection function homogeneity:** At a detection limit of $10$ photons, the nominal flux limit is reached across $97\%$ of the survey sky, and neglecting lower-sensitivity regions would miss only $\sim 14$ clusters.[^raw]
- **Comparison with RASS faint limit and REFLEX II:** A typical RASS faint-source detection of $6$ photons in a $2\ \mathrm{arcmin}$ radius aperture ($\sim 400\ \mathrm{s}$ exposure, $\sim 1.5$ background photons) corresponds to $\sim 3.7\sigma$ and a flux limit of $\sim 3 \times 10^{-13}\ \mathrm{erg\,s^{-1}\,cm^{-2}}$, whereas the ongoing REFLEX II extension lowers the flux limit to $1.8 \times 10^{-12}\ \mathrm{erg\,s^{-1}\,cm^{-2}}$ to include more than $800$ clusters.[^raw]
- **High-$z$ XMM-Newton verification:** An [XMM-Newton](../entities/xmm-newton.md) follow-up of a complete subsample of $13$ luminous REFLEX clusters ($L_x \ge 10^{45}\ \mathrm{erg\,s^{-1}}$ at $0.27 \le z \le 0.31$) confirmed that all $13$ are dominated by diffuse thermal intracluster medium emission, with only $2$ showing a point-source contribution of at most $30\%$.[^raw]

## Key Equations & Formalism
- **Spectral hardness ratio** (used in Table 1 for $T_X = 5\ \mathrm{keV}$ to discriminate cluster emission from soft/AGN sources):
  $$\mathrm{HR} = \frac{\mathrm{counts}(0.5\text{--}2.0\ \mathrm{keV}) - \mathrm{counts}(0.1\text{--}0.4\ \mathrm{keV})}{\mathrm{counts}(0.5\text{--}2.0\ \mathrm{keV}) + \mathrm{counts}(0.1\text{--}0.4\ \mathrm{keV})}$$
  where counts are measured in the hard (channels 52–201) and soft ROSAT PSPC energy bands.[^raw]
- **Rest-frame $K$-correction** (Table 2):
  $$L_{\mathrm{rest}} = K(z, T_X)\, L_{\mathrm{obs}}$$
  where $K(z, T_X)$ is tabulated as a function of redshift $z$ and cluster X-ray temperature $T_X$ to convert observed-band luminosity $L_{\mathrm{obs}}$ to rest-frame luminosity $L_{\mathrm{rest}}$.[^raw]
- **Nominal flux selection threshold:**
  $$F_n \ge 3 \times 10^{-12}\ \mathrm{erg\,s^{-1}\,cm^{-2}} \quad (0.1\text{--}2.4\ \mathrm{keV})$$
  computed using a Raymond–Smith thermal spectrum ($T_X = 5\ \mathrm{keV}$, metallicity $0.3\ Z_\odot$, $z = 0$) absorbed by the Galactic neutral hydrogen column density $N_H$, prior to iterative redshift- and temperature-dependent refinement to $F_x$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $F_n$ | Nominal unabsorbed X-ray flux ($0.1$–$2.4\ \mathrm{keV}$; $T_X = 5\ \mathrm{keV}$, $Z = 0.3\,Z_\odot$, $z = 0$) | $\mathrm{erg\,s^{-1}\,cm^{-2}}$ |
| $F_x$ | Revised unabsorbed X-ray flux using iterative $T_X$ and $z$ | $\mathrm{erg\,s^{-1}\,cm^{-2}}$ |
| $L_x$ | Cluster X-ray luminosity | $\mathrm{erg\,s^{-1}}$ |
| $T_X$ | Cluster intracluster medium X-ray temperature | $\mathrm{keV}$ |
| $N_H$ | Galactic neutral hydrogen column density | $10^{20}\ \mathrm{cm^{-2}}$ |
| $\mathrm{HR}$ | X-ray spectral hardness ratio between $0.5$–$2.0\ \mathrm{keV}$ and $0.1$–$0.4\ \mathrm{keV}$ | dimensionless |
| $z$ | Cluster spectroscopic redshift | dimensionless |
| $H_0$ | Hubble constant (fiducial $70$; EdS comparison $50$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\Omega_m$ | Cosmic matter density parameter (fiducial $0.3$; EdS $1.0$) | dimensionless |
| $\Omega_\Lambda$ | Cosmological constant density parameter (fiducial $0.7$; EdS $0$) | dimensionless |
| $b_{II}$ | Galactic latitude (survey excludes $\|b_{II}\| \le 20^\circ$) | $\mathrm{deg}$ |
| $\delta$ | Equatorial declination (survey boundary $\delta \le +2.5^\circ$) | $\mathrm{deg}$ |

## Data, Mocks & Tools Used
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) (RASS II and RASS III) — X-ray source detection and cluster center redetermination.[^raw]
- **EXSAS** (`entities/exsas`, candidate) — X-ray data reduction and spectral folding with Dickey & Lockman (1990) $N_H$ maps.[^raw]
- **COSMOS** (`entities/cosmos-ukst`, candidate) — Optical galaxy density database from digital scans of UK Schmidt IIIa-J plates used to correlate RASS X-ray sources.[^raw]
- **ESO La Silla** (`entities/eso`, candidate) — Spectroscopic follow-up observations under an ESO key programme.[^raw]
- [SDSS](../entities/sdss.md) — Cross-comparison of parent optical cluster samples with RASS down to $8 \times 10^{-13}\ \mathrm{erg\,s^{-1}\,cm^{-2}}$.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Deep follow-up of $13$ high-luminosity REFLEX clusters ($0.27 \le z \le 0.31$) and a $33$-cluster volume-complete sample.[^raw]

## Entities Mentioned
- [ROSAT](../entities/rosat.md) — X-ray observatory providing the all-sky survey data.
- [RASS](../entities/rass.md) — ROSAT All-Sky Survey (RASS II for selection, RASS III for updated centers).
- [XMM-Newton](../entities/xmm-newton.md) — Follow-up X-ray observatory for high-luminosity and volume-complete subsamples.
- [SDSS](../entities/sdss.md) — Optical survey used for joint RASS–optical cluster detection comparisons.
- [WMAP](../entities/wmap.md) — Cosmic microwave background dataset noted for cross-correlation studies.
- [REFLEX](../entities/reflex.md) — ROSAT-ESO Flux Limited X-ray galaxy cluster survey.
- **XBACS** (`entities/xbacs`, candidate) — X-ray Brightest Abell-type Cluster Sample compared against REFLEX.
- **HIFLUGCS** (`entities/hiflugcs`, candidate) — Highest X-ray Flux Galaxy Cluster Sample, fully contained within REFLEX in the overlap area.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Use of a statistically complete X-ray cluster sample with a 3D selection function to trace large-scale structure and constrain cosmological models.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining X-ray RASS detections with optical COSMOS/SDSS galaxy catalogs, VLT dynamics, and SZ/CMB observations.
- **Survey Selection Function** (`concepts/survey-selection-function`, candidate) — Sky-coverage and angular modulation of the flux-limited detection probability.
- **Growth Curve Analysis** (`concepts/growth-curve-analysis`, candidate) — Cumulative X-ray count-rate integration to a flat plateau to measure total fluxes of extended cluster sources.
- **X-Ray Luminosity-Mass Relation** (`concepts/xray-luminosity-mass-relation`, candidate) — Correlation between X-ray luminosity, temperature, and total gravitational mass underpinning cluster cosmology.

## Limitations & Caveats
- The candidate list was frozen in 1998 using RASS II rather than RASS III, although cluster centers were updated using RASS III and X-ray properties were verified to be consistent.[^raw]
- Up to $9\%$ of the catalogued cluster sources may have significant X-ray flux contamination from AGN.[^raw]
- Two clusters from the RASS1 Bright Sample (RXCJ2129.6+0005 and RXJ0600.5-4846) were not flagged by the automated COSMOS optical correlation and were excluded from the main catalogue to preserve homogeneous selection.[^raw]
- Extending to lower flux limits (such as REFLEX II at $1.8 \times 10^{-12}\ \mathrm{erg\,s^{-1}\,cm^{-2}}$) degrades flux accuracy, complicates AGN discrimination and optical identification, and makes spatial modulation of the selection function non-negligible.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Böhringer, H. (2004). "The ROSAT-ESO Flux Limited X-ray (REFLEX) Galaxy cluster survey. V. The cluster catalogue." 2004A&A...425..367B.
