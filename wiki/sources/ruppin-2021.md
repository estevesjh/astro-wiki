---
type: Source
title: "Stability of Cool Cores during Galaxy Cluster Growth: A Joint Chandra/SPT Analysis of 67 Galaxy Clusters along a Common Evolutionary Track Spanning 9 Gyr"
description: "Joint Chandra X-ray and SPT Sunyaev-Zel'dovich analysis of 67 progenitor-selected galaxy clusters at 0.3 < z < 1.3 showing that cool-core density and cool-core fraction remain constant over ~9 Gyr despite a factor of ~4 growth in total mass."
tags: ["galaxy-clusters", "xray-sz-analysis", "cool-cores"]
aliases: ["2021ApJ...918...43R", "2012.14669"]
bibcode: "2021ApJ...918...43R"
arxiv: "2012.14669"
doi: "10.3847/1538-4357/ac0bba"
year: 2021
first_author: "Ruppin, F."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021ApJ...918...43R"
sources:
  - id: "raw"
    resource: "../../raw/2021ApJ...918...43R"
    title: "Stability of Cool Cores during Galaxy Cluster Growth: A Joint Chandra/SPT Analysis of 67 Galaxy Clusters along a Common Evolutionary Track Spanning 9 Gyr"
    author: "human:ruppin"
    last_modified: "2021-01-01T00:00:00Z"
---

# Ruppin (2021): Stability of Cool Cores during Galaxy Cluster Growth: A Joint Chandra/SPT Analysis of 67 Galaxy Clusters along a Common Evolutionary Track Spanning 9 Gyr

## Summary

This paper investigates the evolution of intracluster medium (ICM) core properties along a common mass-growth evolutionary track using a joint [Chandra X-ray Observatory](../entities/chandra.md) X-ray and South Pole Telescope Sunyaev-Zel'dovich (SZ) analysis of 67 galaxy clusters spanning $0.3 < z < 1.3$.[^raw] The sample is selected from the [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [SPTpol](../entities/sptpol.md) 100d catalogs to trace the progenitors of typical present-day massive clusters with $\mathrm{M}_{500}(z=0) \in [6.3, 13.0] \times 10^{14}~\mathrm{M}_{\odot}$, such as Perseus and Abell 2390, over the past ${\sim}9~\mathrm{Gyr}$ of hierarchical growth.[^raw]

To overcome the challenge of estimating ICM density profiles in low-mass, high-redshift clusters with shallow X-ray exposures (${\sim}150$–$180$ counts in the $0.7$–$2~\mathrm{keV}$ band), the authors jointly deproject the Chandra X-ray surface brightness profile and the integrated Compton parameter from the SPT cluster catalogs rather than relying on background-dominated X-ray spectroscopy for the mean ICM temperature.[^raw] Because the 50 high-S/N clusters (mostly from the Chandra X-ray Visionary Project, plus SPT-CLJ0000-5748) have much deeper exposures than the 17 low-S/N SPTpol clusters, the high-S/N event files are down-sampled to 180 counts with a scaled background realization so that all 67 clusters have matched S/N profiles when measuring redshift evolution.[^raw]

Applying this joint X-ray/SZ procedure to the full sample, the authors find that the gas density profile evolution is well described by an early-formed ($z > 1.3$) core with fixed properties combined with a self-similarly evolving bulk non-cool-core gas distribution.[^raw] Both the central electron density $n_{e,0}$ and the cool-core fraction ($n_{e,0} > 1.5 \times 10^{-2}~\mathrm{cm}^{-3}$) remain consistent with a constant across $0.3 < z < 1.3$ even as clusters grow in total mass by a factor of ${\sim}4$, in tension with hydrodynamic simulations such as [IllustrisTNG](../entities/illustristng.md) that predict a steeper positive redshift slope.[^raw]

## Key Claims & Measurements

