---
type: Concept
title: "Baryon Acoustic Oscillations"
description: "A standard-ruler feature in the large-scale clustering of matter, galaxies, and intergalactic gas used to measure cosmic expansion history and constrain dark energy, spatial curvature, and the Hubble constant."
tags: ["observable", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:36:33Z }
sources:
  - id: "adame-2025b"
    resource: "../sources/adame-2025b.md"
    title: "DESI 2024 VI: cosmological constraints from the measurements of baryon acoustic oscillations"
    author: "human:adame-a-g"
    last_modified: 2025-01-01T00:00:00Z
  - id: "alam-2017"
    resource: "../sources/alam-2017.md"
    title: "The clustering of galaxies in the completed SDSS-III Baryon Oscillation Spectroscopic Survey: cosmological analysis of the DR12 galaxy sample"
    author: "human:alam-shadab"
    last_modified: 2017-01-01T00:00:00Z
  - id: "beutler-2011"
    resource: "../sources/beutler-2011.md"
    title: "The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant"
    author: "human:beutler-florian"
    last_modified: 2011-01-01T00:00:00Z
  - id: "des-2026c"
    resource: "../sources/des-2026c.md"
    title: "Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "du-mas-des-bourboux-2020"
    resource: "../sources/du-mas-des-bourboux-2020.md"
    title: "The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests"
    author: "human:du-mas-des-bourboux-helion"
    last_modified: 2020-01-01T00:00:00Z
  - id: "eifler-2021"
    resource: "../sources/eifler-2021.md"
    title: "Cosmology with the Roman Space Telescope - multiprobe strategies"
    author: "human:eifler-tim"
    last_modified: 2021-01-01T00:00:00Z
  - id: "kazin-2014"
    resource: "../sources/kazin-2014.md"
    title: "The WiggleZ Dark Energy Survey: improved distance measurements to z = 1 with reconstruction of the baryonic acoustic feature"
    author: "human:kazin-eyal-a"
    last_modified: 2014-01-01T00:00:00Z
  - id: "springel-2018"
    resource: "../sources/springel-2018.md"
    title: "First results from the IllustrisTNG simulations: matter and galaxy clustering"
    author: "human:springel-volker"
    last_modified: 2018-01-01T00:00:00Z
---

# Baryon Acoustic Oscillations

## Definition

Baryon acoustic oscillations (BAO) provide a characteristic clustering feature—appearing as a peak at $\approx 105\,h^{-1}\,\mathrm{Mpc}$ in the large-scale two-point correlation function $\xi(s)$—that serves as a geometric standard ruler for measuring the cosmic distance-redshift relation across cosmic time.[^beutler-2011][^alam-2017][^adame-2025b] By calibrating the sound-horizon scale $r_{\mathrm{d}}$ (also denoted $r_{\mathrm{s}}(z_d)$) against cosmic microwave background (CMB) observations or Big Bang Nucleosynthesis (BBN) priors, BAO surveys map transverse, radial, and angle-averaged cosmological distances from $z \approx 0.1$ out to $z > 4$.[^beutler-2011][^adame-2025b]

## Mathematical Formulation

BAO measurements extract dimensionless ratios comparing cosmological distance scales to the sound-horizon scale $r_{\mathrm{d}}$ (or $r_{\mathrm{s}}$) across effective redshifts $z_{\mathrm{eff}}$:[^beutler-2011][^kazin-2014][^du-mas-des-bourboux-2020][^adame-2025b]

$$\frac{D_{\mathrm{M}}(z)}{r_{\mathrm{d}}}, \qquad \frac{D_{\mathrm{H}}(z)}{r_{\mathrm{d}}}, \qquad \frac{D_{\mathrm{V}}(z)}{r_{\mathrm{d}}}$$

where $D_{\mathrm{M}}(z)$ is the comoving angular-diameter distance, $D_{\mathrm{H}}(z)$ is the Hubble distance, and $D_{\mathrm{V}}(z)$ is the angle-averaged distance scale.[^alam-2017][^du-mas-des-bourboux-2020][^adame-2025b] In isotropic low-redshift or broadband-marginalized fits, these are equivalently expressed as $r_s(z_d)/D_V(z_{\mathrm{eff}})$ or the fiducial-normalized ratio $D_{\mathrm{V}}(r_{\mathrm{s}}^{\mathrm{fid}}/r_{\mathrm{s}})$ obtained by marginalizing over the broadband shape of $\xi$.[^beutler-2011][^kazin-2014]

