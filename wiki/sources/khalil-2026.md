---
type: Source
title: "eROSITA cosmology with galaxy groups: Hot gas budget out to the virial radius"
description: "Quantifies the hot gas fraction out to R200c for 25 eRASS1-2MRS galaxy groups and constrains AGN baryonic feedback and matter power spectrum suppression."
tags: ["cluster-cosmology", "baryonic-feedback", "xray-groups"]
aliases: ["2026A&A...714A.194K", "2608.17735"]
bibcode: "2026A&A...714A.194K"
arxiv: "2608.17735"
doi: "10.1051/0004-6361/202660299"
year: 2026
first_author: "Khalil, H."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:06Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...714A.194K"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...714A.194K"
    title: "eROSITA cosmology with galaxy groups: Hot gas budget out to the virial radius"
    author: "human:khalil"
    last_modified: "2026-01-01T00:00:00Z"
---

# Khalil (2026): eROSITA cosmology with galaxy groups: Hot gas budget out to the virial radius

## Summary

This paper measures the hot gas budget and X-ray scaling relations out to the virial radius ($R_{\mathrm{200c}}$) for a complete, unstacked sample of 25 low-redshift ($0.01 < z < 0.025$) galaxy groups selected by cross-matching the first public release of eROSITA-DE data (eRASS1) with the Two Micron Redshift Survey (2MRS) optical group catalogue.[^raw] Using $[0.6-2.3]\ \mathrm{keV}$ images (excluding the $[1.4-1.6]\ \mathrm{keV}$ Al-K$\alpha$ instrumental line and excising $<0.15 R_{\mathrm{500c}}$ cores), the authors extract surface brightness (SBx) profiles, de-project emission measure profiles to obtain hot gas masses ($M_{\mathrm{gas}}$) and hot gas fractions ($f_{\mathrm{gas}}$), and perform a Bayesian analysis of $M_{\mathrm{gas}}-M_{\mathrm{tot}}$, $L_{\mathrm{X}}-M_{\mathrm{tot}}$, and $L_{\mathrm{X}}-M_{\mathrm{gas}}$ scaling relations while accounting for aperture-induced covariance.[^raw]

The authors find uniformly flat inner SBx profiles ($\beta = 0.38 \pm 0.04$ within $[0.15-1] R_{\mathrm{500c}}$) that steepen significantly beyond $R_{\mathrm{500c}}$ ($\beta = 0.76 \pm 0.19$ across $R_{\mathrm{500c}}-R_{\mathrm{200c}}$), alongside sub-cosmic hot gas fractions at both $R_{\mathrm{500c}}$ and $R_{\mathrm{200c}}$ that achieve roughly twice the statistical precision of recent eROSITA stacking studies.[^raw] Comparing these individual-system constraints with modern hydrodynamical simulations reveals strong tension ($2.5\sigma$ to $8.0\sigma$ overall, and up to $8.6\sigma$ in $L_{\mathrm{X,500}}-M_{\mathrm{500c}}$) with strong-feedback variants of FLAMINGO, whereas fiducial FLAMINGO and BAHAMAS reproduce the observations.[^raw] Propagating the measured baryon fractions through the ANTILLES-based `SP(k)` model yields a $10\%-15\%$ suppression of the matter power spectrum at $k = 5\ h\ \mathrm{Mpc}^{-1}$ relative to a dark-matter-only universe.[^raw]

## Key Claims & Measurements

