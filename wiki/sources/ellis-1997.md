---
type: Source
title: "The Homogeneity of Spheroidal Populations in Distant Clusters"
description: "High-precision HST WFPC-2 rest-frame UV-optical photometry of morphologically selected spheroidal galaxies in three $z\\sim0.54$ clusters reveals $<0.1$ mag rms color scatter, constraining their primary star formation epoch to $z_F > 3$."
tags: ["galaxy-evolution", "cluster-galaxies", "color-magnitude-relation"]
aliases: ["1997ApJ...483..582E", "astro-ph/9607154"]
bibcode: "1997ApJ...483..582E"
arxiv: "astro-ph/9607154"
doi: "10.48550/arXiv.astro-ph/9607154"
year: 1997
first_author: "Ellis, Richard S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:48:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/1997ApJ...483..582E"
sources:
  - id: "raw"
    resource: "../../raw/1997ApJ...483..582E"
    title: "The Homogeneity of Spheroidal Populations in Distant Clusters"
    author: "human:ellis"
    last_modified: "1997-01-01T00:00:00Z"
---

# Ellis (1997): The Homogeneity of Spheroidal Populations in Distant Clusters

## Summary
This paper extends the local rest-frame $(U-V)$ color-magnitude (C-M) scatter test of Bower, Lucey & Ellis (1992, BLE) to three intermediate-redshift galaxy clusters at $\overline{z} \simeq 0.54$: Cl0016+16 ($z = 0.546$), Cl0054$-$27 ($z = 0.563$), and Cl0412$-$65 ($z = 0.510$).[^raw] Using deep [Hubble Space Telescope (HST)](../entities/hst.md) **WFPC-2** (`entities/wfpc2`, candidate) imaging in the F555W and F814W passbands—which closely sample rest-frame $U$ ($341 \pm 40$ nm) and $V$ ($538 \pm 57$ nm) at $z = 0.54$—the authors morphologically isolate spheroidal galaxies (E and S0) from disk galaxies down to $I_{814} = 23.0$ ($M_V < -17.8 + 5\log h$).[^raw] Photometric zero-points across the three clusters are cross-calibrated to $4\%$ precision using single-night ground-based Johnson $V$ and Cousins $I$ observations from the **2.5m Du Pont Telescope (LCO)** (`entities/du-pont-lco`, candidate).[^raw]

Across all three clusters, the authors measure an intrinsic rms scatter of $< 0.1$ mag (and $< 0.07$ mag in the primary analysis) in $(V_{555} - I_{814})$ around the C-M relation for ellipticals and E/S0 galaxies, with no significant increase in scatter toward fainter luminosities down to $L \sim L_V^* + 3$ beyond observational errors and no distinction in scatter between E and S0 subclasses.[^raw] Furthermore, the cluster-to-cluster external scatter in mean C-M color ($\lesssim 0.03$ mag) is smaller than the internal scatter within individual clusters ($\lesssim 0.07$ mag), despite the wide range in cluster richness and X-ray luminosity.[^raw] Interpreting this homogeneity at $z = 0.54$ implies a minimum stellar population age of $5$–$6$ Gyr at the epoch of observation, placing the bulk of star formation in cluster spheroidals before $z_F \simeq 3$ in conventional cosmologies without a dominant cosmological constant.[^raw]

