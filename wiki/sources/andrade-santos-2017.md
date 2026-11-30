---
type: Source
title: "The Fraction of Cool-core Clusters in X-Ray versus SZ Samples Using Chandra Observations"
description: "Compares the cool-core cluster fraction in the Planck ESZ sample (164 clusters) and a flux-limited ROSAT X-ray sample (100 clusters) using Chandra observations, showing that Malmquist bias causes X-ray selection to over-represent cool-core clusters by a factor of ~1.4-1.7."
tags: ["cluster-astrophysics", "x-ray-observations", "sunyaev-zeldovich", "selection-bias"]
aliases: ["2017ApJ...843...76A", "1703.08690"]
bibcode: "2017ApJ...843...76A"
arxiv: "1703.08690"
doi: "10.3847/1538-4357/aa7461"
year: 2017
first_author: "Andrade-Santos, Felipe"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:04:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...843...76A"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...843...76A"
    title: "The Fraction of Cool-core Clusters in X-Ray versus SZ Samples Using Chandra Observations"
    author: "human:andrade-santos"
    last_modified: "2017-01-01T00:00:00Z"
---

# Andrade-Santos (2017): The Fraction of Cool-core Clusters in X-Ray versus SZ Samples Using Chandra Observations

## Summary
Andrade-Santos et al. (2017) use uniform [Chandra X-ray Observatory](../entities/chandra.md) observations to measure and compare the fraction of cool-core (CC) galaxy clusters in two samples: 164 Sunyaev-Zel'dovich (SZ) selected clusters from the [Planck Collaboration](../entities/planck.md) Early SZ (ESZ) catalog ($z \le 0.35$) and 100 X-ray flux-limited clusters ($0.025 < z < 0.30$, $|b| > 20^\circ$, $f_{\rm X} > 7.5 \times 10^{-12}~\mathrm{erg~s^{-1}~cm^{-2}}$ in $0.5\text{--}2.0\,\mathrm{keV}$) drawn from [ROSAT](../entities/rosat.md) All-Sky Survey catalogs.[^raw] Because moderate-exposure X-ray observations often lack the photon statistics needed for detailed radial temperature profiles, the authors characterize cluster cores using four structural metrics derived from deprojected gas density and emissivity profiles: two surface-brightness concentration parameters ($C_{\rm SB}$ and $C_{\rm SB4}$), the gas density cuspiness ($\delta$), and the central gas density ($n_{\rm core}$).[^raw]

Across all four metrics, the X-ray flux-limited sample exhibits a significantly higher CC fraction than the approximately mass-limited SZ sample.[^raw] The authors demonstrate that CC clusters are $\sim 1.6\text{--}1.8$ times more X-ray luminous than non-cool-core (NCC) clusters at fixed mass, and formulate an analytic Malmquist-bias model that quantitatively predicts the observed over-representation of CC clusters in flux-limited X-ray surveys.[^raw] They conclude that SZ-selected samples provide a much less biased census of the intrinsic cluster core population, whereas X-ray flux-limited cosmological studies can suffer biases in $\Omega_{\rm M}$ and $\sigma_8$ if cluster masses are inferred via the $L_{\rm X}$–$M$ relation rather than lower-scatter proxies such as $Y_{\rm X}$ or weak lensing.[^raw]

