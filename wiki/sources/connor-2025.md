---
type: Source
title: "A gas-rich cosmic web revealed by the partitioning of the missing baryons"
description: "Localized fast radio bursts from DSA-110 and literature samples partition the cosmic baryon budget, finding roughly four-fifths of baryons in the intergalactic medium and constraining the late-Universe baryon density to 10% precision."
tags: ["cosmology", "missing-baryons", "fast-radio-bursts"]
aliases: ["2025NatAs...9.1226C", "2409.16952"]
bibcode: "2025NatAs...9.1226C"
arxiv: "2409.16952"
doi: "10.1038/s41550-025-02566-y"
year: 2025
first_author: "Connor, Liam"
journal: "NatAs"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:22:11Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025NatAs...9.1226C"
sources:
  - id: "raw"
    resource: "../../raw/2025NatAs...9.1226C"
    title: "A gas-rich cosmic web revealed by the partitioning of the missing baryons"
    author: "human:connor"
    last_modified: "2025-01-01T00:00:00Z"
---

# Connor (2025): A gas-rich cosmic web revealed by the partitioning of the missing baryons

## Summary
Most of the Universe's baryonic matter resides in a diffuse ($<10^{-3}\,\mathrm{cm}^{-3}$), ionized (neutral fraction $<10^{-4}$) state in the intergalactic medium (IGM) and in the halos of galaxy clusters, groups, and galaxies, making it difficult to observe directly.[^raw] Using the dispersion measure (DM) of extragalactic fast radio bursts (FRBs) localized to host galaxies with known redshifts, this work partitions the cosmic baryon budget across the IGM, galaxy clusters and groups, and galaxies.[^raw] Between January 2022 and March 2024, the DSA-110 interferometer discovered 60 new FRBs, of which 39 have spectroscopic host galaxy redshifts (including 9 sources newly presented here and 3 sources near or beyond $z = 1$), which are combined with 30 previously localized FRBs from the literature.[^raw]

To separate the IGM contribution ($\mathrm{DM_{IGM}}$), intervening dark matter halos ($\mathrm{DM_{X}}$), and host galaxy dispersion ($\mathrm{DM_{host}}$), the authors employ a simulation-based inference framework calibrated on mock FRB surveys in the IllustrisTNG (TNG300) cosmological hydrodynamical simulation alongside Markov Chain Monte Carlo (MCMC) likelihood estimation.[^raw] The data exhibit a pronounced lower floor in extragalactic DM per unit redshift (the "DM Cliff"), with no source beyond $z = 0.1$ having $\mathrm{DM_{ex}}/z_s < 800\,\mathrm{pc\,cm^{-3}}$, strongly ruling out models in which baryons trace dark matter or reside primarily in galaxy halos.[^raw]

Synthesizing the FRB constraints with multiwavelength X-ray and Sunyaev–Zeldovich (SZ) observations of galaxy groups and clusters, 21 cm and volumetric cold-gas surveys, and stellar mass estimates, the study accounts for the missing baryons and shows that roughly four-fifths of all baryons reside in the cosmic web outside virialized halos.[^raw] This baryon-deficient circumgalactic medium (CGM) and gas-rich IGM require strong astrophysical feedback to expel gas from lower-mass halos, which suppresses the matter power spectrum and may help alleviate the cosmological $S_8$ tension.[^raw]