When combined with CMB and Type Ia supernova (SN Ia) datasets, BAO geometric anchors break parameter degeneracies in the Chevallier-Polarski-Linder (CPL) dynamical dark energy equation of state:[^adame-2025b][^des-2026c]

$$w(a) = w_0 + w_a(1 - a)$$

where $a$ is the scale factor, $w_0$ is the present-day equation-of-state parameter, and $w_a$ parameterizes its time evolution ($\Lambda$CDM corresponds to $w_0 = -1, w_a = 0$).[^adame-2025b][^des-2026c]

## How It Works

1. **Tracers across cosmic epochs:** BAO can be measured in three dimensions using spectroscopic galaxy and quasar catalogs—including bright galaxies (BGS), luminous red galaxies (LRGs), emission-line galaxies (ELGs), and quasars (QSOs)—in two dimensions via angular clustering of photometric imaging samples, and at high redshift ($z \approx 2.4$) using transmitted flux fluctuations $\delta_q(\lambda)$ in neutral-hydrogen Lyman-$\alpha$ ($\mathrm{Ly}\alpha$) and $\mathrm{Ly}\beta$ forest absorption spectra of background quasars cross-correlated with discrete tracer quasars.[^kazin-2014][^du-mas-des-bourboux-2020][^adame-2025b][^des-2026c]
2. **Density-field reconstruction:** Because non-linear structure growth smears the acoustic peak, surveys apply BAO reconstruction by estimating large-scale Zel'dovich displacement fields from the smoothed galaxy overdensity field and shifting galaxies back toward their near-original linear positions, sharpening the peak and improving distance precision.[^kazin-2014][^alam-2017]
3. **Full-shape & Alcock-Paczynski synergy:** Combining post-reconstruction BAO distance measurements with full-shape anisotropic clustering—which probes **Redshift-Space Distortions** (`concepts/redshift-space-distortions`, candidate) and the **Alcock-Paczynski Effect** (`concepts/alcock-paczynski-effect`, candidate) on sub-BAO scales—breaks the degeneracy between $D_{\mathrm{M}}(z)$ and $H(z)$ while constraining structure growth $f\sigma_8(z)$.[^alam-2017]
4. **Systematics & bias modeling:** Accurate BAO inference requires accounting for survey completeness and edge effects, inverse-density Feldman-Kaiser-Peacock (FKP) weighting, scale-dependent tracer bias out to BAO scales, and spurious correlations such as sky-subtraction residuals in $\mathrm{Ly}\alpha$ forest spectra, all validated against large mock suites (e.g., log-normal, WiZ-COLA, and Gaussian random field mocks) or hydrodynamical simulations.[^beutler-2011][^kazin-2014][^springel-2018][^du-mas-des-bourboux-2020]

## Key Points

- **Low-redshift Hubble anchor:** Because low-redshift BAO measurements (such as at $z_{\mathrm{eff}} = 0.106$) are nearly insensitive to spatial curvature $\Omega_k$ and dark energy $w$, they provide a direct CMB- or BBN-calibrated measurement of $H_0$ independent of the local distance ladder.[^beutler-2011][^adame-2025b]
- **Volume-equivalent gains from reconstruction:** In patchy, shot-noise-limited surveys ($nP \sim 1$ at $k \sim 0.15\,h\,\mathrm{Mpc}^{-1}$), density-field reconstruction delivers distance precision equivalent to $2.5$ times the survey volume relative to pre-reconstruction full-shape $\xi$ fits (and up to $4.7$ times relative to BAO-only pre-reconstruction fits), sharpening the acoustic feature in $65\%$ of mock realizations.[^kazin-2014]
- **Baryonic physics & tracer bias on BAO scales:** Hydrodynamical simulations show that baryonic back-reaction damps the total matter power spectrum by $20\%$ up to $k \sim 10\,h\,\mathrm{Mpc}^{-1}$, while realistic galaxy formation reproduces observed clustering across stellar mass and color and predicts scale-dependent galaxy bias extending to BAO scales.[^springel-2018]
- **Degeneracy breaking in multi-probe cosmology:** Anchoring the expansion history with BAO breaks geometric degeneracies in CMB and $3\times2\mathrm{pt}$ weak-lensing/clustering data, tightening constraints on $\Omega_K$, $\sum m_\nu$, and $w_0\text{--}w_a$, while leaving the $S_8$ offset between $3\times2\mathrm{pt}$ and primary CMB unresolved at $1.7\sigma$ ($1.2\sigma$ in 2D $\Omega_{\mathrm{m}}\text{--}S_8$).[^alam-2017][^adame-2025b][^des-2026c]