- **Sample definition:** 25 galaxy groups at $0.01 < z < 0.025$ from 2MRS-eRASS1 (from an initial 37 candidates after excluding 12 due to elevated X-ray background, overlapping-system projection, sky-rights boundaries, or FOV edge truncation), with $N_{\mathrm{gal}} \geq 5$, $\mathrm{nH} < 7 \times 10^{20}\ \mathrm{cm}^{-2}$, $M_{\mathrm{500c}} > 2 \times 10^{13}\ M_{\odot}$, and $3 \times 10^{42} < L_{\mathrm{X}} < 3 \times 10^{43}\ \mathrm{erg\ s}^{-1}$.[^raw]
- **Surface brightness profile steepening:** Stacked $[0.6-2.3]\ \mathrm{keV}$ SBx profiles show a flat $\beta = 0.38 \pm 0.04$ in $[0.15-1]R_{\mathrm{500c}}$, steepening to $\beta = 0.76 \pm 0.19$ in $R_{\mathrm{500c}}-R_{\mathrm{200c}}$.[^raw]
- **Core excision impact on scatter:** Including the central $<0.15 R_{\mathrm{500c}}$ region increases the scatter in the $L_{\mathrm{X,500}}-M_{\mathrm{gas,500}}$ relation by a factor of $1.8 \pm 0.4$.[^raw]
- **Hot gas fraction at $R_{\mathrm{500c}}$:** At the median mass $M_{\mathrm{500c}} = 2.54 \times 10^{13}\ M_{\odot}$ ($\log_{10} M_{\mathrm{500c}}/M_{\odot} = 13.4$), $f_{\mathrm{gas,500}} = 4.32 \pm 0.42\%$, well below the cosmic baryon fraction $f_{\mathrm{b,cosmic}} = \Omega_{\mathrm{b}}/\Omega_{\mathrm{m}} \approx 0.157$.[^raw]
- **Hot gas fraction at $R_{\mathrm{200c}}$:** At the median mass $M_{\mathrm{200c}} = 3.69 \times 10^{13}\ M_{\odot}$ ($\log_{10} M_{\mathrm{200c}}/M_{\odot} = 13.57$), $f_{\mathrm{gas,200}} = 5.78 \pm 0.69\%$, with a median $M_{\mathrm{gas}}-M_{\mathrm{tot}}$ slope of $B = 1.53$ at $R_{\mathrm{200c}}$.[^raw]
- **Hydrodynamical simulation comparisons at $R_{\mathrm{500c}}$:** Fiducial FLAMINGO (`L1_m9`) matches $f_{\mathrm{gas,500}}$ at the median mass within $0.17\sigma$, whereas FLAMINGO strong-feedback variants `fgas-8sigma`, `fgas-4sigma`, and `fgas-2sigma` underpredict $f_{\mathrm{gas,500}}$ by $5.1\sigma$, $3.6\sigma$, and $2.2\sigma$, respectively, and `Jet` and `fgas+2sigma` overpredict it by $3.9\sigma$ and $4.7\sigma$.[^raw] In $L_{\mathrm{X,500}}-M_{\mathrm{500c}}$, `fgas-4sigma` and `fgas-8sigma` deviate by $6.5\sigma$ and $8.6\sigma$ at the median mass.[^raw]
- **Hydrodynamical simulation comparisons at $R_{\mathrm{200c}}$:** BAHAMAS and SIMBA match the observed $f_{\mathrm{gas,200}}-M_{\mathrm{200c}}$ relation, while IllustrisTNG100 and EAGLE overpredict $f_{\mathrm{gas,200}}$ at the median mass by $\approx 5\sigma$ and $10\sigma$, respectively.[^raw]
- **Matter power spectrum suppression:** Combining $f_{\mathrm{gas}}$ with stellar mass fractions ($0.012 < f_{\star} < 0.025$ at the median $M_{\mathrm{500c}}$, with $\sigma_{\star,\mathrm{sys}} \approx 0.25\ \mathrm{dex}$) in `SP(k)` yields $0.85 \leq P(k)/P_{\mathrm{DMO}}(k) \leq 0.90$ ($10\%-15\%$ suppression) at $k = 5\ h\ \mathrm{Mpc}^{-1}$.[^raw]

## Key Equations & Formalism

- **Critical density of the Universe:**
  $$\rho_{\mathrm{c}} = \frac{3H^{2}(z)}{8\pi G}$$
  used to define overdensity radii $R_{\mathrm{500c}}$ and $R_{\mathrm{200c}}$ enclosing $500\rho_{\mathrm{c}}$ and $200\rho_{\mathrm{c}}$ at redshift $z$ (with $H_0 = 70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$, $\Omega_{\mathrm{m}} = 0.3$, $\Omega_{\Lambda} = 0.7$).[^raw]
- **Extended-to-point-source flux separation factor:**
  $$\mathrm{factor} = \frac{\mathrm{Flux\ of\ extended\ source}}{\mathrm{Limit\ of\ point\ source\ detection}}$$
  which is typically $\sim 30$ for eROSITA in this study, ruling out unresolved point-source contamination as the origin of the extended group emission.[^raw]
- **Large-radius $\beta$-model / King-model slope relation:**
  $$\alpha = 3\beta - 0.5$$
  relating the 1D $\beta$-model parameter $\beta$ to the King-model outer slope $\alpha$ at $r \gg R_{\mathrm{c}}$ (for the eROSITA in-flight PSF calibration, $R_{\mathrm{c}} = 6\ \mathrm{arcsec}$ and $\alpha = 1.19$).[^raw]
- **Baryon fraction scaling for matter power spectrum suppression (`SP(k)`):**
  $$\frac{f_{\mathrm{b},500}}{\Omega_{\mathrm{b}}/\Omega_{\mathrm{m}}} = \alpha \left(\frac{M_{500\mathrm{c}}}{M_{\mathrm{piv}}}\right)^{\gamma}$$
  where $f_{\mathrm{b},500} = f_{\mathrm{gas},500} + f_{\star}$ is the total baryon fraction within $R_{\mathrm{500c}}$, normalized to the cosmic baryon fraction $\Omega_{\mathrm{b}}/\Omega_{\mathrm{m}}$, with power-law amplitude $\alpha$, slope $\gamma$, and pivot mass $M_{\mathrm{piv}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\mathrm{500c}}, R_{\mathrm{200c}}$ | Radius enclosing 500 or 200 times $\rho_{\mathrm{c}}(z)$ | $\mathrm{Mpc}$ or $\mathrm{arcmin}$ |
