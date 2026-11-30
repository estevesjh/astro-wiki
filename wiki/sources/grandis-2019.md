---
type: Source
title: "Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast"
description: "Forecasts cosmological parameter constraints from eROSITA X-ray cluster number counts calibrated with weak lensing shear profiles from DES+HSC, Euclid, and LSST, identifying the distance-amplitude degeneracy and synergies with BAO and CMB priors."
tags: ["cluster-cosmology", "weak-lensing", "xray-clusters", "author-selection"]
author_selection: true
aliases: ["2019MNRAS.488.2041G", "1810.10553"]
bibcode: "2019MNRAS.488.2041G"
arxiv: "1810.10553"
doi: "10.1093/mnras/stz1778"
year: 2019
first_author: "Grandis, S."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.488.2041G"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.488.2041G"
    title: "Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast"
    author: "human:grandis"
    last_modified: "2019-01-01T00:00:00Z"
---

# Grandis (2019): Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast

## Summary
This paper forecasts the cosmological constraining power of X-ray selected galaxy cluster number counts from the eROSITA all-sky survey when calibrated with weak lensing (WL) tangential shear profiles from ongoing (DES+HSC) and upcoming (Euclid, LSST) optical imaging surveys.[^raw] Using a prototype Bayesian eROSITA cluster cosmology pipeline extended from SPT analyses, the authors generate mock cluster catalogs from the Tinker et al. (2008) halo mass function over the 14,892 deg$^2$ eROSITA-DE extragalactic footprint ($|b| > 20$ deg, $N_\text{H} < 10^{21}\text{ cm}^{-2}$), assigning rest-frame $0.5\text{--}2\text{ keV}$ luminosities and temperatures from SPT-calibrated XMM-Newton scaling relations and converting them to Poisson-sampled eROSITA count rates.[^raw]

The baseline cosmology catalog comprises $\sim 13,000$ clusters selected above a count rate $\eta > 2.5 \times 10^{-2}\text{ ct s}^{-1}$ (corresponding to $\sim 40$ photons at median exposure $t_\text{exp} = 1600\text{ s}$ and detection significance $\xi_\text{det} > 7$), with a raised low-redshift ($z < 0.7$) threshold excluding groups below $M_{500\text{c}} \lesssim 2 \times 10^{14}\text{ M}_{\sun}$.[^raw] A secondary 43,000-object sample extends the low-redshift selection down to $M_{500\text{c}} \lesssim 5 \times 10^{13}\text{ M}_{\sun}$ to test the impact of galaxy groups.[^raw] WL calibration substantially tightens constraints on $\Omega_\text{M}$, $\sigma_8$, and $w$ in $\nu$-$w$CDM (marginalized over $\sum m_\nu$), though precision on $w$ is limited by a degeneracy between the observable-mass scaling relation parameters and the luminosity distance-redshift relation.[^raw]

