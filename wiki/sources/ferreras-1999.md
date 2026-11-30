---
type: Source
title: "The Age and Metallicity Range of Early-Type Galaxies in Clusters"
description: "Unbiased photometric constraints on the allowed age and metallicity ranges of cluster early-type galaxies from Coma to z ~ 0.9, showing that the tight color-magnitude relation allows extended assembly if younger galaxies are more metal-rich."
tags: ["galaxy-evolution", "early-type-galaxies", "color-magnitude-relation"]
aliases: ["1999ApJ...521...81F", "astro-ph/9803235"]
bibcode: "1999ApJ...521...81F"
arxiv: "astro-ph/9803235"
doi: "10.48550/arXiv.astro-ph/9803235"
year: 1999
first_author: "Ferreras, Ignacio"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:48:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/1999ApJ...521...81F"
sources:
  - id: "raw"
    resource: "../../raw/1999ApJ...521...81F"
    title: "The Age and Metallicity Range of Early-Type Galaxies in Clusters"
    author: "human:ferreras"
    last_modified: "1999-01-01T00:00:00Z"
---

# Ferreras (1999): The Age and Metallicity Range of Early-Type Galaxies in Clusters

## Summary
This paper presents a model-independent method to determine the full range of ages and metallicities allowed by the broadband photometric properties of morphologically classified early-type (E/S0) galaxies in clusters.[^raw] Using Bruzual & Charlot (1998) instantaneous-burst stellar population synthesis models spanning $5\times 10^{-3} \leq Z/Z_\odot \leq 5$, the authors map the regions in age–metallicity space that simultaneously reproduce the local Coma cluster color-magnitude (CM) relation at $z \approx 0$ and the optical-to-near-infrared CM relations of 17 clusters observed with the *Hubble Space Telescope* (*HST*) over $0.308 \leq z \leq 0.895$.[^raw]

The analysis confirms that metallicity variations must play a role in establishing the slope of the cluster CM relation, as pure age-driven models fail to preserve both the slope and magnitude range over cosmic time.[^raw] Crucially, the authors demonstrate that the small scatter of the CM relation out to $z \sim 1$ does not formally require a single, synchronous high-redshift star-formation epoch ($z_F > 2$) for all early-type galaxies, contrary to earlier fixed-metallicity $\partial(U-V)/\partial t$ arguments.[^raw] Instead, the observations allow a broad range of formation redshifts provided that galaxies assembling more recently are systematically more metal-rich than older galaxies of similar luminosity.[^raw]

Across the entire allowed age–metallicity region, the predicted evolution of commonly used Lick/IDS spectral indices ($\mathrm{Mg}_2$, $\mathrm{H}\beta$, $\mathrm{C4668}$, $\mathrm{Mg}_b$, $\mathrm{H}\gamma_A$, and $\mathrm{MgFe}$) and the luminosity dependence of the $V$-band mass-to-light ratio ($M/L_V$) remain consistent with *apparently* passive evolution and independent dynamical observations.[^raw] Consequently, broadband spectrophotometric properties alone cannot distinguish between monolithic collapse at high redshift and hierarchical disk-merging scenarios; additional probes such as high-redshift red-galaxy counts and separate E vs. S0 morphological evolution are required.[^raw]

