---
type: Source
title: "Direct detection of the kinetic Sunyaev-Zel'dovich effect in galaxy clusters"
description: "Direct 3.5σ detection of the kinetic Sunyaev-Zel'dovich effect out to >3 R500 by velocity-weighted stacking of Planck 217 GHz maps on 30,431 SDSS WHL galaxy clusters, yielding f_gas,500 = 0.12 ± 0.04."
tags: ["cluster-astrophysics", "kinetic-sunyaev-zeldovich", "intracluster-medium"]
aliases: ["2021A&A...645A.112T", "2007.02952"]
bibcode: "2021A&A...645A.112T"
arxiv: "2007.02952"
doi: "10.48550/arXiv.2007.02952"
year: 2021
first_author: "Tanimura, Hideki"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021A&A...645A.112T"
sources:
  - id: "raw"
    resource: "../../raw/2021A&A...645A.112T"
    title: "Direct detection of the kinetic Sunyaev-Zel'dovich effect in galaxy clusters"
    author: "human:tanimura"
    last_modified: "2021-01-01T00:00:00Z"
---

# Tanimura (2021): Direct detection of the kinetic Sunyaev-Zel'dovich effect in galaxy clusters

## Summary
Tanimura et al. (2021) report a $3.5\sigma$ direct detection of the kinetic Sunyaev-Zel'dovich (kSZ) effect around galaxy clusters by stacking the [Planck](../entities/planck.md) 2018 HFI 217 GHz temperature map—corresponding to the null frequency of the thermal Sunyaev-Zel'dovich (tSZ) effect—at the positions of 30,431 Wen-Han-Liu (WHL) galaxy clusters with spectroscopic redshifts in $0.25 < z < 0.55$ and $M_{500} > 10^{13.5}\,M_\odot$.[^raw] Unlike matched-filter or aperture-photometry estimators that assume a gas density profile or aperture scale, the authors apply a spatial Fourier filter to suppress primordial CMB fluctuations above 15–30 arcmin and stack clusters in scaled angular coordinates $-10 < \theta/\theta_{500} < 10$.[^raw]

To prevent cancellation between approaching and receding clusters, peculiar velocities along the line of sight (LOS) are reconstructed in the linear regime from the 3D galaxy overdensity field of [SDSS](../entities/sdss.md) [BOSS](../entities/boss.md) LOWZ and CMASS galaxies assuming a linear galaxy bias $b = 2$ within $240^3\text{ Mpc}^3$ boxes.[^raw] Weighting each cluster stack by its reconstructed LOS velocity aligns the kSZ signal to a single sign while canceling uncorrelated CMB, tSZ, and cosmic infrared background (CIB) emission; the resulting kSZ signal extends beyond $3 \times R_{500}$, and fitting a standard $\beta$-model yields an average gas mass fraction $f_{\rm gas,500} = 0.12 \pm 0.04$ consistent with [Magneticum simulations](../entities/magneticum.md) and prior X-ray and kSZ studies within uncertainties.[^raw]

