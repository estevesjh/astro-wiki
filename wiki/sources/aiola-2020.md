---
type: Source
title: "The Atacama Cosmology Telescope: DR4 maps and cosmological parameters"
description: "Presents ACT DR4 arcminute-resolution CMB temperature and polarization maps from 2013–2016 nighttime observations over 17,000 deg^2 and derives cosmological parameter constraints independent of Planck."
tags: ["cosmology", "cmb", "act-dr4"]
aliases: ["2020JCAP...12..047A", "2007.07288"]
bibcode: "2020JCAP...12..047A"
arxiv: "2007.07288"
doi: "10.1088/1475-7516/2020/12/047"
year: 2020
first_author: "Aiola, Simone"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:16:48Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020JCAP...12..047A"
sources:
  - id: "raw"
    resource: "../../raw/2020JCAP...12..047A"
    title: "The Atacama Cosmology Telescope: DR4 maps and cosmological parameters"
    author: "human:aiola"
    last_modified: "2020-01-01T00:00:00Z"
---

# Aiola (2020): The Atacama Cosmology Telescope: DR4 maps and cosmological parameters

## Summary
This paper presents the fourth data release (DR4) of the [Atacama Cosmology Telescope (ACT)](../entities/act.md), consisting of arcminute-resolution Cosmic Microwave Background (CMB) temperature and linear polarization maps from nighttime observations (2300–1100 UTC) conducted between 2013 and 2016 (seasons s13–s16) with the ACTPol receiver.[^raw] The maps span more than 17,000\,deg$^2$ across regions including D1, D5, D6, D56, BN, D8, and AA, with the deepest 600\,deg$^2$ reaching noise levels below $10\,\mu\mathrm{K}$-arcmin.[^raw] Cosmological constraints are derived from the angular power spectra of nearly 6,000\,deg$^2$ (the deepest 15\% of the sky), as detailed in the companion spectrum and likelihood paper (Choi et al. 2020).[^raw]

By measuring the angular scale of acoustic features in both $E$-mode polarization and temperature anisotropies, ACT traces both the velocity and density of the photon-baryon fluid at last scattering, enabling an independent determination of the distance to the last-scattering surface and the Hubble constant $H_0$.[^raw] The $\Lambda$CDM model provides a good fit to the ACT DR4 data, and combining ACT with large-scale CMB measurements from [WMAP](../entities/wmap.md) yields an $H_0$ constraint in excellent agreement with [Planck](../entities/planck.md) while remaining experimentally independent of it.[^raw] Beyond $\Lambda$CDM, the paper tests spatial curvature, gravitational lensing amplitude, neutrino mass, the effective number of relativistic species $N_{\rm eff}$, running of the spectral index, and the primordial Helium abundance $Y_{\rm HE}$, finding consistency with standard $\Lambda$CDM predictions.[^raw]

