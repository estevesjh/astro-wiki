---
type: Source
title: "Log-normal Star Formation Histories in Simulated and Observed Galaxies"
description: "Tests the log-normal star formation history hypothesis against Illustris simulated galaxies and observationally inferred SFHs, quantifying fit quality, parameter distributions, and comparison with delayed-tau and double-power-law models."
tags: ["galaxy-evolution", "star-formation-histories", "hydrodynamical-simulations"]
aliases: ["2017ApJ...839...26D", "1701.02308"]
bibcode: "2017ApJ...839...26D"
arxiv: "1701.02308"
doi: "10.3847/1538-4357/aa68e5"
year: 2017
first_author: "Diemer, Benedikt"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:04:30Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...839...26D"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...839...26D"
    title: "Log-normal Star Formation Histories in Simulated and Observed Galaxies"
    author: "human:diemer"
    last_modified: "2017-01-01T00:00:00Z"
---

# Diemer (2017): Log-normal Star Formation Histories in Simulated and Observed Galaxies

## Summary

Diemer et al. (2017) systematically test the conjecture of Gladders et al. (2013; G13) that the star formation histories (SFHs) of individual galaxies are well described by a three-parameter log-normal function in cosmic time, implying a steep rise and a slow decline rather than rapid quenching.[^raw] The authors extract SFHs for galaxies with $M_* \geq 10^9\,M_\odot$ from the [Illustris](../entities/illustris.md) cosmological hydrodynamical simulation and compare them against the G13 observational sample and the observationally inferred quiescent-galaxy SFHs of Pacifici et al. (2016; P16).[^raw]

While the smooth log-normal form necessarily averages over short-lived starbursts and merger-driven spikes, it captures the overall shape of the vast majority of cumulative SFHs with high accuracy.[^raw] Across the parameter space of normalization, peak time, and full width at half maximum, simulated and observed samples occupy similar regions, though [Illustris](../entities/illustris.md) predicts wider and later-forming SFHs on average.[^raw] The log-normal ensemble reproduces complex population metrics such as evolution across the star formation main sequence, but overpredicts quenching timescales in rapidly quenched systems, particularly satellites.[^raw]

Finally, the authors show that [Illustris](../entities/illustris.md) SFHs are not governed by any single physical galaxy property, yet follow a tight scaling relation where the SFH width scales with peak time as $(\mathrm{peak\ time})^{3/2}$.[^raw] They demonstrate that this relation can be qualitatively—though not quantitatively—explained by a close link between the growth histories of dark matter halos and the galaxies they host.[^raw]

## Key Claims & Measurements

- **Log-normal fit accuracy in Illustris:** 85% of cumulative SFHs in [Illustris](../entities/illustris.md) are fitted to within a maximum deviation $D$ of 5% of the total stellar mass formed, and 99% are fitted to within 10%.[^raw] The median fit deviation $D$ is 3.1% for the [Illustris](../entities/illustris.md) sample.[^raw]
- **Log-normal fit accuracy on Pacifici et al. (2016) SFHs:** For the median inferred SFHs of 845 quiescent galaxies in P16 (across six redshift bins and six mass bins), $D$ ranges between 1.4% and 5%, with a median of 2.8%.[^raw]
- **Model comparison:** The three-parameter log-normal systematically outperforms the three-parameter delayed-$\tau$ model and is outperformed only by functions with more than three free parameters, such as the four-parameter double power law (which captures sudden post-infall quenching better but loses predictive power when only the rising phase is observed).[^raw]
- **Failure modes:** Poor log-normal fits occur primarily in galaxies that experienced rapid quenching after becoming satellites or formed most of their stars in discrete starbursts.[^raw]
- **Peak time–width scaling:** [Illustris](../entities/illustris.md) SFHs follow a tight relation of the form $\mathrm{width} \propto (\mathrm{peak\ time})^{3/2}$, which appears tighter in peak time–FWHM space than in the original $(T_0, \tau)$ parameterization.[^raw]
- **Stellar mass retention factor:** In [Illustris](../entities/illustris.md), the stellar mass retention factor $f_{\mathrm{ret}}$ varies from $0.54$ for the oldest stellar populations to $0.62$ for the youngest, with a mean of $0.57$, closely matching the constant $f_{\mathrm{ret}} = 0.6$ assumed by G13.[^raw]

## Key Equations & Formalism

- **Log-normal star formation rate:**
  $$\mathrm{SFR}(t) = \frac{A}{\sqrt{2 \pi \tau^2} \times t} \exp \left(-\frac{(\ln t - T_0)^2}{2 \tau^2} \right)$$
  where $t$ is cosmic time since the big bang (in Gyr), $A$ is the normalization, $T_0$ is the logarithmic half-mass time, and $\tau$ is the logarithmic width.[^raw]
