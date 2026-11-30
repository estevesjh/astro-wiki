---
type: Source
title: "The Evolution of Active Galactic Nuclei in Clusters of Galaxies to Redshift 1.3"
description: "Measures an eight-fold increase in the fraction of luminous galaxies hosting hard X-ray AGN in galaxy clusters from z ~ 0.2 to z ~ 1.3."
tags: ["galaxy-clusters", "agn", "x-ray"]
aliases: ["2009ApJ...701...66M", "0906.1843"]
bibcode: "2009ApJ...701...66M"
arxiv: "0906.1843"
doi: "10.1088/0004-637X/701/1/66"
year: 2009
first_author: "Martini, Paul"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:10Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009ApJ...701...66M"
sources:
  - id: "raw"
    resource: "../../raw/2009ApJ...701...66M"
    title: "The Evolution of Active Galactic Nuclei in Clusters of Galaxies to Redshift 1.3"
    author: "human:martini"
    last_modified: "2009-01-01T00:00:00Z"
---

# Martini (2009): The Evolution of Active Galactic Nuclei in Clusters of Galaxies to Redshift 1.3

## Summary
This paper measures the evolution of the luminous X-ray Active Galactic Nucleus (AGN) population in 32 galaxy clusters spanning $z \sim 0.05$ to $z \sim 1.3$, combining 17 low-redshift clusters ($z < 0.4$) with 15 high-redshift clusters ($z > 0.4$) drawn from archival Chandra observations in the SEXSI and ChaMP surveys.[^raw] At $z < 0.4$, new Chandra X-ray analyses and spectroscopic follow-up of six additional clusters extending out to $R_{200}$ yield no new luminous AGN, leaving only two luminous AGN across the entire 17-cluster low-redshift sample.[^raw] By contrast, the 15 high-redshift clusters host 18 luminous AGN despite incomplete spectroscopic coverage, corresponding to an average of more than one luminous AGN per cluster.[^raw]

Parameterizing the population by the fraction $f_A$ of luminous galaxies ($M_R < M_R^*(z) + 1$) hosting AGN with rest-frame hard X-ray [2–10 keV] luminosities $L_{X,H} \geq 10^{43}\text{ erg s}^{-1}$, the authors find an eight-fold increase from $z \sim 0.2$ to $z \sim 1$ at $3.8\sigma$ significance, scaling as $(1+z)^{5.3}$.[^raw] Unlike low-redshift cluster AGN, the high-redshift AGN are not strongly centrally concentrated when normalized by $R_{200}$, indicating a substantial population in cluster outskirts consistent with infall of gas-rich galaxies.[^raw] The authors also measure the high-redshift cluster X-ray luminosity function (XLF) and discuss implications for black hole–galaxy coevolution, AGN feedback, Sunyaev-Zel'dovich cluster surveys, and environment-dependent downsizing.[^raw]

