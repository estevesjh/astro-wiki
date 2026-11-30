---
type: Source
title: "Galaxy Star Formation as a Function of Environment in the Early Data Release of the Sloan Digital Sky Survey"
description: "Uses a volume-limited sample of 8598 galaxies from the SDSS Early Data Release to establish the density–SFR relation, finding that star formation is suppressed above a characteristic projected density of ~1 h_75^-2 Mpc^-2 and out to 3–4 virial radii around groups and clusters."
tags: ["galaxy-evolution", "galaxy-quenching", "sdss"]
aliases: ["2003ApJ...584..210G", "astro-ph/0210193"]
bibcode: "2003ApJ...584..210G"
arxiv: "astro-ph/0210193"
doi: "10.1086/345593"
year: 2003
first_author: "Gómez, Percy L."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2003ApJ...584..210G"
sources:
  - id: "raw"
    resource: "../../raw/2003ApJ...584..210G"
    title: "Galaxy Star Formation as a Function of Environment in the Early Data Release of the Sloan Digital Sky Survey"
    author: "human:gomez"
    last_modified: "2003-01-01T00:00:00Z"
---

# Gómez (2003): Galaxy Star Formation as a Function of Environment in the Early Data Release of the Sloan Digital Sky Survey

## Summary
This paper investigates the environmental dependence of galaxy star formation at low redshift ($0.05 \le z \le 0.095$) using a volume-limited sample of $8598$ galaxies ($M(r^*) \le -20.45$) drawn from the Early Data Release (EDR) of the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md).[^raw] Star formation activity is quantified uniformly for all galaxies—not solely emission-line objects—using $\mathrm{H}\alpha$ and $[\mathrm{O\,\textsc{ii}}]$ equivalent widths (EWs), $\mathrm{H}\alpha$-derived star formation rates ($\mathrm{SFR}$), and $z^*$-band normalized star formation rates ($\mathrm{SFRN}$).[^raw] Local environment is measured both via the projected surface density to the 10th nearest spectroscopic neighbor ($0.08$ to $10\,h_{75}^{-2}\,\mathrm{Mpc}^{-2}$) and via clustercentric radius relative to $17$ objectively selected clusters and groups spanning velocity dispersions of $\simeq 200$ to $1000\,\mathrm{km\,s^{-1}}$.[^raw]

The authors establish a continuous *density–SFR relation* analogous to the Dressler (1980) [Morphology-Density Relation](../concepts/morphology-density-relation.md), characterized by an overall shift to lower SFRs in dense regions, a strong suppression of the strongly star-forming tail ($\mathrm{H}\alpha$ $\mathrm{EW} > 5\,\text{\AA}$, 75th percentile), and a characteristic "break" at a projected galaxy density of $\simeq 1\,h_{75}^{-2}\,\mathrm{Mpc}^{-2}$.[^raw] Around the $17$ clusters and groups, galaxy SFRs begin to decline relative to the field at $3$–$4$ virial radii ($>1\sigma$ significance), matching the $\simeq 1\,h_{75}^{-2}\,\mathrm{Mpc}^{-2}$ density break at $2$–$3$ virial radii.[^raw] Using the SDSS inverse concentration index, the authors find that strongly star-forming late-type galaxies within $2$ virial radii differ from field late-types, suggesting that morphology alone is unlikely to explain the observed environmental [Galaxy Quenching](../concepts/galaxy-quenching.md).[^raw]