- **Peak time and peak SFR:**
  $$t_{\mathrm{peak}} = e^{T_0 - \tau^2}, \qquad \mathrm{SFR}_{\mathrm{peak}} = \frac{A}{\sqrt{2 \pi \tau^2}} e^{-T_0 + \tau^2 / 2}$$
  showing that the peak occurs earlier than $e^{T_0}$.[^raw]
- **Cumulative SFH and total stellar mass formed:**
  $$\mathrm{cSFR}(t) \equiv \int_0^t \mathrm{SFR}(t')\,dt' = \frac{A}{2} \left[ 1 - \mathrm{erf} \left( -\frac{\ln t - T_0}{\tau \sqrt{2}} \right)\right], \qquad M_{\mathrm{limit}} = A \times 10^9 \times f_{\mathrm{ret}}$$
  where $\mathrm{erf}$ is the error function and $f_{\mathrm{ret}} = 0.6$ accounts for stellar mass loss.[^raw]
- **Linear-time full width at half maximum ($\beta = 2$):**
  $$w = 2\, t_{\mathrm{peak}} \sinh \left(\sqrt{2 \ln(2)}\, \tau \right)$$
  translating the logarithmic width $\tau$ into a linear-time duration between half-maximum crossings.[^raw]
- **Alternative SFH parameterizations tested (delayed-$\tau$ and double power law):**
  $$\mathrm{SFR}_{\mathrm{del\text{-}\tau}}(t) = \frac{A}{\tau^2} (t - t_{\mathrm{i}}) \exp\left( -\frac{t - t_{\mathrm{i}}}{\tau} \right), \qquad \mathrm{SFR}_{\mathrm{DPL}}(t) = A \left[ \left( \frac{t}{\tau}\right)^B + \left( \frac{t}{\tau}\right)^{-C} \right]^{-1}$$
  where $t_{\mathrm{i}}$ is the onset time in the delayed-$\tau$ model and $B, C$ are independent rising and declining power-law slopes in the double power law.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $t$ | Cosmic time since the big bang | Gyr |
| $\mathrm{SFR}(t)$ | Star formation rate as a function of cosmic time | $M_\odot\,\mathrm{yr}^{-1}$ |
| $\mathrm{cSFR}(t)$ | Cumulative star formation history ($\int_0^t \mathrm{SFR}(t')\,dt'$) | $M_\odot$ |
| $A$ | Log-normal normalization (integrated SFR in $10^9\,M_\odot$) | $10^9\,M_\odot$ |
| $T_0$ | Logarithmic time when half the stars have formed | $\ln(\mathrm{Gyr})$ |
| $\tau$ | Logarithmic width parameter of the log-normal SFH | dimensionless |
| $t_{\mathrm{peak}}$ | Cosmic time at which $\mathrm{SFR}(t)$ reaches its peak | Gyr |
| $w$ | Full width at half maximum (FWHM) of $\mathrm{SFR}(t)$ in linear time | Gyr |
| $M_{\mathrm{limit}}$ | Total stellar mass formed after retention ($A \times 10^9 \times f_{\mathrm{ret}}$) | $M_\odot$ |
| $f_{\mathrm{ret}}$ | Stellar mass retention factor after stellar evolution mass loss | dimensionless ($0.6$ fiducial) |
| $D$ | Maximum deviation between true and fitted cumulative SFH | fraction / percent |
| $M_*$ | Surviving galaxy stellar mass | $M_\odot$ |
| $\mathrm{sSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_*$) | $\mathrm{yr}^{-1}$ |

## Data, Mocks & Tools Used

- [Illustris](../entities/illustris.md) — Primary cosmological hydrodynamical simulation ($106.5\ \mathrm{Mpc}$ box, WMAP9 cosmology, Chabrier IMF), providing 29,203 galaxies with $M_* \geq 10^9\,M_\odot$ (19,375 centrals, 9,828 satellites) and a high-mass subsample of 6,947 galaxies with $M_* \geq 10^{10}\,M_\odot$ (4,643 centrals, 2,304 satellites).[^raw]
- [AREPO](../entities/arepo.md) — Moving-mesh hydrodynamical code used to run the [Illustris](../entities/illustris.md) simulation.[^raw]
- [SUBFIND](../entities/subfind.md) — Halo and subhalo finder used to identify galaxies and compute bound properties within twice the stellar half-mass radius.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of stellar masses and SFRs for observed galaxies with $M_* > 4 \times 10^{10}\,M_\odot$ in the G13 sample (2,094 galaxies total at mean $z = 0.0678$, complete above $M_* = 10^{10}\,M_\odot$).[^raw]
- **PG2MC** (`entities/pg2mc`, candidate) — Galaxy survey providing $M_* < 4 \times 10^{10}\,M_\odot$ galaxies in the G13 sample.[^raw]
- **IMACS Cluster Building Survey (ICBS)** (`entities/icbs`, candidate) — Provided observational SFRD and SFR distribution constraints back to $z \approx 1$ used in G13.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Underlying $N$-body merger trees combined with the De Lucia & Blaizot (2007) semi-analytic model and Bruzual & Charlot (2003) SPS to build the 500,000-SED library for P16's 845 quiescent galaxies.[^raw]
- [WMAP](../entities/wmap.md) — WMAP9 cosmological parameters adopted in [Illustris](../entities/illustris.md) and all calculations in this paper.[^raw]

## Entities Mentioned

- [Illustris](../entities/illustris.md) — Simulated galaxy population used to test log-normal, delayed-$\tau$, and double-power-law SFH models.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Observational galaxy survey contributing high-mass galaxies to the G13 sample.[^raw]
- [SUBFIND](../entities/subfind.md) — Subhalo identification algorithm defining [Illustris](../entities/illustris.md) galaxies and parent group properties.[^raw]
- [WMAP](../entities/wmap.md) — WMAP9 cosmology baseline.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Dark matter simulation underlying the P16 SED library.[^raw]
- [AREPO](../entities/arepo.md) — Hydrodynamical code behind [Illustris](../entities/illustris.md).[^raw]

## Concepts Covered

- **Star Formation History** (`concepts/star-formation-history`, candidate) — Central observable and theoretical quantity tested via log-normal, delayed-$\tau$, and double-power-law parameterizations.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Evaluated through slow log-normal declines versus rapid post-infall satellite quenching, where log-normal fits fail.[^raw]
- **Star Formation Main Sequence** (`concepts/star-formation-main-sequence`, candidate) — Population-level correlation reproduced by the log-normal fit ensemble.[^raw]
- **Downsizing** (`concepts/downsizing`, candidate) — Trend of massive galaxies forming their stars earlier, reflected in the log-normal parameter space.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Global observational constraint used in G13's log-normal inference framework.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Referenced among theoretical models linking galaxy stellar mass growth to dark matter halos.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Stellar winds, supernovae, and AGN feedback implemented in [Illustris](../entities/illustris.md) that shape galaxy SFHs.[^raw]

## Limitations & Caveats

- The log-normal form enforces symmetry between the rise and decline of star formation in logarithmic time, coupling the rising and declining timescales and preventing it from capturing sudden environmental quenching (e.g., rapid satellite quenching after infall).[^raw]
- Short-lived features such as merger-induced starbursts and stochastic SFR fluctuations are smoothed over by the three-parameter log-normal fit.[^raw]
- Comparing [Illustris](../entities/illustris.md) to G13 relies on assuming a constant stellar mass retention factor ($f_{\mathrm{ret}} = 0.6$), whereas in [Illustris](../entities/illustris.md) $f_{\mathrm{ret}}$ varies mildly with stellar age ($0.54$–$0.62$, mean $0.57$).[^raw]
- While the four-parameter double power law yields lower fit residuals $D$ than the log-normal, its declining slope becomes unconstrained when data only sample the rising phase of late-forming galaxies, reducing predictive power.[^raw]

## Key Figures

- `fit_000000.pdf` — Representative log-normal SFH fit for a massive, early-forming [Illustris](../entities/illustris.md) galaxy that ceased star formation a few Gyr ago.[^raw]
- `fit_029200.pdf` — Representative log-normal fit for an [Illustris](../entities/illustris.md) satellite experiencing a post-infall burst followed by slow quenching.[^raw]
- `fit_015800.pdf` — Representative log-normal fit for a galaxy with a very broad SFH.[^raw]
- `fit_013087.pdf` — Representative log-normal fit for a rising SFH whose peak time lies in the future ($z < 0$).[^raw]
- `fit_012718.pdf` — Worst-fitted SFH in the [Illustris](../entities/illustris.md) high-mass sample, formed in two early starbursts.[^raw]
- `fit_000309.pdf` — Representative log-normal fit for a "late bloomer" formed in a single intense starburst.[^raw]
- `fit_010020.pdf` — Representative log-normal fit for a galaxy with a major-merger starburst.[^raw]
- `fit_001630.pdf` — Representative log-normal fit for a satellite that experienced a burst upon accretion and then quenched abruptly.[^raw]
- `fit_parameters.pdf` — Distribution of log-normal parameters in $T_0$–$\tau$ space comparing G13 and the [Illustris](../entities/illustris.md) high-mass sample ($M_* > 10^{10}\,M_\odot$).[^raw]
- `correlation_cat_sh_halfmrad_stars_dev.pdf`, `correlation_cat_sh_mbh_dev.pdf`, `correlation_env_5thnn_2_dev.pdf`, `correlation_prop_halo_fit2_zform_1_dev.pdf`, `correlation_prop_halo_mpeak_dev.pdf`, `correlation_prop_halo_z_starve_dev.pdf` — Extracted correlation figures present in the raw directory examining links between SFH parameters and galaxy, black hole, environment, and halo properties.[^raw]

[^raw]: Diemer, Benedikt (2017). "Log-normal Star Formation Histories in Simulated and Observed Galaxies." 2017ApJ...839...26D.
