---
type: Source
title: "The effects of gas on morphological transformation in mergers: implications for bulge and disc demographics"
description: "Incorporating gas-fraction-dependent suppression of merger-induced bulge formation into semi-empirical and semi-analytic cosmological models resolves the overproduction of bulges in low-mass galaxies and reproduces the observed morphology-mass relation."
tags: ["galaxy-formation", "galaxy-mergers", "bulge-disk-demographics"]
aliases: ["2009MNRAS.397..802H", "0901.4111"]
bibcode: "2009MNRAS.397..802H"
arxiv: "0901.4111"
doi: "10.1111/j.1365-2966.2009.14983.x"
year: 2009
first_author: "Hopkins, Philip F."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:18Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009MNRAS.397..802H"
sources:
  - id: "raw"
    resource: "../../raw/2009MNRAS.397..802H"
    title: "The effects of gas on morphological transformation in mergers: implications for bulge and disc demographics"
    author: "human:hopkins"
    last_modified: "2009-01-01T00:00:00Z"
---

# Hopkins (2009): The effects of gas on morphological transformation in mergers: implications for bulge and disc demographics

## Summary
In hierarchical $\Lambda$CDM structure formation, galaxy mergers are ubiquitous, and models that treat mergers as scale-free, dissipationless events consistently overproduce stellar bulges in low- and intermediate-mass galaxies.[^raw] Even when tuned to match observed merger rates, gas-fraction-independent prescriptions fail to reproduce the strong observed morphology-mass relation because purely gravitational $N$-body interactions are self-similar across mass scales.[^raw]

To evaluate the cosmological impact of gas physics in mergers, this work embeds the simulation-calibrated, gas-fraction-dependent bulge formation model of Hopkins et al. (2009) into both an empirical halo-occupation model and a full semi-analytic galaxy formation model (Somerville et al. 2008).[^raw] Because collisional gas cannot violently relax and must lose angular momentum primarily via internal torques from non-axisymmetric stellar distortions in the same disk, angular momentum loss and starburst bulge formation are suppressed by a factor $\sim (1 - f_{\rm gas})$ in gas-rich mergers.[^raw]

Because observed low-mass galaxies ($M_{\ast} < 10^{10}\,M_{\odot}$) are gas-rich ($f_{\rm gas} \gtrsim 0.5$), accounting for gas breaks the self-similarity of dark matter halo merger histories and suppresses bulge growth in low-mass systems, yielding $B/T \sim 0.1$ at $M_{\ast} < 10^{10}\,M_{\odot}$ and an abundance of bulgeless disks consistent with observations.[^raw] At higher redshifts ($z > 2$--$3$), where even $\sim L_{\ast}$ galaxies have $f_{\rm gas} \gtrsim 0.5$, this suppression propagates to higher masses and predicts less bulge-dominated galaxies at early times.[^raw]

