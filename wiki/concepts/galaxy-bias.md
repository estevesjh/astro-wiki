---
type: Concept
title: "Galaxy Bias"
description: "The non-local, scale-, mass-, and redshift-dependent relationship between the spatial clustering of galaxies and the underlying dark matter distribution."
tags: ["physical-effect", "galaxy-clustering"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:26:57Z }
sources:
  - id: "abbott-2023a"
    resource: "../sources/abbott-2023a.md"
    title: "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints"
    author: "human:abbott-t-m-c"
    last_modified: 2023-01-01T00:00:00Z
  - id: "hildebrandt-2021"
    resource: "../sources/hildebrandt-2021.md"
    title: "KiDS-1000 catalogue: Redshift distributions and their calibration"
    author: "human:hildebrandt-h"
    last_modified: 2021-01-01T00:00:00Z
  - id: "kravtsov-2004"
    resource: "../sources/kravtsov-2004.md"
    title: "The Dark Side of the Halo Occupation Distribution"
    author: "human:kravtsov-andrey-v"
    last_modified: 2004-01-01T00:00:00Z
  - id: "mandelbaum-2013"
    resource: "../sources/mandelbaum-2013.md"
    title: "Cosmological parameter constraints from galaxy-galaxy lensing and galaxy clustering with the SDSS DR7"
    author: "human:mandelbaum-rachel"
    last_modified: 2013-01-01T00:00:00Z
  - id: "peacock-2000"
    resource: "../sources/peacock-2000.md"
    title: "Halo occupation numbers and galaxy bias"
    author: "human:peacock-j-a"
    last_modified: 2000-01-01T00:00:00Z
  - id: "prat-2018"
    resource: "../sources/prat-2018.md"
    title: "Dark Energy Survey year 1 results: Galaxy-galaxy lensing"
    author: "human:prat-j"
    last_modified: 2018-01-01T00:00:00Z
  - id: "sailer-2025"
    resource: "../sources/sailer-2025.md"
    title: "Cosmological constraints from the cross-correlation of DESI Luminous Red Galaxies with CMB lensing from Planck PR4 and ACT DR6"
    author: "human:sailer-noah"
    last_modified: 2025-01-01T00:00:00Z
  - id: "springel-2018"
    resource: "../sources/springel-2018.md"
    title: "First results from the IllustrisTNG simulations: matter and galaxy clustering"
    author: "human:springel-volker"
    last_modified: 2018-01-01T00:00:00Z
---

# Galaxy Bias

## Definition
Galaxy bias describes the physical and statistical discrepancy between the clustering of observed galaxies and the clustering of the underlying dark matter density field across cosmic scales and epochs.[^peacock-2000][^springel-2018] Because galaxies form and reside within virialized dark matter haloes, galaxy clustering depends on how haloes trace dark matter, how galaxies occupy haloes as a function of halo mass, and how baryonic physics and environment modulate galaxy populations across stellar mass, colour, and redshift.[^peacock-2000][^kravtsov-2004][^springel-2018] In cosmological analyses of galaxy clustering, galaxy-galaxy lensing, and **CMB Lensing** (`concepts/cmb-lensing`, candidate) cross-correlations, galaxy bias acts as a key nuisance parameterization that must be marginalized over or modeled consistently from linear to nonlinear scales to recover unbiased matter-clustering constraints such as $S_8$ and $\Omega_{\rm m}$.[^mandelbaum-2013][^abbott-2023a][^sailer-2025]

