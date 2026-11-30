---
type: Source
title: "The impact of strong feedback on galaxy group scaling relations"
description: "XMM-Newton observations of 44 X-GAP galaxy groups show that the L_X-T scaling relation favors the fiducial FLAMINGO AGN feedback calibration and rules out the strongly ejective f_gas -8sigma model at 5.7sigma."
tags: ["galaxy-groups", "baryonic-feedback", "xray-scaling-relations"]
aliases: ["2026A&A...709L...4E", "2512.04203"]
bibcode: "2026A&A...709L...4E"
arxiv: "2512.04203"
doi: "10.1051/0004-6361/202558334"
year: 2026
first_author: "Eckert, D."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...709L...4E"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...709L...4E"
    title: "The impact of strong feedback on galaxy group scaling relations"
    author: "human:eckert"
    last_modified: "2026-01-01T00:00:00Z"
---

# Eckert (2026): The impact of strong feedback on galaxy group scaling relations

## Summary
Feedback from active galactic nuclei (AGN) regulates star formation in massive galaxies and ejects gas from galaxy group halos ($M_{500} \sim 10^{13}$–$10^{14}\,M_\odot$), where AGN energy input rivals or exceeds the gas binding energy.[^raw] Recent cosmological simulations such as [FLAMINGO](../entities/flamingo.md) calibrate sub-grid feedback efficiency against galaxy group baryon fractions, while newer [eROSITA](../entities/erosita.md), optical stacking, and kinetic Sunyaev–Zel'dovich (kSZ) studies have suggested lower gas fractions consistent with strongly ejective feedback variants (such as the $-8\sigma$ run).[^raw]

Using [XMM-Newton](../entities/xmm-newton.md) observations of 44 nearby galaxy groups from the **X-GAP** (`entities/x-gap`, candidate) sample—a complete sub-sample of **AXES-SDSS** (`entities/axes-sdss`, candidate) selected by cross-matching [SDSS](../entities/sdss.md) spectroscopic groups with extended [ROSAT](../entities/rosat.md) X-ray sources—the authors measure the X-ray luminosity–mass ($L_X$–$M$) and luminosity–temperature ($L_X$–$T$) scaling relations.[^raw] Because $L_X$ and $T$ are directly observable and minimally correlated, focusing on $L_X$–$T$ avoids the large systematic uncertainties in halo mass and gas-fraction estimation.[^raw]

The observed X-GAP $L_X$–$M$ and $L_X$–$T$ relations agree with the fiducial [FLAMINGO](../entities/flamingo.md) run (`L1_m9`) and reject the strongest feedback model ($-8\sigma$) at $5.7\sigma$ significance, even after accounting for selection effects via 10,000 Monte Carlo mock realizations.[^raw] The authors conclude that validating feedback prescriptions directly against observable scaling relations is essential, because converting stacked observables into gas fractions carries factor-of-two systematic uncertainties at $M_{500} \sim 3 \times 10^{13}\,M_\odot$.[^raw]

## Key Claims & Measurements
- **Sample size and properties:** The final complete X-GAP selection comprises 44 galaxy groups at $z \le 0.05$ in the mass range $10^{13}$–$10^{14}\,M_\odot$ (from an initial 45 groups fulfilling the criteria plus 4 systems at $0.05 < z \le 0.06$ excluded from this analysis, and excluding one misassociated optical group, SDSSTG 16386), each observed with [XMM-Newton](../entities/xmm-newton.md) to at least 20,000 net source counts.[^raw]
- **Sample temperature distribution:** The X-GAP sample has a median spectroscopic temperature of $1.13\;\mathrm{keV}$, with 16th and 84th percentiles of $0.86\;\mathrm{keV}$ and $1.82\;\mathrm{keV}$.[^raw]
- **Comparison with eFEDS stacks:** The X-GAP $L_X$–$M$ relation for systems with direct hydrostatic equilibrium (HSE) masses agrees with the relation obtained from stacking optically selected groups in the eFEDS field with [eROSITA](../entities/erosita.md), showing that X-GAP groups are not over-luminous for their mass.[^raw]
- **Luminosity excess over strong feedback:** At $T = 1\;\mathrm{keV}$ ($\sim 3 \times 10^{13}\,M_\odot$), the median X-ray luminosity of X-GAP groups exceeds the [FLAMINGO](../entities/flamingo.md) $-8\sigma$ strong-feedback prediction by $\sim 0.5\;\mathrm{dex}$, with no observed groups falling below the median of the $-8\sigma$ run.[^raw]
- **Core vs. outskirts contribution:** Only $\sim 15\%$ of the measured X-ray luminosity originates from the core ($< 0.15\,R_{500}$), demonstrating that the discrepancy with strong feedback is not driven solely by the central regions.[^raw]
- **Selection-bias Monte Carlo test:** Across 10,000 mock X-GAP-like samples drawn from the [colossus](../entities/colossus.md) halo mass function over an [SDSS](../entities/sdss.md)-equivalent area ($7,480\;\mathrm{deg}^2$, $0.01 < z < 0.05$) with a $+0.1\;\mathrm{dex}$ line-of-sight projection correction ($\beta = 0.4$), the fiducial [FLAMINGO](../entities/flamingo.md) run predicts $N_{\mathrm{det}} = 40 \pm 6$ groups with median temperature $\bar{T} = 1.21 \pm 0.07\;\mathrm{keV}$, matching the data.[^raw]
- **Rejection of the $-8\sigma$ model:** Under the same selection function, the [FLAMINGO](../entities/flamingo.md) $-8\sigma$ run predicts $N_{\mathrm{det}} = 21^{+5}_{-4}$ groups and $\bar{T} = 1.79 \pm 0.18\;\mathrm{keV}$; combining these two uncorrelated indicators rejects the $-8\sigma$ model at $5.7\sigma$ significance.[^raw]
- **Gas-fraction systematics:** Emissivity sensitivity to temperature and metallicity gradients at $\sim 1\;\mathrm{keV}$ (factor of 3 variation for fixed emission measure, $\sim 30\%$ gas mass uncertainty), unvirialized optical group contamination ($\sim 30\%$), and $f_{\mathrm{gas}}$–$M$ anti-correlation combine to produce a factor-of-two systematic uncertainty in group gas fractions at $M_{500} \sim 3 \times 10^{13}\,M_\odot$.[^raw]

