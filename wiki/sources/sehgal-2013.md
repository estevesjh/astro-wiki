---
type: Source
title: "The Atacama Cosmology Telescope: Relation Between Galaxy Cluster Optical Richness and Sunyaev-Zel'dovich Effect"
description: "Stacks ACT 148 and 218 GHz millimeter-wave maps on 474 optically-selected MaxBCG clusters and 52 X-ray-selected MCXC clusters, finding agreement for X-ray clusters but a significantly lower SZ signal than both expectations and Planck measurements for optical clusters."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "optical-selection"]
aliases: ["2013ApJ...767...38S", "1205.2369"]
bibcode: "2013ApJ...767...38S"
arxiv: "1205.2369"
doi: ""
year: 2013
first_author: "Neelima Sehgal"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013ApJ...767...38S"
sources:
  - id: "raw"
    resource: "../../raw/2013ApJ...767...38S"
    title: "The Atacama Cosmology Telescope: Relation Between Galaxy Cluster Optical Richness and Sunyaev-Zel'dovich Effect"
    author: "human:sehgal"
    last_modified: "2013-01-01T00:00:00Z"
---

# Neelima Sehgal (2013): The Atacama Cosmology Telescope: Relation Between Galaxy Cluster Optical Richness and Sunyaev-Zel'dovich Effect

## Summary
This paper measures the thermal Sunyaev-Zel'dovich (SZ) flux stacked on 474 optically-selected MaxBCG galaxy clusters in a $510~\mathrm{deg}^2$ Atacama Cosmology Telescope (ACT) Equatorial survey region overlapping Sloan Digital Sky Survey (SDSS) Stripe 82, as well as 52 X-ray-selected MCXC clusters across the ACT Equatorial and Southern ($455~\mathrm{deg}^2$) survey regions using 148 and 218 GHz maps from the 2008–2010 observing seasons.[^raw] Using a multi-frequency matched filter with the universal pressure profile of Arnaud et al. (2010), the authors recover the integrated Compton parameter $\tilde{Y}_{500}$ and compare the measurements against X-ray-calibrated model expectations and *Planck* stacking results.[^raw]

For the 52 X-ray-selected MCXC clusters, the measured ACT SZ flux agrees with expectations from the $Y_{500c}$–$M_{500c}$ scaling relation and *Planck* results, validating the ACT flux-recovery pipeline.[^raw] In contrast, the stacked SZ signal for the 474 optically-selected MaxBCG clusters is significantly lower than both model expectations (based on the Rozo et al. 2009 richness–mass relation) and the SZ flux measured by *Planck*.[^raw]

Because ACT has finer angular resolution than *Planck*, the authors test whether positional offsets between brightest cluster galaxies (BCGs) and SZ gas peaks can explain the lower ACT signal.[^raw] While the observed offset distribution between BCGs and X-ray peaks in 208 overlapping MaxBCG–MCXC clusters peaks within $0.2~\mathrm{Mpc}$ and is insufficient to explain the discrepancy, a uniform random offset distribution between $0$ and $1.5~\mathrm{Mpc}$ can reproduce both the ACT and *Planck* deficits.[^raw] Because such large offsets appear unlikely, the authors conclude that multiple effects—such as a lower mass–richness normalization, higher false-detection fraction, radio/infrared contamination, intrinsically lower SZ signal, or X-ray mass calibration differences—likely combine with miscentering to produce the observed discrepancy.[^raw]

## Key Claims & Measurements
- **X-ray cluster consistency:** Stacked ACT SZ measurements on 52 MCXC X-ray-selected clusters across $965~\mathrm{deg}^2$ ($510~\mathrm{deg}^2$ Equatorial + $455~\mathrm{deg}^2$ Southern; 74 MCXC clusters fall in the footprint) agree with the expected $Y_{500c}$–$M_{500c}$ relation.[^raw]
- **Optical cluster SZ deficit:** Stacked ACT SZ flux from 474 MaxBCG clusters in the $510~\mathrm{deg}^2$ Equatorial region (492 total in footprint, with only 6 in common with the 74 MCXC clusters) is significantly lower than both model expectations and the *Planck* recovered SZ signal.[^raw]
- **BCG–X-ray peak offset distribution:** Across 208 clusters common to both the MaxBCG and MCXC catalogs (100 rich with $N_{200m} \ge 35$ and 108 poor with $N_{200m} < 35$), the physical separation between the BCG and X-ray gas peak has a narrow distribution peaking within $0.2~\mathrm{Mpc}$.[^raw]
- **Miscentering test with simulations:** Embedding 446–447 simulated MaxBCG-like clusters into ACT maps shows unbiased $Y_{500}$ recovery when centers are known, and shows that the MaxBCG–MCXC X-ray offset distribution is too small to explain the observed ACT deficit.[^raw]
- **Required offset scale:** Assuming BCGs are offset from SZ maxima with a uniform random distribution between $0$ and $1.5~\mathrm{Mpc}$ can explain the entire SZ discrepancy for both ACT and *Planck*.[^raw]
- **Two-component test:** Lowering simulated cluster SZ signals to match *Planck* measurements and applying the observed BCG–X-ray offset distribution still yields a recovered ACT SZ signal at least a factor of two higher than measured by ACT.[^raw]