## Mathematical Formulation
Within the [Halo Model](../concepts/halo-model.md) framework, non-local galaxy bias is formulated by separating the nonlinear clustering of dark matter haloes from the occupation and spatial distribution of galaxies inside individual haloes.[^peacock-2000] First, the nonlinear dark matter power spectrum is decomposed into the shot-noise power of randomly placed haloes (weighted by the [Halo Mass Function](../concepts/halo-mass-function.md) and convolved with halo density profiles) plus the linear power spectrum governing large-scale halo correlations:
$$\Delta_{\mathrm{tot}}^2 = \Delta_{\mathrm{random\,haloes}}^2 + \Delta_{\mathrm{linear}}^2$$
where the random-halo term alone falls below the exact nonlinear result only at large scales ($k \lesssim 1\,h\,\mathrm{Mpc}^{-1}$).[^peacock-2000] To map this halo field to galaxies, the [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) (HOD) $P(N \mid M)$ specifies the number of galaxies in a halo of mass $M$, decomposing into a step-like central galaxy component $P_{\rm c}(M)$ above a threshold mass $M_{\rm min}$ and a Poisson-distributed satellite component $P_s(N_s \mid M)$ with a power-law mean:
$$\langle N_s \rangle = \left(\frac{M}{M_1}\right)^\beta$$
where $\beta \approx 1$ across number densities, redshifts ($z = 0$ to $z = 5$), and $\sigma_8$ values.[^kravtsov-2004]

When combining galaxy clustering and galaxy-galaxy weak lensing to separate galaxy bias from the underlying matter clustering amplitude, small-scale halo occupation and [Baryonic Feedback](../concepts/baryonic-feedback.md) uncertainties can be excised using the annular differential surface density (ADSD) statistic $\Upsilon(R; R_0)$ above minimum scale cuts $R_0$.[^mandelbaum-2013] On large scales where the galaxy-matter cross-correlation coefficient $r_{\mathrm{cc}}$ (also denoted $r$) approaches unity, residual departures from linear deterministic biasing are modeled via perturbation theory with a non-linear galaxy bias parameter $b_2$ constrained by galaxy clustering, or via Hybrid Effective Field Theory (HEFT) counterterms and nonlinear galaxy bias expansions on quasi-linear and nonlinear scales.[^mandelbaum-2013][^prat-2018][^abbott-2023a][^sailer-2025]

## How It Works
At the halo level, galaxy bias arises from two distinct regimes corresponding to the one-halo and two-halo terms of clustering.[^peacock-2000][^kravtsov-2004] On large, linear scales ($k < 0.1\,h\,\mathrm{Mpc}^{-1}$), galaxies trace the large-scale clustering of their host dark matter haloes.[^peacock-2000][^sailer-2025] On intermediate and small scales, galaxy clustering is shaped by the central-plus-satellite occupation of haloes, the radial distribution of satellite galaxies tracing halo mass, and physical processes such as cluster subhalo tidal disruption, which produces a small-scale anti-bias in the $z=0$ galaxy correlation function down to $\sim 100\,h^{-1}\,\mathrm{kpc}$.[^peacock-2000][^kravtsov-2004] At higher redshifts ($z \gtrsim 1$), the transition between the one-halo and two-halo regimes sharpens, generating a small-scale steepening above a single power law (for example, around $r \sim 300\,h^{-1}$ comoving kpc at $z=3$) that can bias simple power-law clustering fits.[^kravtsov-2004]

In cosmological hydrodynamical simulations such as [IllustrisTNG](../entities/illustristng.md), galaxy and halo bias evolve with redshift and depend on galaxy stellar mass and colour, exhibiting scale dependence that extends out to [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) (BAO) scales while baryonic physics damps the total matter power spectrum up to $k \sim 10\,h\,\mathrm{Mpc}^{-1}$.[^springel-2018] In observational analyses, failing to account for nonlinear or evolving galaxy bias introduces systematic errors when extracting redshift distributions via clustering redshifts or when fitting small angular scales in multi-probe cosmological data vectors.[^hildebrandt-2021][^abbott-2023a]

