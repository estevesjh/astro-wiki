---
type: Relationship
title: "DESI Galaxies Cross-Correlate with ACT kSZ and CMB Lensing"
description: "Cross-correlating DESI spectroscopic and Legacy Imaging Survey galaxies with ACT DR6 temperature and CMB lensing maps probes ionized circumgalactic gas profiles, baryonic feedback, and late-time structure growth across mass and redshift."
tags: ["relationship", "cross-correlates"]
relation: "cross-correlates"
between: ["entities/desi", "entities/act"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:32:21Z }
sources:
  - id: "hadzhiyska-2026"
    resource: "../sources/hadzhiyska-2026.md"
    title: "Precision kinematic Sunyaev-Zel'dovich measurements across halo mass and redshift with DESI DR2 and ACT DR6. II. Bright galaxy survey and emission-line galaxies"
    author: "human:hadzhiyska-b"
    last_modified: 2026-01-01T00:00:00Z
  - id: "qu-2026a"
    resource: "../sources/qu-2026a.md"
    title: "Precision kinematic Sunyaev-Zel'dovich measurements across halo mass and redshift with DESI DR2 and ACT DR6. I. Luminous red galaxies"
    author: "human:qu-f-j"
    last_modified: 2026-01-01T00:00:00Z
  - id: "ried-guachalla-2025"
    resource: "../sources/ried-guachalla-2025.md"
    title: "Backlighting extended gas halos around luminous red galaxies: Kinematic Sunyaev-Zel'dovich effect from DESI Y1 and ACT data"
    author: "human:ried-guachalla-bernardita"
    last_modified: 2025-01-01T00:00:00Z
  - id: "sailer-2025"
    resource: "../sources/sailer-2025.md"
    title: "Cosmological constraints from the cross-correlation of DESI Luminous Red Galaxies with CMB lensing from Planck PR4 and ACT DR6"
    author: "human:sailer-noah"
    last_modified: 2025-01-01T00:00:00Z
  - id: "siegel-2026a"
    resource: "../sources/siegel-2026a.md"
    title: "Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters"
    author: "human:siegel-jared-c"
    last_modified: 2026-01-01T00:00:00Z
---

# DESI Galaxies Cross-Correlate with ACT kSZ and CMB Lensing

## Summary

Cross-correlations between galaxy samples from the [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) and cosmic microwave background (CMB) maps from the [Atacama Cosmology Telescope (ACT)](../entities/act.md) connect galaxy positions and reconstructed velocities to both ionized baryon distributions via the [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) (specifically the kinematic SZ, or kSZ, effect) and total projected matter via [CMB Lensing](../concepts/cmb-lensing.md).[^ried-guachalla-2025][^sailer-2025][^qu-2026a][^hadzhiyska-2026] Spectroscopic DESI Y1 and DR2 tracers—including Luminous Red Galaxies (LRGs), Bright Galaxy Survey (BGS) galaxies, and Emission-Line Galaxies (ELGs)—enable line-of-sight peculiar velocity reconstruction for velocity-weighted stacking and harmonic-space kSZ cross-correlations on ACT Data Release 6 (DR6) temperature maps.[^ried-guachalla-2025][^qu-2026a][^hadzhiyska-2026]

Complementing these gaseous-halo measurements, tomographic cross-correlation of photometric LRGs from the DESI Legacy Imaging Survey DR9 with ACT DR6 and [Planck](../entities/planck.md) PR4 CMB lensing convergence maps constrains late-time structure growth on linear scales, while joint analyses combining ACT DR6 CMB lensing or weak lensing with DESI kSZ break degeneracies between host halo mass, satellite fraction, and [Baryonic Feedback](../concepts/baryonic-feedback.md).[^sailer-2025][^hadzhiyska-2026][^siegel-2026a]

## Key Differences

Because the kSZ effect and CMB lensing respond to different physical components of DESI-traced dark matter halos, cross-correlating [DESI](../entities/desi.md) with [ACT](../entities/act.md) spans two complementary observational regimes:

- **Kinematic SZ cross-correlations (DESI spectroscopic tracers $\times$ ACT DR6 temperature):** Weight ACT DR6 temperature cutouts (via compensated aperture photometry, CAP) or harmonic-space templates ($C_\ell^{\,g\tau}$) by line-of-sight peculiar velocities reconstructed from spectroscopic DESI galaxies to isolate the ionized electron density profile around halos and constrain AGN-driven gas expulsion.[^ried-guachalla-2025][^qu-2026a][^hadzhiyska-2026]
- **CMB lensing cross-correlations (DESI imaging/spectroscopic tracers $\times$ ACT DR6 $\kappa$):** Correlate projected galaxy overdensities with ACT DR6 CMB lensing convergence maps (alongside *Planck* PR4) to measure total halo masses in joint kSZ analyses and constrain cosmological structure growth ($S_8$) on linear scales ($k < 0.1\,h\,\mathrm{Mpc}^{-1}$) after marginalizing over Hybrid Effective Field Theory (HEFT) uncertainties.[^sailer-2025][^hadzhiyska-2026]