## Measurement & Model Evolution

- **2026 (DES Y6 + DESI DR2 + CMB):** Full six-year **Dark Energy Survey (DES)** (`entities/des`, candidate) angular BAO from nearly 16 million galaxies at $z_{\mathrm{eff}} = 0.85$ combines with DES $3\times2\mathrm{pt}$ and DES-SN5YR to give $w_0 = -0.84 \pm 0.10$, $w_a = -0.44^{+0.60}_{-0.55}$ ($\mathrm{FoM} = 48$, $2.2\sigma$ from $\Lambda$CDM).[^des-2026c] Adding **DESI** (`entities/desi`, candidate) DR2 BAO doubles low-$z$ constraining power ($\mathrm{FoM} = 110$, $2.3\sigma$), and adding primary CMB (**Planck Collaboration / CMB** (`entities/planck`, candidate) PR4 + ACT DR6 + SPT-3G DR1) yields $\mathrm{FoM} = 222$, $w_0 = -0.82 \pm 0.05$, $w_a = -0.63^{+0.21}_{-0.18}$, and a $3.0\sigma$ preference for dynamical dark energy ($2.6\sigma$ even without SNe Ia).[^des-2026c]
- **2025 (DESI DR1):** Over 6 million extragalactic redshifts across seven bins ($0.1 < z < 4.2$, $\sim 7,500\,\mathrm{deg}^2$) constrain flat $\Lambda$CDM to $\Omega_{\mathrm{m}} = 0.295 \pm 0.015$ and $r_{\mathrm{d}} h = (101.8 \pm 1.3)\;\mathrm{Mpc}$ from BAO alone, yielding $H_0 = (68.53 \pm 0.80)\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$ with BBN ($>3\sigma$ tension with SH0ES) and $H_0 = (68.52 \pm 0.62)\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$ with $\theta_\ast$.[^adame-2025b] Combined with Planck/ACT CMB and SN Ia (Pantheon+, Union3, DES-SN5YR), DESI DR1 bounds $\Omega_K = -0.0024 \pm 0.0016$, $\sum m_\nu < 0.072\;\mathrm{eV}$ (95% CL), and $w_0\text{--}w_a$ at $2.5\sigma$–$3.9\sigma$ over $\Lambda$CDM.[^adame-2025b]
- **2021 (Roman Space Telescope HLSS Forecast):** Fisher forecasts for the 1.6-year, $2000\;\mathrm{deg}^2$ **Nancy Grace Roman Space Telescope** (`entities/roman`, candidate) High Latitude Spectroscopic Survey using H$\alpha$+[N$_{\rm II}$] and [O$_{\rm III}$] galaxies beyond $z = 3$ project $\mathrm{FoM} = 8.19$ for RSD+BAO alone and $\mathrm{FoM} = 300.11$ when combined with 3x2pt, galaxy clusters, and SN Ia.[^eifler-2021]
- **2020 (SDSS-IV eBOSS DR16 Ly$\alpha$):** Using $\sim 210{,}000$ $\mathrm{Ly}\alpha$ and $70{,}000$ $\mathrm{Ly}\beta$ quasar spectra (a $52\%$ tracer and $23\%$ forest increase over DR12, cutting correlation variance by $0.5$), four $\mathrm{Ly}\alpha/\mathrm{Ly}\beta\times\mathrm{Ly}\alpha/\mathrm{QSO}$ correlations at $z \approx 2.4$ yield $D_H(z_{\mathrm{eff}})/r_d = 8.99 \pm 0.19$ and $D_M(z_{\mathrm{eff}})/r_d = 37.5 \pm 1.1$, within $1.5\sigma$ of Planck 2016 flat $\Lambda$CDM *(high-redshift BAO constraints later extended by [adame-2025b](../sources/adame-2025b.md))*.[^du-mas-des-bourboux-2020]
- **2017 (SDSS-III BOSS DR12):** 1.2 million massive galaxies ($9329\,\mathrm{deg}^2$, $18.7\,\mathrm{Gpc}^3$) at $z_{\rm eff} = 0.38, 0.51, 0.61$ detect BAO at $>10\sigma$, measuring $H(z)$ to $<2.4\%$ and $D_M(z)$ to $<1.5\%$ per bin ($1.0\%$ transverse and $1.6\%$ radial combined), plus $f\sigma_8(z)$ to $\leq 9.2\%$; with Planck 2015, flat $\Lambda$CDM gives $\Omega_m = 0.310 \pm 0.005$ ($0.311 \pm 0.006$ in conclusions) and $H_0 = 67.6 \pm 0.5\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ *(superseded by [adame-2025b](../sources/adame-2025b.md))*.[^alam-2017]
- **2014 (WiggleZ Post-Reconstruction):** $158{,}741$ ELGs ($0.2 < z < 1$) yield $D_{\rm V}(r_{\rm s}^{\rm fid}/r_{\rm s})$ to $4.8\%$, $4.5\%$, and $3.4\%$ at $z_{\rm eff} = 0.44, 0.6, 0.73$; combining with Planck T, WMAP9 pol, and 6dFGS gives $H_0 = 67.15 \pm 0.98\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ ($2.6\sigma$ SH0ES tension), $\Omega_{\rm m} = 0.317 \pm 0.014$, and $w_{\rm DE} = -1.080 \pm 0.135$ *(superseded by [alam-2017](../sources/alam-2017.md) and [adame-2025b](../sources/adame-2025b.md))*.[^kazin-2014]
- **2011 (6dFGS):** $75{,}117$ $K$-selected southern-sky galaxies ($z_{\rm eff} = 0.106$, $V_{\rm eff} = 0.08\,h^{-3}\,\mathrm{Gpc}^3$) detect the BAO peak at $2.4\sigma$ ($\approx 105\,h^{-1}\,\mathrm{Mpc}$), measuring $D_V(z_{\rm eff}) = 456 \pm 27\;\mathrm{Mpc}$ ($5.9\%$), $r_s(z_d)/D_V(z_{\rm eff}) = 0.336 \pm 0.015$ ($4.5\%$), $H_0 = 67 \pm 3.2\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$, and $w = -0.97 \pm 0.13$ with WMAP-7 + higher-$z$ BAO *(cosmological parameter constraints superseded by [adame-2025b](../sources/adame-2025b.md))*.[^beutler-2011]