## Key Equations & Formalism
- **X-GAP upper-bound luminosity selection criterion** (corresponding to $R_{500} < 15\;\mathrm{arcmin}$):
  $$\log L_{0.5-2, 500}(z) \leq 43.65 + 4.69 \log\left(\frac{z}{0.05}\right)$$
  where $L_{0.5-2, 500}$ is the $0.5$–$2\;\mathrm{keV}$ X-ray luminosity within $R_{500}$ (in $\mathrm{erg\,s^{-1}}$) and $z$ is the group redshift.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Halo mass enclosed within $R_{500}$ | $M_\odot$ |
| $R_{500}$ | Radius enclosing a mean density of 500 times the critical density | $\mathrm{arcmin}$ (angular aperture) |
| $L_X$ | Group X-ray luminosity | $\mathrm{erg\,s^{-1}}$ |
| $L_{0.5-2, 500}$ | X-ray luminosity in the $0.5$–$2\;\mathrm{keV}$ band within $R_{500}$ | $\mathrm{erg\,s^{-1}}$ |
| $T$ | Spectroscopic X-ray temperature | $\mathrm{keV}$ |
| $\bar{T}$ | Median temperature of a selected group sample | $\mathrm{keV}$ |
| $N_{\mathrm{det}}$ | Number of detected/selected galaxy groups | dimensionless |
| $f_{\mathrm{gas}}$ | Halo gas mass fraction | dimensionless |
| $z$ | Group redshift | dimensionless |
| $\beta$ | Surface-brightness $\beta$-model slope parameter | dimensionless ($\beta = 0.4$) |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ ($67.8$) |
| $\Omega_m$ | Present-day matter density parameter | dimensionless ($0.3075$) |

## Data, Mocks & Tools Used
- [XMM-Newton](../entities/xmm-newton.md) — deep X-ray follow-up observations (proposal ID 090389, $\ge 20,000$ net source counts per group) for all X-GAP systems.[^raw]
- **X-GAP** (`entities/x-gap`, candidate) — complete 44-group sub-sample of **AXES-SDSS** (`entities/axes-sdss`, candidate) at $z \le 0.05$ used to measure $L_X$–$M$ and $L_X$–$T$.[^raw]
- [SDSS](../entities/sdss.md) — spectroscopic galaxy group catalog ($\ge 5$ members, $> 8$ for X-GAP; $7,480\;\mathrm{deg}^2$ footprint) used to build AXES-SDSS.[^raw]
- [ROSAT](../entities/rosat.md) — all-sky survey extended X-ray sources cross-correlated with SDSS groups to define AXES-SDSS (flux limit $\sim 10^{-12}\;\mathrm{erg\,cm^{-2}\,s^{-1}}$ in $0.1$–$2.4\;\mathrm{keV}$).[^raw]
- [FLAMINGO](../entities/flamingo.md) — cosmological hydrodynamical simulation suite (`L1_m9` fiducial thermal AGN feedback run and $+2\sigma$, $-2\sigma$, $-4\sigma$, $-8\sigma$ $f_{\mathrm{gas}}$ variants) compared against X-GAP.[^raw]
- [colossus](../entities/colossus.md) — public cosmology toolkit used to compute the halo mass function for the 10,000 Monte Carlo mock samples.[^raw]
- [Planck](../entities/planck.md) — source of the assumed concordance cosmological parameters ($H_0 = 67.8\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_m = 0.3075$).[^raw]