| $M_{\mathrm{500c}}, M_{\mathrm{200c}}$ | Total halo mass within $R_{\mathrm{500c}}$ or $R_{\mathrm{200c}}$ | $M_{\odot}$ (dynamical 2MRS masses) |
| $M_{\mathrm{gas}}$ | Hot intragroup gas mass | $M_{\odot}$ |
| $f_{\mathrm{gas,500}}, f_{\mathrm{gas,200}}$ | Hot gas mass fraction within $R_{\mathrm{500c}}$ or $R_{\mathrm{200c}}$ | dimensionless / $\%$ |
| $f_{\star}$ | Stellar mass fraction | dimensionless (Chabrier IMF) |
| $f_{\mathrm{b,500}}$ | Total baryon fraction ($f_{\mathrm{gas,500}} + f_{\star}$) | dimensionless |
| $f_{\mathrm{b,cosmic}}$ | Cosmic baryon fraction $\Omega_{\mathrm{b}}/\Omega_{\mathrm{m}}$ | dimensionless ($\approx 0.157$) |
| $L_{\mathrm{X}}$ | Core-excised ($>0.15 R_{\mathrm{500c}}$) X-ray luminosity ($[0.1-2.4]\ \mathrm{keV}$) | $\mathrm{erg\ s^{-1}}$ |
| $\beta$ | Surface brightness $\beta$-model slope parameter | dimensionless |
| $R_{\mathrm{c}}, \alpha$ | King-model core radius and outer slope | $\mathrm{arcsec}$, dimensionless |
| $P(k)/P_{\mathrm{DMO}}(k)$ | Baryonic-to-dark-matter-only matter power spectrum ratio | dimensionless ($k$ in $h\ \mathrm{Mpc}^{-1}$) |
| $\mathrm{nH}$ | Neutral hydrogen column density | $\mathrm{cm}^{-2}$ |

## Data, Mocks & Tools Used

- [eROSITA](../entities/erosita.md) — eRASS1 event lists ($[0.6-2.3]\ \mathrm{keV}$, $l > 179.6^{\circ}$) used for X-ray SBx profiles, luminosities, and gas mass de-projection.[^raw]
- [eSASS](../entities/esass.md) — `eSASS4DR1` v010 (`evtool`, `flaregti`, `expmap`) and `CALDB` for image and exposure map generation.[^raw]
- **2MRS** (`entities/2mrs`, candidate) — Two Micron Redshift Survey optical group catalogue providing group identifications and dynamical halo masses ($N_{\mathrm{gal}} \geq 5$).[^raw]
- **pyproffit** (`entities/pyproffit`, candidate) — Used to extract and fit 1D radial X-ray surface brightness profiles with exposure, background, and PSF corrections.[^raw]
- [SExtractor](../entities/sextractor.md) — Used on $<1\ \mathrm{arcmin}$ wavelet scales to detect and mask point sources.[^raw]
- [FLAMINGO](../entities/flamingo.md), [BAHAMAS](../entities/bahamas.md), [IllustrisTNG](../entities/illustristng.md), [EAGLE simulations](../entities/eagle.md), [SIMBA simulations](../entities/simba.md), and **ANTILLES simulations** (`entities/antilles`, candidate) — Hydrodynamical simulation suites compared against observed $f_{\mathrm{gas}}-M$ and $L_{\mathrm{X}}-M$ relations and used via `SP(k)` to infer matter power spectrum suppression.[^raw]

## Entities Mentioned

