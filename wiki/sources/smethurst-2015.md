---
type: Source
title: "Galaxy Zoo: evidence for diverse star formation histories through the green valley"
description: "Bayesian analysis of optical and NUV colours for 126,316 Galaxy Zoo 2 galaxies reveals three morphology-dependent quenching pathways—rapid, intermediate, and slow—through the green valley."
tags: ["galaxy-evolution", "star-formation-history", "galaxy-quenching"]
aliases: ["2015MNRAS.450..435S", "1501.05955"]
bibcode: "2015MNRAS.450..435S"
arxiv: "1501.05955"
doi: "10.1093/mnras/stv161"
year: 2015
first_author: "Smethurst, R. J."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.450..435S"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.450..435S"
    title: "Galaxy Zoo: evidence for diverse star formation histories through the green valley"
    author: "human:smethurst"
    last_modified: "2015-01-01T00:00:00Z"
---

# Smethurst (2015): Galaxy Zoo: evidence for diverse star formation histories through the green valley

## Summary
Smethurst et al. (2015) investigate whether galaxies transition through the green valley via a single evolutionary pathway or multiple morphology-dependent routes. Using a sample of $126,316$ galaxies ($0.01 < z < 0.25$) with continuous, probabilistic morphological vote fractions from Galaxy Zoo 2 (GZ2) matched to SDSS DR8 optical photometry and GALEX near-ultraviolet (NUV) photometry, the authors model each galaxy's star formation history (SFH) as an exponentially declining star formation rate parameterized by a quenching onset time $t_q$ and an exponential quenching timescale $\tau$.[^raw]

By comparing predicted $u-r$ and $NUV-u$ colours from Bruzual & Charlot (2003) stellar population synthesis models against the observed colours in a Bayesian framework (implemented in the `starpy` module), the study demonstrates that the green valley is a transitional population across all morphological types, but one traversed along distinct timescales. Smooth-like galaxies ($p_s > 0.5$) in the NUV-detected red sequence are dominated by rapid quenching ($\tau < 1.0~\mathrm{Gyr}$), whereas disc-like galaxies ($p_d > 0.5$) across the colour-magnitude diagram predominantly undergo slow quenching ($\tau > 2.0~\mathrm{Gyr}$).[^raw]

Crucially, the Bayesian analysis also reveals that intermediate quenching timescales ($1.0 < \tau~[\mathrm{Gyr}] < 2.0$) occur with comparable probability across both red sequence and green valley populations for both smooth- and disc-like morphologies, and represent the typical pathway for galaxies currently passing through the green valley. The authors attribute rapid quenching to major mergers with black hole feedback (accompanied by morphological transformation for $\tau < 1.5~\mathrm{Gyr}$), intermediate timescales to minor mergers, galaxy harassment, or environmental interactions, and slow quenching to internal secular evolution.[^raw]