## Key Claims & Measurements
- **Cluster sample:** 17 clusters at $0.308 \leq z_{cl} \leq 0.895$ from Stanford, Eisenhardt & Dickinson (1998) with *HST* WFPC2 E/S0 morphologies, near-infrared $J, H, K$ photometry ($5\sigma$ detection down to $2\text{ mag}$ fainter than $L_\star$, corresponding to $K = 17.6$ at $z = 0.308$ and $K = 20.0$ at $z = 0.895$), and two *blue*/*red* optical bands bracketing the $4000\text{ \AA}$ break, with $>85\%$ expected cluster membership.[^raw]
- **Cosmology and Coma calibration:** Adopts $H_0 = 60\text{ km s}^{-1}\text{ Mpc}^{-1}$ and $\Omega_0 = 0.3$, yielding a Coma cluster distance modulus of $35.41\text{ mag}$ for $cz \approx 7186\text{ km s}^{-1}$.[^raw]
- **Age–metallicity degeneracy slopes ($\Delta\log t/\Delta\log Z$):** At $M_V = -17.5, -19.0, -20.5, -22.0$, the Bruzual & Charlot (1998) models give $\Delta\log t/\Delta\log Z = 1.19, 1.24, 1.30, 1.35$ for $U-V$; $1.59, 1.69, 1.79, 1.89$ for $V-K$; $1.33, 1.36, 1.40, 1.45$ for $\mathrm{Mg}_b$; and $0.47, 0.48, 0.49, 0.50$ for $\mathrm{H}\beta$, deviating by $\sim 20\%$ from Worthey's (1994) fixed "3/2 rule".[^raw]
- **Photometric acceptance criterion:** Models are retained if they match the Coma CM relation at $z \approx 0$ and simultaneously lie within $3\sigma$ of the cluster CM relation in *blue*$-K$, *red*$-K$, $J-K$, and $H-K$ across four $\sim 1\text{ mag}$ apparent $K$-magnitude bins.[^raw]
- **Age–metallicity tradeoff:** The tight CM scatter out to $z \sim 1$ does not require a common formation epoch, provided that younger early-type galaxies are on average more metal-rich than older galaxies of the same luminosity.[^raw]
- **Faint blue outliers:** Morphologically classified E/S0 galaxies at $22 \lesssim I \lesssim 23$ with colors bluer than the CM relation in clusters such as F1557.19TC, Cl 0016+16, and J1888.16CL would correspond to young, metal-poor galaxies at low $z_F$ if they are true cluster members rather than field contaminants.[^raw]
- **Spectral indices and mass-to-light ratios:** Across the allowed age–metallicity space, predicted Lick/IDS indices and $M/L_V$ (normalized to $\log(M/L_V) = 0.8$ at $L_V = L_\ast$) match passive evolution ($z_F = 5$, $Z_\odot$ and $0.4\,Z_\odot$) and observed fundamental-plane $M/L_V$ trends.[^raw]

## Key Equations & Formalism
- **Coma cluster color-magnitude relations** (from Bower, Lucey & Ellis 1992a,b, with standard deviations $\sigma_{U-V} = 0.055\text{ mag}$ and $\sigma_{V-K} = 0.065\text{ mag}$):
  $$U - V = -0.0819\,V + 2.41, \qquad V - K = -0.0743\,V + 4.21$$
  where $U$, $V$, and $K$ are rest-frame apparent magnitudes of Coma E/S0 galaxies.[^raw]
- **Age–metallicity degeneracy slope** (Worthey 1994):
  $$\frac{\Delta\log t}{\Delta\log Z}$$
  defined as the ratio of the change in logarithmic age $\Delta\log t$ required to offset a change in logarithmic metallicity $\Delta\log Z$ at fixed color or spectral index.[^raw]
- **Color evolution rate** (used in fixed-metallicity scatter arguments):
  $$\frac{\partial(U-V)}{\partial t}$$
  which decreases with stellar population age $t$, causing solar-metallicity-only analyses to infer restrictive high formation redshifts ($z_F > 2$).[^raw]
- **Iron abundance conversion:**
  $$\mathrm{[Fe/H]} = \log(Z/X) - \log(Z_\odot/X_\odot)$$
  with solar metallicity adopted as $Z_\odot = 0.02$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{cl}$ | Cluster redshift | dimensionless |
| $z_F$ | Galaxy star-formation redshift | dimensionless |
| $t$ | Stellar population age | $\mathrm{Gyr}$ |
| $Z / Z_\odot$ | Total metallicity relative to solar | dimensionless ($Z_\odot = 0.02$) |
| $\mathrm{[Fe/H]}$ | Logarithmic iron-to-hydrogen abundance ratio | $\mathrm{dex}$ ($\log(Z/X) - \log(Z_\odot/X_\odot)$) |
| $\Delta\log t / \Delta\log Z$ | Age–metallicity degeneracy slope at fixed color or index | dimensionless |
| $M_V$ | Absolute $V$-band magnitude | $\mathrm{mag}$ |
| $L_\star, L_\ast$ | Characteristic galaxy luminosity | $L_\odot$ |
| $M / L_V$ | $V$-band mass-to-light ratio | $M_\odot / L_\odot$ |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ ($60$) |
| $\Omega_0$ | Present-day matter density parameter | dimensionless ($0.3$) |

## Data, Mocks & Tools Used
- [Hubble Space Telescope (HST)](../entities/hst.md) — WFPC2 imaging used for morphological classification of E/S0 galaxies in 17 clusters at $0.308 \leq z \leq 0.895$.[^raw]
- **Bruzual & Charlot (1998) Stellar Population Synthesis Models** (`entities/bruzual-charlot-1998`, candidate) — instantaneous-burst spectral evolution models over $5\times 10^{-3} \leq Z/Z_\odot \leq 5$ with a Scalo (1986) IMF ($0.1$–$100\,M_\odot$).[^raw]
- **Lick/IDS System** (`entities/lick-ids`, candidate) — 21 stellar absorption-line indices ($\mathrm{Mg}_b$, $\mathrm{Mg}_2$, $\mathrm{H}\beta$, $\mathrm{H}\gamma_A$, $\mathrm{C4668}$, $\mathrm{MgFe}$) computed via Worthey et al. (1994) fitting functions.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — optical WFPC2 imaging and morphological classification of cluster E/S0 galaxies.[^raw]

## Concepts Covered
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — checked against the Aragón-Salamanca et al. (1998) $K$-band luminosity–redshift relation to rule out bright-end selection bias.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — cited via Dressler et al. (1997) as external evidence pointing to different formation epochs for E and S0 galaxies.[^raw]
- **Color-Magnitude Relation** (`concepts/color-magnitude-relation`, candidate) — tight linear relation between galaxy color and luminosity in clusters from $z \approx 0$ to $z \approx 0.9$.[^raw]
- **Age-Metallicity Degeneracy** (`concepts/age-metallicity-degeneracy`, candidate) — degeneracy between age and metallicity in broadband colors and spectral indices, quantified by $\Delta\log t / \Delta\log Z$.[^raw]
- **Stellar Population Synthesis** (`concepts/stellar-population-synthesis`, candidate) — modeling of integrated galaxy spectra, colors, and Lick/IDS indices from stellar evolution tracks.[^raw]
- **Passive Evolution** (`concepts/passive-evolution`, candidate) — evolution of aging stellar populations without ongoing star formation, which remains consistent with the allowed age–metallicity locus.[^raw]

## Limitations & Caveats
- **Stellar population synthesis uncertainties:** Model predictions carry systematic uncertainties up to $0.05\text{ mag}$ in rest-frame $B-V$, $0.25\text{ mag}$ in rest-frame $V-K$, and a $25\%$ dispersion in $M/L_V$, motivating the $3\sigma$ acceptance criterion and focus on relative trends rather than absolute ages or metallicities.[^raw]
- **Alpha-element enhancement:** Massive elliptical galaxies exhibit $\mathrm{[Mg/Fe]}$ enhancements of $\sim 0.2$–$0.3\text{ dex}$ above solar-neighborhood stars, which limits the accuracy of predicted $\mathrm{Mg}_2$ indices in bright ellipticals even though light-element enhancement has negligible impact on broadband colors.[^raw]
- **Instantaneous-burst approximation:** Models approximate early-type galaxies as single-burst populations, which accurately tracks the luminosity-weighted stellar populations but only constrains the epoch of the last major star-formation event in merger-driven scenarios.[^raw]
- **Global vs. aperture indices:** Predicted spectral indices represent global averages over all stars in a galaxy, whereas observations of nearby E/S0 galaxies show radial gradients between central and outer regions.[^raw]
- **Field contamination among faint blue galaxies:** Approximately $15\%$ of the morphologically classified E/S0 sample may be non-members, and the faint blue outliers ($22 \lesssim I \lesssim 23$) could be foreground/background contaminants rather than true cluster members.[^raw]

## Key Figures
- `fig1.eps` — Age–metallicity contours for fixed $U-V$, $V-K$, $\mathrm{Mg}_b$, and $\mathrm{H}\beta$ values compared against Worthey (1994) $\Delta\log\text{age}/\Delta\log Z$ arrows.[^raw]
- `fig2.eps` — $U-V$ color evolution over $[t, t+3\text{ Gyr}]$ and corresponding $\partial(U-V)/\partial t$ versus age $t$ for several $Z/Z_\odot$ metallicities.[^raw]
- `fig3a.eps` — Allowed regions in $\mathrm{[Fe/H]}$–$z_F$ space across four luminosity bins for clusters at $0.3 < z < 0.5$.[^raw]
- `fig3b.eps` — Allowed regions in $\mathrm{[Fe/H]}$–$z_F$ space across four luminosity bins for clusters at $0.5 < z < 0.7$.[^raw]
- `fig3c.eps` — Allowed regions in $\mathrm{[Fe/H]}$–$z_F$ space across four luminosity bins for clusters at $0.7 < z < 1.0$.[^raw]
- `fig4.eps` — Allowed $\mathrm{[Fe/H]}$–$z_F$ regions for Cl 0016+16 ($z = 0.545$) under two cosmological models, highlighting the low-$z_F$ locus of faint blue outliers.[^raw]
- `fig5.eps` — Predicted mean $M/L_V$ versus luminosity for cluster E/S0 galaxies normalized at $L_V = L_\ast$, compared with Jørgensen et al. (1996) and Graham & Colless (1997) relations.[^raw]
- `fig6.eps` — Predicted $\mathrm{Mg}_2$, $\mathrm{H}\beta$, $\mathrm{C4668}$, $\mathrm{Mg}_b$, $\mathrm{H}\gamma_A$, and $\mathrm{MgFe}$ indices across four luminosity bins compared with passive evolution tracks ($z_F = 5$, $Z_\odot$ and $0.4\,Z_\odot$).[^raw]

[^raw]: Ferreras, Ignacio (1999). "The Age and Metallicity Range of Early-Type Galaxies in Clusters." 1999ApJ...521...81F.