## Key Claims & Measurements
- **Volume-limited SDSS EDR sample:** From $\sim 50{,}000$ EDR spectra over $460\,\mathrm{deg}^2$, quality cuts ($z$ confidence $\ge 0.7$, removal of warning flags, duplicates, $z^* > 22.83$ objects, and masked $\mathrm{H}\alpha$/$[\mathrm{O\,\textsc{ii}}]$ spectra) followed by $0.05 \le z \le 0.095$ and $M(r^*) \le -20.45$ ($\simeq M^\star(r^*) + 1$) yield $8598$ galaxies ($6626$ after removing $1972$ galaxies with $<75\%$ of their 10th-nearest-neighbor circle inside the EDR boundary).[^raw]
- **Characteristic density break:** The density–EW, density–SFR, and density–SFRN relations exhibit a break at a local projected galaxy density of $\sim 1\,h_{75}^{-2}\,\mathrm{Mpc}^{-2}$ (for galaxies brighter than $M^\star$), with the strongest suppression seen in the 75th percentile of strongly star-forming galaxies ($\mathrm{H}\alpha$ $\mathrm{EW} > 5\,\text{\AA}$).[^raw]
- **Clustercentric radial onset:** Across $17$ clusters and groups ($\sigma_v \simeq 200$–$1000\,\mathrm{km\,s^{-1}}$), the SFR distribution begins to diverge from the field at $3$–$4$ virial radii ($>1\sigma$ statistical significance via KS and bootstrap tests), corresponding to the $\simeq 1\,h_{75}^{-2}\,\mathrm{Mpc}^{-2}$ density break at $2$–$3$ virial radii.[^raw]
- **Cluster core EWs:** Within $1$ virial radius of the $17$ clusters/groups, the mean (median) $\mathrm{H}\alpha$ EW is $3.4\,\text{\AA}$ ($-0.7\,\text{\AA}$) and the mean (median) $[\mathrm{O\,\textsc{ii}}]$ EW is $3.2\,\text{\AA}$ ($1.8\,\text{\AA}$).[^raw]
- **Morphology vs. SFR:** More than $75\%$ of strongly star-forming galaxies ($\mathrm{H}\alpha$ $\mathrm{EW} > 5\,\text{\AA}$) are classified as late-type via the SDSS inverse concentration index, and a KS test indicates that this star-forming late-type population differs within $2$ virial radii compared to the field.[^raw]
- **Luminosity function invariance:** Over the bright $z^*$-band luminosity range probed, the galaxy luminosity function remains unchanged within errors as a function of local galaxy density.[^raw]
- **Cosmology assumed:** $H_0 = 75\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_m = 0.3$, and $\Omega_\Lambda = 0.7$.[^raw]

## Key Equations & Formalism
- **$\mathrm{H}\alpha$ star formation rate calibration** (Kennicutt 1998, Case B recombination, Salpeter IMF):
  $$\mathrm{SFR}\,(M_\odot\,\mathrm{yr}^{-1}) = 7.9 \times 10^{-42}\,L(\mathrm{H}\alpha)$$
  where $L(\mathrm{H}\alpha)$ is the observed $\mathrm{H}\alpha$ luminosity in $\mathrm{erg\,s^{-1}}$ (subsequently corrected for SFR-dependent reddening using Hopkins et al. 2001).[^raw]
- **Normalized star formation rate ($\mathrm{SFRN}$):**
  $$\mathrm{SFRN} = \frac{\mathrm{SFR}}{L^{\mathrm{AB}}_{z^*}}$$
  where $L^{\mathrm{AB}}_{z^*}$ is the $k$-corrected ($<0.2\,\mathrm{mag}$) AB $z^*$-band luminosity at $9049\,\text{\AA}$ in $\mathrm{erg\,s^{-1}\,\AA^{-1}}$, re-normalized by the characteristic luminosity $L^\star(z^*) = 6.34 \times 10^{41}\,\mathrm{erg\,s^{-1}\,\AA^{-1}}$ as a stellar-mass proxy.[^raw]