## Key Claims & Measurements
- **Sample and morphological decomposition:** Matching $304,022$ GZ2 SDSS DR8 galaxies (each classified by $\ge 17$ volunteers, mean $\sim 42$) to GALEX NUV photometry within $1''$ ($\sim 42\%$ match rate, removing $p_{\mathrm{star/artefact}} \ge 0.8$ and $p_{\mathrm{merger}} \ge 0.420$) yields $126,316$ galaxies in $0.01 < z < 0.25$, complete for Milky Way $L_*$ galaxies ($M_u \sim -20.5$) out to $z \sim 0.25$.[^raw]
- **Colour-magnitude diagram breakdown:** Using the Baldry et al. (2004) $\pm 1\sigma$ green valley definition, the sample comprises $28,146$ ($22.3\%$) red sequence galaxies ($61.9\%$ smooth-like with $p_s > 0.5$; $38.1\%$ disc-like with $p_d > 0.5$), $23,944$ ($18.9\%$) green valley galaxies ($44.6\%$ smooth-like; $55.4\%$ disc-like), and $74,226$ ($58.7\%$) blue cloud galaxies ($19.3\%$ smooth-like; $59,884$ disc-like).[^raw]
- **Three quenching timescale regimes:** Quenching histories separate into rapid ($\tau < 1.0~\mathrm{Gyr}$, attributed to major mergers with AGN feedback), intermediate ($1.0 < \tau~[\mathrm{Gyr}] < 2.0$, attributed to minor mergers, gas-rich mergers without black hole feedback, harassment, or ram-pressure stripping), and slow ($\tau > 2.0~\mathrm{Gyr}$, attributed to secular evolution).[^raw]
- **Morphological transformation threshold:** To match the observed smooth-to-disc ratio in the red sequence from the green valley, the authors hypothesize that morphological transformation from disc- to bulge-dominated occurs in systems quenched with $\tau < 1.5~\mathrm{Gyr}$.[^raw]
- **Present-epoch green valley vs. red sequence build-up:** Rapid quenching timescales ($\tau < 1.0~\mathrm{Gyr}$) are detected with lower probability in the green valley than in the NUV-detected red sequence, indicating that rapid quenching was instrumental in building the red sequence at earlier times ($t_q$ earlier), whereas galaxies currently transiting the green valley typically do so on intermediate timescales ($\sim 1.0\text{--}1.5~\mathrm{Gyr}$) or via slow disc evolution.[^raw]
- **Blue cloud and blue ellipticals:** Blue cloud galaxies are poorly fit by a quenching model due to sustained high star formation rates, though a small signal of slow quenching in blue elliptical galaxies is attributed to a past star formation reinvigoration that is slowly depleting its gas reservoir.[^raw]

## Key Equations & Formalism
- **Green valley colour-magnitude boundary** (Baldry et al. 2004, Eq. 1):
  $$C'_{ur}(M_{r}) = 2.06 - 0.244 \tanh \left( \frac{M_r + 20.07}{1.09}\right)$$
  where $C'_{ur}(M_r)$ is the $u-r$ colour divider between the blue cloud and red sequence as a function of absolute $r$-band magnitude $M_r$; galaxies within $\pm 1\sigma$ of this relation define the green valley.[^raw]
- **Exponentially declining star formation history** (Eq. 2):
  $$SFR = \begin{cases} i_{sfr}(t_q) & \text{if } t < t_q \\ i_{sfr}(t_q) \times \exp{\left( \frac{-(t-t_{q})}{\tau}\right)} & \text{if } t > t_q \end{cases}$$
  where $t_q$ is the quenching onset time ($0 \le t \le 13.8~\mathrm{Gyr}$), $\tau$ is the exponential quenching timescale, and $i_{sfr}(t_q)$ is the initial constant SFR prior to quenching.[^raw]
- **Specific star formation rate main sequence** (Peng et al. 2010):
  $$sSFR(m,t) = 2.5 \left( \frac{m}{10^{10} M_{\odot}} \right)^{-0.1} \left(\frac{t}{3.5~\rm{Gyr}}\right)^{-2.2} \rm{Gyr}^{-1}$$
  where $m$ is galaxy stellar mass (evaluated at the GZ2 sample mean $m = 10^{10.27}\,M_\odot$) and $t$ is cosmic time, held constant prior to $t = 3~\mathrm{Gyr}$ ($z \sim 2.3$) to set $i_{sfr}(t_q)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $t_q$ | Quenching onset time | $\mathrm{Gyr}$ (cosmic time, $0 \le t \le 13.8~\mathrm{Gyr}$) |
