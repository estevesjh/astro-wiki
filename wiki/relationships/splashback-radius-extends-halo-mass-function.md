---
type: Relationship
title: "Splashback Boundary Extends the Halo Mass Function"
description: "Replacing conventional spherical overdensity radii with the dynamical splashback boundary yields a more universal halo mass function and reclassifies backsplash halos as subhalos."
tags: ["relationship", "extends"]
relation: "extends"
between: ["concepts/splashback-radius", "concepts/halo-mass-function"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:32:21Z }
sources:
  - id: "diemer-2020a"
    resource: "../sources/diemer-2020a.md"
    title: "Universal at Last? The Splashback Mass Function of Dark Matter Halos"
    author: "human:diemer-benedikt"
    last_modified: 2020-01-01T00:00:00Z
  - id: "diemer-2020b"
    resource: "../sources/diemer-2020b.md"
    title: "The Splashback Radius of Halos from Particle Dynamics. III. Halo Catalogs, Merger Trees, and Host-Subhalo Relations"
    author: "human:diemer-benedikt"
    last_modified: 2020-01-01T00:00:00Z
  - id: "diemer-2021"
    resource: "../sources/diemer-2021.md"
    title: "Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary"
    author: "human:diemer-benedikt"
    last_modified: 2021-01-01T00:00:00Z
  - id: "shin-2023"
    resource: "../sources/shin-2023.md"
    title: "What sets the splashback radius of dark matter haloes: accretion history or other properties?"
    author: "human:shin-tae-hyeon"
    last_modified: 2023-01-01T00:00:00Z
  - id: "xhakaj-2020"
    resource: "../sources/xhakaj-2020.md"
    title: "How accurately can we detect the splashback radius of dark matter haloes and its correlation with accretion rate?"
    author: "human:xhakaj-enia"
    last_modified: 2020-01-01T00:00:00Z
---

# Splashback Boundary Extends the Halo Mass Function

## Summary

The [Splashback Radius](../concepts/splashback-radius.md) ($R_{\rm sp}$) extends the [Halo Mass Function](../concepts/halo-mass-function.md) by replacing arbitrary spherical overdensity (SO) boundaries ($R_{\rm 500c}$, $R_{\rm 200c}$, $R_{\rm vir}$, $R_{\rm 200m}$) with a physically motivated dynamical halo boundary traced by the first orbital apocenters of infalling particles and subhalos.[^diemer-2020a][^diemer-2020b] Conventional SO mass definitions suffer from pseudo-evolution, evolve due to [Dark Energy](../concepts/dark-energy.md) at low redshift, and omit orbiting backsplash ("flyby") halos outside $R_{\rm vir}$, introducing substantial non-universality into the multiplicity function $f(\nu)$ and ambiguity into host–subhalo separation.[^diemer-2020a][^diemer-2020b][^diemer-2021]

Evaluating splashback masses $M_{\rm sp}$ across particle-tracking catalogs constructed with [SPARTA](../entities/sparta.md) and **MORIA** (`entities/moria`, candidate) demonstrates that high-percentile splashback mass functions—such as those defined at $R_{\rm sp,90\%}$—are universal to better than $10\%$ at $z \lesssim 2$ in $\Lambda$CDM and remain universal to $40\%$–$60\%$ across self-similar cosmologies where SO mass functions diverge by $180\%$–$450\%$.[^diemer-2020a][^diemer-2020b] Extending host–subhalo classification to $R_{\rm sp}$ simultaneously absorbs the vast majority of flyby halos into the subhalo population, increasing the low-mass subhalo fraction by $50\%$–$100\%$ relative to $R_{\rm vir}$.[^diemer-2021]

## Key Differences

Extending the [Halo Mass Function](../concepts/halo-mass-function.md) from SO definitions to the [Splashback Radius](../concepts/splashback-radius.md) alters mass universality, redshift scaling, and host–subhalo accounting:

- **Boundary criterion and pseudo-evolution:** SO masses ($M_{200\mathrm{c}}$, $M_{500\mathrm{c}}$, $M_{\rm vir}$, $M_{200\mathrm{m}}$) depend on redshift-dependent background or critical reference densities that drive pseudo-evolution and low-redshift [Dark Energy](../concepts/dark-energy.md) evolution, whereas $M_{\rm sp}$ encloses particles within their dynamical first-apocenter boundary ($R_{\rm sp,mn}$, $R_{\rm sp,50\%}$, $R_{\rm sp,75\%}$, $R_{\rm sp,90\%}$).[^diemer-2020a][^diemer-2020b]
- **Multiplicity function universality:** In $\Lambda$CDM, $M_{200\mathrm{c}}$ and $M_{500\mathrm{c}}$ are non-universal at all masses, $M_{\rm vir}$ exceeds $50\%$ non-universality at high peak height $\nu$, and $M_{200\mathrm{m}}$ exhibits $\sim 20\%$ deviations; by contrast, $M_{\rm sp}$ (especially using $R_{\rm sp,90\%}$) achieves $<10\%$ universality at $z \lesssim 2$, while still showing $\sim 40\%$ non-universality at the highest masses and redshifts.[^diemer-2020a]
- **Self-similar power-spectrum scaling:** Across two $\Lambda$CDM models and four self-similar Einstein–de Sitter power-law spectra ($n = -1.0, -1.5, -2.0, -2.5$), SO mass functions diverge by $180\%$–$450\%$, whereas splashback mass functions stay universal within $40\%$–$60\%$.[^diemer-2020a]
- **Host vs. subhalo census:** Relative to $R_{\rm vir}$, shrinking the boundary to $R_{\rm 500c}$ cuts subhalo abundance by up to $60\%$, whereas expanding to $R_{\rm sp}$ increases the subhalo fraction $f_{\rm sub}$ by $50\%$–$100\%$ at low masses and monotonically lowers the flyby fraction $f_{\rm fb}$.[^diemer-2021]