## Key Claims & Measurements
- **Sky coverage and depth:** ACT DR4 maps cover more than 17,000\,deg$^2$ (roughly half the sky, with AA alone covering roughly 40\% of the sky in s16), with the deepest 600\,deg$^2$ achieving noise levels below $10\,\mu\mathrm{K}$-arcmin; cosmological parameters are inferred from nearly 6,000\,deg$^2$ (the deepest 15\% of the sky).[^raw]
- **Hubble constant ($H_0$):** From ACT alone, $H_0 = 67.9 \pm 1.5\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ (68\% confidence); combining ACT with [WMAP](../entities/wmap.md) yields $H_0 = 67.6 \pm 1.1\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ (68\% confidence), in excellent agreement with [Planck](../entities/planck.md).[^raw]
- **$\Lambda$CDM consistency and ACT vs. Planck:** Spatial curvature and departures from the standard gravitational lensing signal in the power spectrum are consistent with zero within $1\sigma$.[^raw] Best-fit parameters from ACT alone differ from [Planck](../entities/planck.md)-alone by 2–3$\sigma$, while ACT, [WMAP](../entities/wmap.md), and [Planck](../entities/planck.md) show good overall consistency.[^raw]
- **Neutrino mass ($\sum m_\nu$):** ACT + [WMAP](../entities/wmap.md) gives $\sum m_\nu < 1.2\,\mathrm{eV}$ at 95\% confidence; adding [Planck](../entities/planck.md) lensing and BAO data from [BOSS](../entities/boss.md) DR12, 6dFGS, and [SDSS](../entities/sdss.md) MGS tightens this to $\sum m_\nu < 0.27\,\mathrm{eV}$ at 95\% confidence (compared to $<0.19\,\mathrm{eV}$ at 95\% confidence from [Planck](../entities/planck.md) with the same external datasets and $\tau$ prior).[^raw]
- **Primordial extensions:** ACT alone mildly prefers less small-scale damping ($N_{\rm eff} < 3.046$, $dn_s/d\ln k > 0$ at $\sim 2.4\sigma$, or $Y_{\rm HE} < 0.247$), but combining with [WMAP](../entities/wmap.md) shifts all three extensions into consistency with $\Lambda$CDM at the 1.5–2.2$\sigma$ level.[^raw] Excess neutrino models are strongly disfavored, with $N_{\rm eff} = 4$ ruled out at $6\sigma$ and $N_{\rm eff} = 3.5$ disfavored at $4\sigma$.[^raw]

