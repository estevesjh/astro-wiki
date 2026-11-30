---
type: Relationship
title: "Observed Baryonic Feedback in Tension with FLAMINGO"
description: "Multi-wavelength observations of baryonic feedback exhibit sharp, probe-dependent tensions with FLAMINGO hydrodynamical simulations: stacked kSZ and eROSITA analyses reject fiducial FLAMINGO in favor of the extreme f_gas-8σ variant, whereas local X-ray group samples reject f_gas-8σ and prefer fiducial to moderately stronger feedback."
tags: ["relationship", "tensions-with"]
relation: "tensions-with"
between: ["concepts/baryonic-feedback", "entities/flamingo"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:32:21Z }
sources:
  - id: "khalil-2026"
    resource: "../sources/khalil-2026.md"
    title: "eROSITA cosmology with galaxy groups: Hot gas budget out to the virial radius"
    author: "human:khalil-h"
    last_modified: 2026-01-01T00:00:00Z
  - id: "kovac-2025"
    resource: "../sources/kovac-2025.md"
    title: "Baryonification II: constraining feedback with X-ray and kinematic Sunyaev-Zel'dovich observations"
    author: "human:kovac-michael"
    last_modified: 2025-01-01T00:00:00Z
  - id: "seppi-2026a"
    resource: "../sources/seppi-2026a.md"
    title: "Bound or blown: The fate of hot gas in galaxy groups"
    author: "human:seppi-r"
    last_modified: 2026-01-01T00:00:00Z
  - id: "siegel-2026a"
    resource: "../sources/siegel-2026a.md"
    title: "Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters"
    author: "human:siegel-jared-c"
    last_modified: 2026-01-01T00:00:00Z
---

# Observed Baryonic Feedback in Tension with FLAMINGO

## Summary

Observational constraints on [Baryonic Feedback](../concepts/baryonic-feedback.md) in galaxy groups and clusters reveal a two-sided tension with the [FLAMINGO](../entities/flamingo.md) cosmological hydrodynamical simulation suite.[^khalil-2026][^seppi-2026a][^siegel-2026a][^kovac-2025] On one side, joint analyses of [ACT](../entities/act.md) kinetic [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) (kSZ) profiles, [eROSITA](../entities/erosita.md) eRASS1 X-ray gas fractions, and [DES](../entities/des.md)/[KiDS](../entities/kids.md)/[HSC](../entities/hsc.md) [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) (GGL) find that the fiducial $1\,\mathrm{Gpc}^3$ FLAMINGO run retains too much hot gas, favoring instead the strongest-feedback FLAMINGO $\mathrm{f_{gas}}-8\sigma$ variant.[^siegel-2026a][^kovac-2025]

On the other side, targeted X-ray studies of local galaxy groups find the opposite disagreement with the extreme-feedback FLAMINGO runs.[^khalil-2026][^seppi-2026a] End-to-end forward-modelled [XMM-Newton](../entities/xmm-newton.md) observations of the **X-GAP** (`entities/x-gap`, candidate) sample rule out FLAMINGO $\mathrm{f_{gas}}-8\sigma$ at $>4\sigma$ while preferring a moderately enhanced $\mathrm{f_{gas}}-2\sigma$ model, and an unstacked sample of 25 low-redshift eRASS1-2MRS groups rejects strong-feedback FLAMINGO variants at $2.5\sigma$–$8.6\sigma$ while remaining consistent with fiducial FLAMINGO and [BAHAMAS](../entities/bahamas.md).[^khalil-2026][^seppi-2026a]

## Key Differences

Rather than a single uniform offset, the discrepancy between observational probes and FLAMINGO separates cleanly by feedback calibration tier and observational methodology:

