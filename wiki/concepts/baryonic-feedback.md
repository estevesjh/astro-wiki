---
type: Concept
title: "Baryonic Feedback"
description: "Astrophysical redistribution of matter by radiative cooling, star formation, supernova winds, and active galactic nuclei (AGN) that suppresses small-scale matter clustering and modifies galaxy cluster mass profiles and abundances relative to dark-matter-only predictions."
tags: ["physical-effect", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:36:45Z }
sources:
  - id: "adhikari-2025"
    resource: "../sources/adhikari-2025.md"
    title: "Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey"
    author: "human:adhikari-susmita"
    last_modified: 2025-01-01T00:00:00Z
  - id: "anbajagane-2026"
    resource: "../sources/anbajagane-2026.md"
    title: "Dark Energy Camera All Data Everywhere cosmic shear project. V. Constraints on cosmology and astrophysics from 270 million galaxies across <inline-formula><mml:math><mml:mn>13,000</mml:mn><mml:mtext> </mml:mtext><mml:mrow><mml:msup><mml:mrow><mml:mi>deg</mml:mi></mml:mrow><mml:mrow><mml:mn>2</mml:mn></mml:mrow></mml:msup></mml:mrow></mml:math></inline-formula> of the sky"
    author: "human:anbajagane-d"
    last_modified: 2026-01-01T00:00:00Z
  - id: "bigwood-2024"
    resource: "../sources/bigwood-2024.md"
    title: "Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback"
    author: "human:bigwood-l"
    last_modified: 2024-01-01T00:00:00Z
  - id: "des-2026a"
    resource: "../sources/des-2026a.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "euclid-2024b"
    resource: "../sources/euclid-2024b.md"
    title: "Euclid preparation. XXXIX. The effect of baryons on the halo mass function"
    author: "human:euclid-collaboration"
    last_modified: 2024-01-01T00:00:00Z
  - id: "grandis-2024"
    resource: "../sources/grandis-2024.md"
    title: "The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters"
    author: "human:grandis-s"
    last_modified: 2024-01-01T00:00:00Z
  - id: "mead-2015"
    resource: "../sources/mead-2015.md"
    title: "An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models"
    author: "human:mead-a-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "planck-2016b"
    resource: "../sources/planck-2016b.md"
    title: "Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts"
    author: "human:planck-collaboration"
    last_modified: 2016-01-01T00:00:00Z
  - id: "salcedo-2025"
    resource: "../sources/salcedo-2025.md"
    title: "Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling"
    author: "human:salcedo-andres-n"
    last_modified: 2025-01-01T00:00:00Z
  - id: "semboloni-2011"
    resource: "../sources/semboloni-2011.md"
    title: "Quantifying the effect of baryon physics on weak lensing tomography"
    author: "human:semboloni-elisabetta"
    last_modified: 2011-01-01T00:00:00Z
  - id: "shin-2026"
    resource: "../sources/shin-2026.md"
    title: "Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data"
    author: "human:shin-t"
    last_modified: 2026-01-01T00:00:00Z
  - id: "to-2024b"
    resource: "../sources/to-2024b.md"
    title: "Deciphering baryonic feedback with galaxy clusters"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
---

# Baryonic Feedback

## Definition

Baryonic feedback encompasses the non-gravitational baryonic processes—radiative cooling, star formation, supernova winds, and energy injection from active galactic nuclei (AGN)—that heat and eject gas from dark matter halos, redistributing total matter relative to dark-matter-only (DMO) gravitational collapse.[^semboloni-2011][^bigwood-2024] On nonlinear cosmological scales ($k > 0.1\,h\,\mathrm{Mpc}^{-1}$), this gas expulsion suppresses the total matter power spectrum by up to $\sim 30\%$ relative to DMO predictions and alters internal halo density profiles and cluster virial masses, making it a primary astrophysical systematic for cosmic shear and **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate).[^bigwood-2024][^euclid-2024b]

## Mathematical Formulation