## Key Equations & Formalism
- **Multi-frequency matched filter:**
  $$\boldsymbol{\Psi}(\mathbf{k}) = \sigma^2_{\theta} [\mathbf{P}(\mathbf{k})]^{-1} \cdot \boldsymbol{\tau}(\mathbf{k}), \quad \tau_{\nu}(\mathbf{k}) = \tau'(\mathbf{k}) j_{\nu} B_{\nu}(\mathbf{k})$$
  where $\mathbf{P}(\mathbf{k})$ is the total noise power spectrum approximated by the data power spectrum, $j_{\nu}$ is the thermal SZ frequency dependence, $\tau'(\mathbf{k})$ is the Fourier-space cluster profile, $B_{\nu}(\mathbf{k})$ is the instrument beam, and $\sigma^2_{\theta}$ is the unbiased filter normalization.[^raw]
- **Universal 3D pressure profile (Arnaud et al. 2010):**
  $$P^{3D}(r) \propto \frac{1}{x^{\gamma}(1 + x^{\alpha})^{(\beta - \gamma)/\alpha}}$$
  where $x = r/r_s$, $r_s = R_{500c}/c_{500}$, $c_{500} = 1.156$, $\alpha = 1.0620$, $\beta = 5.4807$, and $\gamma = 0.3292$.[^raw]
- **Projected 2D SZ template and spherical conversion:**
  $$P^{2D}(\theta) = \int_0^{l_{\max}} 2\, P^{3D}\!\left(\sqrt{l^2 + \theta^2 D_A(z)^2}\right) dl, \quad Y^{sph}_{R_{500c}} = \frac{0.986}{1.814} Y^{cyl}_{5R_{500c}}$$
  where $l_{\max} = 5 R_{500c}$, $D_A(z)$ is the angular diameter distance, and the scaled integrated SZ flux is $\tilde{Y}_{500} \equiv Y_{500} E^{-2/3}(z) (D_A(z)/500~\mathrm{Mpc})^2$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500c}$ | Halo mass within $R_{500c}$ | $M_\odot$, mean density $500\rho_c(z)$ |