- **Fiducial FLAMINGO vs. kSZ + eRASS1:** Fiducial FLAMINGO was calibrated to pre-eROSITA X-ray gas fractions without full selection-effect corrections, predicting gas fractions $2\times$ higher than eROSITA eRASS1 and disagreeing with combined [SDSS](../entities/sdss.md)+ACT and [DESI](../entities/desi.md)+ACT kSZ profiles at $>8\sigma$.[^siegel-2026a] By contrast, fiducial FLAMINGO reproduces the unstacked $0.01 < z < 0.025$ 2MRS-eRASS1 group gas fractions and scaling relations out to $R_{\mathrm{200c}}$.[^khalil-2026]
- **Extreme $\mathrm{f_{gas}}-8\sigma$ FLAMINGO vs. local X-ray groups:** The $\mathrm{f_{gas}}-8\sigma$ FLAMINGO prescription matches the large-scale gas expulsion beyond several $R_{500}$ inferred from joint kSZ, eRASS1, and GGL data across $M_{500} = 10^{13\text{--}14}\,M_\odot$ and $0 < z < 1$, as well as the matter power spectrum suppression inferred from component-wise baryonification fits to ACT kSZ + eROSITA.[^siegel-2026a][^kovac-2025] However, $\mathrm{f_{gas}}-8\sigma$ is excluded at $4.4\sigma$ by X-GAP forward-modelled group scaling relations ($3.8\%$ simulated gas fraction vs. $6.1\%$ in the best-fitting $\mathrm{f_{gas}}-2\sigma$ model) and at $2.5\sigma$–$8.0\sigma$ overall (up to $8.6\sigma$ in $L_{\mathrm{X,500}}-M_{\mathrm{500c}}$) by unstacked 2MRS-eRASS1 groups.[^khalil-2026][^seppi-2026a]

## Evidence

- **Joint kSZ, eROSITA eRASS1, and weak lensing ($>8\sigma$ tension with fiducial FLAMINGO):** Combining DESI+ACT and SDSS+ACT kSZ profiles with eRASS1 X-ray gas fractions and DES/KiDS/HSC GGL mass and satellite-fraction calibrations across $M_{500} = 10^{13\text{--}14}\,M_\odot$ and $0 < z < 1$ yields eRASS1 gas fractions $2\times$ lower than fiducial FLAMINGO and a $>8\sigma$ discrepancy with fiducial FLAMINGO kSZ profiles, while matching the $\mathrm{f_{gas}}-8\sigma$ variant.[^siegel-2026a]
- **ACT kSZ + eROSITA baryonification (alignment with $\mathrm{f_{gas}}-8\sigma$):** Jointly fitting ACT kSZ and eROSITA X-ray gas fractions with an empirical baryonification model yields mutually consistent constraints favoring strong feedback, predicting $>1\%$ matter power spectrum suppression at $k > 0.3\;h/\mathrm{Mpc}$ and up to $25\%$ at $k = 5\;h/\mathrm{Mpc}$, matching FLAMINGO $\mathrm{f_{gas}}-8\sigma$, whereas pre-eROSITA X-ray gas fractions prefer weaker feedback and clash with the kSZ signal.[^kovac-2025]
- **X-GAP 49-group forward-modelled comparison ($4.4\sigma$ exclusion of $\mathrm{f_{gas}}-8\sigma$):** Combining $L$--$T$ and $M_{\rm gas}$--$T$ scaling-relation normalisations, mean temperature, mean galaxy velocity dispersion, and group counts via a Gaussian copula against end-to-end [RASS](../entities/rass.md)/SDSS-selected and XMM-Newton mock-observed FLAMINGO L1\_m9 runs favors $\mathrm{f_{gas}}-2\sigma$ ($0.8\sigma$ combined tension; $6.1\%$ gas fraction) and excludes $\mathrm{f_{gas}}-8\sigma$ ($3.8\%$ gas fraction) at $4.4\sigma$.[^seppi-2026a]
- **Unstacked 2MRS-eRASS1 groups ($2.5\sigma$–$8.6\sigma$ tension with strong-feedback FLAMINGO):** Individual-system X-ray measurements out to $R_{\mathrm{200c}}$ for 25 optically selected groups ($M_{\mathrm{500c}} > 2 \times 10^{13}\ M_{\odot}$, $0.01 < z < 0.025$) find flat inner surface brightness profiles ($\beta = 0.38 \pm 0.04$ in $[0.15-1] R_{\mathrm{500c}}$) steepening beyond $R_{\mathrm{500c}}$ ($\beta = 0.76 \pm 0.19$) and sub-cosmic gas fractions consistent with fiducial FLAMINGO and BAHAMAS, while rejecting strong-feedback FLAMINGO variants at $2.5\sigma$–$8.0\sigma$ overall and up to $8.6\sigma$ in $L_{\mathrm{X,500}}-M_{\mathrm{500c}}$.[^khalil-2026]

## Tradeoffs / Physical Mechanism