- [eROSITA](../entities/erosita.md) — Primary X-ray survey (eRASS1) providing group outskirts observations.[^raw]
- [eSASS](../entities/esass.md) — Data reduction pipeline for eRASS1 event lists.[^raw]
- [2MASS](../entities/2mass.md) — Parent infrared survey underlying the 2MRS group catalogue.[^raw]
- **2MRS** (`entities/2mrs`, candidate) — Optical spectroscopic group catalogue cross-matched with eRASS1.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — Prior all-sky X-ray survey used in the AXES-2MRS precursor catalogue.[^raw]
- [Chandra](../entities/chandra.md), [XMM-Newton](../entities/xmm-newton.md), and **Suzaku** (`entities/suzaku`, candidate) — Prior X-ray observatories establishing sub-cosmic $f_{\mathrm{gas,500}}$ and outer-radius context.[^raw]
- [Planck](../entities/planck.md) — Source of the cosmic baryon fraction reference $f_{\mathrm{b,cosmic}} \approx 0.157$.[^raw]
- [FLAMINGO](../entities/flamingo.md) — Hydrodynamical suite (fiducial `L1_m9`, `fgas-2sigma/-4sigma/-8sigma/+2sigma`, `Jet` variants) tested against group $f_{\mathrm{gas}}$ and $L_{\mathrm{X}}$.[^raw]
- [BAHAMAS](../entities/bahamas.md) — Hydrodynamical simulation matching observed $f_{\mathrm{gas}}$ and MPS suppression.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamical simulation (`TNG100`) compared at $R_{\mathrm{500c}}$ and $R_{\mathrm{200c}}$.[^raw]
- [EAGLE simulations](../entities/eagle.md) — Hydrodynamical simulation overpredicting $f_{\mathrm{gas,200}}$ at the median group mass.[^raw]
- [SIMBA simulations](../entities/simba.md) — Hydrodynamical simulation compared for $f_{\mathrm{gas}}$ and MPS suppression.[^raw]
- **ANTILLES simulations** (`entities/antilles`, candidate) — 400-simulation suite calibrating the `SP(k)` matter power spectrum suppression model.[^raw]
- [SExtractor](../entities/sextractor.md) — Point-source detection software used for masking.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Euclid](../entities/euclid.md), and [Nancy Grace Roman Space Telescope](../entities/roman.md) — Upcoming large-scale structure surveys impacted by baryonic MPS suppression uncertainties.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback expelling hot gas beyond $R_{\mathrm{500c}}$ and suppressing the matter power spectrum.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Using group baryon budgets to constrain cosmological matter distribution and feedback physics.[^raw]
- **Hot Gas Fraction** (`concepts/hot-gas-fraction`, candidate) — Radial $f_{\mathrm{gas}}$ profiles out to $R_{\mathrm{200c}}$ relative to $f_{\mathrm{b,cosmic}}$.[^raw]
- **X-Ray Scaling Relations** (`concepts/xray-scaling-relations`, candidate) — Bayesian $M_{\mathrm{gas}}-M_{\mathrm{tot}}$, $L_{\mathrm{X}}-M_{\mathrm{tot}}$, and $L_{\mathrm{X}}-M_{\mathrm{gas}}$ relations with aperture covariance correction.[^raw]
- **Matter Power Spectrum Suppression** (`concepts/matter-power-spectrum-suppression`, candidate) — Constraints on $P(k)/P_{\mathrm{DMO}}(k)$ at $k = 5\ h\ \mathrm{Mpc}^{-1}$ via `SP(k)`.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Exclusion of two eRASS1 tiles affected by overlapping optical systems with 3D separations $<100\ \mathrm{Mpc}$.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — eROSITA TM5/TM7 optical light leak, Al-K$\alpha$ instrumental line excision, and in-flight King-model PSF calibration.[^raw]

## Limitations & Caveats

- **Redshift and mass selection:** The analysis is restricted to $0.01 < z < 0.025$ and $M_{\mathrm{500c}} > 2 \times 10^{13}\ M_{\odot}$ to avoid source confusion, ensure completeness, and maintain $>50\%$ eRASS1-2MRS identification fraction.[^raw]
- **Excluded systems:** 12 of the 37 initially selected groups were removed due to high X-ray background, projection effects, proprietary sky boundaries, or FOV edge truncation.[^raw]
- **Foreground Galactic bubbles and background:** Nine remaining groups lie within the eROSITA Galactic foreground bubbles, requiring multi-region background subtraction (though excluding them only marginally flattens $M_{\mathrm{gas}}-M_{\mathrm{tot}}$).[^raw]
- **Stellar fraction systematics in MPS inference:** Constraining $P(k)/P_{\mathrm{DMO}}(k)$ requires external stellar mass fractions from the literature with a $\sigma_{\star,\mathrm{sys}} \approx 0.25\ \mathrm{dex}$ systematic uncertainty dominated by IMF assumptions.[^raw]
- **Dynamical mass reliance:** Total halo masses rely on 2MRS dynamical estimates (limited to $N_{\mathrm{gal}} \geq 5$) rather than direct weak-lensing masses.[^raw]

## Key Figures

- Extracted figure PDFs present in the raw directory (corresponding to the paper's sample selection, eROSITA bubble sky map, SBx profiles, gas fraction scaling relations, MPS suppression, and wavelet gallery figures): `343.pdf`, `391.pdf`, `1075.pdf`, `1683.pdf`, `1925.pdf`, `2657.pdf`, `2938.pdf`, `3089.pdf`, `3148.pdf`, `3224.pdf`, `3657.pdf`, `3807.pdf`, `4021.pdf`, `4050.pdf`, `4271.pdf`.[^raw]

[^raw]: Khalil, H. (2026). "eROSITA cosmology with galaxy groups: Hot gas budget out to the virial radius." 2026A&A...714A.194K.
