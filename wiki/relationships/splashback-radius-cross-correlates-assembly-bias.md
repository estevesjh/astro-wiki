---
type: Relationship
title: "Splashback Radius and Halo Assembly Bias"
description: "The splashback radius tracks halo mass accretion rate and connects observational cluster member concentrations to halo assembly bias in large-scale clustering."
tags: ["cluster-cosmology", "splashback-radius", "assembly-bias"]
relation: "cross-correlates"
between: ["concepts/splashback-radius", "concepts/assembly-bias"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:50:48Z }
sources:
  - id: "more-2015"
    resource: "../sources/more-2015.md"
    title: "The Splashback Radius as a Physical Halo Boundary and the Growth of Halo Mass"
    author: "human:more-surhud"
    last_modified: 2015-01-01T00:00:00Z
  - id: "more-2016"
    resource: "../sources/more-2016.md"
    title: "Detection of the Splashback Radius and Halo Assembly Bias of Massive Galaxy Clusters"
    author: "human:more-surhud"
    last_modified: 2016-01-01T00:00:00Z
---

# Splashback Radius and Halo Assembly Bias

## Summary
The [Splashback Radius](../concepts/splashback-radius.md), $R_{\rm sp}$, is a physical dark matter halo boundary defined as the radius where newly accreted matter reaches its first orbital apocenter after turnaround, manifesting as a sharp steepening (caustic) in the outer density profile.[^more-2015] Because $R_{\rm sp}/R_{\rm 200m}$ and the enclosed mass ratio $M_{\rm sp}/M_{\rm 200m}$ depend primarily on the halo mass accretion rate $\Gamma$ (in addition to peak height $\nu_{\rm 200m}$ and redshift $z$), $R_{\rm sp}$ directly reflects a halo's mass assembly history rather than pseudo-evolution of a background reference density.[^more-2015]