## Key Points
- **Non-local halo origin:** Non-local galaxy bias is naturally explained by combining the clustering of dark matter haloes with an empirically or simulation-constrained HOD separating central galaxies from satellites.[^peacock-2000][^kravtsov-2004]
- **Subhalo disruption and anti-bias:** Tidal disruption of subhalos in clusters drives a small-scale anti-bias at $z=0$ that weakens in lower-$\sigma_8$ cosmologies due to later cluster formation.[^kravtsov-2004]
- **Scale and tracer dependence:** Tracer bias varies with stellar mass, galaxy colour, and redshift, remaining scale-dependent out to BAO scales in hydrodynamical simulations.[^springel-2018]
- **Cross-correlation coefficient $r = 1$:** Combining galaxy-galaxy lensing and galaxy clustering allows direct tests of the large-scale $r = 1$ ($r_{\mathrm{cc}} \to 1$) assumption, breaking degeneracies between galaxy bias and matter density fluctuations.[^mandelbaum-2013][^prat-2018]
- **Linear vs. nonlinear modeling tradeoffs:** Restricting to linear scales ($k < 0.1\,h\,\mathrm{Mpc}^{-1}$) or applying large-scale ADSD cuts ($R_0 = 2\,h^{-1}\,\mathrm{Mpc}$ for lensing, $R_0 = 4\,h^{-1}\,\mathrm{Mpc}$ for clustering) minimizes sensitivity to small-scale bias physics, whereas adopting nonlinear galaxy bias models to incorporate smaller angular scales tightens $S_8$ and $\Omega_{\rm m}$ constraints by roughly $10\%$.[^mandelbaum-2013][^abbott-2023a][^sailer-2025]
- **Systematic impact on photo-$z$ calibration:** Evolving galaxy bias is an explicit systematic error source in clustering-redshift (CZ) calibrations of weak lensing source distributions and must be quantified on mock catalogues.[^hildebrandt-2021]

## Measurement & Model Evolution
- **2025:** Cross-correlation of four [DESI](../entities/desi.md) Legacy Imaging Survey DR9 Luminous Red Galaxy (LRG) bins ($0.4 \lesssim z \lesssim 1$) with [Planck](../entities/planck.md) PR4 and [ACT](../entities/act.md) DR6 **CMB Lensing** (`concepts/cmb-lensing`, candidate) uses a Hybrid Effective Field Theory (HEFT) emulator with analytic marginalization over linear nuisance parameters (shot noise and counterterms); while $70\%$ of the raw SNR for $\ell_{\rm max} = 600$ lies at $k < 0.3\,h\,\mathrm{Mpc}^{-1}$, marginalizing over higher-order bias/astrophysical uncertainties leaves the $S_8$ constraint predominantly sensitive to linear scales ($k < 0.1\,h\,\mathrm{Mpc}^{-1}$).[^sailer-2025]
- **2023:** Joint 5x2pt/6x2pt analysis of [DES Year 3](../entities/des-y3.md) **MagLim** (`entities/maglim`, candidate) galaxy clustering, [Metacalibration](../entities/metacalibration.md) weak lensing, and SPT + [Planck](../entities/planck.md) CMB lensing establishes fiducial galaxy bias priors and shows that replacing linear bias with a nonlinear galaxy bias model to access smaller angular scales improves $S_8$ and $\Omega_{\rm m}$ precision by roughly $10\%$ *(superseding linear-only cosmological scale treatments such as [prat-2018](../sources/prat-2018.md))*.[^abbott-2023a]
- **2021:** [KiDS](../entities/kids.md) (KiDS-1000) clustering-redshift validation against [GAMA](../entities/gama.md), [BOSS](../entities/boss.md), 2dFLenS, WiggleZ, zCOSMOS, DEEP2, and VVDS-Deep quantifies evolving galaxy bias and model bias across 100 MICE mock lines of sight as part of tomographic $n(z)$ calibration.[^hildebrandt-2021]
- **2018:** [DES Year 1](../entities/des-y1.md) galaxy-galaxy lensing of 660,000 [redMaGiC](../entities/redmagic.md) lenses ($0.15 < z < 0.9$) and [Metacalibration](../entities/metacalibration.md) / **im3shape** (`entities/im3shape`, candidate) sources compares galaxy bias inferred from $\gamma_t$ and galaxy clustering on cosmological scales to test the $r = 1$ galaxy-matter cross-correlation assumption *(subsequently extended by nonlinear bias modeling in [abbott-2023a](../sources/abbott-2023a.md))*.[^prat-2018]
- **2018:** [IllustrisTNG](../entities/illustristng.md) (TNG300 and TNG100) matches [SDSS](../entities/sdss.md) $z \simeq 0.1$ galaxy clustering across stellar mass and colour, predicting stellar-mass and redshift evolution of halo/galaxy bias and scale-dependent tracer bias out to BAO scales.[^springel-2018]
- **2013:** [SDSS](../entities/sdss.md) DR7 joint galaxy-galaxy lensing and clustering over $7131\,\mathrm{deg}^2$ ($z < 0.47$) models residual departures from $r_{\mathrm{cc}} = 1$ above $R_0 = 2$–$4\,h^{-1}\,\mathrm{Mpc}$ using perturbation theory and a non-linear bias parameter $b_2$, constraining low-redshift matter clustering to $\sim 6\%$ precision and breaking [WMAP](../entities/wmap.md) parameter degeneracies.[^mandelbaum-2013]
- **2004:** High-resolution dissipationless $\Lambda\mathrm{CDM}$ simulations resolve subhalos via $V_{\rm max}$ to demonstrate that the total HOD $P(N \mid M)$ decomposes into a step-like central component and a Poisson power-law satellite component ($\beta \approx 1$), explaining $z=0$ small-scale anti-bias and $z \gtrsim 1$ one-halo/two-halo steepening *(superseding the heuristic halo-profile placement model of [peacock-2000](../sources/peacock-2000.md))*.[^kravtsov-2004]
- **2000:** Heuristic halo-model prescription pairs empirically constrained $N(M)$ from CfA and ESO Slice Project group richness and AGS luminosity functions with central-plus-satellite placement inside Moore et al. (1999) halo profiles to reproduce observed $\Lambda\mathrm{CDM}$ ($\Omega_m = 0.3$) galaxy correlations and lower galaxy pairwise velocity dispersions *(superseded by subhalo-resolved HOD modeling in [kravtsov-2004](../sources/kravtsov-2004.md))*.[^peacock-2000]