## Key Claims & Measurements
- **Sample overlap and redshift/mass coverage:** Out of the 100 X-ray selected clusters ($z < 0.3$), 49 are also present in the 164-cluster Planck ESZ sample ($z \le 0.35$), and 47 belong to the HIFLUGCS catalog; the X-ray sample extends to lower masses than the ESZ sample, while both reach the same maximum mass.[^raw]
- **Cool-core fractions ($C_{\rm SB}$, $0.15\text{--}1.0\,r_{500}$, break $0.4$):** $44 \pm 7\%$ in the X-ray sample versus $28 \pm 4\%$ in the ESZ sample.[^raw]
- **Cool-core fractions ($C_{\rm SB4}$, $40\text{--}400\,\mathrm{kpc}$):** $61 \pm 8\%$ in the X-ray sample versus $36 \pm 5\%$ in the ESZ sample.[^raw]
- **Cool-core fractions (cuspiness $\delta$ at $0.04\,r_{500}$, break $0.5$):** $64 \pm 8\%$ in the X-ray sample versus $38 \pm 5\%$ in the ESZ sample.[^raw]
- **Cool-core fractions (central density $n_{\rm core}$ at $0.01\,r_{500}$, break $1.5 \times 10^{-2}\,\mathrm{cm^{-3}}$):** $53 \pm 7\%$ in the X-ray sample versus $39 \pm 5\%$ in the ESZ sample.[^raw]
- **Metric correlations:** Spearman rank correlation coefficients among the four metrics range from $0.75\text{--}0.93$ in the X-ray sample and $0.69\text{--}0.91$ in the ESZ sample.[^raw]
- **Agreement with hydrodynamic simulations:** Applying the four metrics to the 29 simulated clusters at $z=0$ from Rasia et al. (2015) yields CC fractions of $33 \pm 11\%$ ($C_{\rm SB}$), $26 \pm 10\%$ ($C_{\rm SB4}$), $38 \pm 11\%$ ($\delta$), and $48 \pm 13\%$ ($n_{\rm core}$), consistent with the Planck ESZ sample.[^raw]
- **Luminosity boost and Malmquist over-population:** At fixed mass, CC clusters have an average $0.5\text{--}2.0\,\mathrm{keV}$ luminosity ratio $\langle L_{\rm CC}\rangle / \langle L_{\rm NCC}\rangle$ of $1.80 \pm 0.16$ ($C_{\rm SB}$), $1.63 \pm 0.15$ ($C_{\rm SB4}$), $1.57 \pm 0.15$ ($\delta$), and $1.69 \pm 0.15$ ($n_{\rm core}$).[^raw] Using a local mass-function slope $\gamma = 2.54 \pm 0.79$ and $L_{\rm X}$–$M$ slope $\beta = 1.61 \pm 0.14$, the analytic model predicts an over-population factor $\Delta = 2.1\text{--}2.7$ (uncertainty $\sim 0.7\text{--}1.0$), consistent within uncertainties with the observed over-population factors of $1.4\text{--}1.7 \pm 0.3$.[^raw]

## Key Equations & Formalism
- **Modified double-$\beta$ gas density profile (Vikhlinin et al. 2006) fit to the $0.7\text{--}2.0\,\mathrm{keV}$ emission measure:**
  $$n_{\rm e}n_{\rm p} = n_0^2 \frac{(r/r_{\rm c})^{-\alpha}}{(1+r^2/r_{\rm c}^2)^{3\beta-\alpha/2}} \frac{1}{(1+r^\gamma/r_{\rm s}^\gamma)^{\epsilon/\gamma}} + \frac{n_{02}^2}{(1+r^2/r_{\rm c2}^2)^{3\beta_2}}$$
  where $n_0, n_{02}$ are component normalizations, $r_{\rm c}, r_{\rm c2}, r_{\rm s}$ are characteristic radii, $\alpha, \beta, \beta_2, \epsilon$ control radial slopes, $\gamma$ sets the transition width, and $n_{\rm e}/n_{\rm p} = 1.1995$ for $0.3\,Z_\odot$.[^raw]
- **Total cluster mass from the $Y_{\rm X}$–$M$ scaling relation:**
  $$M_{500,Y_{\rm X}} = E^{-2/5}(z) A_{\rm YM} \left(\frac{Y_{\rm X}}{3 \times 10^{14} M_\odot\,\mathrm{keV}}\right)^{B_{\rm YM}}, \qquad M_{500,Y_{\rm X}} \equiv 500 \rho_c \frac{4\pi}{3} r_{500}^3$$
  where $Y_{\rm X} = M_{\rm gas,500} \times kT_{\rm X}$ (with $T_{\rm X}$ measured in $0.15\text{--}1\,r_{500}$), $A_{\rm YM} = 5.77 \times 10^{14} h^{1/2} M_\odot$, $B_{\rm YM} = 0.57$, and $E(z) = [\Omega_{\rm M}(1+z)^3 + (1-\Omega_{\rm M}-\Omega_\Lambda)(1+z)^2 + \Omega_\Lambda]^{1/2}$ is solved iteratively to $< 1\%$ mass convergence.[^raw]