This sensitivity to mass accretion history links [Splashback Radius](../concepts/splashback-radius.md) directly to [Halo Assembly Bias](../concepts/assembly-bias.md) in massive galaxy clusters.[^more-2016] When [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters at fixed [Cluster Richness](../concepts/cluster-richness.md) and redshift are split by the median membership-weighted projected separation of member galaxies ($\langle R_{\rm mem}\rangle$) into high-$c_{\rm gal}$ and low-$c_{\rm gal}$ subsamples, the two subsamples exhibit significantly different splashback radii relative to $R_{\rm 200m}$ at matched weak-lensing mass—indicating distinct mass accretion rates—and display a $6.6\sigma$ halo assembly bias signal in cluster–photometric galaxy cross-correlations.[^more-2016]

## Key Differences
Rather than representing competing definitions, [Splashback Radius](../concepts/splashback-radius.md) and [Halo Assembly Bias](../concepts/assembly-bias.md) capture complementary manifestations of halo mass assembly at different spatial scales: $R_{\rm sp}$ probes the internal boundary and recent mass accretion rate $\Gamma$ via the outer density profile steepening, whereas assembly bias measures the dependence of large-scale cluster–galaxy cross-correlations on secondary halo properties at fixed mass.[^more-2015][^more-2016] Combining splashback profile measurements with cluster–photometric galaxy cross-correlations confirms that galaxy-selected cluster subsamples with distinct spatial concentrations trace halos with different accretion rates and clustering amplitudes.[^more-2016]

## Evidence
- **Dependence of $R_{\rm sp}$ on accretion rate in simulations:** Calibration on the Diemer & Kravtsov (2014) $\Lambda$CDM simulation suite shows that $R_{\rm sp}$ spans $\approx 0.8\text{--}1\,R_{\rm 200m}$ for rapidly accreting halos and extends to $\approx 1.5\text{--}1.6\,R_{\rm 200m}$ (up to $\approx 2\,R_{\rm 200c}$) for slowly accreting halos, with illustrative cluster-sized halos at $\Gamma = 2.7$ and $\Gamma = 0.8$ reaching logarithmic density slopes of $-7$ near $R_{\rm sp}$.[^more-2015]
- **Divergent $R_{\rm sp}$ across concentration-split cluster subsamples:** Across 8,648 [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) v5.10 clusters ($20 < \lambda < 100$, $0.1 \le z_\lambda \le 0.33$), splitting by $\langle R_{\rm mem}\rangle$ into 4,413 high-$c_{\rm gal}$ and 4,235 low-$c_{\rm gal}$ clusters yields significantly different splashback radii for photometric galaxies with $M_i - 5\log h < -19.43$: $R_{\rm sp}^{\rm 2d} = 0.778_{-0.014}^{+0.015}\,h^{-1}\text{Mpc}$ and $R_{\rm sp}^{\rm 3d} = 0.971_{-0.021}^{+0.025}\,h^{-1}\text{Mpc}$ ($\chi^2/\text{dof} = 6.0/8$) for high-$c_{\rm gal}$, versus $R_{\rm sp}^{\rm 2d} = 1.153_{-0.021}^{+0.029}\,h^{-1}\text{Mpc}$ and $R_{\rm sp}^{\rm 3d} = 1.378_{-0.026}^{+0.026}\,h^{-1}\text{Mpc}$ ($\chi^2/\text{dof} = 13.2/8$) for low-$c_{\rm gal}$ (assuming flat $\Lambda$CDM with $\Omega_{\rm m} = 0.27$ and $h = 0.7$).[^more-2016]
- **Joint detection of assembly bias:** Cluster–photometric galaxy cross-correlations between the low- and high-$c_{\rm gal}$ subsamples yield a $6.6\sigma$ detection of [Halo Assembly Bias](../concepts/assembly-bias.md), expanding on Miyatake et al. (2016).[^more-2016]
- **Tension with $N$-body expectations:** The observed splashback radii are smaller and the measured assembly bias amplitude is stronger than $\Lambda$CDM $N$-body predictions from **MultiDark Planck II** (`entities/multidark-planck-ii`, candidate).[^more-2016]

## Tradeoffs / Physical Mechanism
- **Accretion rate as the shared physical link:** Faster mass accretion deepens the halo potential more rapidly, drawing the first orbital apocenter inward and producing a smaller $R_{\rm sp}/R_{\rm 200m}$ than in slowly accreting halos.[^more-2015][^more-2016]
- **Diagnostic power beyond spherical overdensity definitions:** Standard spherical overdensity radii $R_\Delta$ suffer from pseudo-evolution as the mean ($\rho_{\rm m}$) or critical ($\rho_{\rm c}$) reference density declines with cosmic time, whereas $R_{\rm sp}$ and the inner mass $M_{\rm 4r_s}$ separate quiescent interiors from continued outer accretion.[^more-2015]
- **Observational proxy sensitivity:** Splitting clusters by member separation $\langle R_{\rm mem}\rangle$ at matched weak-lensing mass successfully isolates subsamples with distinct $R_{\rm sp}/R_{\rm 200m}$ and clustering bias, though the quantitative mismatch with **MultiDark Planck II** (`entities/multidark-planck-ii`, candidate) indicates either stronger-than-expected assembly bias or observational/modeling systematics in connecting $\langle R_{\rm mem}\rangle$, $R_{\rm sp}$, and accretion rate.[^more-2016]

## Related
- [Splashback Radius](../concepts/splashback-radius.md) — Physical halo boundary set by the first orbital apocenter and sensitive to mass accretion rate $\Gamma$.
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Dependence of large-scale halo clustering on accretion history and secondary properties at fixed halo mass.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used to select and bin the [SDSS](../entities/sdss.md) [redMaPPer](../entities/redmapper.md) sample before splitting by $\langle R_{\rm mem}\rangle$.

## Source History
- [more-2015](../sources/more-2015.md) — Motivated $R_{\rm sp}$ as a physical halo boundary and calibrated $R_{\rm sp}/R_{\rm 200m}$ and $M_{\rm sp}/M_{\rm 200m}$ against mass accretion rate $\Gamma$, $\nu_{\rm 200m}$, and $z$.
- [more-2016](../sources/more-2016.md) — Detected $R_{\rm sp}$ in [SDSS](../entities/sdss.md) [redMaPPer](../entities/redmapper.md) clusters split by $\langle R_{\rm mem}\rangle$ and established a $6.6\sigma$ [Halo Assembly Bias](../concepts/assembly-bias.md) signal via cluster–galaxy cross-correlations.

[^more-2015]: The Splashback Radius as a Physical Halo Boundary and the Growth of Halo Mass. More, Surhud. 2015.
[^more-2016]: Detection of the Splashback Radius and Halo Assembly Bias of Massive Galaxy Clusters. More, Surhud. 2016.
