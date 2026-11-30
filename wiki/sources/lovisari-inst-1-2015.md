---
type: Source
title: "Scaling properties of a complete X-ray selected galaxy group sample"
description: "XMM-Newton analysis of a complete sample of 20 ROSAT-selected galaxy groups (0.010 <= z <= 0.035) to constrain selection-bias-corrected X-ray scaling relations and quantify non-gravitational feedback."
tags: ["galaxy-groups", "xray-scaling-relations", "baryonic-feedback"]
aliases: ["2015A&A...573A.118L", "1409.3845"]
bibcode: "2015A&A...573A.118L"
arxiv: "1409.3845"
doi: ""
year: 2015
first_author: "L. Lovisari\inst{1} \"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:36Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015A&A...573A.118L"
sources:
  - id: "raw"
    resource: "../../raw/2015A&A...573A.118L"
    title: "Scaling properties of a complete X-ray selected galaxy group sample"
    author: "human:lovisari-inst-1"
    last_modified: "2015-01-01T00:00:00Z"
---

# L. Lovisari\inst{1} \ (2015): Scaling properties of a complete X-ray selected galaxy group sample

## Summary
This paper investigates X-ray scaling relations in the galaxy group regime using [XMM-Newton](../entities/xmm-newton.md) observations of a complete, flux-limited sample selected from the [NORAS](../entities/noras.md) and [REFLEX](../entities/reflex.md) catalogs (derived from the [ROSAT](../entities/rosat.md) All-Sky Survey, [RASS](../entities/rass.md)). Applying a flux limit of $f_{\mathrm{lim}}(0.1\text{--}2.4\ \mathrm{keV}) = 5 \times 10^{-12}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$ and redshift cuts $0.010 \le z \le 0.035$ yields 23 groups, of which 20 are analyzed after excluding three objects (NGC6107, AWM5, and A3574E) due to severe flaring or observational/pileup issues. The primary objective is to measure group-scale scaling relations—specifically correcting $L_{\mathrm{X}}$-$M$ and $L_{\mathrm{X}}$-$T$ for selection effects (such as Malmquist bias)—and compare them with massive clusters ($kT \ge 3\ \mathrm{keV}$) from **HIFLUGCS** (`entities/hiflugcs`, candidate) to test for breaks in self-similarity.[^raw]

To model the faint group emission accurately, the authors subtract the quiescent particle background using filter-wheel-closed templates renormalized in the [3–10] keV band and jointly fit the [XMM-Newton](../entities/xmm-newton.md) spectra with [RASS](../entities/rass.md) data beyond the virial radius to constrain the cosmic X-ray background. Surface brightness profiles in the [0.7–2] keV band are fit with PSF-convolved single and double $\beta$-models. Combining the 20 groups with massive clusters forms a master sample of 82 objects spanning two orders of magnitude in mass, enabling tight constraints on the mass dependence of the gas mass fraction and direct comparisons with hydrodynamical simulations.[^raw]

After correcting for selection biases, the group $L_{\mathrm{X}}$-$M$ relation steepens relative to the observed uncorrected relation and is steeper than that of massive HIFLUGCS clusters, pointing to a gradual mass-dependent change in the true $L_{\mathrm{X}}$-$M$ relation rather than a sharp break in uncorrected mass-proxy relations. Comparison with hydrodynamical simulations demonstrates that gravitational heating alone cannot reproduce the observed $M$-$Y_{\mathrm{X}}$ and $M_{\mathrm{gas}}$-$M$ relations; AGN feedback is required to match the normalization and gas depletion in groups. Furthermore, the choice of **AtomDB** (`entities/atomdb`, candidate) version significantly impacts derived group gas fractions.[^raw]

