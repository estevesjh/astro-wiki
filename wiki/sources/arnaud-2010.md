---
type: Source
title: "The universal galaxy cluster pressure profile from a representative sample of nearby systems (REXCESS) and the Y<SUB>SZ</SUB> - M<SUB>500</SUB> relation"
description: "Derives a universal galaxy cluster pressure profile and calibrates the Y_SZ-M_500 and Y_SZ-L_X scaling relations using XMM-Newton observations of the representative REXCESS sample combined with numerical simulations."
tags: ["cluster-cosmology", "pressure-profile", "sunyaev-zeldovich-effect", "x-ray-observations"]
aliases: ["2010A&A...517A..92A", "0910.1234"]
bibcode: "2010A&A...517A..92A"
arxiv: "0910.1234"
doi: "10.1051/0004-6361/200913416"
year: 2010
first_author: "Arnaud, M."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:27Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010A&A...517A..92A"
sources:
  - id: "raw"
    resource: "../../raw/2010A&A...517A..92A"
    title: "The universal galaxy cluster pressure profile from a representative sample of nearby systems (REXCESS) and the Y<SUB>SZ</SUB> - M<SUB>500</SUB> relation"
    author: "human:arnaud"
    last_modified: "2010-01-01T00:00:00Z"
---

# Arnaud (2010): The universal galaxy cluster pressure profile from a representative sample of nearby systems (REXCESS) and the Y<SUB>SZ</SUB> - M<SUB>500</SUB> relation

## Summary
This paper investigates the regularity and scaling of galaxy cluster intracluster medium (ICM) pressure profiles using [REXCESS](../entities/rexcess.md), a representative sample of 33 local ($z < 0.2$) clusters drawn from the [REFLEX](../entities/reflex.md) catalogue and observed with [XMM-Newton](../entities/xmm-newton.md) (with two bimodal/supercluster systems, RXCJ0956.4-1004 and J2157.4-0747, excluded from the analysis).[^raw] Spanning $10^{14}\,{\rm M_\odot} < M_{500} < 10^{15}\,{\rm M_\odot}$, the individual pressure profiles are scaled by mass and redshift according to the standard self-similar model, with $M_{500}$ estimated iteratively from an updated $M_{500}$--$Y_{\rm X}$ relation calibrated on 20 relaxed clusters.[^raw] Beyond $0.2\,R_{500}$, the dispersion about the average scaled pressure profile is less than 30%, while larger core scatter reflects differences between concentrated cool-core clusters and shallower morphologically disturbed systems.[^raw]

Comparing the observed scaled profiles against three independent sets of numerical simulations reveals good agreement outside the core, with simulations agreeing within 20% over $[0.1\text{--}3]\,R_{500}$ and lying parallel to the [REXCESS](../entities/rexcess.md) average profile with a $\sim 10\%$ offset when scaled by hydrostatic mass.[^raw] Combining the observational average profile in $[0.03\text{--}1]\,R_{500}$ with the simulation average in $[1\text{--}4]\,R_{500}$ and fitting a generalised [NFW Profile](../concepts/nfw-profile.md) yields a dimensionless universal pressure profile up to the cluster boundary.[^raw] This universal profile is used to predict both the spherically integrated Compton parameter $Y_{\rm sph}(R)$ and the cylindrically integrated [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) signal $Y_{\rm cyl}(R) = Y_{\rm SZ} D_{\rm A}^2$ as functions of $M_{500}$ and soft-band X-ray luminosity $L_{\rm X}$ for arbitrary apertures.[^raw]