## Evidence

- **Universality in the Erebos suite:** Across $14$ $N$-body simulations in **Erebos** (`entities/erebos`, candidate) spanning [WMAP](../entities/wmap.md) $\Lambda$CDM, [Planck](../entities/planck.md) $\Lambda$CDM, and four self-similar cosmologies ($n = -1.0, -1.5, -2.0, -2.5$), [SPARTA](../entities/sparta.md)-measured splashback mass functions yield a four-parameter universal fitting function for $f(\nu)$ with $<10\%$ deviations at $z \lesssim 2$ in $\Lambda$CDM and $40\%$–$60\%$ spread across all six cosmologies (versus $180\%$–$450\%$ for SO definitions).[^diemer-2020a]
- **Boundary-consistent catalogs and merger trees:** Combining [SPARTA](../entities/sparta.md) with [Rockstar](../entities/rockstar.md), [Consistent-Trees](../entities/consistent-trees.md), and **MORIA** (`entities/moria`, candidate) across the $14$ **Erebos** (`entities/erebos`, candidate) $1024^3$-particle runs provides all-particle and bound-only SO masses, four apocenter-percentile splashback definitions, tracer subhalo masses ($M_{\rm \Delta,tcr}$), and separate host–subhalo relations for each boundary definition.[^diemer-2020b]
- **Reclassification of flyby halos:** Measuring $f_{\rm sub}$ and $f_{\rm fb}$ across SO and splashback boundaries in **Erebos** (`entities/erebos`, candidate) demonstrates that infalling subhalos begin losing mass around $2\,R_{\rm vir}$ and that most flyby halos orbiting outside $R_{\rm vir}$ are backsplash satellites recovered as subhalos within $R_{\rm sp}$, yielding a $f_{\rm sub}$ fitting function accurate to $20\%$ across mass, redshift, and cosmology as a function of peak height $\nu$ and the linear power-spectrum slope.[^diemer-2021]
- **Dynamical driver of boundary extent:** Tracking $R_{\rm sp,75\%}/R_{\rm 200m}$ across $45$ snapshots ($z = 4.0$ to $0.13$) in nine **Erebos** (`entities/erebos`, candidate) boxes confirms that the normalized splashback boundary strongly anti-correlates with the mass accretion rate over the past crossing time ($\Gamma_{\rm 200m,Tdyn}$), with weaker secondary dependencies on mass, formation time, ellipticity, tidal forces, and $T/|U|$.[^shin-2023]
- **Observational traceability in profiles:** In $\sim 25{,}000$ [Rockstar](../entities/rockstar.md) host haloes ($z = 0.36$, $10^{13.8} < M_{\rm 200m} < 10^{14.1}~\mathrm{M}_\odot/h$) from **MultiDark Planck 2 (MDPL2)** (`entities/mdpl2`, candidate) compared against [SPARTA](../entities/sparta.md) trajectories in **L500-Planck** (`entities/l500-planck`, candidate), the steepest slope of the 3D matter density profile shifts from $R^{75}_{\rm SPARTA}$ ($\Gamma_{\rm dyn} > 2.5$) to $R^{87}_{\rm SPARTA}$ ($\Gamma_{\rm dyn} < 2.5$) due to a second caustic, whereas DESI Y1-like subhalo profiles consistently trace $R^{63}_{\rm SPARTA}$.[^xhakaj-2020]

## Tradeoffs / Physical Mechanism