## Evidence

- **DESI Y1 LRGs $\times$ ACT DR6 kSZ ($S/N = 9.8$):** Cross-matching $>800{,}000$ spectroscopic DESI Y1 LRGs with ACT DR6 temperature maps over $\geq 4{,}000\ \mathrm{deg}^2$ yields a stacked CAP kSZ detection of $S/N = 9.8$ ($S/N \approx 10$), disfavoring a dark-matter-tracing profile at $99.5\%$ confidence ($\mathrm{PTE} = 0.005$) and showing higher kSZ amplitudes for higher stellar mass and brighter $g, r, z$ absolute magnitudes without significant redshift evolution.[^ried-guachalla-2025]
- **DESI DR2 LRGs $\times$ ACT DR6 kSZ ($18\sigma$):** Extending to $2.4$ million spectroscopic DESI DR2 LRGs yields $18\sigma$ kSZ detections in both harmonic-space momentum-weighted cross-correlations and real-space CAP stacking, with $\mathrm{SNR} \approx 5$--$10$ across four redshift bins and amplitude evolution tracking the expected decline in mean halo mass at fixed comoving number density.[^qu-2026a] Forward-modeling $C_\ell^{ge}$ with a 10D Gaussian Process emulator (`class-sz`, six [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) parameters and four generalized [NFW Profile](../concepts/nfw-profile.md) gas parameters) demonstrates strong deviations from dark-matter NFW profiles and favors feedback efficiencies stronger than the Battaglia profile in group-scale halos ($M_{200c} \sim 10^{13}$--$10^{14}~M_\odot$).[^qu-2026a]
- **DESI DR2 BGS and ELGs $\times$ ACT DR6 kSZ + CMB lensing:** Splitting DESI DR2 `BGS_BRIGHT-20.2` ($M_r < -20.2$, $z \lesssim 0.4$) and `ELG_LOPnotQSO` ($0.8 < z < 1.5$) samples by `CIGALE` stellar mass yields kSZ SNRs up to $\sim 9$ (BGS) and $\sim 7.5$ (ELGs; real-space `dynesty` GNFW fit $\mathrm{SNR} = 7.49$ for ELG all, $\chi^2_{\rm null} = 56.71$, $\chi^2_{\rm bf} = 0.64$), the first kSZ detection in ELGs.[^hadzhiyska-2026] Jointly interpreting kSZ with ACT DR6 CMB lensing indicates low virial-radius gas fractions in BGS halos (consistent with AGN feedback) and higher gas fractions pointing to weaker feedback in ELG host halos.[^hadzhiyska-2026]
- **Joint DESI+ACT kSZ, X-ray, and weak lensing ($>8\sigma$ feedback tension):** Combining DESI+ACT and [SDSS](../entities/sdss.md)+ACT kSZ profiles with [eROSITA](../entities/erosita.md) eRASS1 gas fractions and [DES](../entities/des.md)/[KiDS](../entities/kids.md)/[HSC](../entities/hsc.md) [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) across $M_{500} = 10^{13\text{--}14}\,M_\odot$ and $0 < z < 1$ shows that combined kSZ measurements are $>8\sigma$ discrepant with the fiducial $1\,\mathrm{Gpc}^3$ [FLAMINGO](../entities/flamingo.md) simulation, instead matching the strongest-feedback FLAMINGO variant (which suppresses the matter power spectrum by $\sim 10\%$ at $k = 1\,h\,\mathrm{Mpc}^{-1}$).[^siegel-2026a]
- **DESI Legacy Survey DR9 LRGs $\times$ ACT DR6 CMB lensing:** Cross-correlating four photometric LRG redshift bins ($0.4 \lesssim z \lesssim 1$, surface density $500\text{ deg}^{-2}$, $0.3\%$ stellar contamination, calibrated with $2.3$ million DESI spectra) over $7900\text{ deg}^2$ of overlap with ACT DR6 (and $16600\text{ deg}^2$ with *Planck* PR4) achieves $70\%$ of its raw SNR at $k < 0.3\,h\,\mathrm{Mpc}^{-1}$ for $\ell_{\rm max} = 600$, while constraining $S_8$ primarily from linear scales ($k < 0.1\,h\,\mathrm{Mpc}^{-1}$) after HEFT marginalization.[^sailer-2025]

## Tradeoffs / Physical Mechanism

