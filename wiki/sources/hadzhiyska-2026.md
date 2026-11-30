---
type: Source
title: "Precision kinematic Sunyaev-Zel'dovich measurements across halo mass and redshift with DESI DR2 and ACT DR6. II. Bright galaxy survey and emission-line galaxies"
description: "First high-significance spectroscopic stacked kinematic Sunyaev-Zel'dovich measurements of circumgalactic gas profiles around DESI DR2 BGS and ELG galaxies using ACT DR6 temperature and CMB lensing maps."
tags: ["ksz", "baryonic-feedback", "desi-dr2", "act-dr6", "circumgalactic-medium"]
aliases: ["2026PhRvD.114h3541H", "2604.19745"]
bibcode: "2026PhRvD.114h3541H"
arxiv: "2604.19745"
doi: "10.48550/arXiv.2604.19745"
year: 2026
first_author: "Hadzhiyska, B."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:19:19Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026PhRvD.114h3541H"
sources:
  - id: "raw"
    resource: "../../raw/2026PhRvD.114h3541H"
    title: "Precision kinematic Sunyaev-Zel'dovich measurements across halo mass and redshift with DESI DR2 and ACT DR6. II. Bright galaxy survey and emission-line galaxies"
    author: "human:hadzhiyska"
    last_modified: "2026-01-01T00:00:00Z"
---

# Hadzhiyska (2026): Precision kinematic Sunyaev-Zel'dovich measurements across halo mass and redshift with DESI DR2 and ACT DR6. II. Bright galaxy survey and emission-line galaxies

## Summary
This paper presents the first high-significance spectroscopic stacked kinematic Sunyaev--Zel'dovich (kSZ) measurements of the circumgalactic gas distribution around Bright Galaxy Survey (BGS) and Emission-Line Galaxy (ELG) tracers by combining Dark Energy Spectroscopic Instrument (DESI) Data Release 2 (DR2) with Atacama Cosmology Telescope (ACT) Data Release 6 (DR6) temperature maps.[^raw] Using reconstructed line-of-sight velocities from spectroscopic DESI galaxies in both real space (compensated aperture photometry, CAP) and harmonic space ($C_\ell^{\,g\tau}$), the authors map the ionized baryon distribution across halo mass and redshift, extending spectroscopic kSZ measurements beyond the Luminous Red Galaxies (LRGs) studied in Paper I.[^raw]

To connect the kSZ signal to the underlying halo mass and gas-to-mass ratio, the authors split both BGS (`BGS_BRIGHT-20.2`, $M_r < -20.2$, $z \lesssim 0.4$) and ELG (`ELG_LOPnotQSO`, $0.8 < z < 1.5$) samples into stellar-mass bins using physical properties from the DESI DR2 `CIGALE` value-added catalog, and jointly interpret the kSZ profiles with ACT DR6 CMB lensing measurements.[^raw] They find that BGS host halos exhibit relatively low gas fractions around the virial radius compared to standard expectations—likely driven by active galactic nuclei (AGN) feedback—with hints that higher-mass halos retain more baryons, whereas ELG host halos show the first kSZ detection of circumgalactic gas in star-forming systems with relatively high gas fractions pointing toward weaker feedback at their mass scale.[^raw]