Baryonic feedback is incorporated into cosmological inference through several complementary parameterizations of halo structure, power-spectrum suppression, and cluster mass shifts:

- **Halo-model internal structure parameters:** In the optimized **Halo Model** (`concepts/halo-model`, candidate) of [mead-2015](../sources/mead-2015.md), baryonic modifications to halo internal structure are captured by two redshift-independent parameters $(A, \eta_0)$ fitted to hydrodynamical matter power spectra for $z \leq 1$ and $k \leq 10\,\mathrm{Mpc}^{-1}$.[^mead-2015] Modern cosmic shear pipelines such as **DES** (`entities/des`, candidate) Year 6 employ `HMCode2020` parameterized by the AGN feedback temperature parameter $\Theta_{\rm AGN}$ (e.g., $\Theta_{\rm AGN} = 7.7$), alongside multi-component dark matter + gas + stars halo models and flexible baryonification (`BCEmu` / `BCEmu7`) or hydrodynamical emulators (`SP(k)`, `Bacco`, `HMx`, `BFG`).[^semboloni-2011][^bigwood-2024][^des-2026a][^anbajagane-2026]
- **Quasi-adiabatic halo mass correction:** To map baryonic cluster masses onto DMO equivalents in the **Halo Mass Function** (`concepts/halo-mass-function`, candidate), a two-parameter quasi-adiabatic model takes the mean baryon fraction inside the virial radius,
  $$\langle f_{\rm b, vir}(M, z) \rangle,$$
  together with one parameter governing minimum baryonic depletion in non-radiative simulations and a second parameter ($\beta$) governing deviations from adiabatic behavior (with calibration parameter $\alpha$ for the baryon fraction relation).[^euclid-2024b]
- **Cluster density and mean-mass observables:** At the individual-cluster level, weak-lensing forward models incorporate baryonic feedback via a generalized NFW (gNFW) profile prescription alongside hydrostatic mass bias $M_{\rm HSE} = (1 - b) M_{\rm true}$, or via a dark matter + baryon (DMB) halo model calibrated to weak-lensing-measured mean masses binned by thermal Sunyaev-Zel'dovich (tSZ) signal, $\langle M | Y_{500c} \rangle$.[^to-2024b][^shin-2026]

## How It Works

During structure formation, early AGN gas ejection ($2 \lesssim z \lesssim 4$ in the **OWLS** (`entities/owls`, candidate) `AGN` simulation) heats intracluster and intragroup gas and prevents subsequent radiative cooling, driving a suppression in total matter clustering that grows toward lower redshift ($z \to 0$).[^semboloni-2011] Because massive galaxy groups and clusters ($M_{500c} > 1.13 \times 10^{14}\,M_\odot$) contribute strongly to the matter correlation function on scales $< 1\,h^{-1}\,\mathrm{Mpc}$ despite containing only $7\%$ of the cosmic matter budget, feedback-driven gas depletion in these halos directly modifies small-scale cosmic shear correlation functions $\xi_\pm(\theta)$ and convergence spectra $C(\ell)$.[^mead-2015][^to-2024b]

At the same time, gas expulsion reduces the enclosed total mass inside a given overdensity radius relative to a DMO halo, shifting the **Halo Mass Function** (`concepts/halo-mass-function`, candidate) and introducing a systematic floor in **Stacked Cluster Weak Lensing** (`concepts/weak-lensing-deltasigma`, candidate) mass calibration.[^euclid-2024b][^grandis-2024] Because different hydrodynamical simulations (**OWLS** (`entities/owls`, candidate), **Magneticum** (`entities/magneticum`, candidate), **IllustrisTNG** (`entities/illustristng`, candidate)) predict widely varying suppression amplitudes depending on sub-grid physics, box size, and resolution, uninformative marginalization over flexible baryon models in cosmic shear alone degrades $S_8$ precision by absorbing small-scale signal, motivating joint constraints with kinetic or thermal Sunyaev-Zel'dovich (kSZ/tSZ) observations.[^bigwood-2024][^to-2024b][^anbajagane-2026]