## Key Claims & Measurements
- **kSZ detection significance:** $3.5\sigma$ direct detection in the stacked [Planck](../entities/planck.md) 217 GHz map around 30,431 WHL clusters ($0.25 < z < 0.55$, $M_{500} > 10^{13.5}\,M_\odot$), with extended signal detected beyond $3 \times R_{500}$.[^raw]
- **Cluster sample split:** Of the 30,431 selected WHL clusters, 16,338 have positive reconstructed LOS velocities (moving away) and 14,093 have negative LOS velocities (approaching), and the separated signal amplitude increases with velocity cuts ($|\varv_r| > 100\text{ km s}^{-1}$ and $> 200\text{ km s}^{-1}$).[^raw]
- **Velocity reconstruction accuracy:** Validated on the [Magneticum](../entities/magneticum.md) `Box2b_hr` snapshot at $z \sim 0.42$, the reconstructed LOS velocities correlate with true velocities with a Gaussian scatter of $\sim 180\text{ km s}^{-1}$ without [redshift-space distortions](../concepts/redshift-space-distortions.md) (RSD) and $\sim 260\text{ km s}^{-1}$ (with a non-significant $\sim 40\text{ km s}^{-1}$ negative bias) when RSD are included.[^raw]
- **Optical depth and gas mass:** Assuming the $\beta$-model profile from Plagge et al. (2010) (reduced $\chi^2 = 1.3$), the average electron optical depth is $\overline{\tau}_{\rm e, 500} = (3.0 \pm 0.9) \times 10^{-3}$ and the average gas mass is $\overline{M}_{\rm gas, 500} \sim 1.2 \times 10^{13}\,M_\odot$ for clusters with $M_{500} \sim 1.0 \times 10^{14}\,M_\odot$.[^raw]
- **Gas mass fraction:** $f_{\rm gas, 500} = 0.12 \pm 0.04$ at $M_{500} \sim 1.0 \times 10^{14}\,M_\odot$, statistically consistent with [Magneticum](../entities/magneticum.md), X-ray constraints (Gonzalez et al. 2013), kSZ measurements (Soergel et al. 2016: $f_{\rm gas,500} = 0.08 \pm 0.02$), Lim et al. (2020: $f_{\rm gas} \sim 0.17$), and the universal baryon fraction within uncertainties.[^raw]
- **Scaled kSZ estimator:** Converted to the Lim et al. (2020) estimator at $M_{500} \sim 1.3 \times 10^{14}\,M_\odot$, the measurement corresponds to $\widetilde{K}_{500} = (1.4 \pm 0.4) \times 10^{-2}$, consistent within $\sim 1\sigma$.[^raw]

## Key Equations & Formalism
- **Linear peculiar velocity estimator** (Eq. 1):
  $$\mathbf{v}(\mathbf{x}) = \frac{f(\Omega) a H(a)}{4 \pi} \int \mathrm{d}^3 \mathbf{y} \, \delta(\mathbf{y}) \, \frac{\mathbf{y} - \mathbf{x}}{|\mathbf{y} - \mathbf{x}|^3}$$
  where $a$ is the scale factor, $H(a)$ is the Hubble parameter, $f(\Omega) \simeq \Omega_{\rm m}^{0.545}$ is the linear velocity growth rate, and $\delta(\mathbf{y}) = \delta_g(\mathbf{y}) / b$ is the matter overdensity reconstructed from the galaxy overdensity $\delta_g$ with linear galaxy bias $b = 2$.[^raw]
- **Comoving Cartesian coordinate transformation** (Eq. 2):
  $$X = r(z) \cos \alpha \cos \delta, \quad Y = r(z) \sin \alpha \cos \delta, \quad Z = r(z) \sin \delta$$
  where $\alpha$ and $\delta$ are J2000.0 right ascension and declination, and $r(z)$ is the comoving distance at redshift $z$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Mass enclosed within radius $R_{500}$ | $M_\odot$ (critical density $\Delta = 500$) |
| $R_{500}$ | Radius enclosing $500 \times \rho_{\rm crit}(z)$ | physical/comoving distance |
| $\theta_{500}$ | Angular radius corresponding to $R_{500}$ | arcmin |
| $\mathbf{v}(\mathbf{x})$ | Cluster peculiar velocity vector | $\text{km s}^{-1}$ |
| $f(\Omega)$ | Linear velocity growth rate ($\simeq \Omega_{\rm m}^{0.545}$) | dimensionless |
| $\delta, \delta_g$ | Matter and galaxy overdensity fields ($\delta_g = b\,\delta$) | dimensionless |
| $b$ | Linear galaxy bias ($b = 2$ adopted) | dimensionless |
| $\overline{\tau}_{\rm e, 500}$ | Average cluster electron optical depth within $R_{500}$ | dimensionless |
| $\overline{M}_{\rm gas, 500}$ | Average cluster gas mass within $R_{500}$ | $M_\odot$ |
| $f_{\rm gas, 500}$ | Cluster gas mass fraction within $R_{500}$ | dimensionless |
| $\widetilde{K}_{500}$ | Intrinsic kSZ signal scaled to $z=0$ and fixed $D_A$ | dimensionless |