## Key Claims & Measurements
- **Low outer dispersion:** Beyond $0.2\,R_{500}$, the dispersion around the average scaled pressure profile is less than 30%, increasing inward to $\sim 80\%$ at $0.03\,R_{500}$ due to cool-core versus disturbed cluster variations (yet remaining smaller than density/entropy scatter because density and temperature deviations anti-correlate inside $0.2\,R_{500}$).[^raw]
- **Residual mass dependence:** The scaled pressure profiles show a residual mass-dependence slope of $\sim 0.12$, consistent with the empirical non-standard slope of the $M_{500}$--$Y_{\rm X}$ relation, with the departure decreasing with radius and consistent with zero at $R_{500}$.[^raw]
- **Updated $M_{500}$--$Y_{\rm X}$ calibration:** From 20 relaxed clusters (8 from Arnaud et al. 2007 plus 12 relaxed [REXCESS](../entities/rexcess.md) systems with mass profiles measured down to $\delta = 550$), BCES orthogonal regression yields a slope of $0.561 \pm 0.018$ and normalisation $10^{14.567 \pm 0.010}\,h_{70}^{-1}\,{\rm M_\odot}$ at $Y_{\rm X} = 2 \times 10^{14}\,h_{70}^{-5/2}\,{\rm M_\odot\,keV}$ (within $\sim 2\sigma$ of the standard self-similar slope $3/5$, which gives normalisation $10^{14.561 \pm 0.009}\,h_{70}^{-1}\,{\rm M_\odot}$).[^raw]
- **Tight $Y_{\rm sph}(R_{500})$--$Y_{\rm X}$ relation:** Direct spherical integration of the observed profiles yields a $Y_{\rm sph}(R_{500})$--$Y_{\rm X}$ dispersion consistent with $<5\%$ statistical scatter, demonstrating that pressure profile shape variations add negligible intrinsic scatter to $Y_{\rm sph}(R_{500})$--$M_{500}$ relative to $Y_{\rm X}$--$M_{500}$.[^raw]
- **Aperture & model comparisons:** The total-to-$R_{500}$ integrated Compton parameter ratio from the universal profile is $I(5)/I(1) = 1.796$.[^raw] Relative to a fully standard self-similar model, total $Y_{\rm SZ}$ differs by $-19\%$ to $+6\%$ across $[10^{14}\text{--}10^{15}]\,{\rm M_\odot}$, while $Y$--$L_{\rm X}$ differs by $<5\%$ across $[0.1\text{--}10] \times 10^{44}\,{\rm erg\,s^{-1}}$.[^raw]
- **Isothermal $\beta$-model bias & HSE mass bias:** An isothermal $\beta$-model overestimates $Y$ at fixed mass by nearly a factor of two at $2\,R_{500}$.[^raw] Relating the derived $Y_{\rm SZ}$--$M_{500}$ relation (calibrated on hydrostatic masses of relaxed systems) to true mass requires correcting for the hydrostatic mass bias at $R_{500}$, typically $\sim 13\%$ in numerical simulations.[^raw]

## Key Equations & Formalism
- **Link between integrated Compton parameter $Y_{\rm SZ}$ and X-ray proxy $Y_{\rm X}$:**
  $$\frac{Y_{\rm SZ} D_{\rm A}^2}{Y_{\rm X}} = \frac{\sigma_{\rm T}}{m_{\rm e} c^2}\frac{1}{\mu_{\rm e} m_{\rm p}} \frac{\langle n_{\rm e} T\rangle}{\langle n_{\rm e}\rangle_{R_{500}} T_{\rm X}}$$
  where $\sigma_{\rm T}$ is the Thomson cross-section, $m_{\rm e}$ is the electron rest mass, $m_{\rm p}$ is the proton mass, $\mu_{\rm e}$ is the mean molecular weight per electron, $D_{\rm A}$ is the angular diameter distance, and angle brackets denote volume-averaged quantities.[^raw]
- **Updated empirical $M_{500}$--$Y_{\rm X}$ relation (free slope):**
  $$h(z)^{2/5}\,M_{500} = 10^{14.567\pm0.010}\left[\frac{Y_{\rm X}}{2\times10^{14}\,h_{70}^{-5/2}\,{\rm M_\odot\,keV}}\right]^{0.561\pm0.018}\,h_{70}^{-1}\,{\rm M_\odot}$$
  where $h(z) = H(z)/H_0$ is the dimensionless Hubble parameter for $H_0 = 70\,{\rm km\,s^{-1}\,Mpc^{-1}}$, $\Omega_{\rm M} = 0.3$, $\Omega_\Lambda = 0.7$.[^raw]
- **Standard-slope ($3/5$) $M_{500}$--$Y_{\rm X}$ relation:**
  $$h(z)^{2/5}\,M_{500} = 10^{14.561\pm0.009}\left[\frac{Y_{\rm X}}{2\times10^{14}\,h_{70}^{-5/2}\,{\rm M_\odot\,keV}}\right]^{3/5}\,h_{70}^{-1}\,{\rm M_\odot}$$
  used as the self-similar baseline comparison.[^raw]
- **Scaled pressure profile and characteristic self-similar pressure $P_{500}$:**
  $$p(x) = \frac{P(r)}{P_{500}}, \qquad x = \frac{r}{R_{500}}$$
  $$P_{500} = 1.65\times10^{-3}\,h(z)^{8/3}\,\left[\frac{M_{500}}{3\times10^{14}\,h_{70}^{-1}\,{\rm M_\odot}}\right]^{2/3}\,h_{70}^{2}\,{\rm keV\,cm^{-3}}$$
  reflecting the purely gravitational self-similar mass and redshift scaling.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Total mass within overdensity $\delta = 500$ relative to $\rho_{\rm c}(z)$ | $h_{70}^{-1}\,{\rm M_\odot}$ |