## Key Equations & Formalism
- Explicit display equations for mapmaking, beams, and the CMB-only likelihood reside in the middle sections of the paper not included in the provided excerpt; the cosmological analysis in the provided text frames constraints in terms of the six-parameter $\Lambda$CDM model and single-parameter extensions ($\sum m_\nu$, $N_{\rm eff}$, $dn_s/d\ln k$, $Y_{\rm HE}$, and spatial curvature) fit to the temperature and $E$-mode polarization angular power spectra.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $H_0$ | Local Hubble expansion rate | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\ell$ | Angular multipole | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | $\mathrm{eV}$ |
| $N_{\rm eff}$ | Effective number of relativistic species | dimensionless |
| $n_s$ | Scalar spectral index | dimensionless |
| $d n_s / d\ln k$ | Running of the scalar spectral index | dimensionless |
| $Y_{\rm HE}$ | Primordial Helium mass fraction | dimensionless |
| $\tau$ | Optical depth to reionization | dimensionless |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR4 nighttime (2300–1100 UTC) observations from 2013–2016 (s13–s16) using ACTPol detector arrays PA1, PA2, and dichroic PA3.[^raw]
- [WMAP](../entities/wmap.md) — Combined with ACT to supply large-scale CMB information not measured by ACT.[^raw]
- [Planck](../entities/planck.md) — Used for parameter-level comparison and, in extended neutrino-mass fits, external CMB lensing potential measurements.[^raw]
- [BOSS](../entities/boss.md), [SDSS](../entities/sdss.md), and [6dFGS](../entities/6dfgs.md) — BAO datasets combined with ACT + [WMAP](../entities/wmap.md) + [Planck](../entities/planck.md) lensing to break degeneracies on $\sum m_\nu$.[^raw]
- [CosmoMC](../entities/cosmomc.md), [CAMB](../entities/camb.md), [HEALPix](../entities/healpix.md), [Astropy](../entities/astropy.md), [pixell](../entities/pixell.md), **libsharp** (`entities/libsharp`, candidate), **SOFA** (`entities/sofa`, candidate), and **SLATEC** (`entities/slatec`, candidate) — Software packages used for Boltzmann evolution, MCMC sampling, spherical harmonic transforms, and map/data processing.[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Primary experiment; DR4 maps and cosmological parameter constraints.[^raw]
- [WMAP](../entities/wmap.md) — Large-scale CMB dataset combined with ACT.[^raw]
- [Planck](../entities/planck.md) — Satellite CMB benchmark for parameter comparisons and external lensing data.[^raw]
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — Ground-based high-resolution CMB experiment referenced in the context of extending temperature and $E$-mode polarization measurements beyond [Planck](../entities/planck.md).[^raw]
- [BOSS](../entities/boss.md) — Optical spectroscopic survey overlapping with the BN region and providing DR12 BAO constraints.[^raw]
- [SDSS](../entities/sdss.md) — Provides MGS BAO data used in neutrino mass constraints.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used in cosmological analysis.[^raw]
- [HEALPix](../entities/healpix.md) — Pixelization and spherical harmonic analysis library (`healpy` / `HEALPix`).[^raw]
- [Astropy](../entities/astropy.md) — Core astronomy Python package used in the analysis.[^raw]

## Concepts Covered
- [CMB Lensing](../concepts/cmb-lensing.md) — Gravitational lensing signal in the CMB power spectrum used to constrain spatial curvature and $\sum m_\nu$, and external [Planck](../entities/planck.md) lensing potential data.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — External geometric measurements from BOSS DR12, 6dFGS, and SDSS MGS used to break degeneracies in $\sum m_\nu$.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Early dark energy mentioned as an example alternative model that reduces the sound horizon to address the Hubble tension.[^raw]
- **Hubble Constant Tension** (`concepts/hubble-tension`, candidate) — Independent CMB-inferred $H_0$ measurement compared against Cepheid- and TRGB-calibrated Type Ia supernovae and strong-lensing time delays.[^raw]
- **Effective Number of Relativistic Species** (`concepts/effective-number-of-relativistic-species`, candidate) — Constraints on $N_{\rm eff}$ and its degeneracy with $n_s$ and $H_0$.[^raw]

## Limitations & Caveats
- ACT does not measure the largest angular scales of the CMB, leading to correlations between $n_s$, baryon density, and damping-tail parameters ($N_{\rm eff}$, $dn_s/d\ln k$, $Y_{\rm HE}$) when ACT is analyzed alone without [WMAP](../entities/wmap.md) or [Planck](../entities/planck.md).[^raw]
- Foreground modeling degrees of freedom (including whether MBAC data are used to anchor foreground parameters) shift the best-fit $N_{\rm eff}$ through multi-dimensional parameter degeneracies with spectrum amplitude and calibration/polarization efficiency.[^raw]
- Neutrino mass is poorly constrained from ACT alone without large-scale CMB information, and the ACT + [WMAP](../entities/wmap.md) upper limit ($\sum m_\nu < 1.2\,\mathrm{eV}$) is looser than [Planck](../entities/planck.md) power-spectrum-only limits in part because ACT prefers a slightly lower lensing signal.[^raw]
- The 2–3$\sigma$ difference between ACT-alone and [Planck](../entities/planck.md)-alone best-fit $\Lambda$CDM parameters could reflect a statistical fluctuation, unknown systematic effects, or new physics across the different angular scale ranges probed.[^raw]
- Data from the AdvACT PA4 array (2016+) and 2017–2020 seasons, as well as test data taken with a spinning half-wave plate, are excluded from DR4 and deferred to future releases.[^raw]

## Key Figures
- `fig01.pdf` — Mollweide projection of the ACT DR4 footprints (D1, D5, D6, D56, D8, BN, and AA) in Galactic coordinates.[^raw]
- `fig02.pdf`, `fig03.pdf`, `fig04a.png`, `fig04b.png`, `fig05.pdf`, `fig06a.png`, `fig06b.png`, `fig06c.png`, `fig06d.png`, `fig06e.png`, `fig07a.png`, `fig07b.png`, `fig07c.png`, `fig07d.png` — Additional figures present in the raw directory (captions reside in the truncated middle sections of the provided paper excerpt).[^raw]

[^raw]: Aiola, Simone (2020). "The Atacama Cosmology Telescope: DR4 maps and cosmological parameters." 2020JCAP...12..047A.
