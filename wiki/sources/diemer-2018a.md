---
type: Source
title: "Modeling the Atomic-to-molecular Transition in Cosmological Simulations of Galaxy Formation"
description: "Presents a 2D face-on projection postprocessing framework and optically thin UV propagation model to compare five H I-to-H2 transition prescriptions in the IllustrisTNG simulations."
tags: ["galaxy-formation", "ism", "molecular-hydrogen", "illustristng"]
aliases: ["2018ApJS..238...33D", "1806.02341"]
bibcode: "2018ApJS..238...33D"
arxiv: "1806.02341"
doi: "10.48550/arXiv.1806.02341"
year: 2018
first_author: "Diemer, Benedikt"
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ApJS..238...33D"
sources:
  - id: "raw"
    resource: "../../raw/2018ApJS..238...33D"
    title: "Modeling the Atomic-to-molecular Transition in Cosmological Simulations of Galaxy Formation"
    author: "human:diemer"
    last_modified: "2018-01-01T00:00:00Z"
---

# Diemer (2018): Modeling the Atomic-to-molecular Transition in Cosmological Simulations of Galaxy Formation

## Summary
Cosmological hydrodynamical simulations of galaxy formation typically achieve spatial resolutions of roughly a kiloparsec and baryonic mass resolutions around $10^6\ M_{\odot}$, which are insufficient to resolve the dense, cold interstellar medium (ISM) clouds where molecular hydrogen ($\rm H_2$) forms on dust grains and is shielded from Lyman–Werner (LW) ultraviolet (UV) radiation.[^raw] Consequently, the atomic-to-molecular ($\rm HI$-to-$\rm H_2$) transition must be modeled in postprocessing to compare simulated galaxies with 21 cm $\rm HI$ and CO/dust $\rm H_2$ observations.[^raw]

Diemer et al. (2018) develop an improved postprocessing framework applied to the IllustrisTNG simulation suite (TNG100, TNG300, TNG100-2, and TNG100-3) and systematically compare five $\rm HI$-to-$\rm H_2$ models spanning empirical midplane-pressure relations (L08), simulation-calibrated prescriptions (GK11, GD14), and analytical equilibrium cloud models (K13, S14).[^raw] They demonstrate that converting volume densities to surface densities via the commonly used Jeans length approximation introduces systematic bias and large cell-to-cell scatter, and instead propose computing all surface quantities in face-on two-dimensional projections alongside an optically thin UV propagation model from young stars assuming a constant escape fraction.[^raw]

While the volumetric and 2D projection methods agree on average, their predictions diverge for individual galaxies and for midplane-pressure-based models.[^raw] Overall, the five transition models yield broadly consistent average molecular fractions once subgrid clumping and UV modeling are treated carefully, but they differ for individual galaxies and in the spatial distribution of $\rm H_2$, underscoring that postprocessed molecular fractions carry significant systematic uncertainties.[^raw]