## Applications
- **Multi-probe cosmological inference ($3\times 2$pt / $5\times 2$pt / $6\times 2$pt):** Marginalizing over linear or nonlinear galaxy bias enables joint galaxy clustering, galaxy-galaxy lensing, [Cosmic Shear](../concepts/cosmic-shear.md), and **CMB Lensing** (`concepts/cmb-lensing`, candidate) analyses to break degeneracies among $\sigma_8$, $S_8$, $\Omega_m$, $H_0$, [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) ($w_{\mathrm{de}}$), and $\sum m_\nu$, and to probe the [S8 Tension](../concepts/s8-tension.md).[^mandelbaum-2013][^abbott-2023a][^sailer-2025]
- **Clustering-redshift (CZ) calibration:** Modeling and mitigating evolving galaxy bias is essential when cross-correlating photometric weak-lensing source catalogues with spectroscopic reference samples to calibrate tomographic [Photometric Redshifts](../concepts/photometric-redshifts.md).[^hildebrandt-2021]
- **BAO and hydrodynamical mock validation:** Predictions of scale-dependent tracer bias from magnetohydrodynamical simulations such as [IllustrisTNG](../entities/illustristng.md) quantify how galaxy bias affects [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) and validate clustering measurements against [SDSS](../entities/sdss.md).[^springel-2018]

## Related Concepts
- [Halo Model](../concepts/halo-model.md) — provides the 1-halo and 2-halo decomposition underlying non-local galaxy bias.[^peacock-2000][^kravtsov-2004]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — specifies central and satellite galaxy numbers $P(N\mid M)$ within dark matter haloes.[^peacock-2000][^kravtsov-2004]
- [Halo Mass Function](../concepts/halo-mass-function.md) — weights halo abundance in halo-model predictions of nonlinear clustering and bias.[^peacock-2000]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — modifies small-scale dark matter and total matter clustering, motivating large-scale ADSD cuts or hydrodynamical modeling.[^mandelbaum-2013][^springel-2018]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — large-scale clustering feature impacted by scale-dependent tracer bias.[^springel-2018]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — clustering-redshift calibration of $n(z)$ is directly sensitive to evolving galaxy bias.[^hildebrandt-2021]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — co-modeled astrophysical nuisance alongside galaxy bias in multi-probe weak-lensing and clustering analyses.[^mandelbaum-2013][^abbott-2023a]
- **CMB Lensing** (`concepts/cmb-lensing`, candidate) — cross-correlates with galaxy overdensity to break galaxy bias degeneracies and constrain $S_8$.[^abbott-2023a][^sailer-2025]