- **Dynamical decoupling from background expansion:** Because $R_{\rm sp}$ is governed by particle orbital mechanics and mass accretion over the past crossing time ($t_{\rm dyn,200m}$) rather than an arbitrary overdensity threshold relative to $\rho_{\rm c}(z)$ or $\rho_{\rm m}(z)$, $M_{\rm sp}$ removes artificial pseudo-evolution and dark-energy-induced boundary drift in the [Halo Mass Function](../concepts/halo-mass-function.md).[^diemer-2020a][^diemer-2020b][^shin-2023]
- **Percentile choice and high-$\nu$ residual non-universality:** The splashback boundary is not unique because individual particle apocenters form a distribution ($R_{\rm sp,mn}$, $R_{\rm sp,50\%}$, $R_{\rm sp,75\%}$, $R_{\rm sp,90\%}$); high percentiles like $R_{\rm sp,90\%}$ minimize low-redshift $\Lambda$CDM non-universality, yet all definitions retain $20\%$–$500\%$ (or $\sim 40\%$ for $M_{\rm sp}$) non-universality at the highest peak heights and redshifts.[^diemer-2020a][^diemer-2020b]
- **Binned mass convention sensitivity:** When constructing subhalo statistics and mass functions under splashback boundaries, $f_{\rm sub}$ remains systematically lower when binned by current bound-only mass ($M_{\rm X,bnd}$) than when binned by peak mass ($M_{\rm X,peak}$) or maximum circular velocity ($V_{\rm max}$).[^diemer-2021]
- **Observational measurement limits:** Direct splashback mass functions cannot be counted halo-by-halo in survey data without stacked profiles or proxies; while [DES Year 1](../entities/des-y1.md) [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) ($\Delta\Sigma$) uncertainties cannot constrain the $R_{\rm sp}$–$\Gamma_{\rm dyn}$ relation, forecasts for [Hyper Suprime-Cam (HSC)](../entities/hsc.md), [WFIRST](../entities/wfirst.md), [Euclid Mission](../entities/euclid.md), and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) reach $>5\sigma$ sensitivity given an ideal zero-scatter accretion-rate tracer (such as the host-$M_{\rm 200m}$ to most-massive-subhalo-$M_{\rm peak}$ ratio proxy for magnitude gap).[^xhakaj-2020][^shin-2023]

## Related

- [Splashback Radius](../concepts/splashback-radius.md) — Dynamical first-apocenter halo boundary extending traditional SO radii.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Number density and multiplicity function $f(\nu)$ parameterized by halo mass definition.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Galaxy–halo modeling sensitive to boundary-dependent host–subhalo separation.
- [Assembly Bias](../concepts/assembly-bias.md) — Secondary halo clustering affected by backsplash and flyby reclassification under $R_{\rm sp}$.
- [Splashback Radius Cross-Correlates Assembly Bias](../relationships/splashback-radius-cross-correlates-assembly-bias.md) — Related linkage between dynamical boundaries and accretion-history-driven clustering.
- [SPARTA](../entities/sparta.md) — Particle-tracking code measuring individual apocenters and splashback radii in simulations.
- **MORIA** (`entities/moria`, candidate) — Extension to [SPARTA](../entities/sparta.md) generating boundary-consistent halo catalogs and 2D HDF5 merger trees.

## Source History

- [shin-2023](../sources/shin-2023.md) — Established that $R_{\rm sp,75\%}/R_{\rm 200m}$ is primarily set by mass accretion over the past crossing time ($t_{\rm dyn,200m}$) and tested the magnitude-gap proxy.
- [diemer-2021](../sources/diemer-2021.md) — Quantified how $R_{\rm sp}$ versus SO boundaries shifts subhalo ($+50\%$–$100\%$ at low mass) and flyby fractions and provided a $20\%$-accurate universal $f_{\rm sub}$ fit.
- [diemer-2020a](../sources/diemer-2020a.md) — Demonstrated $<10\%$ universality for splashback mass functions at $z \lesssim 2$ in $\Lambda$CDM and $40\%$–$60\%$ universality across self-similar spectra, providing a four-parameter $f(\nu)$ fit.
- [diemer-2020b](../sources/diemer-2020b.md) — Released public **MORIA** (`entities/moria`, candidate) catalogs and 2D merger trees for **Erebos** (`entities/erebos`, candidate) with multiple SO, $R_{\rm sp}$ percentile, and subhalo boundary definitions.
- [xhakaj-2020](../sources/xhakaj-2020.md) — Calibrated the relation between steepest density slopes and [SPARTA](../entities/sparta.md) $R_{\rm sp}$ percentiles and forecast $>5\sigma$ lensing detectability for future surveys.

[^diemer-2020a]: Universal at Last? The Splashback Mass Function of Dark Matter Halos. human:diemer-benedikt. 2020.
[^diemer-2020b]: The Splashback Radius of Halos from Particle Dynamics. III. Halo Catalogs, Merger Trees, and Host-Subhalo Relations. human:diemer-benedikt. 2020.
[^diemer-2021]: Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary. human:diemer-benedikt. 2021.
[^shin-2023]: What sets the splashback radius of dark matter haloes: accretion history or other properties?. human:shin-tae-hyeon. 2023.
[^xhakaj-2020]: How accurately can we detect the splashback radius of dark matter haloes and its correlation with accretion rate?. human:xhakaj-enia. 2020.