## Key Claims & Measurements
- **Sample construction:** Flux limit $f_{\mathrm{lim}}(0.1\text{--}2.4\ \mathrm{keV}) = 5 \times 10^{-12}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$ and $0.010 \le z \le 0.035$ selected 23 groups from [NORAS](../entities/noras.md) and [REFLEX](../entities/reflex.md), with 20 groups analyzed after excluding 3 for flaring/window-mode/pileup issues (combined with massive clusters into an 82-object master sample spanning two orders of magnitude in mass).[^raw]
- **Selection-corrected $L_{\mathrm{X}}$-$M$ slope:** The bias-corrected $L_{\mathrm{X}}$-$M$ slope for galaxy groups is $1.66 \pm 0.22$, which is steeper than both the uncorrected observed relation and the bias-corrected slope of $1.08 \pm 0.21$ for massive HIFLUGCS clusters ($kT \ge 3\ \mathrm{keV}$).[^raw]
- **Uncorrected scaling relations & scatter:** Observed (uncorrected) scaling relations for other mass proxies do not exhibit a break at the group scale, and low-mass groups show an intrinsic scatter similar to or smaller than that of massive clusters; $M$-$Y_{\mathrm{X}}$ is least sensitive to dynamical state.[^raw]
- **Gas mass fraction dependence:** Across the 82-object master sample, the gas mass fraction $f_{\mathrm{gas}}$ in galaxy groups is almost a factor of two lower than in massive galaxy clusters.[^raw]
- **AtomDB systematic effect:** Using an updated **AtomDB** (`entities/atomdb`, candidate) version to compute group temperatures and densities yields gas fractions up to $20\%$ lower than an older version (and accounts for a $\sim 13\%$ higher global temperature relative to Sun et al. 2009).[^raw]
- **Simulation comparisons:** For $M$-$Y_{\mathrm{X}}$, simulations including supernovae and AGN feedback (Short et al. 2010 FO run) match the observed slope, though the observed normalization is $\sim 14\%$ lower; for $M$-$T$, observations and simulations agree within $<10\%$ at $10\ \mathrm{keV}$ but differ by $\sim 25\%$ at $1\ \mathrm{keV}$.[^raw]
- **AGN feedback in $M_{\mathrm{gas}}$-$M$:** The observed $M_{\mathrm{gas}}$-$M$ relation agrees to better than $10\%$ at $5 \times 10^{13}\ M_{\odot}$ with Fabjan et al. (2011) simulations that include AGN feedback, whereas simulations with only galactic winds disagree by $>50\%$ at $5 \times 10^{13}\ M_{\odot}$.[^raw]
- **Literature gas-fraction comparisons:** At $R_{2500}$, gas fractions agree within $\le 20\%$ (mean $\sim 10\%$) with Sun et al. (2009), and gas masses agree within $\sim 10\%$ with Sun et al. (2009) and Gastaldello et al. (2007), while 7 of 10 overlapping groups in Eckmiller et al. (2011) have gas masses $25\text{--}75\%$ lower.[^raw]

## Key Equations & Formalism
- **Single and double $\beta$-model surface brightness profile** (convolved with the [XMM-Newton](../entities/xmm-newton.md) PSF and fit in the [0.7–2] keV band for $N=1,2$):
  $$S_X = \sum_{i=1}^N S_i \left[1 + \left(\frac{r}{r_{c,i}}\right)^2\right]^{-3\beta_i + 0.5}$$
  where $S_i$ is the central surface brightness normalization, $r_{c,i}$ is the core radius, and $\beta_i$ is the outer slope parameter of the $i$-th component.[^raw]
- **ICM thermal energy mass proxy ($Y_{\mathrm{X}}$):**
  $$Y_{\mathrm{X}} = M_{\mathrm{gas}} \times T$$
  where $M_{\mathrm{gas}}$ is the gas mass and $T$ is the gas temperature, used as a low-scatter mass proxy insensitive to dynamical state.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L_{\mathrm{X}}$ | X-ray luminosity in the 0.1–2.4 keV band | $10^{43}\ \mathrm{erg\ s^{-1}}$ |
| $M$, $M_{\mathrm{tot}}$ | Total gravitational mass | $M_{\odot}$ |
| $M_{\mathrm{gas}}$ | Intracluster/intragroup gas mass | $M_{\odot}$ |
| $f_{\mathrm{gas}}$ | Gas mass fraction ($M_{\mathrm{gas}} / M_{\mathrm{tot}}$) | dimensionless |
| $T$, $kT$ | X-ray gas temperature | $\mathrm{keV}$ |
| $Y_{\mathrm{X}}$ | Thermal energy mass proxy ($M_{\mathrm{gas}} \times T$) | $M_{\odot}\ \mathrm{keV}$ |
| $R_{500}$, $R_{2500}$ | Overdensity radii enclosing 500 or 2500 times critical density | physical radius |
| $S_X$ | Radial X-ray surface brightness in the [0.7–2] keV band | surface brightness |
| $r_{c,i}$, $\beta_i$ | Core radius and slope of the $i$-th $\beta$-model component | radius, dimensionless |
| $N_{\mathrm{H}}$ | Galactic neutral hydrogen column density | $10^{20}\ \mathrm{cm^{-2}}$ |
| $z$ | Group redshift | dimensionless |
| $f_{\mathrm{lim}}$ | Sample flux limit in the 0.1–2.4 keV band | $\mathrm{erg\ s^{-1}\ cm^{-2}}$ |