## Key Claims & Measurements
- **DSA-110 and combined sample:** 60 new FRBs were discovered by DSA-110 between January 2022 and March 2024, 39 with spectroscopic host redshifts (including 9 newly reported sources and 3 near or beyond $z=1$), combined with 30 previously localized FRBs from literature surveys.[^raw]
- **IGM dominance ("DM Cliff"):** No FRB in the sample beyond $z > 0.1$ has $\mathrm{DM_{ex}}/z_s < 800\,\mathrm{pc\,cm^{-3}}$, demonstrating a statistical floor from the IGM and ruling out scenarios where baryons trace dark matter; the fiducial partition finds roughly four-fifths of all baryons in the IGM ($f_{\rm IGM} \approx 0.80$, $f_X \approx 0.10$ in the fiducial likelihood model).[^raw]
- **Hot gas in galaxy clusters and groups:** Multiwavelength X-ray and SZ synthesis yields $f_{\rm ICM} = 3.75 \pm 0.5\%$ of cosmic baryons in the intracluster medium (ICM) and $5.4 \pm 1.0\%$ in galaxy groups ($10^{12.7}\,M_\odot \leq M_h \leq 10^{14}\,M_\odot$), totaling $9.2_{-1.6}^{+1.6}\%$ (roughly $9\%$) in massive halos.[^raw]
- **Cold neutral gas in galaxies:** From volumetric surveys, the baryon fractions in cold gas are $f_{\rm HI} = 9.6_{-2.3}^{+3.8} \times 10^{-3}$ ($\Omega_{\rm HI} = 4.7_{-1.1}^{+1.9} \times 10^{-4}$), $f_{\rm H_2} = 1.6_{-0.4}^{+0.8} \times 10^{-3}$ ($\Omega_{\rm H_2} = 7.9_{-2}^{+4} \times 10^{-5}$), and total cold gas $f_{\rm cold} = 1.1_{-0.2}^{+0.3} \times 10^{-2}$ ($\sim 1\%$).[^raw]
- **Stellar baryon fraction and IMF constraint:** Using $f_* = 1 - f_d - f_{\rm cold}$, the FRB total diffuse gas constraint places a $90\%$ confidence upper limit of $f_* \leq 9\%$ ($\rho_* \leq 5.6 \times 10^8\,M_\odot\,\mathrm{Mpc}^{-3}$) at low redshift, ruling out a Salpeter initial mass function (IMF) with a low-mass cut-off below $0.10\,M_\odot$ when tethered to Chabrier-based stellar mass estimates ($f_* \approx 4\text{--}7\%$).[^raw]
- **Late-Universe baryon density and Hubble constant:** Leaving the cosmic baryon density free yields a late-Universe measurement of $\Omega_b h_{70}$ consistent at the $10\%$ level with early-Universe Big Bang Nucleosynthesis (BBN) and Cosmic Microwave Background (CMB) constraints, and $H_0 = 71_{-7}^{+7}\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ when $\Omega_b$ is fixed to early-Universe values.[^raw]
- **CGM depletion and feedback:** Foreground halo sightlines at low impact parameter show no significant excess DM, requiring strong feedback to evacuate gas from halos ($10^9\,M_\odot < M < 5 \times 10^{12}\,M_\odot$) into the IGM, consistent with IllustrisTNG ($f_{\rm IGM} \approx 80\%$) and SIMBA with AGN feedback ($f_{\rm IGM} > 85\%$, versus $\approx 60\%$ without feedback).[^raw]

## Key Equations & Formalism
- **Line-of-sight decomposition of observed FRB dispersion measure:**
  $$\mathrm{DM_{obs} = DM_{MW} + DM_{IGM}}(z_s) + \sum_{i}^{N_X}\,\frac{\mathrm{DM_{X}}(M_i, b_\perp)}{1+z_i} + \frac{\mathrm{DM_{host}}}{1+z_s}$$
  where $\mathrm{DM_{MW}}$ includes the Milky Way ISM and halo, $\mathrm{DM_{IGM}}(z_s)$ is the ionized gas outside virialized halos, $\mathrm{DM_X}(M_i, b_\perp)$ is the rest-frame DM from the $i$-th intersected halo of mass $M_i$ at redshift $z_i$ and impact parameter $b_\perp$, and $\mathrm{DM_{host}}$ is the rest-frame host galaxy contribution at source redshift $z_s$.[^raw]
- **Mean cosmological dispersion measure:**
  $$\left< \mathrm{DM_{cos}} \right> = \frac{3c\,\Omega_b\,H_0}{8\pi\,G\,m_p} \int_0^{z_s} \frac{(1+z)\,f_d(z)\,f_e(z)}{\sqrt{\Omega_\Lambda + \Omega_m (1+z)^3}}\,\mathrm{d}z$$
  where $\mathrm{DM_{cos}} \equiv \mathrm{DM_{IGM}} + \mathrm{DM_X}$, $\Omega_b$ is the cosmic baryon density parameter, $H_0$ is the Hubble constant, $f_e$ is the number of free electrons per baryon (taken as $0.875$), and $f_d(z)$ is the diffuse ionized baryon fraction, yielding $\left<\mathrm{DM_{cos}}\right> \approx 1085\,z\,f_d\left(\frac{\Omega_b h_{70}}{0.04703}\right)\,\mathrm{pc\,cm^{-3}}$ for $z_s \lesssim 1$.[^raw]