## Key Claims & Measurements
- Ignoring gas-fraction effects in mergers overpredicts bulge-to-total stellar mass ratios in low- and intermediate-mass galaxies, yielding $B/T \sim 0.5$ at $M_{\ast} < 10^{10}\,M_{\odot}$ with almost no bulgeless systems.[^raw]
- Including gas-fraction-dependent suppression of bulge formation yields $B/T \sim 0.1$ at $M_{\ast} < 10^{10}\,M_{\odot}$ and produces a population of bulgeless or low-$B/T$ ($B/T \lesssim 0.1$--$0.2$) disks in good agreement with local observations.[^raw]
- Observations indicate $\sim 5$--$10\%$ of low- and intermediate-mass galaxies ($M_{\ast} \lesssim 10^{10}\,M_{\odot}$ at $z \sim 0.2$--$1.2$) are in mergers or close pairs, while observed merger fractions increase by only a factor $\sim 2$ from $M_{\ast} \sim 10^{9}$ to $10^{11}\,M_{\odot}$, far weaker than the order-of-magnitude change in the bulge-dominated fraction over the same mass range.[^raw]
- Local low-mass disks exhibit high cold gas fractions ($f_{\rm gas} \gtrsim 0.5$ at $M_{\ast} < 10^{10}\,M_{\odot}$), and at $z > 2$--$3$ even $\sim L_{\ast}$ galaxies reach $f_{\rm gas} \gtrsim 0.5$.[^raw]
- The dissipational (starburst) mass fraction of merger-built bulges scales as $\sim f_{\rm gas} / (1 + f_{\rm gas})$ rather than $\sim f_{\rm gas}$, naturally asymptoting to the observed $\sim 0.3$--$0.4$ maximum dissipational fraction at low masses for $f_{\rm gas} \sim 0.5$--$0.9$.[^raw]
- Suppressing bulge formation only at $z > 2$ in a gas-fraction-independent threshold model (e.g., Khochfar & Silk) fails to match observed $B/T$ distributions at $M_{\ast} > 10^{10}\,M_{\odot}$ because late-time ($z < 2$) mergers still overproduce bulges.[^raw]
- A test that destroys disk mass at the dissipationless rate while adding only the gas-fraction-dependent mass to the bulge produces results almost unchanged from the full gas-fraction-dependent model, demonstrating that the discrepancy in traditional models arises from excessive bulge formation rather than insufficient early disk survival.[^raw]

## Key Equations & Formalism
- **Cold baryonic disk gas fraction**:
  $$f_{\rm gas} \equiv \frac{m_{\rm HI} + m_{\rm H_2}}{m_{\rm HI} + m_{\rm H_2} + m_{\ast}}$$
  where $m_{\rm HI}$, $m_{\rm H_2}$, and $m_{\ast}$ are the atomic gas, molecular gas, and stellar masses in the galaxy disk, respectively.[^raw]
- **Merger-induced stellar relaxation and gas angular-momentum loss**:
  $$f_{\rm relax,\ast} \sim \mu, \qquad f_{\rm loss,gas} \sim (1 - f_{\rm gas})\,\mu$$
  where $\mu$ is the merger mass ratio (tracked above a minimum $\mu \sim 0.01$), $f_{\rm relax,\ast}$ is the fraction of the primary stellar disk violently relaxed into the bulge, and $f_{\rm loss,gas}$ is the fraction of disk gas that loses angular momentum to internal stellar torques and fuels a nuclear starburst.[^raw]
- **Dissipational mass fraction in merger-built bulges**:
  $$f_{\rm diss} \sim \frac{f_{\rm gas}}{1 + f_{\rm gas}}$$
  where $f_{\rm diss}$ is the mass fraction of the resulting spheroid formed in the central dissipational starburst.[^raw]
- **Adopted flat $\Lambda$CDM cosmology**:
  $$\Omega_{\rm M} = 0.3, \quad \Omega_{\Lambda} = 0.7, \quad H_0 = 70\,{\rm km\,s^{-1}\,Mpc^{-1}}$$
  where $\Omega_{\rm M}$ and $\Omega_{\Lambda}$ are the present-day matter and dark energy density parameters and $H_0$ is the Hubble constant.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\ast}$ | Galaxy stellar mass | $M_{\odot}$ |
