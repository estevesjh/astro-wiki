---
type: Relationship
title: "Full-Shape RSD Clustering Extends BAO Geometry"
description: "Full-shape modeling of redshift-space clustering multipoles extends BAO geometric distance measurements by extracting broadband growth-of-structure, fluctuation-amplitude, neutrino-mass, and modified-gravity constraints from the same galaxy surveys."
tags: ["relationship", "extends"]
relation: "extends"
between: ["concepts/redshift-space-distortions", "concepts/baryon-acoustic-oscillations"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:32:21Z }
sources:
  - id: "abbott-2024"
    resource: "../sources/abbott-2024.md"
    title: "Dark Energy Survey: A 2.1% measurement of the angular baryonic acoustic oscillation scale at redshift <inline-formula><mml:math display='inline'><mml:mrow><mml:msub><mml:mrow><mml:mi>z</mml:mi></mml:mrow><mml:mrow><mml:mi>eff</mml:mi></mml:mrow></mml:msub><mml:mo>=</mml:mo><mml:mn>0.85</mml:mn></mml:mrow></mml:math></inline-formula> from the final dataset"
    author: "human:abbott-t-m-c"
    last_modified: 2024-01-01T00:00:00Z
  - id: "adame-2025d"
    resource: "../sources/adame-2025d.md"
    title: "DESI 2024 VII: cosmological constraints from the full-shape modeling of clustering measurements"
    author: "human:adame-a-g"
    last_modified: 2025-01-01T00:00:00Z
  - id: "fumagalli-2026"
    resource: "../sources/fumagalli-2026.md"
    title: "Euclid: Modelling observational effects in cluster counts and cluster clustering"
    author: "human:fumagalli-a"
    last_modified: 2026-01-01T00:00:00Z
  - id: "semenaite-2026"
    resource: "../sources/semenaite-2026.md"
    title: "Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space"
    author: "human:semenaite-a"
    last_modified: 2026-01-01T00:00:00Z
---

# Full-Shape RSD Clustering Extends BAO Geometry

## Summary

While [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) isolate the acoustic peak in galaxy clustering to probe the background expansion geometry via distance ratios such as $D_M(z_{\mathrm{eff}})/r_d$, full-shape modeling of [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) extends those measurements by modeling the broadband clustering signal and anisotropic multipoles across scales.[^adame-2025d][^abbott-2024] Adding the full-shape broadband signal to BAO measurements makes spectroscopic clustering directly sensitive to the growth rate of cosmic structure $f$, the matter fluctuation amplitude $\sigma_8$, neutrino masses $\sum m_\nu$, and modified gravity.[^adame-2025d]

In modern survey analyses, full-shape RSD clustering is modeled jointly with BAO in Fourier space—as in [DESI](../entities/desi.md) DR1 (`DESI (FS+BAO)`)—or in configuration space alongside [Cosmic Shear](../concepts/cosmic-shear.md) and [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) in $3\times 2$-pt shear$\times$RSD fits.[^adame-2025d][^semenaite-2026] Beyond galaxy clustering, RSDs also affect the redshift-space clustering amplitude and [Covariance Estimation](../concepts/covariance-estimation.md) of galaxy clusters in [Cluster Cosmology](../concepts/cluster-cosmology.md).[^fumagalli-2026]

## Key Differences

- **Physical observables probed:** BAO-only measurements—such as the [DES Y6](../entities/des-y6.md) photometric angular BAO analysis using the Angular Correlation Function (ACF), Angular Power Spectrum (APS), and Projected Correlation Function (PCF)—measure the geometric shift parameter $\alpha = (D_M/r_d)/(D_M/r_d)_{\mathrm{Planck}}$ without sensitivity to the growth rate of structure.[^abbott-2024][^adame-2025d] By contrast, full-shape RSD analyses model the monopole and quadrupole of the pre-reconstruction power spectrum or the configuration-space two-point correlation function multipoles $\xi^\ell(s)$ for $\ell = \{0, 2, 4\}$ to probe both geometry and structure growth.[^adame-2025d][^semenaite-2026]
- **Cosmological parameter reach:** BAO alone constrains background expansion, whereas combining full-shape RSD clustering with BAO constrains $\Omega_m$, $\sigma_8$, $S_8$, $H_0$, neutrino masses, modified gravity, and [Dark Energy](../concepts/dark-energy.md) beyond $\Lambda$CDM.[^adame-2025d]
- **Photometric vs. spectroscopic regimes:** Photometric imaging surveys such as [DES](../entities/des.md) Y6 can extract precise angular BAO scales over wide areas despite [Photometric Redshifts](../concepts/photometric-redshifts.md) uncertainties, whereas full-shape spectroscopic multipoles require high-precision spectroscopic redshifts from surveys such as [DESI](../entities/desi.md) DR1.[^abbott-2024][^adame-2025d][^semenaite-2026]