## Applications

- **Testing Dynamical Dark Energy:** Combining BAO distance ladders with $3\times2\mathrm{pt}$ growth-of-structure probes, SN Ia compilations, and primary CMB breaks the $w_0\text{--}w_a$ degeneracy, driving multi-probe Dark Energy Figure of Merit improvements from $\mathrm{FoM} = 48$ (DES alone) to $\mathrm{FoM} = 222$ (DES + DESI DR2 + CMB) and reaching a $2.5\sigma$–$3.9\sigma$ preference for $w_0 > -1, w_a < 0$.[^adame-2025b][^des-2026c]
- **Hubble Constant & Spatial Curvature Determination:** Low- and intermediate-redshift BAO measurements calibrated with BBN or CMB acoustic scales ($r_{\mathrm{d}}$, $\theta_\ast$) provide independent $H_0$ determinations in $2.6\sigma$–$>3\sigma$ tension with local distance-ladder measurements and tightly constrain $\Omega_K$ near flatness.[^beutler-2011][^kazin-2014][^adame-2025b]
- **Neutrino Mass Bounds & Growth-of-Structure Synergy:** Combining BAO geometry with CMB lensing/anisotropies and RSD structure-growth measurements ($f\sigma_8$) places upper limits on the sum of neutrino masses ($\sum m_\nu < 0.072\;\mathrm{eV}$) and tests General Relativity predictions for structure growth.[^alam-2017][^adame-2025b]
- **Future Survey Optimization:** Multi-probe Fisher and MCMC forecasts for **Nancy Grace Roman Space Telescope** (`entities/roman`, candidate) HLSS and local H I/optical surveys (**WALLABY** (`entities/wallaby`, candidate), **TAIPAN1** (`entities/taipan1`, candidate)) use BAO signal-to-noise tradeoffs between area and depth to optimize low-$z$ $H_0$ ($3\%$ precision) and high-$z$ ($z > 3$) dark energy constraints.[^beutler-2011][^eifler-2021]

## Related Concepts