- **Volume-limited magnitude threshold:**
  $$M^\star_{r^*} = -20.8 + 5\log h, \qquad M(r^*) \le -20.45$$
  defining the $h = 0.75$ luminosity cut corresponding to $\simeq M^\star(r^*) + 1$ at the SDSS spectroscopic limit $r^* = 17.7$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathrm{SFR}$ | Star formation rate from $\mathrm{H}\alpha$ | $M_\odot\,\mathrm{yr}^{-1}$ (3" fiber, Case B, Salpeter IMF) |
| $L(\mathrm{H}\alpha)$ | Observed $\mathrm{H}\alpha$ emission-line luminosity | $\mathrm{erg\,s^{-1}}$ |
| $\mathrm{SFRN}$ | Normalized star formation rate ($\mathrm{SFR}/L^{\mathrm{AB}}_{z^*}$) | SFR per unit $z^*$-band luminosity (scaled by $L^\star(z^*)$) |
| $L^{\mathrm{AB}}_{z^*}$ | $k$-corrected AB $z^*$-band luminosity at $9049\,\text{\AA}$ | $\mathrm{erg\,s^{-1}\,\AA^{-1}}$ |
| $L^\star(z^*)$ | Characteristic $z^*$-band AB luminosity ($6.34 \times 10^{41}$) | $\mathrm{erg\,s^{-1}\,\AA^{-1}}$ |
| $\mathrm{EW}$ | Rest-frame emission-line equivalent width ($\mathrm{H}\alpha$ or $[\mathrm{O\,\textsc{ii}}]$) | $\text{\AA}$ |
| $M(r^*)$ | $k$-corrected $r^*$-band absolute Petrosian magnitude | mag ($H_0 = 75\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) |
| $M^\star_{r^*}$ | Characteristic $r^*$-band absolute magnitude ($-20.8 + 5\log h$) | mag |
| $R_v$ | Cluster/group virial radius (projected in data; 3D in models) | $h_{75}^{-1}\,\mathrm{Mpc}$ |
| $z$ | Spectroscopic galaxy redshift | dimensionless ($0.05 \le z \le 0.095$) |
| $H_0$ | Hubble constant ($75$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\Omega_m, \Omega_\Lambda$ | Matter and dark energy density parameters ($0.3, 0.7$) | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Early Data Release (EDR) 5-band ($u^*g^*r^*i^*z^*$) photometry and $R \simeq 1800$ fiber spectroscopy reduced with the SDSS photometric and spectroscopic pipelines.[^raw]
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — External spectroscopic survey used to cross-check the critical density break ($\sim 1\,\mathrm{Mpc}^{-2}$) and radial suppression beyond $3$ virial radii.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary survey providing the $8598$-galaxy volume-limited sample and $17$ clusters/groups.[^raw]
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — Compared against for environmental SFR suppression and critical projected density.[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Central phenomenon: suppression of $\mathrm{H}\alpha$ and $[\mathrm{O\,\textsc{ii}}]$ EWs, SFR, and SFRN above $\sim 1\,h_{75}^{-2}\,\mathrm{Mpc}^{-2}$ and within $3$–$4\,R_v$ of groups and clusters.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Tested as a potential driver of the density–SFR relation using SDSS inverse concentration indices; star-forming late-types still show reduced SFRs within $2\,R_v$.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Cited alongside hot-gas reservoir stripping ("strangulation" in hierarchical models), galaxy harassment, and tidal disruption as candidate physical mechanisms.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Related via the invariance of the bright $z^*$-band luminosity function across local density and the use of $L^{\mathrm{AB}}_{z^*}$ as a stellar-mass proxy in SFRN.[^raw]

## Limitations & Caveats
- **Fiber aperture bias:** SDSS $3''$ fiber spectra sample only the inner regions of galaxies ($\sim 5.5\,\mathrm{kpc}$ at $z=0.1$), making measured SFRs systematically lower by a factor of $\sim 5$ than total galaxy SFRs; the $z \ge 0.05$ lower limit mitigates redshift-dependent aperture variation.[^raw]
- **Negative EWs and stellar absorption:** Statistical noise and underlying stellar $\mathrm{H}\alpha$ absorption ($< 5\,\text{\AA}$) produce a small tail of negative EWs/SFRs, which are retained when computing medians and quartiles to avoid artificially skewing the distributions.[^raw]
- **Survey geometry edge effects:** The narrow EDR strips ($14.8\,h_{75}^{-1}\,\mathrm{Mpc}$ wide at median redshift) require discarding $1972$ galaxies whose 10th-nearest-neighbor circle falls $< 75\%$ inside the survey boundary.[^raw]
- **Morphological classification uncertainty:** Potential systematic biases in the inverse concentration index prevent definitive claims on the independence of the density–SFR and density–morphology relations.[^raw]
- **Dust extinction:** Dust optical depth and geometry remain the largest calibration uncertainty for emission-line SFRs, though cross-checks with $[\mathrm{O\,\textsc{ii}}]$ and SFR-dependent reddening corrections indicate the trends are robust.[^raw]

## Key Figures
- `f1.eps`, `f2.eps`, `f3.eps`, `f4.eps`, `f5.eps`, `f6.eps`, `f7.eps`, `f8.eps`, `f10.eps`, `f11.eps`, `f12.eps`, `f14.eps`, `f15.eps`, `f16.eps`, `f18.eps` — Figures extracted in the raw directory (individual captions are not present in the provided text excerpt; referenced plots in the text include the $\mathrm{H}\alpha$ and $[\mathrm{O\,\textsc{ii}}]$ EW distributions, the density–EW and density–SFR/SFRN relations, and the mapping between local projected density and clustercentric virial radius).[^raw]

[^raw]: Gómez, Percy L. (2003). "Galaxy Star Formation as a Function of Environment in the Early Data Release of the Sloan Digital Sky Survey." 2003ApJ...584..210G.