## Key Claims & Measurements
- **Sample & depth:** WFPC-2 F555W and F814W observations cover the central $0.7\ h^{-1}\mathrm{Mpc}$ ($\sim 0.35\ h^{-1}\mathrm{kpc\ pixel^{-1}}$) of Cl0016+16 ($z=0.546$), Cl0054$-$27 ($z=0.563$), and Cl0412$-$65 ($z=0.510$), reaching a $5\sigma$ limiting depth of $I_{814} = 26.7$.[^raw]
- **Photometric precision:** Aperture $(V_{555} - I_{814})$ colors within $5\ h^{-1}\mathrm{kpc}$ ($\sim 1.4$ arcsec) achieve $< 2\%$ precision at $I_{814} = 21.0$, $\pm 0.016$ mag average error ($\pm 0.015$ mag median) at $I_{814} = 22.0$, and $\pm 0.063$ mag average error ($\pm 0.053$ mag median) at $I_{814} = 23.0$.[^raw]
- **Inter-cluster & chip-to-chip calibration:** Ground-based LCO $V, I$ calibration yields WFPC-2 zero-point offsets of $-0.017 \pm 0.035$ (Cl0016+16), $-0.062 \pm 0.043$ (Cl0054$-$27), and $+0.072 \pm 0.036$ mag (Cl0412$-$65), achieving $4\%$ relative color precision across clusters; chip-to-chip offsets across the three WFC CCDs are bounded at $\Delta < 0.02$ mag.[^raw]
- **Color-magnitude slope & bluing:** The rest-frame UV-optical C-M slope at $z = 0.54$ matches the local slope, with a modest mean bluing of $\Delta \simeq -0.3$ mag relative to $z = 0$.[^raw]
- **Internal & external C-M scatter:** The rms scatter in $(V_{555} - I_{814})$ is $\leq 0.1$ mag (and $< 0.07$ mag) down to $I_{814} = 23.0$ ($M_V = -17.8 + 5\log h$), with no luminosity trend and no difference between E and S0 galaxies; external cluster-to-cluster scatter is $\lesssim 0.03$ mag, smaller than the internal scatter ($\lesssim 0.07$ mag).[^raw]
- **Formation epoch constraint:** A scatter $< 0.07$ mag at $z = 0.54$ implies a minimum stellar age of $t_F \simeq 5$ Gyr (or $> 6$ Gyr for a $1$ Gyr burst with synchronicity parameter $\beta = 1$ and $t_H = 15$ Gyr, $h = 0.5$). For $h = 0.7$, $\Omega_0 = 0.05$ (or $\Omega_0 = 1$, $h = 0.5$), the bulk of star formation occurred prior to $z_F \simeq 3$ for any $\beta > 0.3$.[^raw]
- **E:S0 ratio evolution:** The E:S0 number ratio in the $z \simeq 0.54$ clusters is substantially higher than in local clusters like Coma and Virgo, indicating continued S0 production after $z = 0.54$ even though luminous S0s at $z = 0.54$ share the same tight color scatter as ellipticals.[^raw]

## Key Equations & Formalism
- **Foreground Galactic reddening correction** applied to $(V_{555} - I_{814})$ colors (reducing all clusters to Cl0016+16 using NED $A_B$ values of $0.08$, $0.06$, and $0.10$ mag):
  $$\delta(V_{555} - I_{814}) = 0.36\, A_B$$
  where $A_B$ is the $B$-band extinction.[^raw]
- **Differential $k$-correction** across the narrow cluster redshift range around $\overline{z} = 0.54$, adopting a present-day giant elliptical SED:
  $$\frac{\delta k(V_{555} - I_{814})}{\delta z} = 1.8$$
  yielding combined reddening and redshift color corrections of $-0.025$ mag (Cl0054$-$27) and $+0.057$ mag (Cl0412$-$65) relative to Cl0016+16.[^raw]
- **Absolute magnitude limits** for the bright ($I_{814} < 21.0$) and faint ($I_{814} < 23.0$) spheroidal samples (assuming $q_0 = 0.5$):
  $$M_V \simeq -19.8 + 5 \log h \quad (I_{814} < 21.0), \qquad M_V < -17.8 + 5 \log h \quad (I_{814} < 23.0)$$
  where $h = H_0 / (100\ \mathrm{km\ s^{-1}\ Mpc^{-1}})$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster or formation redshift ($\overline{z} = 0.54$, $z_F$) | dimensionless |
| $V_{555}, I_{814}$ | HST WFPC-2 F555W and F814W apparent magnitudes | mag (WFPC-2 flight system) |
| $(V_{555} - I_{814})$ | Observed WFPC-2 color (rest-frame $\sim U - V$ at $z=0.54$) | mag |
| $(U - V)$ | Rest-frame UV-optical color | mag |
| $M_V$ | Absolute $V$-band magnitude | mag ($+ 5 \log h$) |
| $L_V^*$ | Characteristic $V$-band galaxy luminosity | $L_\odot$ |
| $h$ | Dimensionless Hubble parameter, $H_0 / (100\ \mathrm{km\ s^{-1}\ Mpc^{-1}})$ | dimensionless |
| $q_0$ | Cosmological deceleration parameter (fiducial $q_0 = 0.5$) | dimensionless |
| $\Omega_0, \Omega_\Lambda$ | Matter and cosmological-constant density parameters | dimensionless |
| $A_B$ | Foreground Galactic $B$-band extinction | mag |
| $k(V_{555} - I_{814})$ | Color $k$-correction | mag |
| $t_F, t_H$ | Stellar population formation age and Hubble time | Gyr |
| $\beta$ | Star-formation synchronicity parameter (from BLE) | dimensionless |