## Data, Mocks & Tools Used
- [XMM-Newton](../entities/xmm-newton.md) — EPIC MOS and pn observations of all 23 candidate groups (20 analyzed), reduced with **XMMSAS** (`entities/xmmsas`, candidate) v11.0.0 (`emchain`, `epchain`, `ewavelet`).[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — All-sky survey data used for sample selection and for joint spectral fitting of the cosmic X-ray background beyond the virial radius.[^raw]
- [REFLEX](../entities/reflex.md) & [NORAS](../entities/noras.md) — Parent X-ray cluster catalogs from which the complete group sample was selected.[^raw]
- **HIFLUGCS** (`entities/hiflugcs`, candidate) — Massive cluster comparison sample ($kT \ge 3\ \mathrm{keV}$ subset used to test breaks in scaling relations).[^raw]
- **Sherpa** (`entities/sherpa`, candidate) — Used for F-test model selection between single and double $\beta$-models in surface brightness fitting.[^raw]
- **AtomDB** (`entities/atomdb`, candidate) — Atomic database used in spectral modeling, tested across versions for systematic effects on $T$ and $f_{\mathrm{gas}}$.[^raw]

## Entities Mentioned
- [XMM-Newton](../entities/xmm-newton.md) — Primary X-ray observatory providing EPIC imaging and spectroscopy.
- [ROSAT](../entities/rosat.md) — X-ray mission providing the parent all-sky survey.
- [RASS](../entities/rass.md) — Background spectra extracted beyond the virial radius for joint CXB modeling.
- [REFLEX](../entities/reflex.md) — Southern X-ray cluster catalog used in sample selection.
- [eROSITA](../entities/erosita.md) — Upcoming X-ray survey motivating low-mass scaling relation calibration.
- [Chandra](../entities/chandra.md) — X-ray observatory referenced for group ICM studies.
- [NORAS](../entities/noras.md) — Northern X-ray cluster catalog used in sample selection.
- **HIFLUGCS** (`entities/hiflugcs`, candidate) — Flux-limited massive cluster comparison sample.
- **Suzaku** (`entities/suzaku`, candidate) — X-ray observatory referenced for group gas content studies.
- **XMMSAS** (`entities/xmmsas`, candidate) — XMM-Newton data reduction software (v11.0.0).
- **Sherpa** (`entities/sherpa`, candidate) — Fitting/F-test software for surface brightness profiles.
- **AtomDB** (`entities/atomdb`, candidate) — Atomic database for X-ray plasma emission modeling.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for calibrating low-mass X-ray scaling relations for future surveys like eROSITA.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Role of AGN feedback, cooling, star formation, and galactic winds in depleting group gas fractions and shaping scaling relations.
- **X-ray Selection Bias** (`concepts/xray-selection-bias`, candidate) — Malmquist and selection bias corrections applied to $L_{\mathrm{X}}$-$M$ and $L_{\mathrm{X}}$-$T$ relations.
- **Mass-Observable Scaling Relations** (`concepts/mass-observable-scaling-relations`, candidate) — $L_{\mathrm{X}}$-$M$, $L_{\mathrm{X}}$-$T$, $M$-$T$, $M$-$Y_{\mathrm{X}}$, and $M_{\mathrm{gas}}$-$M$ relations across groups and clusters.
- **Gas Mass Fraction** (`concepts/gas-mass-fraction`, candidate) — Mass dependence of $f_{\mathrm{gas}}$ across two orders of magnitude in mass and sensitivity to AtomDB.

## Limitations & Caveats
- Three of the 23 selected groups (NGC6107, AWM5, and A3574E) had to be excluded due to complete soft-proton flaring, window-mode data loss, or Seyfert-induced pileup.[^raw]
- Group properties at large radii ($R_{500}$) require substantial radial extrapolation from the [XMM-Newton](../entities/xmm-newton.md) field of view, and comparison HIFLUGCS cluster properties were derived using isothermal and single $\beta$-models rather than full temperature profiles.[^raw]
- Simulations without radiative cooling (Short et al. 2010) do not form cool-core systems, limiting direct $M$-$T$ comparison at $1\ \mathrm{keV}$ against a group sample with a large fraction of cool-core systems.[^raw]
- Assumed flat $\Lambda$CDM cosmology ($\Omega_m = 0.27$, $H_0 = 70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$) and 68% confidence-level error bars throughout.[^raw]

## Key Figures
- `8a.eps` — Comparison of the best-fit $M$-$Y_{\mathrm{X}}$ relation from this work with simulations from Short et al. (2010).[^raw]
- `8b.eps` — Comparison of the best-fit $M$-$T$ relation from this work with simulations from Short et al. (2010).[^raw]
- `8c.eps` — Comparison of the best-fit $M_{\mathrm{tot}}$-$M_{\mathrm{gas}}$ relation from this work with simulations from Fabjan et al. (2010/2011).[^raw]
- Additional figures present in the raw directory (captions not included in the provided text excerpt): `1.eps`, `2a.eps`, `2b.eps`, `3a.eps`, `3b.eps`, `4a.eps`, `4b.eps`, `5a.eps`, `5b.eps`, `6.eps`, `A1a.eps`, `A1b.eps`.[^raw]

[^raw]: L. Lovisari\inst{1} \ (2015). "Scaling properties of a complete X-ray selected galaxy group sample." 2015A&A...573A.118L.