- **Cold gas baryon fraction:**
  $$f_{\rm cold} \approx \frac{\Omega_{\rm HI} + \Omega_{\rm H_2} + \Omega_{\rm HeI}}{\Omega_b}$$
  where $\Omega_{\rm HI}$, $\Omega_{\rm H_2}$, and $\Omega_{\rm HeI}$ are the cosmological density parameters of neutral atomic hydrogen, molecular hydrogen, and neutral helium.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathrm{DM_{obs}}$ | Total observed FRB dispersion measure | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM_{MW}}$ | Milky Way ISM and halo dispersion measure | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM_{ex}}$ | Extragalactic dispersion measure ($\mathrm{DM_{obs}} - \mathrm{DM_{MW}}$) | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM_{cos}}$ | Cosmological dispersion measure ($\mathrm{DM_{IGM}} + \mathrm{DM_X}$) | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM_{IGM}}$ | Dispersion measure from the intergalactic medium outside halos | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM_X}$ | Rest-frame dispersion measure from an intersected intervening halo | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM_{host}}$ | Rest-frame dispersion measure from the FRB host galaxy | $\mathrm{pc\,cm^{-3}}$ |
| $z_s$ | Spectroscopic or photometric redshift of the FRB host galaxy | dimensionless |
| $b_\perp$ | Physical impact parameter to an intersected intervening halo | physical distance |
| $f_{\rm IGM}$ | Fraction of cosmic baryons in the IGM ($\Omega_{\rm IGM}/\Omega_b$) | dimensionless |
| $f_X$ | Fraction of cosmic baryons in intersected halos ($\Omega_{\rm halos}/\Omega_b$, ref. $z=0.1$) | dimensionless |
| $f_d$ | Total diffuse ionized baryon fraction | dimensionless |
| $f_*$ | Baryon fraction in stars and stellar remnants | dimensionless |
| $\mu_{\rm host}, \sigma_{\rm host}$ | Log-normal mean and standard deviation of $\mathrm{DM_{host}}$ | dimensionless |

## Data, Mocks & Tools Used
- **DSA-110** (`entities/dsa-110`, candidate) — 48-core + 15-outrigger antenna interferometer (1.28–1.53 GHz) at OVRO providing 39 localized FRBs with spectroscopic redshifts.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — TNG300 (and TNG50 comparison) hydrodynamical simulations used to construct mock FRB surveys for simulation-based inference of $P(\mathrm{DM_{ex}}|z_s, \vec{\theta})$.[^raw]
- [SIMBA](../entities/simba.md) — Hydrodynamical simulation reference used to compare $f_{\rm IGM}$ with and without AGN feedback.[^raw]
- **ASKAP** (`entities/askap`, candidate), **CHIME** (`entities/chime`, candidate), **MeerKAT** (`entities/meerkat`, candidate), **FAST** (`entities/fast`, candidate), **Arecibo** (`entities/arecibo`, candidate), **Parkes** (`entities/parkes`, candidate), and **DSA-10** (`entities/dsa-10`, candidate) — Radio surveys contributing the 30 previously localized literature FRBs.[^raw]
- [SRG/eROSITA](../entities/erosita.md) and [Atacama Cosmology Telescope (ACT)](../entities/act.md) — X-ray and SZ cluster/group datasets synthesized for the hot halo baryon budget ($f_{\rm ICM}$ and group gas) and kSZ/X-ray cross-correlation comparisons.[^raw]
- [Planck](../entities/planck.md) — Early-Universe CMB $\Omega_b h^2$ and $\Lambda$CDM parameter benchmarks.[^raw]

## Entities Mentioned
- **DSA-110** (`entities/dsa-110`, candidate) — Primary FRB discovery and arcsecond-localization interferometer.
- [IllustrisTNG](../entities/illustristng.md) — Baseline hydrodynamical simulation suite (TNG300, TNG50) for mock FRB ray-tracing.
- [SIMBA](../entities/simba.md) — Hydrodynamical simulation demonstrating AGN feedback impact on $f_{\rm IGM}$.
- [SRG/eROSITA](../entities/erosita.md) — X-ray survey used for cluster/group hot gas fractions and CGM stacking.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — SZ cluster catalog and kSZ cross-correlation reference.
- [Planck](../entities/planck.md) — CMB cosmological parameter and SZ cluster reference.
- [Pan-STARRS (PS1)](../entities/pan-starrs.md) — Optical imaging used for host galaxy photometry in Table 3.
- **ASKAP** (`entities/askap`, candidate), **CHIME** (`entities/chime`, candidate), **MeerKAT** (`entities/meerkat`, candidate), **FAST** (`entities/fast`, candidate), **Arecibo** (`entities/arecibo`, candidate), **Parkes** (`entities/parkes`, candidate), **DSA-10** (`entities/dsa-10`, candidate) — Literature FRB facilities.
- [BASS](../entities/bass.md) — Optical imaging survey used for host galaxy $r$-band magnitudes.