## Key Claims & Measurements
- **Baseline & group mock catalogs:** The baseline eROSITA-DE catalog ($14,892\text{ deg}^2$) contains 13k clusters over $0.05 < z < 1.6$ with median redshift $\bar{z} = 0.51$, median mass $\bar{M}_{500\text{c}} = 2.5 \times 10^{14}\text{ M}_{\sun}$, and $\sim 420$ clusters ($3\%$) at $z > 1$.[^raw] Lowering the low-redshift mass exclusion to $M_{500\text{c}} \lesssim 5 \times 10^{13}\text{ M}_{\sun}$ yields 43k objects with $\bar{M}_{500\text{c}} = 1.4 \times 10^{14}\text{ M}_{\sun}$, $\bar{z} = 0.31$, and $\sim 400$ clusters at $z > 1$.[^raw]
- **$\nu$-$w$CDM forecasts (marginalized over $\sum m_\nu$):** eROSITA number counts with baseline SPT-calibrated scaling relation priors constrain $(\Omega_\text{M}, \sigma_8, w)$ to $(0.032, 0.052, 0.101)$.[^raw] Adding WL mass calibration improves these uncertainties to $(0.023, 0.017, 0.085)$ for DES+HSC, $(0.016, 0.012, 0.074)$ for Euclid, and $(0.014, 0.010, 0.071)$ for LSST.[^raw]
- **Adopted WL systematic mass uncertainties:** The forecast adopts systematic WL mass uncertainties of $5.1\%$ for DES+HSC, $1.3\%$ for Euclid, and $1.5\%$ for LSST, noting that achieving these requires improving simulation-based theoretical mass bias calibration (including miscentering and shear profile misfitting) by factors of 2 (DES+HSC) and 5 (Euclid/LSST) relative to current work.[^raw]
- **Optimal mass calibration requirements:** For eROSITA cluster counts to primarily inform cosmological parameters, the mass-observable relation must be calibrated to $4.2\%$ in amplitude, $2.4\%$ in mass trend, and $5.3\%$ in redshift trend; furthermore, the mass trend of the count rate-mass relation must be allowed to vary with redshift to recover unbiased cosmological parameters.[^raw]
- **Synergies with BAO and Planck CMB:** Including DESI-like BAO measurements breaks the distance-amplitude degeneracy, allowing eROSITA + Euclid WL to reach $\sigma(\sigma_8) = 0.005$ and $\sigma(w) = 0.047$ (with $w$ reaching $0.043$ with DESI BAO).[^raw] Combining with Planck CMB priors yields $\sigma(\Omega_\text{M}) = 0.005$ and $\sigma(\sigma_8) = 0.007$ and limits the summed neutrino mass to $\sum m_\nu < 0.241\text{ eV}$ at 95% confidence (in $\nu$-$\Lambda$CDM, CMB alone gives $< 0.514\text{ eV}$, improving to $0.425\text{ eV}$ baseline, $0.404\text{ eV}$ with DES WL, $0.291\text{ eV}$ with Euclid WL, and $0.285\text{ eV}$ with LSST WL).[^raw]
- **Group-scale extension (43k sample):** If systematics on the group mass scale ($M_{500\text{c}} \gtrsim 5 \times 10^{13}\text{ M}_{\sun}$) are controlled and groups follow a simple extrapolation of high-mass scaling relations, the 43k sample constrains $(\Omega_\text{M}, \sigma_8, w)$ to $(0.007, 0.007, 0.050)$ with LSST WL and $(0.009, 0.007, 0.056)$ with Euclid WL.[^raw]

## Key Equations & Formalism
- **X-ray luminosity-mass-redshift scaling relation** (calibrated on SPT-SZ clusters with XMM-Newton):
  $$\frac{L_X}{L_0}= e^{\ln A_\text{L}}\left(\frac{M_{500\text{c}}}{M_0}\right)^{B_\text{L}} \left(\frac{E(z)}{E_0}\right)^2 \left(\frac{1+z}{1+z_0}\right)^{\gamma_\text{L}} e^{\Delta_\text{L}}$$
  where $L_X = L_{[0.5\text{--}2]\text{keV}}$ is the rest-frame $0.5\text{--}2\text{ keV}$ luminosity, $E(z) = H(z)/H_0$, $(\ln A_\text{L}, B_\text{L}, \gamma_\text{L})$ are the amplitude, mass trend, and non-self-similar redshift trend, and $\Delta_\text{L} \sim \mathcal{N}(0, \sigma_\text{L}^2)$ models log-normal intrinsic scatter.[^raw]
- **ICM temperature-mass-redshift scaling relation**:
  $$\frac{T}{T_0}= e^{\ln A_\text{T}}\left(\frac{M_{500\text{c}}}{M_0}\right)^{B_\text{T}} \left(\frac{E(z)}{E_0}\right)^{\frac{2}{3}} \left(\frac{1+z}{1+z_0}\right)^{\gamma_\text{T}} e^{\Delta_\text{T}}$$
  where $(\ln A_\text{T}, B_\text{T}, \gamma_\text{T})$ are the amplitude, mass trend, and redshift trend, and $\Delta_\text{T} \sim \mathcal{N}(0, \sigma_\text{T}^2)$ models uncorrelated log-normal scatter.[^raw]