| $M_{\rm halo}$ | Dark matter halo mass | $M_{\odot}$ |
| $B/T$ | Bulge-to-total stellar mass ratio | dimensionless |
| $B/D$ | Bulge-to-disk ratio | dimensionless |
| $f_{\rm gas}$ | Cold baryonic disk gas fraction, $(m_{\rm HI}+m_{\rm H_2})/(m_{\rm HI}+m_{\rm H_2}+m_{\ast})$ | dimensionless |
| $m_{\rm HI}$ | Atomic hydrogen gas mass in disk | $M_{\odot}$ |
| $m_{\rm H_2}$ | Molecular hydrogen gas mass in disk | $M_{\odot}$ |
| $m_{\ast}$ | Stellar mass in disk | $M_{\odot}$ |
| $\mu$ | Merger mass ratio (tracked for $\mu \gtrsim 0.01$; major threshold $\mu > 0.3$) | dimensionless |
| $L_{\ast}$ | Characteristic galaxy luminosity scale | luminosity |
| $\Omega_{\rm M}$ | Present-day matter density parameter ($0.3$) | dimensionless |
| $\Omega_{\Lambda}$ | Present-day dark energy density parameter ($0.7$) | dimensionless |
| $H_0$ | Hubble constant ($70\,{\rm km\,s^{-1}\,Mpc^{-1}}$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used
- **Somerville et al. (2008) Semi-Analytic Model** (`entities/somerville-2008-sam`, candidate) — Used as an independent first-principles semi-analytic galaxy formation framework with cold/hot accretion modes, supernova feedback, and AGN feedback to test the gas-fraction-dependent merger prescription.[^raw]
- **Fakhouri & Ma Merger Trees** (`entities/fakhouri-ma-merger-trees`, candidate) — Monte Carlo cosmological halo merger and growth trees used to evolve the semi-empirical galaxy population.[^raw]
- [SDSS](../entities/sdss.md) — Observational constraints on galaxy gas fractions and stellar population properties referenced in calibrating the semi-empirical background population.[^raw]
- [2MASS](../entities/2mass.md) — Observational merger mass-function constraints referenced for the weak mass dependence of galaxy merger rates.[^raw]
- [WMAP](../entities/wmap.md) — WMAP5 cosmological parameter constraints ($\Omega_{\rm M}=0.3$, $\Omega_{\Lambda}=0.7$, $H_0=70\,{\rm km\,s^{-1}\,Mpc^{-1}}$) cited for consistency.[^raw]

## Entities Mentioned
- [SDSS](../entities/sdss.md) — Source of empirical gas-fraction constraints in the local Universe.[^raw]
- [2MASS](../entities/2mass.md) — Source of local merger mass-function measurements.[^raw]
- [WMAP](../entities/wmap.md) — Benchmark for the adopted flat $\Lambda$CDM cosmological parameters.[^raw]
- **GOODS** (`entities/goods`, candidate) — Deep survey providing resolved stellar population constraints in bulges and disks.[^raw]
- **SAURON** (`entities/sauron`, candidate) — Integral-field spectroscopic survey providing stellar population gradient constraints in spheroids.[^raw]

## Concepts Covered
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Used to construct the semi-empirical model by populating dark matter halos on empirical $M_{\rm gal}(M_{\rm halo})$ and $f_{\rm gas}(M_{\rm gal})$ relations.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Explains the observed galaxy morphology-mass relation and $B/T$ distribution via gas-fraction-dependent suppression of merger-induced bulge formation.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Reproduced by construction in the semi-empirical halo-occupation model.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Supernova and AGN feedback set initial disk gas fractions and sizes over cosmological timescales prior to mergers.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Active/passive galaxy fractions and star formation efficiency govern gas retention and subsequent bulge-to-disk evolution.[^raw]

## Limitations & Caveats
- The semi-empirical model forces galaxies to follow observed $M_{\rm gal}(M_{\rm halo})$ and $f_{\rm gas}(M_{\rm gal})$ relations at all times without deriving cooling, star formation, or feedback from first principles, creating model degeneracies (though results depend only on reproducing the gas-fraction distribution).[^raw]
- Relative disk inclinations during mergers are drawn randomly from an isotropic distribution, though moderate inclination bias is reported to make no difference.[^raw]
- Observed $B/T$ ratios from Weinzirl et al. are measured in the $H$-band rather than stellar mass; semi-analytic modeling indicates $H$-band $B/T$ is slightly smaller than stellar mass $B/T$ due to lower mass-to-light ratios in younger stellar disks.[^raw]
- Mergers are tracked only above a minimum mass ratio $\mu \sim 0.01$, though the results are reported to be insensitive to this cutoff as long as it is small.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Hopkins, Philip F. (2009). "The effects of gas on morphological transformation in mergers: implications for bulge and disc demographics." 2009MNRAS.397..802H.