## Source History
- [sailer-2025](../sources/sailer-2025.md) — applied a HEFT emulator to [DESI](../entities/desi.md) LRG $\times$ [Planck](../entities/planck.md) PR4 / [ACT](../entities/act.md) DR6 CMB lensing, showing marginalization over higher-order bias/astrophysical parameters restricts $S_8$ sensitivity to $k < 0.1\,h\,\mathrm{Mpc}^{-1}$.[^sailer-2025]
- [abbott-2023a](../sources/abbott-2023a.md) — demonstrated a $\sim 10\%$ precision gain on $S_8$ and $\Omega_{\rm m}$ in [DES Year 3](../entities/des-y3.md) + CMB lensing 5x2pt when adopting a nonlinear galaxy bias model on smaller angular scales.[^abbott-2023a]
- [hildebrandt-2021](../sources/hildebrandt-2021.md) — quantified evolving galaxy bias systematics in [KiDS](../entities/kids.md)-1000 clustering-redshift $n(z)$ calibrations on MICE mocks.[^hildebrandt-2021]
- [prat-2018](../sources/prat-2018.md) — compared galaxy bias from [DES Year 1](../entities/des-y1.md) [redMaGiC](../entities/redmagic.md) galaxy-galaxy lensing and galaxy clustering to test $r = 1$.[^prat-2018]
- [springel-2018](../sources/springel-2018.md) — quantified stellar-mass-, colour-, and redshift-dependent galaxy/halo bias and scale-dependent BAO bias in [IllustrisTNG](../entities/illustristng.md).[^springel-2018]
- [mandelbaum-2013](../sources/mandelbaum-2013.md) — used ADSD scale cuts and non-linear bias $b_2$ in [SDSS](../entities/sdss.md) DR7 galaxy-galaxy lensing plus clustering to constrain matter clustering alongside [WMAP](../entities/wmap.md).[^mandelbaum-2013]
- [kravtsov-2004](../sources/kravtsov-2004.md) — decomposed the subhalo HOD into central step and Poisson power-law satellite terms, explaining small-scale anti-bias and high-$z$ 1h/2h steepening.[^kravtsov-2004]
- [peacock-2000](../sources/peacock-2000.md) — formulated the heuristic halo-occupation prescription for non-local galaxy bias in CDM cosmologies.[^peacock-2000]

[^abbott-2023a]: Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints. human:abbott-t-m-c. 2023.
[^hildebrandt-2021]: KiDS-1000 catalogue: Redshift distributions and their calibration. human:hildebrandt-h. 2021.
[^kravtsov-2004]: The Dark Side of the Halo Occupation Distribution. human:kravtsov-andrey-v. 2004.
[^mandelbaum-2013]: Cosmological parameter constraints from galaxy-galaxy lensing and galaxy clustering with the SDSS DR7. human:mandelbaum-rachel. 2013.
[^peacock-2000]: Halo occupation numbers and galaxy bias. human:peacock-j-a. 2000.
[^prat-2018]: Dark Energy Survey year 1 results: Galaxy-galaxy lensing. human:prat-j. 2018.
[^sailer-2025]: Cosmological constraints from the cross-correlation of DESI Luminous Red Galaxies with CMB lensing from Planck PR4 and ACT DR6. human:sailer-noah. 2025.
[^springel-2018]: First results from the IllustrisTNG simulations: matter and galaxy clustering. human:springel-volker. 2018.