- **Malmquist bias over-population model for flux-limited X-ray selection:**
  $$N(>M) \propto M^{-\gamma}, \qquad L_{\rm X} \propto M^{\beta}, \qquad l \equiv \frac{\langle L_{\rm CC}\rangle}{\langle L_{\rm NCC}\rangle}, \qquad \Delta \equiv l^{\gamma/\beta}$$
  where $\Delta$ is the expected CC-to-NCC over-representation factor in an X-ray flux-limited sample relative to a mass-selected sample.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $r_{500}$ | Radius enclosing mean overdensity $500\rho_c(z)$ | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $M_{500,Y_{\rm X}}$ | Total cluster mass within $r_{500}$ from $Y_{\rm X}$–$M$ | $M_\odot$ |
| $Y_{\rm X}$ | Integrated X-ray Comptonization proxy ($M_{\rm gas,500} \times kT_{\rm X}$) | $M_\odot\,\mathrm{keV}$ |
| $T_{\rm X}$ | Gas temperature measured in $(0.15\text{--}1)\,r_{500}$ | $\mathrm{keV}$ |
| $n_{\rm e}, n_{\rm p}$ | Electron and proton number densities | $\mathrm{cm}^{-3}$ |
| $C_{\rm SB}$ | Emissivity concentration parameter ($0.15\,r_{500}$ to $r_{500}$) | dimensionless |
| $C_{\rm SB4}$ | Emissivity concentration parameter ($40\,\mathrm{kpc}$ to $400\,\mathrm{kpc}$) | dimensionless |
| $\delta$ | Gas density profile cuspiness at $0.04\,r_{500}$ | dimensionless |
| $n_{\rm core}$ | Central gas density measured at $0.01\,r_{500}$ | $\mathrm{cm}^{-3}$ |
| $L_{\rm X}$ | Cluster X-ray luminosity ($0.5\text{--}2.0\,\mathrm{keV}$ band) | $\mathrm{erg\,s^{-1}}$ |
| $l$ | Ratio $\langle L_{\rm CC}\rangle / \langle L_{\rm NCC}\rangle$ at fixed mass | dimensionless |
| $\Delta$ | Expected CC over-population factor ($l^{\gamma/\beta}$) | dimensionless |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS-I and ACIS-S imaging and spectroscopy (including the Chandra-Planck Legacy Program XVP and HRC GTO) reduced with `CALDB 4.7.2`.[^raw]
- [Planck Collaboration](../entities/planck.md) — Early Sunyaev-Zel'dovich (ESZ) catalog of 164 clusters at $z \le 0.35$.[^raw]
- [ROSAT](../entities/rosat.md) — All-Sky Survey source catalogs (extending Voevodkin & Vikhlinin 2004 and HIFLUGCS) defining the 100-cluster X-ray flux-limited sample.[^raw]
- [CIAO](../entities/ciao.md) — `wavdetect` used to identify and mask compact X-ray point sources in the $0.7\text{--}2.0$ and $2.0\text{--}7.0\,\mathrm{keV}$ bands.[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory providing pointed observations for all 164 ESZ and 100 X-ray clusters.[^raw]
- [Planck Collaboration](../entities/planck.md) — Source of the ESZ (and referenced PSZ1) SZ cluster catalogs.[^raw]
- [ROSAT](../entities/rosat.md) — All-Sky Survey parent catalog for the flux-limited X-ray sample.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Cited for earlier cooling-flow spectroscopy and REXCESS / Planck validation studies.[^raw]
- [CIAO](../entities/ciao.md) — Data reduction and point-source detection (`wavdetect`).[^raw]
- **HIFLUGCS** (`entities/hiflugcs`, candidate) — Reference X-ray flux-limited cluster catalog (47 clusters in common with the 100-cluster X-ray sample).[^raw]
- **MACS** (`entities/macs`, candidate) — Massive Cluster Survey X-ray sample compared via Rossetti et al. (2016, 2017).[^raw]
- [REXCESS](../entities/rexcess.md) — Representative XMM-Newton Cluster Structure Survey cited in literature comparisons.[^raw]
- [Millennium-XXL](../entities/millennium.md) — Cosmological N-body simulation cited for wavelength-dependent cluster selection biases.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Implications of X-ray versus SZ selection bias on $\Omega_{\rm M}$–$\sigma_8$ constraints.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Local power-law slope $\gamma = 2.54 \pm 0.79$ (from Warren et al. 2006) entering the Malmquist bias model.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Comparison of X-ray and SZ cluster selection and mass proxies ($Y_{\rm X}$ vs. $L_{\rm X}$).[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Mentioned in the context of alternative mass proxies (weak lensing, $Y_{\rm X}$, hydrostatic mass) avoiding $L_{\rm X}$-based Malmquist bias.[^raw]
- **Cool-Core Clusters** (`concepts/cool-core-clusters`, candidate) — Core classification via $C_{\rm SB}$, $C_{\rm SB4}$, $\delta$, and $n_{\rm core}$.[^raw]
- **Malmquist Bias** (`concepts/malmquist-bias`, candidate) — Preferential selection of X-ray luminous cool-core clusters in flux-limited surveys.[^raw]
- **X-Ray Scaling Relations** (`concepts/x-ray-scaling-relations`, candidate) — $Y_{\rm X}$–$M$ and $L_{\rm X}$–$M$ relations from Vikhlinin et al. (2009).[^raw]

## Limitations & Caveats
- **Data quality and missing temperature profiles:** Moderate exposures (e.g., 14 ks for PLCKESZ G000.44-41.83) prevent measuring resolved radial temperature profiles for every cluster, necessitating structural emissivity and density metrics instead.[^raw]
- **Radial coverage:** Seven clusters in the ESZ sample ($4\%$) and nine clusters in the X-ray sample ($9\%$, four in common) have maximum emission-integral extraction radii $r_{\rm max} < r_{500}$.[^raw]
- **Spherical symmetry and secondary subclusters:** Deprojection assumes spherical symmetry, and secondary X-ray bright subclusters (present in $\sim 10\text{--}20\%$ of systems) are excluded from the main sample comparisons.[^raw]
- **Metric threshold sensitivity:** Varying the cool-core classification break values by $\pm 10\%$ introduces systematic uncertainties comparable in magnitude to the statistical uncertainties.[^raw]

## Key Figures
- `hist_z.eps` — Redshift distributions of the 164 Planck ESZ clusters and 100 X-ray flux-limited clusters.[^raw]
- `hist_myx.eps` — Distribution of $M_{500,Y_{\rm X}}$ cluster masses for the ESZ and X-ray selected samples.[^raw]
- `A2204.eps` — $0.5\text{--}2.0\,\mathrm{keV}$ ACIS-I image of the cool-core cluster A2204 (117 ks) with masked point sources.[^raw]
- `G000.eps` — $0.5\text{--}2.0\,\mathrm{keV}$ Chandra image of the non-cool-core cluster PLCKESZ G000.44-41.83 (14 ks).[^raw]
- `hist_conc.eps` — Distributions of the concentration parameter $C_{\rm SB}$ ($0.15\text{--}1.0\,r_{500}$) for the ESZ and X-ray samples.[^raw]
- `hist_csb4.eps` — Distributions of the concentration parameter $C_{\rm SB4}$ ($40\text{--}400\,\mathrm{kpc}$) for both samples.[^raw]
- `hist_cusp.eps` — Distributions of the gas density cuspiness $\delta$ at $0.04\,r_{500}$ for both samples.[^raw]
- `hist_n0.eps` — Distributions of the central gas density $n_{\rm core}$ at $0.01\,r_{500}$ for both samples.[^raw]
- `conc_csb4.eps`, `conc_cusp.eps`, `conc_n0.eps`, `csb4_cusp.eps`, `csb4_n0.eps`, `cusp_n0.eps` — Pairwise correlation plots among the four cool-core metrics.[^raw]

[^raw]: Andrade-Santos, Felipe (2017). "The Fraction of Cool-core Clusters in X-Ray versus SZ Samples Using Chandra Observations." 2017ApJ...843...76A.