- **Rest-frame X-ray flux and count rate noise**:
  $$f_\text{X} = \frac{L_X}{4 \pi d_\mathrm{L}^2(z)}, \qquad \hat{\eta} = \eta \pm \sqrt{\eta / t_\text{exp}}$$
  where $d_\text{L}(z)$ is the luminosity distance, $\eta$ is the eROSITA count rate computed by convolving the redshifted APEC plasma spectrum ($Z = 0.3\text{ Z}_{\sun}$) with the 7-camera eROSITA ARF in $0.5\text{--}2\text{ keV}$, and $t_\text{exp} = 1600\text{ s}$ is the median 4-year exposure time.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500\text{c}}$ | Halo mass within $r_{500}$ enclosing $500\rho_\text{crit}$ | $\text{M}_{\sun}$ |
| $L_X$ | Rest-frame $0.5\text{--}2\text{ keV}$ X-ray luminosity | physical luminosity |
| $T$ | Intracluster medium (ICM) X-ray temperature | keV |
| $f_\text{X}$ | Rest-frame $0.5\text{--}2\text{ keV}$ X-ray flux | flux |
| $d_\text{L}(z)$ | Luminosity distance at redshift $z$ | distance |
| $\eta, \hat{\eta}$ | Expected and Poisson-realized eROSITA count rate | $\text{ct s}^{-1}$ |
| $t_\text{exp}$ | Median 4-year eROSITA exposure time ($1600\text{ s}$) | s |
| $\xi_\text{det}, \xi_\text{ext}$ | X-ray detection significance and extent likelihood | dimensionless |
| $\Omega_\text{M}, \sigma_8, w$ | Matter density, fluctuation amplitude, dark energy EoS | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | eV |