## Key Claims & Measurements
- **Detection significance:** Stacked kSZ signals reach signal-to-noise ratios (SNRs) of up to $\sim 9$ for BGS and $\sim 7.5$ for ELGs in optimal stellar-mass selections, representing the first kSZ detection for ELGs and, together with Paper I, the most significant kSZ detections from any spectroscopic survey to date.[^raw]
- **Real-space GNFW fits (ELG samples):** Direct real-space CAP fits with `dynesty` yield $\mathrm{SNR} = 7.49$ ($\chi^2_{\rm null} = 56.71$, $\chi^2_{\rm bf} = 0.64$) for ELG (all), $\mathrm{SNR} = 7.25$ ($\chi^2_{\rm null} = 53.23$, $\chi^2_{\rm bf} = 0.73$) for ELG ($\log M_\star > 9.0$), and $\mathrm{SNR} = 6.30$ ($\chi^2_{\rm null} = 46.56$, $\chi^2_{\rm bf} = 6.91$) for ELG ($\log M_\star > 9.5$).[^raw]
- **Real-space GNFW fits (BGS samples):** Real-space CAP fits yield $\mathrm{SNR} = 8.33$ ($\chi^2_{\rm null} = 78.38$, $\chi^2_{\rm bf} = 8.95$) for BGS (all), $\mathrm{SNR} = 8.36$ ($\chi^2_{\rm null} = 76.61$, $\chi^2_{\rm bf} = 6.78$) for BGS ($\log M_\star > 10.0$), $\mathrm{SNR} = 8.23$ ($\chi^2_{\rm null} = 80.77$, $\chi^2_{\rm bf} = 13.07$) for BGS ($\log M_\star > 10.5$), $\mathrm{SNR} = 8.04$ ($\chi^2_{\rm null} = 68.28$, $\chi^2_{\rm bf} = 3.59$) for BGS ($\log M_\star > 11.0$), and $\mathrm{SNR} = 7.17$ ($\chi^2_{\rm null} = 58.17$, $\chi^2_{\rm bf} = 6.71$) for BGS ($\log M_\star > 11.25$).[^raw]
- **GNFW parameter constraints (real space):** Across the ELG and BGS subsamples, the posterior means and $68\%$ confidence intervals span $\log_{10}\rho_0 \in [5.78 \pm 0.55,\, 6.32 \pm 0.62]$, $\alpha \in [0.210 \pm 0.026,\, 0.214 \pm 0.026]$, $\beta \in [3.75 \pm 0.59,\, 4.07 \pm 0.75]$, and $\log_{10}A_{\rm k2h} \in [-0.77 \pm 0.19,\, -0.29 \pm 0.41]$.[^raw]
- **Baryon retention and feedback trends:** BGS galaxies show low gas fractions around the virial radius (consistent with strong AGN feedback, with higher-mass halos retaining a larger baryon fraction), whereas ELGs exhibit relatively high gas fractions suggesting weaker AGN and supernova feedback at lower halo masses and $z \sim 1$.[^raw]
- **Real- vs. harmonic-space consistency and null tests:** Real-space CAP and harmonic-space $C_\ell^{\,g\tau}$ GNFW fits yield consistent SNRs and $\mathcal{O}(1\sigma)$ parameter agreement, and $10{,}000$ velocity-shuffling realizations plus random-position offset tests confirm no detectable systematic bias in the reconstructed-velocity stacking pipeline.[^raw]

## Key Equations & Formalism
- **Outer asymptotic scaling of the GNFW gas density profile:**
  $$\rho_{\rm gas} \propto \rho_0\, r^{-\beta}$$
  where $\rho_0$ is the gas density normalization, $r$ is the radial distance from the halo center, and $\beta$ is the outer power-law slope; the full GNFW + two-halo model fitted in the paper additionally includes the transition parameter $\alpha$ and two-halo amplitude $A_{\rm k2h}$, producing a prominent $\rho_0$--$\beta$ degeneracy over the probed radial range.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\star$ | Galaxy stellar mass from CIGALE SED fits | $M_\odot$ (often $\log_{10} M_\star$) |