| $R_{500c}$ | Cluster radius enclosing $500\rho_c(z)$ | $\mathrm{Mpc}$ |
| $M_{200m}$ | Halo mass within $R_{200m}$ | $M_\odot$, mean density $200\rho_m(z)$ |
| $N_{200m}$ | MaxBCG optical richness within $R_{200m}$ | dimensionless ($L > 0.4 L_*$ in $i$ band) |
| $Y_{500c}$ | Integrated SZ flux within $R_{500c}$ | $\mathrm{Mpc}^2$ or $\mathrm{arcmin}^2$ |
| $\tilde{Y}_{500}$ | Redshift- and distance-scaled SZ flux | $Y_{500} E^{-2/3}(z) (D_A(z)/500~\mathrm{Mpc})^2$ |
| $D_A(z)$ | Angular diameter distance | $\mathrm{Mpc}$ |
| $E(z)$ | Dimensionless Hubble parameter | $[\Omega_m(1+z)^3 + \Omega_\Lambda]^{1/2}$ |
| $\boldsymbol{\Psi}(\mathbf{k})$ | Multi-frequency matched filter in Fourier space | filter units |
| $P^{3D}(r)$ | Three-dimensional electron pressure profile | arbitrary normalization |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — 148 and 218 GHz millimeter-wave maps (2008–2010 seasons) over $510~\mathrm{deg}^2$ Equatorial and $455~\mathrm{deg}^2$ Southern regions.[^raw]
- [MaxBCG](../entities/maxbcg.md) — Optically-selected cluster catalog from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR5 ($0.1 < z < 0.3$, $10 < N_{200m} < 190$), providing 474 stacked clusters in Stripe 82.[^raw]
- [MCXC](../entities/mcxc.md) — Meta-Catalog of X-ray detected Clusters (1743 clusters), providing 52 stacked clusters in ACT fields and 208 overlapping clusters with MaxBCG for offset analysis.[^raw]
- [Planck Collaboration](../entities/planck.md) — Six-channel HFI millimeter-wave SZ measurements used as a resolution and flux comparison benchmark.[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Primary millimeter-wave survey instrument.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical imaging survey (DR5 / Stripe 82) underlying MaxBCG.[^raw]
- [MaxBCG](../entities/maxbcg.md) — Optically-selected galaxy cluster catalog.[^raw]
- [MCXC](../entities/mcxc.md) — X-ray-selected cluster meta-catalog.[^raw]
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — X-ray survey contributing to MCXC and MaxBCG $L_{\rm X}$–$M$ stacking.[^raw]
- [Planck Collaboration](../entities/planck.md) — Full-sky CMB/SZ mission compared against ACT stacking.[^raw]
- [WMAP](../entities/wmap.md) — CMB satellite referenced for fiducial cosmology and prior optical SZ stacking.[^raw]
- [Chandra](../entities/chandra.md) — X-ray observatory used for $L_{\rm X}$–$M_{500c}$ calibration.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory underlying the REXCESS universal pressure profile.[^raw]
- [REXCESS](../entities/rexcess.md) — X-ray cluster sample used by Arnaud et al. (2010) to derive the pressure profile template.[^raw]
- [Millennium / Millennium-XXL simulations](../entities/millennium.md) — N-body simulations referenced regarding richness–mass normalization.[^raw]
- [SPTpol](../entities/sptpol.md) — Forthcoming polarized SZ survey cited for future follow-up.[^raw]
- **ACTPol** (`entities/actpol`, candidate) — Forthcoming polarized ACT survey cited for future follow-up.[^raw]

## Concepts Covered
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $N_{200m}$ as a cluster mass proxy in MaxBCG.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — $N_{200m}$–$M_{500c}$ scaling relation from Rozo et al. (2009) used to set cluster filter scales.[^raw]
- [Miscentering](../concepts/miscentering.md) — Physical or algorithmic offsets between BCGs and SZ/X-ray gas peaks attenuating stacked SZ signals.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint comparison of optical richness, X-ray luminosity, weak lensing, and SZ flux.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Potential impurity, false detections, or selection effects in optically-selected cluster samples.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Weak-lensing mass calibration underlying the MaxBCG richness–mass relation.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Redshift estimates used to compute $D_A(z)$ and $E(z)$ for MaxBCG clusters.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Non-thermal pressure and *Chandra* vs. *XMM-Newton* mass calibration differences.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Consistency of $\sigma_8$ constraints across optical and X-ray cluster samples.[^raw]
- [Sunyaev-Zel'dovich (SZ) Effect](../concepts/sunyaev-zeldovich-effect.md) — Thermal SZ flux $\tilde{Y}_{500}$ as a tracer of cluster gas pressure and mass.[^raw]

## Limitations & Caveats
- **Representativeness of X-ray–optical overlap:** The 208 clusters common to both MaxBCG and MCXC are selected by both optical and X-ray criteria and show no SZ discrepancy in *Planck*, so their narrow BCG–gas offset distribution may not represent the full MaxBCG catalog.[^raw]
- **Assumed universal pressure profile:** The matched filter assumes the Arnaud et al. (2010) pressure profile holds for optically-selected clusters; a broader gas profile would lower ACT recovery relative to *Planck*, though hydrostatic equilibrium would imply lower $M_{500c}$ and lower $\sigma_8$.[^raw]
- **Degenerate physical explanations:** Miscentering alone requires an unrealistically large $0$–$1.5~\mathrm{Mpc}$ uniform offset distribution, leaving open contributions from false detections ($>10\%$), richness–mass normalization shifts, radio/infrared point-source contamination, or X-ray instrument calibration offsets.[^raw]

## Key Figures
- `f1.eps` — Recovered $Y_{500}$ values (black circles) versus input values (blue squares) for 447 simulated MaxBCG-like clusters embedded at random locations in ACT 148 and 218 GHz maps.[^raw]
- `f2.eps` — Distribution of physical offsets between BCGs and X-ray gas peaks for 208 clusters in both MaxBCG and MCXC, split into rich ($N_{200m} \ge 35$, 100 clusters) and poor ($N_{200m} < 35$, 108 clusters) subsamples.[^raw]
- `f3.eps` — Recovered $Y_{500}$ values from 446 embedded simulated clusters when assumed centers are offset according to the Figure 2 BCG–X-ray distribution.[^raw]
- `f4.eps`, `f5.eps`, `f6.eps`, `f7a.eps`, `f7b.eps`, `f8.eps`, `f9.eps`, `f10.eps` — Additional analysis figures extracted in the raw directory (captions omitted in the provided text excerpt).[^raw]

[^raw]: Neelima Sehgal (2013). "The Atacama Cosmology Telescope: Relation Between Galaxy Cluster Optical Richness and Sunyaev-Zel'dovich Effect." 2013ApJ...767...38S.