- **Mass--feedback degeneracy breaking:** The kSZ signal is proportional to the product of free-electron optical depth and peculiar velocity and therefore depends on host halo mass, satellite fraction, and radial gas redistribution.[^qu-2026a][^hadzhiyska-2026][^siegel-2026a] Pairing DESI kSZ profiles with ACT DR6 CMB lensing or overlapping optical galaxy-galaxy lensing anchors the mean halo mass and satellite fraction, isolating the impact of [Baryonic Feedback](../concepts/baryonic-feedback.md) across halo mass and galaxy type.[^hadzhiyska-2026][^siegel-2026a]
- **Real-space CAP vs. harmonic-space kSZ estimators:** Real-space CAP stacking directly measures angular gas profiles around reconstructed velocity-weighted tracers, whereas harmonic-space momentum-weighted cross-correlations yield nearly uncorrelated bandpowers across angular scales that integrate naturally with large-scale structure and CMB lensing cross-correlation pipelines.[^qu-2026a][^hadzhiyska-2026]
- **Cosmological vs. astrophysical scale separation:** In DESI LRG $\times$ ACT DR6 CMB lensing, marginalizing over higher-order HEFT astrophysical nuisance parameters (counterterms and shot noise) shifts sensitivity toward linear scales ($k < 0.1\,h\,\mathrm{Mpc}^{-1}$) to test the [S8 Tension](../concepts/s8-tension.md) robustly against baryonic uncertainties, whereas DESI $\times$ ACT kSZ specifically targets smaller scales around $R_{500}$ and beyond to measure the baryon expulsion driving $\sim 10\%$ matter power suppression at $k = 1\,h\,\mathrm{Mpc}^{-1}$.[^sailer-2025][^siegel-2026a]

## Related

- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — provides spectroscopic LRG, BGS, and ELG velocity-reconstructed samples and Legacy Survey DR9 imaging LRGs
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — provides DR6 high-resolution CMB temperature and CMB lensing convergence maps
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — physical scattering mechanism underlying the DESI $\times$ ACT kSZ gas measurements
- [CMB Lensing](../concepts/cmb-lensing.md) — gravitational lensing signal cross-correlated with DESI LRGs and combined with kSZ for halo mass anchoring
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN-driven gas expulsion beyond the dark matter halo probed by DESI $\times$ ACT kSZ
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint kSZ, X-ray, and lensing framework breaking mass and feedback degeneracies
- [S8 Tension](../concepts/s8-tension.md) — cosmological growth tension tested by DESI LRG $\times$ ACT DR6 / *Planck* PR4 CMB lensing
- [Planck](../entities/planck.md) — provides PR4 CMB lensing maps jointly analyzed with ACT DR6 in DESI LRG cross-correlations
- [FLAMINGO](../entities/flamingo.md) — hydrodynamical simulation suite compared against DESI+ACT kSZ, eROSITA, and GGL observations
- [Illustris](../entities/illustris.md) — hydrodynamical simulation compared against DESI Y1 $\times$ ACT DR6 kSZ profiles
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — future survey whose [redMaGiC](../entities/redmagic.md) sample is forecast to reach $S/N \sim 48$--$50$ in kSZ cross-correlation

## Source History

- [ried-guachalla-2025](../sources/ried-guachalla-2025.md) — first $S/N = 9.8$ DESI Y1 LRG $\times$ ACT DR6 kSZ detection, preliminary BGS/ELG kSZ measurements, and DESI Y3 / Rubin-LSST forecasts
- [sailer-2025](../sources/sailer-2025.md) — tomographic DESI Legacy Survey DR9 LRG $\times$ ACT DR6 and *Planck* PR4 CMB lensing cross-correlation with HEFT modeling
- [siegel-2026a](../sources/siegel-2026a.md) — joint DESI+ACT and SDSS+ACT kSZ, eROSITA eRASS1 X-ray, and DES/KiDS/HSC galaxy-galaxy lensing test against FLAMINGO feedback variants
- [qu-2026a](../sources/qu-2026a.md) — $18\sigma$ DESI DR2 LRG $\times$ ACT DR6 kSZ measurement in harmonic and configuration space with `class-sz` GP emulator constraints
- [hadzhiyska-2026](../sources/hadzhiyska-2026.md) — DESI DR2 BGS and ELG $\times$ ACT DR6 kSZ detections ($S/N \sim 9$ and $\sim 7.5$) jointly interpreted with ACT DR6 CMB lensing

[^hadzhiyska-2026]: Precision kinematic Sunyaev-Zel'dovich measurements across halo mass and redshift with DESI DR2 and ACT DR6. II. Bright galaxy survey and emission-line galaxies. human:hadzhiyska-b. 2026.
[^qu-2026a]: Precision kinematic Sunyaev-Zel'dovich measurements across halo mass and redshift with DESI DR2 and ACT DR6. I. Luminous red galaxies. human:qu-f-j. 2026.
[^ried-guachalla-2025]: Backlighting extended gas halos around luminous red galaxies: Kinematic Sunyaev-Zel'dovich effect from DESI Y1 and ACT data. human:ried-guachalla-bernardita. 2025.
[^sailer-2025]: Cosmological constraints from the cross-correlation of DESI Luminous Red Galaxies with CMB lensing from Planck PR4 and ACT DR6. human:sailer-noah. 2025.
[^siegel-2026a]: Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters. human:siegel-jared-c. 2026.