| $M_r$ | Absolute $r$-band magnitude cut for `BGS_BRIGHT-20.2` ($M_r < -20.2$) | mag |
| $\rho_0$ | GNFW gas density profile normalization | $\log_{10}\rho_0$ |
| $\alpha$ | GNFW intermediate-to-outer transition slope parameter | dimensionless |
| $\beta$ | GNFW outer radial density slope ($\rho_{\rm gas} \propto \rho_0 r^{-\beta}$) | dimensionless |
| $A_{\rm k2h}$ | Two-halo kSZ contribution amplitude | dimensionless ($\log_{10} A_{\rm k2h}$) |
| $C_\ell^{\,g\tau}$ | Harmonic-space galaxy--optical-depth cross-power spectrum | dimensionless |
| $r / r_{\rm fid}$ | Normalized radial coordinate for CAP stacked profiles | dimensionless |
| $\chi^2_{\rm null}$ | Chi-squared relative to the null (zero-signal) hypothesis | dimensionless (7 data points in real space) |
| $\chi^2_{\rm bf}$ | Best-fit chi-squared for the GNFW model | dimensionless |

## Data, Mocks & Tools Used
- [DESI](../entities/desi.md) — DESI DR2 spectroscopic catalogs for `BGS_BRIGHT-20.2` ($z \lesssim 0.4$) and `ELG_LOPnotQSO` ($0.8 < z < 1.5$), plus reconstructed line-of-sight velocities.[^raw]
- [ACT](../entities/act.md) — ACT DR6 harmonic-space Internal Linear Combination (hILC) temperature map, single-frequency 90 GHz and 150 GHz maps for foreground checks, and ACT DR6 CMB lensing maps.[^raw]
- [WISE](../entities/wise.md) — $W1$--$W4$ infrared photometry combined with $g, r, z$ optical bands in the DESI DR2 `CIGALE` value-added catalog ($\sim 26$ million galaxies).[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 cosmology assumed by the DESI DR2 `CIGALE` value-added catalog.[^raw]
- **CIGALE** (`entities/cigale`, candidate) — SED-fitting code used to derive stellar masses, star-formation rates, and AGN fractions for DESI DR2 galaxies.[^raw]
- **dynesty** (`entities/dynesty`, candidate) — Nested sampling package used to sample the four-parameter GNFW + two-halo posterior in both real and harmonic space.[^raw]
- **DESI Legacy Imaging Surveys** (`entities/desi-legacy-imaging-surveys`, candidate) — Parent optical imaging used for DESI BGS and ELG target selection.[^raw]

## Entities Mentioned
- [DESI](../entities/desi.md) — Primary spectroscopic galaxy survey (`BGS_BRIGHT-20.2` and `ELG_LOPnotQSO` in DR2).
- [ACT](../entities/act.md) — Primary CMB temperature and CMB lensing survey (DR6).
- [WISE](../entities/wise.md) — Infrared photometry used in `CIGALE` SED fitting.
- [WMAP](../entities/wmap.md) — Reference WMAP7 cosmology for the `CIGALE` VAC.
- **CIGALE** (`entities/cigale`, candidate) — SED fitting tool for stellar mass and AGN properties.
- **dynesty** (`entities/dynesty`, candidate) — Nested sampler for GNFW parameter inference.

## Concepts Covered
- **Kinematic Sunyaev-Zel'dovich Effect** (`concepts/kinematic-sunyaev-zeldovich-effect`, candidate) — Primary observable tracing free-electron momentum and ionized gas profiles around galaxies.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and supernova feedback redistributing baryons to $\sim 1$--few virial radii and suppressing gas fractions.
- [CMB Lensing](../concepts/cmb-lensing.md) — Stacked ACT DR6 CMB lensing combined with kSZ as a proxy for the gas-to-mass ratio.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Galaxy-halo connection calibrated via kSZ and CMB lensing for previously unconstrained stellar-mass subsamples.
- [Halo Model](../concepts/halo-model.md) — 1-halo GNFW + 2-halo ($A_{\rm k2h}$) modeling of the stacked gas distribution.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Downstream weak-lensing observable affected by baryonic suppression on mildly non-linear scales.
- [S_8 Tension](../concepts/s8-tension.md) — Cosmological parameter ($S_8$) sensitive to unmodeled baryonic effects.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Highly correlated real-space CAP covariance matrices across 7 radial bins and harmonic-space covariances.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Nested sampling with `dynesty` for GNFW parameter posteriors.

## Limitations & Caveats
- **GNFW parameter degeneracies and weak individual constraints:** At the current SNR, $\rho_0$ and $\beta$ are strongly degenerate ($\rho_{\rm gas} \propto \rho_0 r^{-\beta}$), while the transition parameter $\alpha$ and two-halo amplitude $A_{\rm k2h}$ remain largely unconstrained with broad marginalized posteriors; this shallow likelihood surface also causes small shifts between real- and harmonic-space posterior means for BGS.[^raw]
- **Potential residual foregrounds in BGS $\log M_\star > 10.0$:** The second radial bin of the BGS $\log M_\star > 10.0$ CAP profile is systematically lower than in other bins and shows a discrepancy between 90 GHz and 150 GHz single-frequency ACT maps, suggesting possible residual foreground contamination in the fiducial hILC map.[^raw]
- **Correlated real-space bins:** Although the real-space CAP fits formally have 7 data points, strong off-diagonal correlations in the covariance matrix yield reduced $\chi^2$ values well below unity, meaning the effective number of independent degrees of freedom is substantially smaller than 7.[^raw]
- **No full joint kSZ + CMB lensing fit:** The analysis uses the ratio of kSZ to stacked CMB lensing as a proxy for the gas-to-mass ratio rather than performing a full joint likelihood fit of both probes.[^raw]

## Key Figures
- `CAP_BGS_BRIGHT-20.2.pdf` — Real-space stacked CAP kSZ profiles and best-fit GNFW models for BGS samples.[^raw]
- `CAP_ELG_LOPnotqso.pdf` — Real-space stacked CAP kSZ profiles and best-fit GNFW models for ELG samples.[^raw]
- `cap_cov_BGS_BRIGHT-20.2_logm11.25.png` — Real-space CAP covariance matrix for BGS ($\log M_\star > 11.25$).[^raw]
- `cl_BGS_BRIGHT-20.2.pdf` — Harmonic-space $C_\ell^{\,g\tau}$ measurements for BGS samples.[^raw]
- `cl_BGS_BRIGHT-20.2_random.pdf` — Harmonic-space random-position null test for BGS.[^raw]
- `cl_BGS_BRIGHT-20.2_shuffle.pdf` — Harmonic-space velocity-shuffling null test for BGS.[^raw]
- `cl_ELG_LOPnotqso.pdf` — Harmonic-space $C_\ell^{\,g\tau}$ measurements for ELG samples.[^raw]
- `cl_ELG_LOPnotqso_random.pdf` — Harmonic-space random-position null test for ELG.[^raw]
- `cl_ELG_LOPnotqso_shuffle.pdf` — Harmonic-space velocity-shuffling null test for ELG.[^raw]
- `cl_ksz_cov_BGS_BRIGHT-20.2_logm11.25.png` — Harmonic-space kSZ covariance matrix for BGS ($\log M_\star > 11.25$).[^raw]
- `corner_BGS_BRIGHT-20.2_logm10.00.png` — `dynesty` posterior corner plot comparing real- and harmonic-space GNFW fits for BGS ($\log M_\star > 10.0$).[^raw]
- `corner_ELG_LOPnotqso_logm9.00.png` — `dynesty` posterior corner plot comparing real- and harmonic-space GNFW fits for ELG ($\log M_\star > 9.0$).[^raw]
- `dndz.pdf` — Redshift distributions of the DESI DR2 BGS and ELG samples.[^raw]
- `fgas_BGS_BRIGHT-20.2.pdf` — Inferred gas fraction constraints for BGS stellar-mass samples.[^raw]
- `fgas_ELG_LOPnotqso.pdf` — Inferred gas fraction constraints for ELG stellar-mass samples.[^raw]

[^raw]: Hadzhiyska, B. (2026). "Precision kinematic Sunyaev-Zel'dovich measurements across halo mass and redshift with DESI DR2 and ACT DR6. II. Bright galaxy survey and emission-line galaxies." 2026PhRvD.114h3541H.