| $\tau$ | Exponential quenching timescale | $\mathrm{Gyr}$ |
| $i_{sfr}(t_q)$ | Initial constant star formation rate prior to $t_q$ | $M_\odot\,\mathrm{yr}^{-1}$ |
| $p_s$ | Debiased Galaxy Zoo 2 smooth vote fraction | dimensionless ($0 \le p_s \le 1$) |
| $p_d$ | Debiased Galaxy Zoo 2 disc/featured vote fraction | dimensionless ($0 \le p_d \le 1$) |
| $C'_{ur}(M_r)$ | Colour-magnitude divider between blue cloud and red sequence | $\mathrm{mag}$ ($u-r$ vs. $M_r$) |
| $M_r, M_u$ | Absolute $r$- and $u$-band magnitudes (k-corrected to $z=0$) | $\mathrm{mag}$ (AB system) |
| $u-r, NUV-u$ | Optical and near-ultraviolet-optical galaxy colours | $\mathrm{mag}$ (AB system) |
| $sSFR(m,t)$ | Specific star formation rate at mass $m$ and cosmic time $t$ | $\mathrm{Gyr}^{-1}$ |
| $m$ | Galaxy stellar mass | $M_\odot$ (mean sample mass $10^{10.27}\,M_\odot$) |
| $t^{obs}$ | Cosmic time at the mean observed redshift of the GZ2 sample | $\mathrm{Gyr}$ ($12.8~\mathrm{Gyr}$) |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 optical *ugriz* photometry and spectra providing the parent imaging sample and stellar mass/SFR inputs.[^raw]
- [GALEX](../entities/galex.md) — Near-ultraviolet (NUV) photometry matched within $1''$ to constrain recent star formation and quenching.[^raw]
- **Galaxy Zoo 2 (GZ2)** (`entities/galaxy-zoo-2`, candidate) — Citizen-science morphological vote fractions ($p_s, p_d$) for $304,022$ SDSS DR8 galaxies.[^raw]
- **MPA-JHU Catalog** (`entities/mpa-jhu`, candidate) — Aperture- and extinction-corrected stellar masses and star formation rates from SDSS spectra and photometry.[^raw]
- [NYU-VAGC](../entities/nyu-vagc.md) — $z=0.0$ k-corrections and absolute magnitudes for SDSS galaxies.[^raw]
- **starpy** (`entities/starpy`, candidate) — Python Bayesian SFH fitting module developed in this work to sample $[t_q, \tau]$ against Bruzual & Charlot (2003) SPS colour predictions.[^raw]
- [Astropy](../entities/astropy.md) — Used alongside `cosmolopy` to compute galaxy ages from observed redshifts.[^raw]
- [TOPCAT](../entities/topcat.md) — Catalogue cross-matching and table manipulation.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical imaging and spectroscopic survey ($0.01 < z < 0.25$).
- [GALEX](../entities/galex.md) — UV survey providing NUV photometry for $126,316$ GZ2 galaxies.
- **Galaxy Zoo 2 (GZ2)** (`entities/galaxy-zoo-2`, candidate) — Visual morphological classifications ($p_s$, $p_d$).
- [WMAP](../entities/wmap.md) — Seven-Year cosmological parameters $(\Omega_m, \Omega_\lambda, h) = (0.26, 0.73, 0.71)$.
- [zCOSMOS](../entities/zcosmos.md) — Literature sSFR calibration dataset used in the Peng et al. (2010) relation.
- [Hubble Space Telescope (HST)](../entities/hst.md) — Referenced for future higher-redshift ($z \sim 1$) extensions via Galaxy Zoo: Hubble.
- [Astropy](../entities/astropy.md) — Python astrophysics library used in redshift-to-age calculations.
- **starpy** (`entities/starpy`, candidate) — Bayesian SFH inference package introduced in this paper.

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Core focus: measuring quenching onset times $t_q$ and timescales $\tau$ across the blue cloud, green valley, and red sequence.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Probabilistic parameter estimation of $\theta = [t_q, \tau]$ weighted by continuous morphological vote fractions.
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Morphological differences between smooth-like and disc-like quenching pathways, plus future field vs. cluster extensions.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Proposed physical driver of intermediate quenching timescales ($1.0 < \tau~[\mathrm{Gyr}] < 2.0$) alongside minor mergers and harassment.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN/black hole feedback and supernova winds invoked as rapid quenching mechanisms.
- **Star Formation History (SFH)** (`concepts/star-formation-history`, candidate) — Two-parameter exponentially declining SFH model convolved with stellar population synthesis.
- **Green Valley** (`concepts/green-valley`, candidate) — Transitional colour-magnitude region defined via Baldry et al. (2004).