| $R_{500}$ | Cluster radius enclosing mean density $500\,\rho_{\rm c}(z)$ | Mpc (or $h_{70}^{-1}\,{\rm Mpc}$) |
| $x$ | Dimensionless scaled radius $r / R_{500}$ | dimensionless |
| $P(r)$ | Electron thermal pressure profile $n_{\rm e}(r) T(r)$ | ${\rm keV\,cm^{-3}}$ |
| $P_{500}$ | Characteristic self-similar pressure at $R_{500}$ | $h_{70}^{2}\,{\rm keV\,cm^{-3}}$ |
| $p(x)$ | Dimensionless scaled pressure profile $P(r) / P_{500}$ | dimensionless |
| $n_{\rm e}(r)$ | Electron number density profile | ${\rm cm^{-3}}$ |
| $T_{\rm X}$ | Spectroscopic temperature in $[0.15\text{--}0.75]\,R_{500}$ | keV |
| $Y_{\rm X}$ | X-ray Compton-parameter analogue $M_{\rm g,500} T_{\rm X}$ | $h_{70}^{-5/2}\,{\rm M_\odot\,keV}$ |
| $Y_{\rm sph}(R)$ | Spherically integrated Compton parameter within radius $R$ | ${\rm Mpc^2}$ (or ${\rm arcmin^2\,Mpc^2}$) |
| $Y_{\rm cyl}(R)$ | Cylindrically integrated Compton parameter $Y_{\rm SZ}(R) D_{\rm A}^2$ | ${\rm Mpc^2}$ |
| $L_{\rm X}$ | Soft-band X-ray luminosity | ${\rm erg\,s^{-1}}$ |
| $\langle w \rangle$ | X-ray centroid shift morphological indicator | units of $R_{500}$ |

## Data, Mocks & Tools Used
- [REXCESS](../entities/rexcess.md) — representative sample of 33 local ($z < 0.2$) galaxy clusters (31 analysed after excluding two supercluster/bimodal systems) providing deprojected gas density and 3D temperature profiles.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory used to obtain the [REXCESS](../entities/rexcess.md) imaging and spectroscopic observations.[^raw]
- [REFLEX](../entities/reflex.md) — parent X-ray cluster catalogue from which [REXCESS](../entities/rexcess.md) was drawn by luminosity alone.[^raw]
- [Chandra](../entities/chandra.md) — comparison X-ray data for hot relaxed clusters from prior literature.[^raw]
- [WMAP](../entities/wmap.md) — prior CMB stacking analyses of cluster SZ pressure profiles discussed in context.[^raw]
- **SZA** (`entities/sza`, candidate) — Sunyaev-Zel'dovich Array observations of 3 high-mass clusters compared against the universal profile predictions.[^raw]
- [Planck](../entities/planck.md) — upcoming all-sky SZ survey highlighted as a primary target application for the calibrated $Y_{\rm SZ}$--$M_{500}$ relation.[^raw]

## Entities Mentioned
- [REXCESS](../entities/rexcess.md) — primary X-ray cluster sample.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray telescope providing the primary observations.[^raw]
- [REFLEX](../entities/reflex.md) — parent catalogue for [REXCESS](../entities/rexcess.md).[^raw]
- [Chandra](../entities/chandra.md) — X-ray observatory used in prior relaxed-cluster pressure studies.[^raw]
- [Planck](../entities/planck.md) — CMB/SZ mission expected to detect massive high-$z$ clusters.[^raw]
- [WMAP](../entities/wmap.md) — CMB mission used in earlier SZ stacking studies.[^raw]
- **SZA** (`entities/sza`, candidate) — interferometric SZ array providing initial $Y_{\rm SZ}(R_{500})$ comparison data.[^raw]

## Concepts Covered
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — thermal SZ Compton parameter $y$ and integrated $Y_{\rm SZ}$ derived from the universal pressure profile.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — generalised NFW (gNFW) functional form fitted to the hybrid observed+simulated pressure profile.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — $\sim 13\%$ offset between true mass and X-ray hydrostatic mass at $R_{500}$ required when applying the $Y_{\rm SZ}$--$M_{500}$ relation to true-mass predictions.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — cross-calibration linking X-ray $Y_{\rm X}$, $L_{\rm X}$, and SZ $Y_{\rm SZ}$ mass proxies.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — cosmological motivation for calibrating cluster mass-observable relations for SZ surveys.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — non-gravitational gas physics affecting core pressure scatter and deviations from self-similar scaling.[^raw]