- **AGN outburst energetics and radial gas expulsion:** In FLAMINGO, stronger-feedback variants achieve enhanced gas depletion beyond several $R_{500}$ through more powerful, less frequent AGN outbursts, driving stronger matter power spectrum suppression ($\sim 10\%$ at $k = 1\,h\,\mathrm{Mpc}^{-1}$ in $\mathrm{f_{gas}}-8\sigma$ vs. $\sim 2\%$ in typical hydrodynamical runs, and $10\%$–$15\%$ vs. up to $25\%$ at $k = 5\,h\,\mathrm{Mpc}^{-1}$ across unstacked X-ray vs. kSZ+eROSITA fits).[^khalil-2026][^siegel-2026a][^kovac-2025]
- **Selection effects, X-ray priors, and mass/radial regimes:** Pre-eROSITA X-ray compilations used to calibrate fiducial FLAMINGO lacked full selection-effect corrections and prefer weaker feedback than eRASS1 and kSZ.[^siegel-2026a][^kovac-2025] Meanwhile, kSZ probes gas out to several $R_{500}$ around lower-mass groups where suppression is stronger, whereas unstacked eROSITA and forward-modelled XMM-Newton analyses probe inner/virial X-ray scaling relations in selected local groups—where local cosmic variance also induces $>20\%$ fluctuations in group counts across $\sim 0.07\ \mathrm{Gpc}^3$, making scaling-relation normalisations far stronger discriminators than counts alone.[^khalil-2026][^seppi-2026a][^siegel-2026a][^kovac-2025]

## Related

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — physical process governing gas expulsion and small-scale matter power suppression
- [FLAMINGO](../entities/flamingo.md) — hydrodynamical simulation suite spanning fiducial, $\mathrm{f_{gas}}-2\sigma$, and $\mathrm{f_{gas}}-8\sigma$ feedback calibrations
- [Baryonic Feedback Biases Cosmic Shear](../relationships/baryonic-feedback-biases-cosmic-shear.md) — downstream cosmological impact of uncertain small-scale $P(k)$ suppression
- [eROSITA](../entities/erosita.md) — X-ray survey providing both stacked eRASS1 gas fractions and unstacked 2MRS-eRASS1 group measurements
- [ACT](../entities/act.md) — CMB survey delivering kSZ profiles used in joint DESI/SDSS feedback constraints
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory underlying the forward-modelled **X-GAP** (`entities/x-gap`, candidate) comparison
- [BAHAMAS](../entities/bahamas.md) — predecessor hydrodynamical suite consistent with unstacked 2MRS-eRASS1 group gas budgets

## Source History

- [siegel-2026a](../sources/siegel-2026a.md) — demonstrated $>8\sigma$ tension between DESI/SDSS+ACT kSZ, eRASS1 gas fractions, and DES/KiDS/HSC GGL vs. fiducial FLAMINGO, favoring $\mathrm{f_{gas}}-8\sigma$
- [seppi-2026a](../sources/seppi-2026a.md) — forward-modelled 49 X-GAP groups in FLAMINGO, favoring $\mathrm{f_{gas}}-2\sigma$ ($0.8\sigma$ tension) and excluding $\mathrm{f_{gas}}-8\sigma$ at $4.4\sigma$
- [khalil-2026](../sources/khalil-2026.md) — measured unstacked 2MRS-eRASS1 gas fractions out to $R_{\mathrm{200c}}$, finding $2.5\sigma$–$8.6\sigma$ tension with strong-feedback FLAMINGO variants and agreement with fiducial FLAMINGO
- [kovac-2025](../sources/kovac-2025.md) — jointly fit ACT kSZ and eROSITA gas fractions with baryonification, finding strong-feedback suppression matching FLAMINGO $\mathrm{f_{gas}}-8\sigma$ in contrast to pre-eROSITA X-ray compilations

[^khalil-2026]: eROSITA cosmology with galaxy groups: Hot gas budget out to the virial radius. human:khalil-h. 2026.
[^kovac-2025]: Baryonification II: constraining feedback with X-ray and kinematic Sunyaev-Zel'dovich observations. human:kovac-michael. 2025.
[^seppi-2026a]: Bound or blown: The fate of hot gas in galaxy groups. human:seppi-r. 2026.
[^siegel-2026a]: Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters. human:siegel-jared-c. 2026.