## Key Claims & Measurements
- **IllustrisTNG galaxy samples:** Galaxies are selected if they pass either a gas or stellar bound-mass threshold: TNG100 ($m_{\rm baryon} = 1.4 \times 10^{6}\ M_{\odot}$, $M_{\rm gas,min} = 2.0 \times 10^{8}\ M_{\odot}$, $M_{\rm *,min} = 2.0 \times 10^{8}\ M_{\odot}$, $N_{\rm gas} = 142$, $N_{\rm gal} = 152{,}122$, $\sim 1.2$ billion gas cells), TNG300 ($m_{\rm baryon} = 0.9 \times 10^{7}\ M_{\odot}$, $M_{\rm gas,min} = 5.0 \times 10^{9}\ M_{\odot}$, $M_{\rm *,min} = 5.0 \times 10^{10}\ M_{\odot}$, $N_{\rm gas} = 454$, $N_{\rm gal} = 452{,}664$), TNG100-2 ($m_{\rm baryon} = 1.1 \times 10^{7}\ M_{\odot}$, $M_{\rm gas,min} = M_{\rm *,min} = 1.1 \times 10^{9}\ M_{\odot}$, $N_{\rm gas} = 100$, $N_{\rm gal} = 78{,}308$), and TNG100-3 ($m_{\rm baryon} = 8.9 \times 10^{7}\ M_{\odot}$, $M_{\rm gas,min} = M_{\rm *,min} = 9.0 \times 10^{9}\ M_{\odot}$, $N_{\rm gas} = 100$, $N_{\rm gal} = 20{,}635$).[^raw]
- **ISM model parameters:** IllustrisTNG uses a modified Springel & Hernquist (2003) two-phase ISM model with star formation density threshold $n_{\rm H} = 0.106\ {\rm cm}^{-3}$, star formation timescale $3.28\ {\rm Gyr}$, supernova temperature $5.73 \times 10^{7}\ {\rm K}$, cloud evaporation factor $573$, massive-star mass fraction $\beta = 0.226$ (Chabrier 2003 IMF), and softened effective internal energy $u_{\rm eff} = 0.3 u_{\rm eff,SH03} + 0.7 u_4$ (where $u_4$ corresponds to $10{,}000\ {\rm K}$).[^raw]
- **Jeans length vs. 2D projection:** Estimating column densities via the Jeans length approximation introduces systematic bias and large cell-to-cell scatter; 2D face-on projections and volumetric modeling agree on average but diverge for individual galaxies and for midplane-pressure models (L08).[^raw]
- **K13 hydrostatic floor and convergence:** Adopting a kpc-scale clumping factor $f_{\rm c} = 5$ and hydrostatic parameters $\alpha = 5$, $\zeta_{\rm d} = 0.33$, $c_{\rm w} = 8\ {\rm km/s}$, $\tilde{f}_{\rm w} = 0.5$, and $T_{\rm CNM,max} = 243\ {\rm K}$, the modeled midplane stellar and dark matter density $\rho_{\rm sd}$ ranges from $0$ to $\sim 1\ M_{\odot}/{\rm pc}^3$ and strongly alters the spatial distribution of $\rm H_2$.[^raw] Iterating the coupled $P_{\rm th}$–$R_{\rm mol}$ relation changes $f_{\rm mol}$ by $>20\%$ for some parameter combinations compared to dropping $R_{\rm mol}$ terms, and initializing at $f_{\rm mol} = 0.5$ with a $0.7$ update weight reduces convergence ($10^{-3}$ accuracy) from $>50$ iterations to $<10$ iterations.[^raw]
- **S14 clumping factor:** Without a clumping factor, the S14 model underpredicts $f_{\rm mol}$ by an order of magnitude relative to the other models; introducing $f_{\rm c} = 3$ brings S14 into good overall agreement with K13.[^raw]

## Key Equations & Formalism
- **Molecular-to-atomic ratio and molecular fraction**:
  $$R_{\rm mol} \equiv \frac{\Sigma_{\rm H_2}}{\Sigma_{\rm HI}}\,, \qquad f_{\rm mol} \equiv \frac{\Sigma_{\rm H_2}}{\Sigma_{\rm HI} + \Sigma_{\rm H_2}} = \frac{R_{\rm mol}}{R_{\rm mol} + 1}$$
  where $\Sigma_{\rm H_2}$ and $\Sigma_{\rm HI}$ are the surface densities of molecular and atomic hydrogen.[^raw]
- **Krumholz (2013; K13) molecular fraction**:
  $$f_{\rm mol} = \begin{cases} 1 - \dfrac{3s}{4 + s} & \text{if } s < 2 \\ 0 & \text{if } s \geq 2 \end{cases}\,, \qquad s \equiv \frac{\ln(1 + 0.6\chi + 0.01\chi^2)}{0.6\tau_{\rm c}}$$
  where $\chi \equiv 7.2 U_{\rm MW} (n_{\rm CNM} / 10\ {\rm cm}^{-3})^{-1}$ measures UV dissociation relative to recombination, $n_{\rm CNM} = \max(n_{\rm CNM,2p}, n_{\rm CNM,hydro})$, and $\tau_{\rm c} \equiv 0.066 f_{\rm c} D_{\rm MW} (\Sigma_{\rm n} / M_{\odot}\,{\rm pc}^{-2})$ is the dust optical depth with $f_{\rm c} = 5$.[^raw]
- **K13 hydrostatic midplane thermal pressure**:
  $$P_{\rm th} = \frac{\pi G \Sigma_{\rm HI}^2}{4\alpha} \left(1 + 2R_{\rm mol} + \sqrt{(1 + 2R_{\rm mol})^2 + \frac{32\zeta_{\rm d}\alpha\tilde{f}_{\rm w}c_{\rm w}^2\rho_{\rm sd}}{\pi G \Sigma_{\rm HI}^2}}\right)$$
  where $\alpha = 5$, $\zeta_{\rm d} = 0.33$, $c_{\rm w} = 8\ {\rm km/s}$, $\tilde{f}_{\rm w} = 0.5$, and $\rho_{\rm sd}$ is the midplane density of stars and dark matter.[^raw]