## Key Claims & Measurements
- **Sample size:** 32 galaxy clusters total, comprising 17 low-redshift clusters ($z < 0.4$, including 6 newly observed clusters with coverage to projected $R_{200}$) and 15 high-redshift clusters ($z > 0.4$, a three-fold increase over the authors' previous high-redshift sample).[^raw]
- **Luminous AGN counts:** Only 2 luminous AGN ($L_{X,H} \geq 10^{43}\text{ erg s}^{-1}$) are found in the 17 low-redshift clusters, whereas 18 luminous AGN are confirmed in the 15 high-redshift clusters.[^raw]
- **Cluster AGN fraction evolution:** The fraction of galaxies with $M_R < M_R^*(z) + 1$ hosting $L_{X,H} \geq 10^{43}\text{ erg s}^{-1}$ AGN increases from $f_A = 0.134^{+0.18}_{-0.087}\%$ at a median redshift $z = 0.19$ to $f_A = 1.00^{+0.29}_{-0.23}\%$ at a median redshift $z = 0.72$.[^raw]
- **Evolution rate and significance:** The best estimate of the evolution is a factor of 8 increase to $z = 1$, scaling as $(1+z)^{5.3}$, with a statistical significance of $3.8\sigma$.[^raw]
- **Radial distribution:** High-redshift cluster AGN are not strongly centrally concentrated in projected $R/R_{200}$ (spanning $R/R_{200} = 0.01$ to $0.83$ across the 18 high-redshift AGN), supporting an infall origin for at least part of the population.[^raw]
- **Cluster XLF:** The first measurement of the high-redshift cluster AGN XLF is consistent with the field XLF at the same redshift.[^raw]
- **Field vs. cluster comparison:** While the field AGN fraction remains higher than the cluster AGN fraction at all redshifts studied, the data are insufficient to determine whether the evolution rate is faster or slower in clusters than in the field.[^raw]

## Key Equations & Formalism
- **AGN selection thresholds:**
  $$L_{X,H} \geq 10^{43}\text{ erg s}^{-1}, \qquad M_R < M_R^*(z) + 1$$
  where $L_{X,H}$ is the rest-frame 2–10 keV hard X-ray luminosity and $M_R^*(z)$ is the characteristic $R$-band luminosity function magnitude at redshift $z$ (assuming $h = 0.7$).[^raw]
- **Redshift evolution scaling:**
  $$f_A(z) \propto (1 + z)^{5.3}$$
  where $f_A$ is the fraction of luminous cluster galaxies hosting an AGN above the hard X-ray threshold, corresponding to an approximately eight-fold increase from $z \sim 0.2$ to $z \sim 1$.[^raw]
- **Photometric conversion (ChaMP to Vega $R$):**
  $$r'_{\mathrm{AB}} = R_{\mathrm{Vega}} + 0.17$$
  where $r'_{\mathrm{AB}}$ is the SDSS-system magnitude used by ChaMP and $R_{\mathrm{Vega}}$ is the Vega-system $R$-band magnitude.[^raw]
- **Adopted flat $\Lambda$CDM cosmology:**
  $$(\Omega_M, \Omega_\Lambda, h) = (0.3, 0.7, 0.7), \qquad H_0 = 100h\text{ km s}^{-1}\text{ Mpc}^{-1}$$
  where $\Omega_M$ and $\Omega_\Lambda$ are the matter and dark energy density parameters and $H_0$ is the Hubble constant.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster or AGN redshift | dimensionless |
| $f_A$ | Fraction of $M_R < M_R^*(z)+1$ galaxies hosting $L_{X,H} \geq 10^{43}\text{ erg s}^{-1}$ AGN | dimensionless (quoted in %) |
| $L_{X,H}$ | Rest-frame hard X-ray luminosity (2–10 keV) | $\text{erg s}^{-1}$ |
| $M_R$ | Absolute $R$-band magnitude | mag (Vega, $h=0.7$) |
| $M_R^*(z)$ | Characteristic $R$-band luminosity function magnitude at redshift $z$ | mag |
| $R_{200}$ | Cluster virial radius | Mpc |
| $\sigma$ | Cluster line-of-sight velocity dispersion | $\text{km s}^{-1}$ |
| $T_X$ | Cluster X-ray gas temperature | keV |
| $\Gamma$ | X-ray power-law photon index | dimensionless |
| $N_H$ | Intrinsic hydrogen column density | $\text{cm}^{-2}$ |
| $\delta v/\sigma$ | Line-of-sight velocity offset normalized by cluster velocity dispersion | dimensionless |
| $R/R_{200}$ | Projected radial offset from X-ray centroid normalized by virial radius | dimensionless |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS-I and ACIS-S archival X-ray observations used to identify cluster AGN and measure cluster X-ray centroids and temperatures.[^raw]
- **SEXSI** (`entities/sexsi`, candidate) — Serendipitous Extragalactic X-ray Source Identification Program providing spectroscopic redshifts and 2–10 keV X-ray fluxes/luminosities (assuming $\Gamma = 1.5$) for 9 high-redshift clusters.[^raw]
- **ChaMP** (`entities/champ`, candidate) — Chandra Multiwavelength Project providing spectroscopic redshifts and 2–8 keV X-ray luminosities (assuming $\Gamma = 1.9$, converted to 2–10 keV) for 8 high-redshift clusters.[^raw]
- **Hiltner Telescope** (`entities/hiltner`, candidate) — Optical facility listed alongside Chandra (`CXO`) for follow-up observations.[^raw]
- [Spitzer](../entities/spitzer.md) — Mid-infrared ($24\,\mu\text{m}$) observations referenced for overlapping high-redshift clusters (MS 0451.6-0305, MS 2053.7-0449, MS 1054-03).[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory for both low- and high-redshift cluster AGN samples.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Referenced for $z \sim 1$ cluster AGN studies and COSMOS field X-ray observations.[^raw]
- [Spitzer](../entities/spitzer.md) — Referenced for $24\,\mu\text{m}$ star formation and AGN studies in high-redshift clusters.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Referenced for low-redshift emission-line AGN fractions vs. environment and the $r'$ photometric system.[^raw]
- [COSMOS](../entities/cosmos.md) — Referenced for high-redshift group/field X-ray AGN fractions.[^raw]
- [DEEP2](../entities/deep2.md) — Parent redshift survey for AEGIS Extended Groth Strip X-ray AGN comparisons.[^raw]
- **SEXSI** (`entities/sexsi`, candidate) — High-redshift X-ray source spectroscopic survey contributing 9 clusters.[^raw]
- **ChaMP** (`entities/champ`, candidate) — High-redshift X-ray source spectroscopic survey contributing 8 clusters.[^raw]
- **AEGIS** (`entities/aegis`, candidate) — All-wavelength Extended Groth strip International Survey used for group/field AGN comparison at $0.7 < z < 0.9$.[^raw]
- **Hiltner Telescope** (`entities/hiltner`, candidate) — Ground-based optical facility listed in the paper's facility acknowledgment.[^raw]

## Concepts Covered
- **Active Galactic Nuclei (AGN)** (`concepts/active-galactic-nuclei`, candidate) — Luminous ($L_{X,H} \geq 10^{43}\text{ erg s}^{-1}$) X-ray AGN demographics and evolution in clusters.[^raw]
- **Butcher-Oemler Effect** (`concepts/butcher-oemler-effect`, candidate) — Evolution of blue/star-forming cluster galaxies, compared qualitatively to the observed cluster AGN evolution.[^raw]
- **X-ray Luminosity Function (XLF)** (`concepts/x-ray-luminosity-function`, candidate) — First measurement of the high-redshift cluster AGN XLF, found consistent with the field XLF.[^raw]
- [AGN and Baryonic Feedback](../concepts/baryonic-feedback.md) — Implications of evolving cluster AGN energy input for ICM entropy and cooling.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Potential contamination of mm/cm SZ cluster searches if radio-loud AGN evolve similarly to X-ray AGN.[^raw]
- [Environmental and Satellite Galaxy Quenching](../concepts/galaxy-quenching.md) — Context for reduced cold gas and star formation in local cluster galaxies relative to the field.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Physical mechanism affecting cluster galaxy gas supply and potential AGN fueling.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Higher fraction of elliptical and S0 galaxies in dense cluster environments.[^raw]
- [Line-of-Sight Projection Effects](../concepts/projection-effects.md) — Potential contamination of cluster core AGN/star-forming fractions by projected surrounding large-scale structure.[^raw]

## Limitations & Caveats
- Spectroscopic coverage of X-ray point sources in the high-redshift fields is incomplete (average completeness of 67% at $R < 24.4$ mag in SEXSI and 77% at $r' < 22.5$ mag in ChaMP).[^raw]
- The method is insensitive to X-ray AGN in the central cluster galaxy because bright, extended ICM emission makes it difficult to isolate a nuclear point source.[^raw]
- Projected large-scale structure and infalling galaxies at intermediate densities around clusters may contaminate cluster core measurements, and small-number statistics or velocity dispersion biases limit interpretation of the AGN velocity distribution.[^raw]
- Direct comparisons with high-redshift field and group surveys (e.g., AEGIS, COSMOS) are complicated by mismatched X-ray luminosity thresholds (extending down to $L_X > 10^{42}\text{ erg s}^{-1}$) and host galaxy magnitude or stellar mass limits.[^raw]
- The current dataset cannot determine whether the AGN fraction evolves faster or slower in clusters than in the field.[^raw]

## Key Figures
- `martini.fig1.eps` — Figure from the original LaTeX source (caption not included in the provided text excerpt).[^raw]
- `martini.fig2.eps` — Figure from the original LaTeX source (caption not included in the provided text excerpt).[^raw]
- `martini.fig3.eps` — Figure from the original LaTeX source (caption not included in the provided text excerpt).[^raw]
- `martini.fig4.eps` — Figure from the original LaTeX source (caption not included in the provided text excerpt).[^raw]
- `martini.fig5.eps` — Figure from the original LaTeX source (caption not included in the provided text excerpt).[^raw]
- `martini.fig6.eps` — Figure from the original LaTeX source (caption not included in the provided text excerpt).[^raw]
- `martini.fig7.eps` — Figure from the original LaTeX source (caption not included in the provided text excerpt).[^raw]

[^raw]: Martini, Paul (2009). "The Evolution of Active Galactic Nuclei in Clusters of Galaxies to Redshift 1.3." 2009ApJ...701...66M.