## Evidence

- **DES Y6 angular BAO baseline:** Using nearly 16 million galaxies over $4{,}273\ \mathrm{deg}^2$ across $0.6 < z < 1.2$ ($z_{\mathrm{eff}} = 0.85$), [DES Y6](../entities/des-y6.md) achieves a consensus 2.1% geometric constraint of $\alpha = 0.957 \pm 0.020$ and $D_M(z_{\mathrm{eff}})/r_d = 19.51 \pm 0.41$ at 68.3% confidence, which is 4.3% ($2.1\sigma$) smaller than the best-fit [Planck](../entities/planck.md) $\Lambda$CDM prediction.[^abbott-2024]
- **DESI DR1 FS+BAO extension:** Modeling the pre-reconstruction power spectrum monopole and quadrupole over $0.02 < k / (h\,\mathrm{Mpc}^{-1}) < 0.20$ ($\Delta k = 0.005\;h\,\mathrm{Mpc}^{-1}$) for over 4.7 million [DESI](../entities/desi.md) DR1 galaxies and quasars across $\sim 7{,}500\;\mathrm{deg}^2$ ($0.1 < z < 2.1$) combined with DESI DR1 BAO yields $\sim 3\%$ precision on $\Omega_m$ alongside constraints on $\sigma_8$, $S_8$, and $H_0$ in flat $\Lambda$CDM when paired with BBN and $n_s$ priors.[^adame-2025d]
- **Dark energy and neutrino-mass gains over BAO-only:** Adding DESI DR1 full-shape information tightens the $w_0$–$w_a$ [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) parameter space area by $\sim 20\%$ relative to BAO-only combinations—preserving a $2.5\sigma$–$3.8\sigma$ preference for $w_0 w_a$CDM over $\Lambda$CDM when combined with CMB and SN Ia data—while strengthening the 95% upper bound on $\sum m_\nu$ and constraining modified-gravity parameters.[^adame-2025d]
- **Configuration-space shear$\times$RSD combination:** Combining [DESI](../entities/desi.md) DR1 BGS and LRG full-shape $\xi^\ell(s)$ multipoles ($\ell = \{0, 2, 4\}$) with weak lensing over overlapping footprints with [KiDS](../entities/kids.md)-1000 ($447\,\mathrm{deg}^2$), [DES-Y3](../entities/des-y3.md) ($851\,\mathrm{deg}^2$), and [HSC-Y3](../entities/hsc-y3.md) ($441\,\mathrm{deg}^2$) yields $S_8^{\mathrm{DESI\times HSC}} = 0.787 \pm 0.020$, $S_8^{\mathrm{DESI\times DES}} = 0.791 \pm 0.016$, and $S_8^{\mathrm{DESI\times KiDS}} = 0.771 \pm 0.017$, which are $1.9\sigma\text{--}2.9\sigma$ below [Planck](../entities/planck.md) and consistent across all three weak-lensing datasets.[^semenaite-2026]
- **Cluster clustering and RSD covariance:** In [Euclid](../entities/euclid.md)-like light cones generated with **PINOCCHIO** (`entities/pinocchio`, candidate), combining cluster number counts, the redshift-space cluster two-point correlation function monopole, and weak-lensing mass calibration improves the cosmological Figure of Merit (FoM) by more than $300\%$ over number counts plus weak-lensing masses alone, while neglecting RSDs and photo-$z$ uncertainties in the number count covariance biases posterior amplitudes.[^fumagalli-2026]