## Key Points

- **Signal-to-noise vs. bias trade-off in cosmic shear:** Conservatively excising small angular scales affected by baryons discards $\sim 1/3$ of the signal-to-noise in **DES Year 1** (`entities/des-y1`, candidate) and **DES Year 3** (`entities/des-y3`, candidate) (and inflates dark energy errors by a factor of $\sim 3$ for $\lesssim 40\ \mathrm{arcmin}$ cuts in Euclid-like tomography), yet standard scale cuts still leave an $\approx 0.3\sigma$ residual bias in $(S_8, \Omega_{\rm m})$ in $13,000\,\mathrm{deg}^2$ cosmic shear analyses.[^semboloni-2011][^to-2024b][^anbajagane-2026]
- **Degeneracy with cosmology ($S_8$ and $w_0$):** Unmodeled `AGN` feedback can bias $w_0$ by $\sim 40\%$ in Stage-IV weak-lensing tomography, while restrictive baryon prescriptions can underestimate $S_8$; conversely, across **DES Year 3** (`entities/des-y3`, candidate) weak-lensing-only fits, different baryon models shift $S_8$ by $\sim 0.5\text{--}2\sigma$ and inflate its uncertainty by factors of $\sim 1.5\text{--}2$.[^semboloni-2011][^bigwood-2024]
- **Self-calibration limits in shear-only analyses:** Using all angular scales with wide astrophysical priors yields consistent suppression and cosmology across six models (`BCemu`, `Bacco`, `HMx`, `BFG` variants), but provides negligible cosmological gain over scale cuts because small-scale information is absorbed into self-calibrating the baryon model.[^anbajagane-2026]
- **Breaking degeneracies with kSZ and tSZ clusters:** Combining **DES Year 3** (`entities/des-y3`, candidate) cosmic shear with **Atacama Cosmology Telescope (ACT) DR5** (`entities/act-dr5`, candidate) kSZ stacked on **BOSS CMASS** (`entities/boss-cmass`, candidate) galaxies breaks cosmology–feedback degeneracies and shifts $S_8$ upward to $0.823^{+0.019}_{-0.020}$; independently, weak-lensing-calibrated tSZ cluster masses $\langle M | Y_{500c} \rangle$ constrain matter clustering suppression at $1\,h^{-1}\,\mathrm{Mpc}$ to $\simeq 2\%$.[^bigwood-2024][^to-2024b]
- **Apparent tension with X-ray gas fractions:** Joint weak-lensing + kSZ constraints prefer a stronger mean baryonic feedback scenario than predicted by most hydrodynamical simulations and imply lower halo gas and baryon fractions than X-ray inferences in $M_{500} \approx 10^{13}\,M_\odot$ galaxy groups.[^bigwood-2024]
- **Impact on cluster mass calibration and counts:** Hydrodynamical modeling uncertainties impose a $\sim 2\%$ systematic floor on **DES Year 3** (`entities/des-y3`, candidate) weak-lensing mass calibration of **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) clusters at $z < 0.6$, while ignoring baryonic HMF shifts in Euclid cluster forecasts with a $1\%$ richness–mass prior introduces Index of Inconsistency (IOI) tensions of $1.8 \pm 0.1$ (TNG300) to $4.1 \pm 0.2$ (**Magneticum** (`entities/magneticum`, candidate)).[^euclid-2024b][^grandis-2024]

## Measurement & Model Evolution