## Data, Mocks & Tools Used
- [Planck](../entities/planck.md) — 2018 HFI 217 GHz map ($N_{\rm side} = 2048$, $\sim 5\text{ arcmin}$ beam) and component-separated CMB maps (COMMANDER, NILC, SEVEM, SMICA) for kSZ extraction and foreground checks.[^raw]
- **WHL cluster catalog** (`entities/whl-catalog`, candidate) — 158,103 SDSS optical clusters (Wen et al. 2012, 2015), of which 30,431 spectroscopic clusters ($0.25 < z < 0.55$, $M_{500} > 10^{13.5}\,M_\odot$) pass velocity-box edge and mask cuts.[^raw]
- [SDSS](../entities/sdss.md) / [BOSS](../entities/boss.md) — 953,193 NGC and 372,542 SGC LOWZ+CMASS spectroscopic galaxies (Reid et al. 2016) used to reconstruct the 3D density and peculiar velocity field.[^raw]
- [Magneticum simulations](../entities/magneticum.md) — `Box2b_hr` snapshot ($640^3\text{ Mpc}^3$ at $z \sim 0.42$) for velocity-reconstruction validation and $\sim 1600\text{ deg}^2$ kSZ light-cone map for simulation comparison.[^raw]
- [HEALPix](../entities/healpix.md) — Pixelization scheme ($N_{\rm side} = 2048$, $\sim 1.7\text{ arcmin}$) for Planck maps.[^raw]

## Entities Mentioned
- [Planck](../entities/planck.md) — Primary CMB and 217 GHz dataset, Galactic/point-source masks, and reference cosmology.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Parent survey for the WHL cluster catalog and DR7 pairwise kSZ comparison.[^raw]
- [BOSS](../entities/boss.md) — LOWZ and CMASS spectroscopic galaxy samples used for velocity reconstruction.[^raw]
- [Magneticum simulations](../entities/magneticum.md) — Hydrodynamical simulation snapshot and kSZ light-cone used to test velocity reconstruction and gas fraction predictions.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Optical cluster catalog used in Soergel et al. (2016) pairwise kSZ comparison.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — CMB map used in Soergel et al. (2016) pairwise kSZ comparison.[^raw]
- [SPT-3G](../entities/spt-3g.md) — Future CMB experiment expected to tighten kSZ growth-rate constraints.[^raw]
- [Atacama Cosmology Telescope (AdvACT)](../entities/act.md) — Future CMB experiment expected to tighten kSZ growth-rate constraints.[^raw]
- [WMAP](../entities/wmap.md) — Combined with Planck in Planck Collaboration (2016) pairwise kSZ study.[^raw]

## Concepts Covered
- **Kinetic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/kinetic-sunyaev-zeldovich-effect`, candidate) — Primary observable measured via velocity-weighted stacking around galaxy clusters.[^raw]
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/thermal-sunyaev-zeldovich-effect`, candidate) — Nulled at 217 GHz and checked as a potential cluster-correlated contaminant.[^raw]
- [Redshift-space distortions (RSD)](../concepts/redshift-space-distortions.md) — Introduces $\sim 3\text{ Mpc}$ smearing at $300\text{ km s}^{-1}$, motivating $5^3\text{ Mpc}^3$ grid cells and increasing velocity scatter from $\sim 180$ to $\sim 260\text{ km s}^{-1}$.[^raw]
- [Baryonic feedback](../concepts/baryonic-feedback.md) — AGN and supernova feedback processes invoked to explain gas expulsion and $f_{\rm gas,500}$ below the universal baryon fraction.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Future sub-percent kSZ growth-rate measurements can constrain dark energy and modified gravity.[^raw]
- **Gas Mass Fraction** (`concepts/gas-mass-fraction`, candidate) — Measured within $R_{500}$ as $f_{\rm gas, 500} = 0.12 \pm 0.04$ and compared against the universal baryon fraction.[^raw]
- **Cosmic Infrared Background (CIB)** (`concepts/cosmic-infrared-background`, candidate) — Dominant small-scale contaminant in the unweighted 217 GHz cluster stack, canceled by velocity weighting.[^raw]