## Limitations & Caveats
- **NUV selection bias against red sequence galaxies:** Requiring GALEX NUV detections ($\sim 42\%$ of GZ2) preferentially excludes gas-poor, passive red sequence galaxies, skewing the sample toward blue and NUV-bright red sequence galaxies (`the blue end of the red sequence`); hence the green valley boundary is adopted from Baldry et al. (2004) rather than fit to the subsample.[^raw]
- **Incompleteness at low stellar mass:** While $L_*$ galaxies ($M_u \sim -20.5$) are complete out to $z \sim 0.25$, dwarf and lower-mass galaxies are only detected at the lowest redshifts.[^raw]
- **Simple two-parameter SFH:** The exponentially declining model omits starbursts, rejuvenation episodes, and multiple quenching events, and fixes the pre-quenching SFR to the Peng et al. (2010) sSFR relation evaluated at the mean sample mass ($10^{10.27}\,M_\odot$).[^raw]
- **Extinction and k-correction sensitivity:** Combined Galactic extinction ($\Delta(u-r) \sim 0.05$) and k-corrections ($\sim 0.15$ mag typical, up to $\Delta(u-r) \sim 1.0$ at $z \sim 0.25$) are large enough to shift galaxies across the blue cloud, green valley, and red sequence boundaries.[^raw]
- **Non-quenching blue cloud galaxies:** Galaxies in the blue cloud with continuous high star formation are not well described by a declining quenching model.[^raw]

## Key Figures
- `mosaic_disc_fraction_z_0-07_0-075.png` — Randomly selected SDSS *gri* composite images ($0.070 < z < 0.075$, $0.099~\mathrm{arcsec/pixel}$) illustrating continuous debiased GZ2 disc vote fractions.[^raw]
- `mag_redshift_completeness.png` — Absolute $u$-band magnitude versus redshift for SDSS compared to the GZ2-GALEX subsample, showing $L_*$ completeness ($M_u \sim -20.5$) out to $z \sim 0.25$.[^raw]
- `col_mag_GV_Baldry_data.png` — Colour-magnitude diagram comparing the GZ2-GALEX subsample with the Baldry et al. (2004) SDSS sample and the $\pm 1\sigma$ green valley boundaries.[^raw]
- `colours.png` — Model predictions of $u-r$, $NUV-u$, and SFR at $t^{obs} = 12.8~\mathrm{Gyr}$ across the $[t_q, \tau]$ parameter space.[^raw]
- `blue_disc.png` — Posterior SFH parameter distribution for blue cloud disc galaxies.[^raw]
- `blue_smooth.png` — Posterior SFH parameter distribution for blue cloud smooth galaxies.[^raw]
- `green_disc.png` — Posterior SFH parameter distribution for green valley disc galaxies.[^raw]
- `green_smooth.png` — Posterior SFH parameter distribution for green valley smooth galaxies.[^raw]
- `red_disc.png` — Posterior SFH parameter distribution for red sequence disc galaxies.[^raw]
- `green_valley_time.png` — Green valley transition timescale diagnostic plot.[^raw]
- `contour_t_tau_mcmc_bestfit.png` — Best-fit MCMC contour in $[t_q, \tau]$ space.[^raw]
- `corner_test_starfpy_full_sfh_function_0.png` — Corner plot testing the full `starpy` SFH likelihood evaluation.[^raw]
- `corner_test_starfpy_lookup_0.png` — Corner plot testing the `starpy` lookup-table likelihood evaluation.[^raw]
- `discarded_galaxy_colour_colour.png` — Colour-colour diagnostic plot for discarded galaxies.[^raw]
- `mosaic_test.jpg` — Test mosaic of galaxy postage-stamp images.[^raw]

[^raw]: Smethurst, R. J. (2015). "Galaxy Zoo: evidence for diverse star formation histories through the green valley." 2015MNRAS.450..435S.