## Concepts Covered
- **Missing Baryons Problem** (`concepts/missing-baryons-problem`, candidate) — Accounting for and partitioning diffuse ionized baryons across cosmic environments.
- **Fast Radio Burst Dispersion Measure** (`concepts/frb-dispersion-measure`, candidate) — Electron column density observable ($\mathrm{DM}$) probing total ionized gas along cosmological sightlines.
- **Intergalactic Medium (IGM) Baryon Fraction** (`concepts/igm-baryon-fraction`, candidate) — Fraction of baryons residing outside virialized dark matter halos ($f_{\rm IGM}$).
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and stellar feedback expelling gas from galaxy halos into the IGM.
- [S8 Tension](../concepts/s8-tension.md) — Matter clustering amplitude tension potentially alleviated by feedback-induced power spectrum suppression.
- [Sunyaev-Zeldovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Thermal and kinematic SZ probes of hot gas in clusters, groups, and halos.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Used to integrate hot gas fractions across galaxy group and cluster halo masses.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Stellar mass density $\rho_*$ and IMF constraints derived from $f_* \leq 9\%$.
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC posterior estimation over $(f_{\rm IGM}, f_X, \mu_{\rm host}, \sigma_{\rm host})$ and $\Omega_b h_{70}$.
- **Simulation-Based Inference** (`concepts/simulation-based-inference`, candidate) — Likelihood construction from ray-traced mock FRB surveys in TNG300.

## Limitations & Caveats
- **Single-simulation baseline:** The primary simulation-based inference relies on a single cosmological simulation (TNG300), introducing model-mismatch uncertainty; the authors inflate MCMC errors by $30\%$ based on resampling experiments to account for this.[^raw]
- **Host DM parameterization:** The host galaxy contribution is modeled with a single log-normal distribution $P(\mathrm{DM_{host}}|\mu_{\rm host}, \sigma_{\rm host})$ across all FRBs.[^raw]
- **$\Omega_b$–$H_0$ degeneracy:** Mean cosmological DM constrains the product $\Omega_b h_{70} f_d$, so deriving $H_0 = 71_{-7}^{+7}\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ requires fixing $\Omega_b$ to early-Universe CMB/BBN values.[^raw]
- **Feedback model discrimination:** While the data require strong feedback to deplete lower-mass halos ($10^9\,M_\odot < M < 5\times 10^{12}\,M_\odot$) and enrich the IGM, the FRB sample cannot discriminate between specific feedback implementations.[^raw]
- **Selection and redshift caveats:** Two DSA-110 sources in Table 1 (`FRB 20240119A`, `FRB 20240229A`) have photometric rather than spectroscopic redshifts, and 9 new DSA-110 sources were excluded from the companion uniformly selected sample due to host magnitude or date cuts.[^raw]

## Key Figures
- `nature_mainfig_march2025.pdf` — Extragalactic DM versus redshift for the localized FRB sample overlaid on the $P(\mathrm{DM_{ex}}|z_s)$ likelihood ($f_{\rm IGM}=0.80$, $f_X=0.10$), with a radial treemap inset showing the full cosmic baryon partition.[^raw]
- `MCMC_cornerplot.pdf` — Joint posterior distributions of $f_{\rm IGM}$, $f_X$, $\mu_{\rm host}$, and $\sigma_{\rm host}$ comparing the full FRB sample (orange) against the DSA-110-only sub-sample (blue).[^raw]
- `pofdm_comparison.pdf` — Simulated cosmic DM histograms (panel a) and cumulative distributions (panel b) comparing a gas-rich IGM ($f_{\rm IGM}=0.80, f_X=0.12$), baryon-rich halos ($f_{\rm IGM}=0.60, f_X=0.32$), and a semi-analytic model where baryons trace dark matter.[^raw]
- `omega_b_figure.pdf` — Constraints on $\Omega_b h_{70}$ from MCMC and mean-DM maximum-likelihood fits compared against CMB, BBN, and the earlier Macquart et al. (2020) FRB sample.[^raw]

[^raw]: Connor, Liam (2025). "A gas-rich cosmic web revealed by the partitioning of the missing baryons." 2025NatAs...9.1226C.