## Limitations & Caveats
- **Azimuthal averaging & outskirts:** Pressure profiles interior to $R_{500}$ are derived from azimuthally averaged X-ray spectra; while spectroscopic projection bias is corrected, azimuthal temperature variations are not.[^raw] Beyond $R_{500}$, the universal profile relies on numerical simulations, and slower electron-ion equilibration in the outskirts could lower electron pressure and total $Y_{\rm SZ}$ if $T_{\rm e} < T_{\rm i}$.[^raw]
- **Hydrostatic mass calibration:** The $M_{500}$--$Y_{\rm X}$ baseline is calibrated from X-ray hydrostatic mass estimates of relaxed clusters, so the resulting $Y_{\rm SZ}$--$M_{500}$ relation is technically a $Y$--X-ray mass relation and must be corrected for hydrostatic mass bias ($\sim 13\%$) when predicting true masses.[^raw]
- **Redshift evolution:** Because [REXCESS](../entities/rexcess.md) is a local ($z < 0.2$) sample, redshift evolution of the pressure profile shape and $Y_{\rm SZ}$--$M_{500}$ relation is assumed to follow standard self-similar $h(z)$ scaling and remains to be tested at high $z$.[^raw]

## Key Figures
- `Fig_P.eps` — Individual [REXCESS](../entities/rexcess.md) physical pressure profiles $P(r)$ colour-coded by spectroscopic temperature $T_{\rm X}$.[^raw]
- `Fig_Pscdynbis.eps` — Scaled pressure profiles $P(r)/P_{500}$ versus $r/R_{500}$ colour-coded by dynamical state (cool-core, disturbed, and intermediate), with average profile, $\pm 1\sigma$ dispersion, and subsample ratios.[^raw]
- `Fig_Tscdyn.eps` — Scaled temperature profiles colour-coded by dynamical state.[^raw]
- `Fig_comp_standnonstand_profa.eps` — Scaled pressure profiles colour-coded by $T_{\rm X}$ and radial mass-dependence fits.[^raw]
- `Fig_comp_standnonstand_profb.eps` — Companion panel to `Fig_comp_standnonstand_profa.eps` comparing scaled pressure profile mass dependence.[^raw]
- `Fig_comp_standnonstand_profc.eps` — Companion panel to `Fig_comp_standnonstand_profa.eps` comparing scaled pressure profile mass dependence.[^raw]
- `Fig_comp_standnonstand_profd.eps` — Companion panel to `Fig_comp_standnonstand_profa.eps` comparing scaled pressure profile mass dependence.[^raw]
- `Fig_comp_standnonstand_law_ratio.eps` — Ratio between non-standard and standard self-similar scaling laws.[^raw]
- `Fig_compdatachandra.eps` — Comparison of [REXCESS](../entities/rexcess.md) scaled pressure profiles with [Chandra](../entities/chandra.md) observations.[^raw]
- `Fig_compdatasimul.eps` — Comparison of observed scaled pressure profiles with numerical simulation profiles across $[0.03\text{--}4]\,R_{500}$.[^raw]
- `Fig_fit1.eps` — Generalised NFW model fit to the hybrid observed-plus-simulated universal pressure profile.[^raw]
- `Fig_YSZYX.eps` — Observed $Y_{\rm sph}(R_{500})$--$Y_{\rm X}$ scaling relation.[^raw]
- `Fig_YSZM.eps` — $Y_{\rm sph}(R_{500})$--$M_{500}$ and $Y_{\rm SZ}$--$M_{500}$ scaling relations compared with the universal profile prediction.[^raw]
- `Fig_YSZLX.eps` — $Y_{\rm sph}(R_{500})$--$L_{\rm X}$ and $Y_{\rm SZ}$--$L_{\rm X}$ scaling relations.[^raw]
- `Fig_Ysphprofile.eps` — Integrated Compton parameter $Y_{\rm sph}(R)$ radial profile.[^raw]

[^raw]: Arnaud, M. (2010). "The universal galaxy cluster pressure profile from a representative sample of nearby systems (REXCESS) and the Y<SUB>SZ</SUB> - M<SUB>500</SUB> relation." 2010A&A...517A..92A.