- **Dynamical Dark Energy** (`concepts/dynamical-dark-energy`, candidate) — CPL $w_0\text{--}w_a$ expansion-history models directly constrained by combining BAO with CMB, SNe Ia, and $3\times2\mathrm{pt}$.[^adame-2025b][^des-2026c]
- **Redshift-Space Distortions** (`concepts/redshift-space-distortions`, candidate) — Anisotropic clustering observable measured jointly with BAO in full-shape spectroscopic analyses to constrain $f\sigma_8(z)$ and break $D_{\mathrm{M}}\text{--}H$ degeneracies.[^alam-2017][^eifler-2021]
- **Alcock-Paczynski Effect** (`concepts/alcock-paczynski-effect`, candidate) — Geometric distortion on sub-BAO scales used alongside BAO reconstruction to separate transverse $D_{\mathrm{M}}(z)$ from radial $H(z)$.[^alam-2017]
- **BAO Density-Field Reconstruction** (`concepts/bao-reconstruction`, candidate) — Zel'dovich displacement reversal method that sharpens the non-linearly smeared acoustic peak.[^kazin-2014][^alam-2017]
- **Hubble Tension** (`concepts/hubble-tension`, candidate) — Persistent $2.6\sigma$–$>3\sigma$ discrepancy between CMB/BBN-calibrated BAO determinations of $H_0$ and SH0ES distance-ladder measurements.[^kazin-2014][^adame-2025b]
- **S_8 Tension** (`concepts/s8-tension`, candidate) — Growth-of-structure offset between $3\times2\mathrm{pt}$ weak lensing and primary CMB that persists at $1.7\sigma$ even when expansion history is anchored by BAO + SNe Ia.[^des-2026c]
- **Galaxy Bias** (`concepts/galaxy-bias`, candidate) — Scale-dependent clustering relation between galaxies/haloes and dark matter extending out to BAO scales.[^springel-2018]

## Source History

- [des-2026c](../sources/des-2026c.md) — Presents DES Y6 angular BAO ($z_{\mathrm{eff}} = 0.85$) integrated into a single-survey multi-probe analysis and combined with DESI DR2 BAO and primary CMB to test dynamical dark energy and $S_8$.
- [adame-2025b](../sources/adame-2025b.md) — Reports Stage-IV DESI DR1 BAO constraints across $0.1 < z < 4.2$ from $>6$ million redshifts, anchoring $\Omega_{\mathrm{m}}$, $H_0$, $\Omega_K$, $\sum m_\nu$, and $w_0\text{--}w_a$.
- [eifler-2021](../sources/eifler-2021.md) — Forecasts Roman Space Telescope HLSS spectroscopic BAO + RSD constraining power and survey-strategy tradeoffs within a joint multi-probe framework.
- [du-mas-des-bourboux-2020](../sources/du-mas-des-bourboux-2020.md) — Delivers final SDSS-IV eBOSS DR16 high-redshift ($z \approx 2.4$) BAO distance measurements from $\mathrm{Ly}\alpha$ and $\mathrm{Ly}\beta$ forest auto- and cross-correlations with quasars.
- [springel-2018](../sources/springel-2018.md) — Quantifies baryonic back-reaction on matter power spectra and scale-dependent galaxy/halo bias out to BAO scales in IllustrisTNG simulations.
- [alam-2017](../sources/alam-2017.md) — Establishes consensus SDSS-III BOSS DR12 BAO + RSD + AP constraints across $z_{\rm eff} = 0.38, 0.51, 0.61$ at $1.0\%$ transverse and $1.6\%$ radial precision.
- [kazin-2014](../sources/kazin-2014.md) — Applies Zel'dovich density-field reconstruction to WiggleZ ELGs ($0.2 < z < 1$), demonstrating volume-equivalent gains up to $2.5\times$–$4.7\times$ and validating against WiZ-COLA mocks.
- [beutler-2011](../sources/beutler-2011.md) — Detects the lowest-redshift BAO peak ($z_{\rm eff} = 0.106$) in 6dFGS at $2.4\sigma$, providing an early curvature-insensitive BAO anchor on $H_0$.

[^adame-2025b]: DESI 2024 VI: cosmological constraints from the measurements of baryon acoustic oscillations. Adame, A. G. 2025.
[^alam-2017]: The clustering of galaxies in the completed SDSS-III Baryon Oscillation Spectroscopic Survey: cosmological analysis of the DR12 galaxy sample. Alam, Shadab. 2017.
[^beutler-2011]: The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant. Beutler, Florian. 2011.
[^des-2026c]: Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey. DES Collaboration. 2026.
[^du-mas-des-bourboux-2020]: The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests. du Mas des Bourboux, Hélion. 2020.
[^eifler-2021]: Cosmology with the Roman Space Telescope - multiprobe strategies. Eifler, Tim. 2021.
[^kazin-2014]: The WiggleZ Dark Energy Survey: improved distance measurements to z = 1 with reconstruction of the baryonic acoustic feature. Kazin, Eyal A. 2014.
[^springel-2018]: First results from the IllustrisTNG simulations: matter and galaxy clustering. Springel, Volker. 2018.