- **2026:** **DES** (`entities/des`, candidate) Year 6 $3\times2\mathrm{pt}$ adopts `HMCode2020` ($\Theta_{\rm AGN} = 7.7$), measuring $S_8 = 0.789 \pm 0.012$ (linear bias) and $S_8 = 0.789 \pm 0.011$ (nonlinear bias);[^des-2026a] DECADE + **DES Year 3** (`entities/des-y3`, candidate) cosmic shear ($270$ million galaxies over $13,000\,\mathrm{deg}^2$) tests six baryonic-suppression models, recovering consistent $S_8 = 0.805 \pm 0.019$ under wide priors while exposing $\approx 0.3\sigma$ residual bias from scale cuts;[^anbajagane-2026] and **ACT DR5** (`entities/act-dr5`, candidate) $\times$ **DES Year 3** (`entities/des-y3`, candidate) cluster lensing forward-models a gNFW baryonic feedback prescription in constraining $1 - b = 0.74^{+0.06}_{-0.05}$.[^shin-2026]
- **2025:** Simulation-based forward modeling of **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer** (`entities/redmapper`, candidate) clusters down to $\lambda \geq 10$ incorporates baryonic feedback and **Miscentering** (`concepts/miscentering`, candidate) down to $0.2\,h^{-1}\,\mathrm{Mpc}$ ($\Omega_m = 0.254^{+0.026}_{-0.020}$, $\sigma_8 = 0.826^{+0.030}_{-0.034}$, $S_8 = 0.758$, reducing **Planck** (`entities/planck`, candidate) tension to $2.58\sigma$);[^salcedo-2025] concurrently, **DES Year 3** (`entities/des-y3`, candidate) $\times$ **ACT DR5** (`entities/act-dr5`, candidate) cluster $\Delta\Sigma(R)$ profiles at $R < 0.4\,h^{-1}\,\mathrm{Mpc}$ are observed to be cuspier than DMO CDM predictions.[^adhikari-2025]
- **2024:** Multi-probe calibration establishes `BCEmu7` WL + kSZ constraints ($S_8 = 0.823^{+0.019}_{-0.020}$) preferring stronger feedback than hydrodynamical simulations and X-ray group fractions;[^bigwood-2024] a DMB halo model demonstrates $\simeq 2\%$ clustering suppression constraints at $1\,h^{-1}\,\mathrm{Mpc}$ from $\langle M | Y_{500c} \rangle$;[^to-2024b] TNG300-calibrated synthetic shear profiles establish a $\sim 2\%$ baryonic systematic floor in **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) $\times$ **DES Year 3** (`entities/des-y3`, candidate) mass calibration at $z < 0.6$;[^grandis-2024] and a two-parameter quasi-adiabatic correction recovers DMO-equivalent cluster virial masses to $1\%$ accuracy across **Magneticum** (`entities/magneticum`, candidate) and TNG300.[^euclid-2024b]
- **2016:** **Planck** (`entities/planck`, candidate) SZ cluster counts (439 clusters) explore baryonic feedback alongside neutrino mass as extensions to base flat $\Lambda$CDM when evaluating cluster-vs-CMB $(\Omega_{\rm m}, \sigma_8)$ tensions *(superseded by later multi-probe WL+kSZ and simulation-calibrated HMF models in [bigwood-2024](../sources/bigwood-2024.md) and [euclid-2024b](../sources/euclid-2024b.md))*.[^planck-2016b]
- **2015:** `HMCode` models **OWLS** (`entities/owls`, candidate) feedback power spectra to $5\%$ for $z \leq 1$ and $k \leq 10\,\mathrm{Mpc}^{-1}$ using two halo-structure parameters ($A, \eta_0$), showing CFHTLenS uncertainties exceed feedback differences *(later extended by `HMCode2020`, `BCEmu`, and multi-model suites in [bigwood-2024](../sources/bigwood-2024.md), [des-2026a](../sources/des-2026a.md), and [anbajagane-2026](../sources/anbajagane-2026.md))*.[^mead-2015]
- **2011:** Early **OWLS** (`entities/owls`, candidate) tomographic analysis quantifies a $\sim 10\%$ `AGN` power suppression on $0.1\text{--}10\,h^{-1}\,\mathrm{Mpc}$ scales at $z = 0$ and a $\sim 40\%$ $w_0$ bias if ignored, proposing a three-component (dark matter, gas, stars) halo model calibrated to group/cluster gas and stellar fractions *(subsequently superseded by calibrated `HMCode`, baryonification, and simulation-based emulators in [mead-2015](../sources/mead-2015.md) and [bigwood-2024](../sources/bigwood-2024.md))*.[^semboloni-2011]