## Limitations & Caveats
- **Coarse Planck beam:** The $\sim 5\text{ arcmin}$ [Planck](../entities/planck.md) 217 GHz beam is comparable to the $\sim 4\text{ arcmin}$ average angular size of the cluster sample, preventing definitive conclusions on the radial distribution of extended gas relative to $R_{500}$.[^raw]
- **Linear galaxy bias assumption:** Velocity reconstruction assumes a fixed $b = 2$ without propagating large-scale bias uncertainties.[^raw]
- **RSD and sky-masking losses:** Redshift-space distortions inflate LOS velocity uncertainty to $\sim 260\text{ km s}^{-1}$, while the combined Galactic and point-source mask removes $\sim 50\%$ of the sky and clusters with $>20\%$ masking within $10 \times \theta_{500}$ are excluded.[^raw]
- **Model-dependent optical depth:** Extracting $\overline{\tau}_{\rm e,500}$ and $f_{\rm gas,500}$ from the stacked kSZ profile relies on assuming a $\beta$-model gas density profile.[^raw]
- **Unexplained large-scale residual:** Unweighted 217 GHz stacked signals at large angular scales ($> 4 \times R_{500}$) are not fully accounted for by the modeled CMB, CIB, Galactic dust, tSZ, and CO components, though they do not enter the $< 4 \times R_{500}$ kSZ measurement.[^raw]

## Key Figures
- `1stack-HFI217-m135150-Vr0-vweight.png`, `1stack-HFI217-m135150-Vr100-vweight.png`, `1stack-HFI217-m135150-Vr200-vweight.png` — Velocity-weighted stacked radial profiles of the Planck HFI 217 GHz map around WHL clusters for $|\varv_r| > 0, 100, 200\text{ km s}^{-1}$ cuts.[^raw]
- `1stack-HFI217-m135150-Vr0-vweight-diff.png`, `1stack-HFI217-m135150-Vr100-vweight-diff.png`, `1stack-HFI217-m135150-Vr200-vweight-diff.png` — Difference profiles relative to the unweighted stack isolating the kSZ signal across velocity cuts.[^raw]
- `1stack-kSZ-Sim-m135150-Vr0.png`, `1stack-kSZ-Sim-m135150-Vr100.png`, `1stack-kSZ-Sim-m135150-Vr200.png` — Simulated kSZ stacked profiles from Magneticum for $|\varv_r| > 0, 100, 200\text{ km s}^{-1}$.[^raw]
- `1stack-m135150-cmb-vweight.png` — Velocity-weighted stacked profiles using Planck component-separated CMB maps.[^raw]
- `1stack-m135150-components.png` — Radial profile decomposition of the unweighted 217 GHz stack into CMB, CIB, Galactic dust, tSZ, and CO emission (10 arcmin common beam).[^raw]
- `1stack-m135150-comtamination.png` — Estimated contamination to the velocity-weighted kSZ profile from CMB, CIB, Galactic dust, and tSZ.[^raw]
- `1stack-vweight-null-noise.png`, `1stack-vweight-null-random.png`, `1stack-vweight-null-vrand.png` — Null-test stacked profiles using noise maps, random sky positions, and randomized cluster velocities.[^raw]

[^raw]: Tanimura, Hideki (2021). "Direct detection of the kinetic Sunyaev-Zel'dovich effect in galaxy clusters." 2021A&A...645A.112T.