## Data, Mocks & Tools Used
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based optical imaging of Cl0016+16, Cl0054$-$27, and Cl0412$-$65.[^raw]
- **WFPC-2** (`entities/wfpc2`, candidate) — F555W and F814W imaging camera used for morphology and rest-frame UV-optical photometry.[^raw]
- **2.5m Du Pont Telescope (LCO)** (`entities/du-pont-lco`, candidate) — Ground-based Johnson $V$ and Cousins $I$ imaging on a single photometric night for inter-cluster zero-point calibration.[^raw]
- **William Herschel Telescope (WHT)** (`entities/wht`, candidate) — 4.2m ground-based imaging of Cl0016+16 used to test chip-to-chip zero-point stability and compare faint-limit photometric precision.[^raw]
- [SExtractor](../entities/sextractor.md) — Source detection above $\mu_{814} = 25.0\ \mathrm{mag\ arcsec^{-2}}$ and integrated **BEST\_MAG** photometry.[^raw]
- **IRAF/STSDAS** (`entities/iraf-stsdas`, candidate) — Image alignment and cosmic-ray rejection via `CRREJ`.[^raw]
- [NED](../entities/ned.md) — Source of foreground Galactic $A_B$ reddening values.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — Primary imaging facility for the three $z \simeq 0.54$ clusters.
- **WFPC-2** (`entities/wfpc2`, candidate) — Instrument providing F555W and F814W frames.
- **MORPHS Collaboration** (`entities/morphs`, candidate) — Parent morphological study of distant clusters.
- **2.5m Du Pont Telescope (LCO)** (`entities/du-pont-lco`, candidate) — Ground-based photometric calibration telescope.
- **William Herschel Telescope (WHT)** (`entities/wht`, candidate) — Ground-based comparison dataset for Cl0016+16.
- [SExtractor](../entities/sextractor.md) — Galaxy detection and photometry package.
- **IRAF/STSDAS** (`entities/iraf-stsdas`, candidate) — Reduction and stacking software (`CRREJ`).
- [NED](../entities/ned.md) — Extragalactic database for Galactic extinction.
- **Hubble Deep Field (HDF)** (`entities/hdf`, candidate) — Source of Lyman-limit $z \gtrsim 3$ galaxy comparisons.
- [Keck Observatory](../entities/keck.md) — Spectroscopic confirmation of $z > 3$ star-forming galaxies.

## Concepts Covered
- **Color-Magnitude Relation** (`concepts/color-magnitude-relation`, candidate) — Rest-frame $(U-V)$ vs. $M_V$ sequence and its scatter as a clock for spheroidal star formation.
- **Star Formation History** (`concepts/star-formation-history`, candidate) — Single-burst vs. extended/stochastic star formation prior to $z = 0.54$.
- **Morphological Classification** (`concepts/morphological-classification`, candidate) — Blind visual separation of E, S0, and disk galaxies in WFPC-2 frames.
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Evolution of the E:S0 ratio between $z = 0.54$ and local clusters.
- **Passive Evolution** (`concepts/passive-evolution`, candidate) — Modest $\Delta \simeq -0.3$ mag bluing of the C-M relation from $z = 0$ to $z = 0.54$.
- **K-Correction** (`concepts/k-correction`, candidate) — Differential $(V_{555} - I_{814})$ color correction across $z = 0.510$–$0.563$.
- **Hierarchical Galaxy Formation** (`concepts/hierarchical-galaxy-formation`, candidate) — Comparison of $z_F > 3$ constraints with semi-analytic merger models.

## Limitations & Caveats
- **Cluster selection bias:** The three clusters were not selected via well-defined volume-limited search criteria, limiting generalization of the total volume density of red starlight to all rich clusters.[^raw]
- **Progenitor bias:** Selecting the richest clusters at $z \simeq 0.54$ does not guarantee they are direct progenitors of local clusters like Coma and Virgo, and continued formation of some ellipticals or S0s at $z < 0.54$ cannot be ruled out.[^raw]
- **Cosmological & synchronicity degeneracy:** Bringing the inferred formation epoch below $z_F \simeq 3$ requires either highly synchronized formation ($\beta \simeq 0.1$) or a world model dominated by a cosmological constant ($\Omega_\Lambda \simeq 0.8$).[^raw]
- **Color-correction extrapolation:** Ground-based LCO calibration relies on extrapolating standard-star color terms from $(V-I) \sim 1$ to $(V-I) \sim 2.5$ for distant E/S0s, contributing to the $\pm 0.029$ mag ($V$) and $\pm 0.015$ mag ($I$) calibration uncertainty.[^raw]

## Key Figures
- `duv_fig1a.jpg` — WFPC-2 F555W/F814W image of the core region of one of the $z \simeq 0.54$ clusters (Figure 1a).[^raw]
- `duv_fig1b.jpg` — WFPC-2 F555W/F814W image of the core region of the second $z \simeq 0.54$ cluster (Figure 1b).[^raw]
- `duv_fig1c.jpg` — WFPC-2 F555W/F814W image of the core region of the third $z \simeq 0.54$ cluster (Figure 1c).[^raw]

[^raw]: Ellis, Richard S. (1997). "The Homogeneity of Spheroidal Populations in Distant Clusters." 1997ApJ...483..582E.