## Applications

- **Cosmic shear & $3\times2\mathrm{pt}$ cosmology:** Modeling small-scale nonlinear power suppression (`HMCode2020`, `BCEmu`, `SP(k)`, `Bacco`, `HMx`, `BFG`) to retain angular scales below standard cuts without biasing $S_8$, $\Omega_{\rm m}$, or $w_0$ in **DES** (`entities/des`, candidate), DECADE, and Stage-IV **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) surveys.[^semboloni-2011][^to-2024b][^des-2026a][^anbajagane-2026]
- **Joint weak-lensing and SZ feedback constraints:** Combining cosmic shear with kSZ measurements or weak-lensing-calibrated tSZ cluster masses $\langle M | Y_{500c} \rangle$ to break cosmology–feedback degeneracies and test sub-grid AGN feedback against X-ray gas fractions.[^bigwood-2024][^to-2024b]
- **Cluster weak-lensing mass calibration & cluster counts:** Accounting for baryonic mass depletion and inner profile modifications in **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate), **ACT DR5** (`entities/act-dr5`, candidate), **DES Year 1** (`entities/des-y1`, candidate), and Euclid cluster abundance and lensing likelihoods down to $0.2\,h^{-1}\,\mathrm{Mpc}$.[^euclid-2024b][^grandis-2024][^salcedo-2025][^shin-2026]

## Related Concepts

- **Halo Model** (`concepts/halo-model`, candidate) — analytical framework extended with modified halo internal structure, separate gas/stellar profiles, or DMB components to parameterize baryonic suppression.
- **Halo Mass Function** (`concepts/halo-mass-function`, candidate) — shifted by baryonic gas expulsion in cluster virial masses, requiring quasi-adiabatic corrections for precision cluster counts.
- **S8 Tension** (`concepts/s8-tension`, candidate) — small-scale baryonic modeling choices shift inferred $S_8$ in weak lensing and impact **S8 Tension** evaluations against primary CMB measurements ([DES Y1 Tensions with Planck](../relationships/des-y1-tensions-with-planck.md)).
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) & **Stacked Cluster Weak Lensing** (`concepts/weak-lensing-deltasigma`, candidate) — cluster lensing profiles and mass calibrations face a $\sim 2\%$ baryonic systematic floor at $z < 0.6$ while offering direct constraints on matter clustering suppression ([Multiwavelength Calibration Calibrates Cluster Cosmology](../relationships/multiwavelength-calibration-calibrates-cluster-cosmology.md)).
- **Mass-Richness Scaling Relation** (`concepts/mass-richness-relation`, candidate) — tight ($1\%$) priors on richness–mass calibration amplify sensitivity to unmodeled baryonic effects on the halo mass function ([Weak Lensing DeltaSigma Calibrates Mass-Richness Relation](../relationships/weak-lensing-deltasigma-calibrates-mass-richness-relation.md)).

## Source History