## Tradeoffs / Physical Mechanism

- **Broadband perturbation-theory modeling vs. acoustic-scale extraction:** Extracting full-shape RSD information requires modeling nonlinear galaxy bias and redshift-space distortions—for example with a one-loop perturbation-theory (EFT-based) model for $\xi^\ell(s)$—rather than relying solely on the BAO peak position, and requires blinding both the BAO peak position and the RSD growth rate $f$ to prevent confirmation bias.[^semenaite-2026][^adame-2025d]
- **Hybrid probe modeling in joint lensing analyses:** Rather than forcing a single unified model across all scales, configuration-space $3\times 2$-pt shear$\times$RSD analyses pair one-loop EFT modeling for redshift-space galaxy clustering multipoles with a [Halo Model](../concepts/halo-model.md) power spectrum for cosmic shear and galaxy-galaxy lensing, linked through an analytical covariance containing lensing–clustering cross-correlations.[^semenaite-2026]
- **Interplay with photometric errors and scaling-relation scatter:** In cluster clustering, RSDs interact with [Photometric Redshifts](../concepts/photometric-redshifts.md) errors and scatter in the [Mass-Richness Relation](../concepts/mass-richness-relation.md), making explicit inclusion of RSDs and photo-$z$ uncertainties necessary in both the observable model and the number count covariance to avoid biased posteriors.[^fumagalli-2026]

## Related

- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — source concept extending geometric clustering probes to structure growth
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — standard-ruler geometric baseline extended by full-shape RSD modeling
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $(w_0, w_a)$ parameter space tightened by $\sim 20\%$ when adding full-shape clustering to BAO
- [S8 Tension](../concepts/s8-tension.md) — probed directly by combining full-shape RSD multipoles with weak lensing
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — regime where redshift-space cluster clustering and RSD covariances supplement number counts
- [Covariance Estimation](../concepts/covariance-estimation.md) — analytical lensing–clustering cross-covariances and RSD-aware cluster count covariances

## Source History

- [adame-2025d](../sources/adame-2025d.md) — demonstrated `DESI (FS+BAO)` constraints on $\Omega_m$, $\sigma_8$, $S_8$, $H_0$, $\sum m_\nu$, modified gravity, and the $\sim 20\%$ $w_0$–$w_a$ tightening over BAO-only combinations.
- [semenaite-2026](../sources/semenaite-2026.md) — coupled DESI DR1 full-shape configuration-space multipoles ($\ell = \{0, 2, 4\}$) with DES-Y3, KiDS-1000, and HSC-Y3 weak lensing in joint shear$\times$RSD $3\times 2$-pt fits.
- [fumagalli-2026](../sources/fumagalli-2026.md) — quantified the $>300\%$ FoM gain from adding cluster clustering to counts and weak lensing, and showed posterior amplitude bias when RSDs are omitted from cluster count covariance.
- [abbott-2024](../sources/abbott-2024.md) — established the 2.1% DES Y6 photometric angular BAO distance constraint $D_M(z_{\mathrm{eff}})/r_d = 19.51 \pm 0.41$ at $z_{\mathrm{eff}} = 0.85$.

[^abbott-2024]: Dark Energy Survey: A 2.1% measurement of the angular baryonic acoustic oscillation scale at redshift <inline-formula><mml:math display='inline'><mml:mrow><mml:msub><mml:mrow><mml:mi>z</mml:mi></mml:mrow><mml:mrow><mml:mi>eff</mml:mi></mml:mrow></mml:msub><mml:mo>=</mml:mo><mml:mn>0.85</mml:mn></mml:mrow></mml:math></inline-formula> from the final dataset. human:abbott-t-m-c. 2024.
[^adame-2025d]: DESI 2024 VII: cosmological constraints from the full-shape modeling of clustering measurements. human:adame-a-g. 2025.
[^fumagalli-2026]: Euclid: Modelling observational effects in cluster counts and cluster clustering. human:fumagalli-a. 2026.
[^semenaite-2026]: Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space. human:semenaite-a. 2026.