- **Sternberg et al. (2014; S14) atomic column density and molecular fraction**:
  $$N_{\rm HI} = 5.3 \times 10^{20}\ {\rm cm}^{-2} \left(\frac{1}{Z/Z_{\odot}} \ln\left[\frac{\alpha G / f_{\rm c}}{2} + 1\right]\right)\,, \qquad f_{\rm mol} = \max\left(0,\, 1 - \frac{N_{\rm HI}}{N_{\rm n}}\right)$$
  where $\alpha G = D_0 G / (R\,n_{\rm n}) \approx 60 U_{\rm MW} (n_{\rm n}/{\rm cm}^{-3})^{-1}$ at $Z = Z_{\odot}$, $N_{\rm n}$ is the neutral hydrogen column density, and $f_{\rm c} = 3$ is the clumping factor.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\rm mol}$ | Ratio of molecular to atomic hydrogen surface density ($\Sigma_{\rm H_2}/\Sigma_{\rm HI}$) | dimensionless |
| $f_{\rm mol}$ | Molecular fraction of neutral hydrogen | dimensionless |
| $f_{\rm neutral}$ | Fraction of all gas (including He and metals) in neutral hydrogen | dimensionless |
| $\Sigma_{\rm g}, \Sigma_{\rm H}, \Sigma_{\rm n}, \Sigma_{\rm HI}, \Sigma_{\rm H_2}$ | Surface densities of total gas, hydrogen, neutral H, atomic H, and molecular H | $M_{\odot}\ {\rm pc}^{-2}$ |
| $\rho_{\rm g}, \rho_{\rm H}, \rho_{\rm n}, \rho_{\rm HI}, \rho_{\rm H_2}$ | Volumetric mass densities of total gas, hydrogen, neutral H, atomic H, and molecular H | $M_{\odot}\ {\rm pc}^{-3}$ |
| $n_{\rm H}, n_{\rm n}, n_{\rm CNM}$ | Number densities of total H, neutral H, and cold neutral medium | ${\rm cm}^{-3}$ |
| $N_{\rm HI}, N_{\rm n}$ | Column densities of atomic H and neutral H | ${\rm cm}^{-2}$ |
| $U_{\rm MW}$ | Lyman–Werner UV field strength normalized to the Milky Way value | dimensionless |
| $Z$ | Gas metallicity (scaled to solar metallicity $Z_{\odot}$) | dimensionless ($Z_{\odot}$) |
| $f_{\rm c}$ | Subgrid clumping factor ($f_{\rm c}=5$ in K13; $f_{\rm c}=3$ in S14) | dimensionless |
| $\rho_{\rm sd}$ | Midplane volume density of stars and dark matter | $M_{\odot}\ {\rm pc}^{-3}$ |
| $P_{\rm th}$ | Midplane thermal pressure in hydrostatic equilibrium | ${\rm dyn\ cm}^{-2}$ |

## Data, Mocks & Tools Used
- [IllustrisTNG simulations](../entities/illustristng.md) — TNG100, TNG300, TNG100-2, and TNG100-3 cosmological hydrodynamical volumes used to test and compare $\rm HI$-to-$\rm H_2$ postprocessing.[^raw]
- [Arepo](../entities/arepo.md) — moving-mesh hydrodynamical code used to run IllustrisTNG.[^raw]
- [Subfind](../entities/subfind.md) — halo and subhalo finder used to identify galaxies and compute gravitationally bound gas, stellar, and dark matter masses.[^raw]
- [Planck Collaboration](../entities/planck.md) — cosmological parameters ($\Omega_{\rm m} = 0.3089$, $\Omega_{\rm b} = 0.0486$, $h = 0.6774$, $\sigma_8 = 0.8159$).[^raw]

## Entities Mentioned
- [IllustrisTNG simulations](../entities/illustristng.md) — primary simulation suite analyzed.[^raw]
- [Arepo](../entities/arepo.md) — moving-mesh hydrodynamics code underlying IllustrisTNG.[^raw]
- [Subfind](../entities/subfind.md) — structure finder for galaxy selection and host/subhalo classification.[^raw]
- [Planck Collaboration](../entities/planck.md) — source of cosmological parameters.[^raw]
- [Illustris](../entities/illustris.md) — predecessor simulation model upon which TNG is built.[^raw]
- [EAGLE simulations](../entities/eagle.md) — cosmological simulation previously postprocessed for $\rm HI$ and $\rm H_2$ (e.g., Lagos et al. 2015).[^raw]
- [OWLS](../entities/owls.md) — cosmological simulation suite previously postprocessed for $\rm HI$ and $\rm H_2$.[^raw]