- **Progenitor sample selection:** 67 SPT-selected clusters at $0.3 < z < 1.3$ (49 from SPT-SZ XVP, 18 from SPTpol 100d) are selected along evolutionary tracks leading to descendant masses $\mathrm{M}_{500} = [6.3\text{--}13.0] \times 10^{14}~\mathrm{M}_{\odot}$ at $z=0$, corresponding to a factor of ${\sim}4$ mass growth over ${\sim}9~\mathrm{Gyr}$ (from $\mathrm{M}_{500} \sim 2 \times 10^{14}~\mathrm{M}_{\odot}$ at $z \sim 1.4$ to $\sim 8 \times 10^{14}~\mathrm{M}_{\odot}$ at $z=0$).[^raw]
- **Sub-sample properties:** The high-S/N sub-sample comprises 50 clusters with mean redshift $\langle z \rangle = 0.57$ and mean peak $\langle S/N \rangle = 12$ (${\sim}1300$ counts in $0.7\text{--}2~\mathrm{keV}$ for XVP clusters and $4731$ counts for SPT-CLJ0000-5748); the low-S/N sub-sample comprises 17 clusters with $\langle z \rangle = 0.94$ and $\langle S/N \rangle = 3$ (minimum $110$ counts, average $180$ counts in $0.7\text{--}2~\mathrm{keV}$ from $15\text{--}150~\mathrm{ks}$ ACIS-I exposures).[^raw]
- **S/N homogenization:** Down-sampling the 50 high-S/N event files to 180 counts and adding a scaled background realization yields a mean S/N profile $> 2$ over $20 \lesssim r \lesssim 400~\mathrm{kpc}$, matching the 17 low-S/N clusters.[^raw]
- **Joint X-ray/SZ precision gain:** Jointly deprojecting the Chandra X-ray surface brightness profile with the SPT integrated Compton parameter recovers ICM density profiles to ${\sim}20\%$ relative uncertainty without X-ray spectroscopy, reducing density profile uncertainties by a factor of ${\sim}5$ compared to a standard X-ray-only analysis of the low-S/N clusters.[^raw]
- **Deprojection center stability:** The X-ray centroid is stable against S/N variations and serves as a more reliable deprojection center than the X-ray peak for clusters with spatially flat or disturbed cores.[^raw]
- **Non-evolving core density:** Testing $\hat{n}_{e,0}(z) = 10^{az+b}$ under $H_0$ ($a=0$) versus $H_1$ ($a \neq 0$) across 10,000 Monte Carlo realizations yields likelihood-ratio significance $Z = \sqrt{q_0} < 3$ in $92.5\%$ of realizations, showing compatibility with a non-evolving core density distribution.[^raw]
- **Constant cool-core fraction:** Defining cool cores by $n_{e,0} > 1.5 \times 10^{-2}~\mathrm{cm}^{-3}$ across four redshift bins of 16–17 clusters over $0.3 < z < 1.3$, the cool-core fraction shows no significant evolution with redshift (with a non-significant hint of excess high-density cores at $z > 1$ based on only 6 clusters).[^raw]
- **Tension with hydrodynamic simulations:** The null redshift slope in the observed cool-core fraction contrasts with [IllustrisTNG](../entities/illustristng.md) predictions of a positive slope $0.55 \pm 0.10$ with redshift.[^raw]

## Key Equations & Formalism

- **Overdensity mass and radius convention** (assuming flat $\Lambda\mathrm{CDM}$ with $\Omega_m = 0.3$, $\Omega_{\Lambda} = 0.7$, $H_0 = 70~\mathrm{km\,s^{-1}\,Mpc^{-1}}$):
  $$\mathrm{M}_{500} \equiv \frac{4\pi}{3}500\rho_c(z)\mathrm{R}_{500}^3$$
  where $\rho_c(z)$ is the critical density of the Universe at cluster redshift $z$.[^raw]

- **Mean halo mass growth rate** (used to define progenitor evolutionary tracks):
  $$\left\langle \frac{dM}{dt} \right\rangle = 46.1~\mathrm{M_{\odot}yr^{-1}} \left( \frac{M}{10^{12}~\mathrm{M_{\odot}}} \right)^{1.1} (1 + 1.11z)\sqrt{\Omega_m (1+z)^3 + \Omega_{\Lambda}}$$
  where $M$ is the halo mass at time $t$ and redshift $z$.[^raw]

- **X-ray signal-to-noise profile** in radial annuli ($0.7\text{--}2~\mathrm{keV}$ band):
  $$S/N = \frac{N_S}{\sqrt{N_{tot} + \sigma_B^2 \times \mathrm{n_{pix}}}}$$
  where $N_S = N_{tot} - N_B$ is the net signal counts, $N_{tot}$ is the total counts, $N_B$ is the background counts, $\sigma_B$ is the per-pixel background uncertainty, and $\mathrm{n_{pix}}$ is the number of pixels in the annulus.[^raw]