## Entities Mentioned
- [XMM-Newton](../entities/xmm-newton.md) — primary X-ray observatory providing group spectra, temperatures, luminosities, and HSE masses.[^raw]
- [FLAMINGO](../entities/flamingo.md) — primary simulation suite tested across feedback strength variants.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray survey providing eFEDS optically selected group $L_X$–$M$ stacks and gas-fraction comparisons.[^raw]
- [SDSS](../entities/sdss.md) — spectroscopic survey underlying the optical group selection.[^raw]
- [ROSAT](../entities/rosat.md) — X-ray all-sky survey used in AXES-SDSS parent sample construction.[^raw]
- [Planck](../entities/planck.md) — source of the fiducial cosmology.[^raw]
- [colossus](../entities/colossus.md) — software used for halo mass function calculations in selection modeling.[^raw]
- **X-GAP** (`entities/x-gap`, candidate) — XMM-Newton Group AGN Project sample of 44 local galaxy groups.[^raw]
- **AXES-SDSS** (`entities/axes-sdss`, candidate) — All-sky X-ray Extragalactic Sources parent catalog.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN energy injection and gas ejection efficiency in $10^{13}$–$10^{14}\,M_\odot$ group halos.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — bias in HSE mass estimates for dynamically active groups motivating the mass-independent $L_X$–$T$ test.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — halo abundance distribution sampled in the selection-function Monte Carlo simulations.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — $+0.1\;\mathrm{dex}$ line-of-sight gas projection correction applied to mock X-ray luminosities.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — comparison of optical/X-ray cross-matched selection against pure optical stacking and X-ray flux selection.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — implications of group baryonic feedback for matter power spectrum suppression on $\lesssim 1\;\mathrm{Mpc}$ scales.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — tension between X-ray $L_X$–$T$ constraints and kSZ/galaxy-galaxy lensing/eROSITA gas-fraction constraints.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — galaxy population observable reproduced by diverse AGN sub-grid models.[^raw]

## Limitations & Caveats
- The comparison with [FLAMINGO](../entities/flamingo.md) considers only the nominal isotropic thermal AGN feedback model (`L1_m9` and its $f_{\mathrm{gas}}$ variants); a full halo-by-halo comparison including cosmic variance is deferred to Seppi et al. (in prep.).[^raw]
- Four additional X-GAP groups at $0.05 < z \le 0.06$ do not formally satisfy the $z \le 0.05$ selection criteria and are excluded from this analysis.[^raw]
- One initially selected optical group (SDSSTG 16386) was found to be spurious/misassociated with a higher-redshift group (SDSSTG 24595 at $z = 0.058$), consistent with the $\sim 65\%$ purity of the optical group finder.[^raw]
- [FLAMINGO](../entities/flamingo.md) metallicities are substantially overestimated, which overpredicts simulated luminosities at fixed gas fraction; adopting more realistic metallicities would further lower simulated luminosities and widen the discrepancy with X-GAP.[^raw]
- Absolute flux calibration, $H_0$, and projection-effect uncertainties on the observed X-ray luminosities amount to at most $0.1\;\mathrm{dex}$.[^raw]

## Key Figures
- `LxM_vs_FLAMINGO.pdf` — X-GAP luminosity–mass ($L_X$–$M$) relation for groups with direct HSE masses compared against [FLAMINGO](../entities/flamingo.md) feedback runs and eFEDS optically selected group stacks.[^raw]
- `LxT_xgap_vs_FLAMINGO.pdf` — X-GAP luminosity–temperature ($L_X$–$T$) relation for all 44 groups compared against [FLAMINGO](../entities/flamingo.md) feedback runs.[^raw]
- `runs_summary.pdf` — Predicted median temperatures ($\bar{T}$, left) and number of selected groups ($N_{\mathrm{det}}$, right) from 10,000 Monte Carlo mock samples across [FLAMINGO](../entities/flamingo.md) feedback runs versus the observed X-GAP values.[^raw]
- `LxT_xgap_vs_giles.pdf` — Extracted figure in raw directory (not captioned in the provided text excerpt).
- `LxT_xgap_vs_others.pdf` — Extracted figure in raw directory (not captioned in the provided text excerpt).

[^raw]: Eckert, D. (2026). "The impact of strong feedback on galaxy group scaling relations." 2026A&A...709L...4E.