## Data, Mocks & Tools Used
- [SRG/eROSITA](../entities/erosita.md) — Target all-sky X-ray survey ($14,892\text{ deg}^2$ eROSITA-DE footprint, 7-camera ARF, $t_\text{exp} = 1600\text{ s}$).[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [XMM-Newton](../entities/xmm-newton.md) — Source of the 59-cluster X-ray luminosity and temperature scaling relations (Bulbul et al. 2019) and baseline cosmology pipeline architecture.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) and [Hyper Suprime-Cam Survey (HSC)](../entities/hsc.md) — Near-term WL shear and photometric redshift survey configurations ($5.1\%$ WL systematic mass uncertainty).[^raw]
- [Euclid](../entities/euclid.md) and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Next-generation WL survey configurations ($1.3\%$ and $1.5\%$ WL systematic mass uncertainties).[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) and [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — External CMB temperature/polarization and BAO priors used to break cluster degeneracies.[^raw]
- [Multi-Component-Matched-Filter (MCMF)](../entities/mcmf.md) — Optical followup tool assumed to provide cluster photometric redshifts ($\sigma_z/(1+z) \lesssim 0.01$) and suppress X-ray contamination to the sub-percent level.[^raw]

## Entities Mentioned
- [SRG/eROSITA](../entities/erosita.md) — Primary X-ray cluster survey modeled in the forecast.
- [Dark Energy Survey (DES)](../entities/des.md) — Near-term WL calibration survey and MCMF optical followup testbed.
- [Hyper Suprime-Cam Survey (HSC)](../entities/hsc.md) — Near-term WL calibration survey paired with DES.
- [Euclid](../entities/euclid.md) — Future WL calibration survey and independent cluster/shear probe.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future WL calibration survey and photometric redshift provider.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZE cluster survey providing baseline X-ray scaling relations and likelihood code heritage.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory used for pointed observations of SPT-SZ clusters.
- [Planck Collaboration / CMB](../entities/planck.md) — CMB anisotropy constraints combined with eROSITA counts.
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Future BAO survey breaking the distance-amplitude degeneracy.
- [Multi-Component-Matched-Filter (MCMF)](../entities/mcmf.md) — Optical confirmation and photometric redshift pipeline for eROSITA.
- [ROSAT](../entities/rosat.md) — Archival X-ray survey (PSPC / RASS) used as reference for angular resolution, contamination, and MCMF validation.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Number counts of X-ray selected galaxy clusters in $\nu$-$w$CDM and $\nu$-$\Lambda$CDM.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Direct weak lensing tangential shear mass calibration of X-ray selected clusters.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function used to sample mock clusters and evaluate the number counts likelihood.
- [Cluster Miscentering](../concepts/miscentering.md) — Source of theoretical WL mass bias requiring improved simulation calibration for Euclid/LSST.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Tangential shear profiles used as direct, distance-dependent mass observables.
- [Mass-Observable Scaling Relation](../concepts/mass-richness-relation.md) — Power-law $L_X$–$M$, $T$–$M$, and count rate–$M$ scaling relations with log-normal scatter and redshift-dependent mass trends.

## Limitations & Caveats
- **Contamination and Galactic absorption neglected:** The mock catalogs omit X-ray point-source/AGN contamination (assuming MCMF reduces the initial $\sim 10\%$ contamination to sub-percent levels) and ignore Galactic neutral hydrogen absorption (which would lower count rates by $\sim 5\%$ on average at the median $N_\text{H} = 3 \times 10^{20}\text{ cm}^{-2}$).[^raw]
- **Unmodeled systematics and correlations:** Intrinsic scatters in $L_X$ and $T$ are assumed uncorrelated, metallicity is fixed at $Z = 0.3\text{ Z}_{\sun}$ with zero scatter, and CMB lensing mass calibration at high redshift is not modeled.[^raw]
- **Optimistic group-scale extrapolation:** The 43k group-and-cluster forecast assumes low-mass systems ($M_{500\text{c}} \gtrsim 5 \times 10^{13}\text{ M}_{\sun}$) follow a simple extrapolation of high-mass scaling relations without additional physical complexity, which would otherwise weaken constraints.[^raw]
- **Distance-amplitude degeneracy:** Because luminosity distance $d_\text{L}(z)$ is required to map observed count rates to luminosities and shear profiles depend on cosmological distances, WL mass calibration alone cannot reach optimal $w$ precision without external BAO or CMB distance anchors.[^raw]

## Key Figures
- `hist_mass_z_high.pdf` — Mass-redshift ($M_{500\text{c}}$ vs. $z$) distribution of the 13k baseline eROSITA mock cluster catalog ($\eta > 2.5 \times 10^{-2}\text{ ct s}^{-1}$, $M_{500\text{c}} \gtrsim 2 \times 10^{14}\text{ M}_{\sun}$ at $z < 0.7$).[^raw]
- `hist_mass_z_low.pdf` — Mass-redshift distribution of the 43k extended group-and-cluster mock catalog ($M_{500\text{c}} \gtrsim 5 \times 10^{13}\text{ M}_{\sun}$ at low redshift).[^raw]
- Additional figures in the raw archive (not detailed in the provided text excerpt): `CMB_degene_mnu.pdf`, `WL_s2n.pdf`, `WL_two_profiles.pdf`, `breakingCMBdegen.pdf`, `comso_params_shift.pdf`, `cosmo_sensitivity.pdf`, `cosmo_sensitivity_nobs.pdf`, `covs.pdf`, `distance_amplitude_deg.pdf`, `hist_M_z.pdf`, `nmbrcnts_cosmo_w_relev.pdf`, `nmbrcnts_cosmo_w_relev_2.pdf`, `redshift_distr.pdf`.[^raw]

[^raw]: Grandis, S. (2019). "Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast." 2019MNRAS.488.2041G.