- **Likelihood-ratio test for core density redshift evolution**:
  $$q_0 = -2\mathrm{ln}\left[\frac{\mathscr{L}(n_{e,0},H_0)}{\mathscr{L}(n_{e,0},H_1)}\right], \qquad -2\mathrm{ln}\mathscr{L} = \sum_{i=1}^{N} \mathrm{ln}(\sigma^2 + \Delta n_{e,0_i}^2) + \sum_{i=1}^{N} \frac{(n_{e,0_i} - \hat{n}_{e,0}(z_i))^2}{\sigma^2 + \Delta n_{e,0_i}^2}$$
  where $\hat{n}_{e,0}(z) = 10^{az+b}$ ($a=0$ under $H_0$, $a \neq 0$ under $H_1$), $\Delta n_{e,0_i}$ is the measurement uncertainty on core density $n_{e,0_i}$, and $\sigma$ is the intrinsic scatter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $\mathrm{M}_{500}$ | Halo mass within $\mathrm{R}_{500}$ enclosing $500\rho_c(z)$ | $\mathrm{M}_{\odot}$ |
| $\mathrm{R}_{500}$ | Cluster radius enclosing mean density $500\rho_c(z)$ | kpc or Mpc |
| $\rho_c(z)$ | Critical density of the Universe at redshift $z$ | $\mathrm{M}_{\odot}\,\mathrm{Mpc}^{-3}$ |
| $n_{e,0}$ | Intracluster medium core electron density | $\mathrm{cm}^{-3}$ |
| $\Delta n_{e,0}$ | Measurement uncertainty on core electron density | $\mathrm{cm}^{-3}$ |
| $N_S$ | Net X-ray signal counts in $0.7\text{--}2~\mathrm{keV}$ band | counts |
| $N_{tot}$ | Total X-ray counts in a radial annulus | counts |
| $N_B$ | Background X-ray counts in a radial annulus | counts |
| $\sigma_B$ | Per-pixel uncertainty on the background estimate | counts/pixel |
| $\mathrm{n_{pix}}$ | Number of pixels in a radial annulus | pixels |
| $q_0$ | Likelihood-ratio test statistic comparing $H_0$ and $H_1$ | dimensionless |
| $\sigma$ | Intrinsic scatter in the core density distribution | $\mathrm{cm}^{-3}$ |
| $f_{\mathrm{gas}}$ | Cluster gas mass fraction | dimensionless |

## Data, Mocks & Tools Used

- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS-I X-ray observations ($0.7\text{--}2~\mathrm{keV}$ surface brightness profiles and event files from the Chandra XVP program and Cycles 18–20 follow-up).[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ-selected cluster catalog providing 49 high-S/N clusters, $\mathrm{M}_{500}$, $z$, and integrated Compton parameter constraints.[^raw]
- [SPTpol](../entities/sptpol.md) — SPTpol 100d SZ cluster catalog providing 18 $z > 0.7$ clusters (17 low-S/N plus SPT-CLJ0000-5748) extending the progenitor sample to $z = 1.3$.[^raw]
- [Millennium / Millennium-II simulations](../entities/millennium.md) — Dark matter halo merger trees used to define the mean mass-growth evolutionary tracks.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamic simulation benchmark whose predicted redshift slope for the cool-core fraction ($0.55 \pm 0.10$) is compared against observations.[^raw]

## Entities Mentioned

- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory for surface brightness and core density measurements.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ survey and cluster catalog for the $0.3 \lesssim z \lesssim 0.8$ sub-sample.[^raw]
- [SPTpol](../entities/sptpol.md) — Deep $100~\mathrm{deg}^2$ SZ survey extending the sample to $z = 1.3$.[^raw]
- [Planck](../entities/planck.md) — Reference SZ cluster sample shown in the mass-redshift plane comparison.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Reference SZ cluster sample shown in the mass-redshift plane comparison.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Referenced for its ${\sim}6~\mathrm{arcsec}$ PSF limitation at $z > 1$ relative to Chandra.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Cosmological hydrodynamic simulation compared for cool-core fraction evolution.[^raw]
- [Millennium / Millennium-II simulations](../entities/millennium.md) — N-body simulations underlying the halo mass accretion rate formula.[^raw]
- [DECam](../entities/decam.md) — Multi-wavelength optical/NIR ($grizY$) coverage available for the progenitor sample.[^raw]
- [Spitzer](../entities/spitzer.md) — Multi-wavelength infrared ($3.6, 4.5~\mu\mathrm{m}$) coverage available for the sample.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — Future millimeter survey for which this sample serves as a multi-wavelength proving ground.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Future space observatory for which this sample provides analog multi-wavelength datasets.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future optical survey referenced for legacy multi-wavelength synergy.[^raw]
- [James Webb Space Telescope (JWST)](../entities/jwst.md) — Future follow-up facility noted for the legacy progenitor sample.[^raw]

## Concepts Covered

- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint deprojection of Chandra X-ray surface brightness with SPT integrated Compton parameters to break the temperature-density degeneracy at low X-ray counts.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Gentle mechanical AGN feedback maintaining stable cool cores against catastrophic disruption or overheating over $9~\mathrm{Gyr}$.[^raw]
- [Miscentering](../concepts/miscentering.md) — Stability of X-ray centroid versus X-ray peak as the deprojection center in low-S/N and disturbed-core clusters.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for understanding ICM thermodynamic evolution and SZ selection effects in mass-selected cluster samples.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Context for relying on SPT SZ mass estimates ($\mathrm{M}_{500}$) and joint X-ray/SZ thermodynamic modeling.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Monte Carlo sampling and likelihood-ratio testing of the core electron density redshift evolution model.[^raw]

## Limitations & Caveats

- **Small sample size at $z > 1$:** Only 6 clusters in the progenitor sample lie at $z > 1$, resulting in large binomial uncertainties that prevent confirming or ruling out a possible rise in the cool-core fraction above $z = 1$ (addressed by an accepted Chandra Cycle 22 proposal for 7 additional $z > 0.9$ clusters).[^raw]
- **Potential SZ selection bias for gas-poor low-mass systems:** If gas-poor clusters ($f_{\mathrm{gas}} \ll 0.125$) fall below the SPT detection limit at low mass and $z > 1$, the SZ-selected population at high redshift could be biased toward cool-core systems.[^raw]
- **Linear evolution test:** The likelihood-ratio test assumes a log-linear redshift parameterization $\hat{n}_{e,0}(z) = 10^{az+b}$ and does not exclude non-linear evolutionary models.[^raw]
- **Focus on electron density only:** The analysis characterizes the ICM electron density profile and core density, deferring other thermodynamic properties (temperature, pressure, entropy) to future work.[^raw]

## Key Figures

- `M_z_plane.pdf` — Distribution of the 67 progenitor-selected clusters (50 high-S/N purple stars, 17 low-S/N red stars) in the $\mathrm{M}_{500}$–$z$ plane alongside Millennium-II growth tracks and reference SPT, Planck, and ACT samples.[^raw]
- `SNR_brut.pdf` — Raw Chandra $0.7\text{--}2~\mathrm{keV}$ S/N profiles showing the separation between the high-S/N ($\langle S/N \rangle \approx 12$) and low-S/N ($\langle S/N \rangle \approx 3$) sub-samples.[^raw]
- `SNR_rescaled.pdf` — Homogenized S/N profiles for all 67 clusters after down-sampling high-S/N event files to 180 counts and adding scaled background realizations.[^raw]
- `CXOall_vs_XVP_check_ne0.pdf` — Comparison figure from the raw directory checking core electron density $n_{e,0}$ consistency across Chandra datasets.[^raw]
- `EM_profile.pdf` — Emission measure profile figure from the raw directory.[^raw]
- `Eddington_analysis.pdf` — Eddington bias analysis figure from the raw directory.[^raw]
- `SPTCLJ23295831_xsz.pdf` — Joint X-ray/SZ analysis figure for SPT-CLJ2329-5831 from the raw directory.[^raw]
- `SPTCXO_vs_CXOall_check_ne0.pdf` — Core electron density comparison figure between SPT+Chandra joint fits and full Chandra fits from the raw directory.[^raw]
- `Spectrum_180.pdf` — Representative 180-count X-ray spectrum figure from the raw directory.[^raw]
- `Tx_fit_spec_12265.pdf` — X-ray spectroscopic temperature fit figure from the raw directory.[^raw]
- `all_ne_prof_scaled.pdf` — Scaled ICM electron density profiles for the sample from the raw directory.[^raw]
- `bin_rhog_prof.pdf` — Binned gas density profile figure from the raw directory.[^raw]
- `fcc_evol_xsz_xsz_ne0.pdf` — Redshift evolution of the cool-core fraction from the joint X-ray/SZ analysis from the raw directory.[^raw]
- `ne0_evol_all.pdf` — Redshift evolution of core electron density $n_{e,0}$ across the full sample from the raw directory.[^raw]
- `ne_comparison.pdf` — Electron density profile comparison figure from the raw directory.[^raw]

[^raw]: Ruppin, F. (2021). "Stability of Cool Cores during Galaxy Cluster Growth: A Joint Chandra/SPT Analysis of 67 Galaxy Clusters along a Common Evolutionary Track Spanning 9 Gyr." 2021ApJ...918...43R.