- [semboloni-2011](../sources/semboloni-2011.md) — quantified OWLS `AGN` matter power suppression ($\sim 10\%$ at $0.1\text{--}10\,h^{-1}\,\mathrm{Mpc}$), $\sim 40\%$ $w_0$ bias, scale-cut precision loss, and a dark matter + gas + stars halo-model mitigation.
- [mead-2015](../sources/mead-2015.md) — developed `HMCode`, fitting OWLS baryonic feedback power spectra to $5\%$ ($z \leq 1$, $k \leq 10\,\mathrm{Mpc}^{-1}$) with two halo-structure parameters $(A, \eta_0)$.
- [planck-2016b](../sources/planck-2016b.md) — examined baryonic feedback among extensions to flat $\Lambda$CDM in interpreting Planck SZ cluster counts vs. primary CMB constraints.
- [bigwood-2024](../sources/bigwood-2024.md) — compared scale cuts, `HMCode2020`, `SP(k)`, and `BCEmu` on DES Y3 cosmic shear and combined DES Y3 shear with ACT DR5 kSZ (`BCEmu7`), finding $S_8 = 0.823^{+0.019}_{-0.020}$ and tension with X-ray group gas fractions.
- [euclid-2024b](../sources/euclid-2024b.md) — formulated a two-parameter quasi-adiabatic baryonic correction to cluster virial masses accurate to $1\%$ and quantified HMF biases for Euclid cluster count forecasts.
- [grandis-2024](../sources/grandis-2024.md) — calibrated eRASS1 $\times$ DES Y3 cluster weak-lensing masses against TNG300 hydrodynamical maps, establishing a $\sim 2\%$ baryonic modeling floor at $z < 0.6$.
- [to-2024b](../sources/to-2024b.md) — showed via a DMB halo model that WL-calibrated tSZ cluster mean masses $\langle M | Y_{500c} \rangle$ constrain matter clustering suppression at $1\,h^{-1}\,\mathrm{Mpc}$ to $\simeq 2\%$.
- [adhikari-2025](../sources/adhikari-2025.md) — modeled DES Y3 $\times$ ACT DR5 cluster $\Delta\Sigma(R)$ down to $0.2\,h^{-1}\,\mathrm{Mpc}$ with DMO simulations, finding inner profiles at $R < 0.4\,h^{-1}\,\mathrm{Mpc}$ cuspier than DMO CDM predictions.
- [salcedo-2025](../sources/salcedo-2025.md) — forward-modeled DES Y1 redMaPPer cluster abundances and lensing down to $\lambda \geq 10$ and $0.2\,h^{-1}\,\mathrm{Mpc}$ including baryonic feedback in AbacusSummit mocks.
- [anbajagane-2026](../sources/anbajagane-2026.md) — evaluated six baryonic-suppression models across $13,000\,\mathrm{deg}^2$ of DECADE + DES Y3 cosmic shear, quantifying $\approx 0.3\sigma$ scale-cut bias and self-calibration absorption of small-scale information.
- [des-2026a](../sources/des-2026a.md) — adopted `HMCode2020` ($\Theta_{\rm AGN} = 7.7$) for nonlinear modeling in the flagship DES Y6 $3\times2\mathrm{pt}$ cosmological analysis ($S_8 = 0.789 \pm 0.012$).
- [shin-2026](../sources/shin-2026.md) — incorporated a forward-modeled gNFW baryonic feedback prescription in the DES Y3 weak-lensing mass calibration of 443 ACT DR5 SZ clusters.

[^adhikari-2025]: Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey. Adhikari, Susmita. 2025.
[^anbajagane-2026]: Dark Energy Camera All Data Everywhere cosmic shear project. V. Constraints on cosmology and astrophysics from 270 million galaxies across 13,000 deg^2 of the sky. Anbajagane, D. 2026.
[^bigwood-2024]: Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback. Bigwood, L. 2024.
[^des-2026a]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing. DES Collaboration. 2026.
[^euclid-2024b]: Euclid preparation. XXXIX. The effect of baryons on the halo mass function. Euclid Collaboration. 2024.
[^grandis-2024]: The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters. Grandis, S. 2024.
[^mead-2015]: An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models. Mead, A. J. 2015.
[^planck-2016b]: Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts. Planck Collaboration. 2016.
[^salcedo-2025]: Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling. Salcedo, Andrés N. 2025.
[^semboloni-2011]: Quantifying the effect of baryon physics on weak lensing tomography. Semboloni, Elisabetta. 2011.
[^shin-2026]: Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data. Shin, T. 2026.
[^to-2024b]: Deciphering baryonic feedback with galaxy clusters. To, Chun-Hao. 2024.