## Concepts Covered
- [NFW profile](../concepts/nfw-profile.md) — used to model the dark matter density contribution to $\rho_{\rm sd}$ in 2D projections.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Diemer & Kravtsov (2015) concentration-mass relation used for NFW dark matter profiles.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — stellar winds, supernovae, and AGN feedback in IllustrisTNG and SH03 ISM heating.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Chabrier (2003) IMF and stellar-mass-based galaxy selection criteria.[^raw]
- **Atomic-to-molecular transition** (`concepts/atomic-to-molecular-transition`, candidate) — postprocessing prescriptions (L08, GK11, K13, GD14, S14) for $f_{\rm mol}$ and $R_{\rm mol}$.[^raw]
- **Two-phase interstellar medium** (`concepts/two-phase-ism`, candidate) — Springel & Hernquist (2003) effective equation of state and Wolfire et al. (2003) two-phase CNM equilibrium.[^raw]

## Limitations & Caveats
- Kiloparsec-scale cosmological simulations do not resolve individual molecular clouds, dust-to-gas variations, or Lyman–Werner line overlap, requiring free subgrid clumping factors ($f_{\rm c} = 5$ in K13, $f_{\rm c} = 3$ in S14).[^raw]
- Above the star formation threshold ($n_{\rm H} = 0.106\ {\rm cm}^{-3}$), the Springel & Hernquist (2003) effective equation of state represents an average over cold clouds and hot ISM rather than physical midplane pressure or temperature, introducing a slight discontinuity in neutral fraction and $f_{\rm mol}$ at the threshold.[^raw]
- The Lyman–Werner UV radiation field is approximated by assuming a constant escape fraction and optically thin propagation from young stellar populations.[^raw]
- While the five transition models agree roughly on average, their predictions diverge for individual galaxies and in the spatial distribution of $\rm H_2$, leaving substantial systematic uncertainties.[^raw]

## Key Figures
- `ism_conditions_file.pdf` — Distribution of gas cell physical conditions (temperature, pressure, neutral fraction, Jeans length, surface densities, UV field, and predicted $f_{\rm mol}$) vs. $n_{\rm H}$ in TNG100 compared to the SH03 ISM model.[^raw]
- `ism_conditions_file_scale_height.pdf` — ISM physical conditions including disk scale height diagnostics.[^raw]
- `model_comparison.pdf` — Comparison of predicted molecular fractions across the five $\rm HI$-to-$\rm H_2$ models.[^raw]
- `dset_comparison_uv_low_high.pdf` — Model comparison under low and high UV radiation field regimes.[^raw]
- `galaxy_05_502619_paper.pdf` — Example galaxy map illustrating the 2D projection and $\rm H_2$ distribution.[^raw]
- `hist2d_map_SigmaH2_SigmaSFR_GD14_map.pdf` — 2D histogram of projected $\Sigma_{\rm H_2}$ vs. $\Sigma_{\rm SFR}$ for the GD14 map-based model.[^raw]
- `hist2d_map_SigmaHI_SigmaSFR_GD14_map.pdf` — 2D histogram of projected $\Sigma_{\rm HI}$ vs. $\Sigma_{\rm SFR}$ for the GD14 map-based model.[^raw]
- `hist2d_map_Sigman_SigmaSFR.pdf` — 2D histogram of projected neutral hydrogen surface density $\Sigma_{\rm n}$ vs. $\Sigma_{\rm SFR}$.[^raw]
- `mfunc_hi.pdf` — Predicted $\rm HI$ mass function across the transition models.[^raw]
- `mfunc_h2.pdf` — Predicted $\rm H_2$ mass function across the transition models.[^raw]
- `conv_mfunc_h2_map.pdf` — Resolution convergence of the $\rm H_2$ mass function for 2D map-based modeling.[^raw]
- `conv_mfunc_h2_vol.pdf` — Resolution convergence of the $\rm H_2$ mass function for volumetric modeling.[^raw]
- `conv_mstar_fneutral_h2_map.pdf` — Resolution convergence of neutral and molecular fractions vs. stellar mass for map-based modeling.[^raw]
- `conv_mstar_fneutral_h2_vol.pdf` — Resolution convergence of neutral and molecular fractions vs. stellar mass for volumetric modeling.[^raw]
- `conv_mstar_fstar_neutral.pdf` — Resolution convergence of stellar-to-neutral gas fraction vs. stellar mass.[^raw]

[^raw]: Diemer, Benedikt (2018). "Modeling the Atomic-to-molecular Transition in Cosmological Simulations of Galaxy Formation." 2018ApJS..238...33D.
