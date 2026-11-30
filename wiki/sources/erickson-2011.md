---
type: Source
title: "Influence of Projection in Cluster Cosmology Studies"
description: "Quantifies cosmological parameter biases and forecast degradations from line-of-sight projection in optical-IR cluster surveys using a Gaussian mixture mass-observable model."
tags: ["cluster-cosmology", "projection-effects", "mass-richness-relation"]
aliases: ["2011PhRvD..84j3506E", "1106.3067"]
bibcode: "2011PhRvD..84j3506E"
arxiv: "1106.3067"
doi: ""
year: 2011
first_author: "Brandon M. S. Erickson"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011PhRvD..84j3506E"
sources:
  - id: "raw"
    resource: "../../raw/2011PhRvD..84j3506E"
    title: "Influence of Projection in Cluster Cosmology Studies"
    author: "human:erickson"
    last_modified: "2011-01-01T00:00:00Z"
---

# Brandon M. S. Erickson (2011): Influence of Projection in Cluster Cosmology Studies

## Summary
Line-of-sight projection in optical and near-infrared galaxy cluster surveys blends physically distinct halos within long redshift-space cylinders (up to $\sim 500\,h^{-1}\,{\rm Mpc}$ at $z=1$), skewing the mass--observable relation $p(M_{\rm obs}|M,z)$ by creating a sub-population of severely boosted systems.[^raw] Rather than modeling non-Gaussianity via a truncated Edgeworth expansion, this work introduces a two-component Gaussian mixture model in log-mass combining a dominant "clean" log-normal population with a minority "blended" population parameterized by eight additional degrees of freedom describing the redshift-dependent blend fraction $\gamma(z)$, mass bias, and scatter.[^raw]

Using a Fisher matrix forecast for a 5000 deg$^2$ DES+VISTA-like survey extending to $z_{\rm max}=1.1$ with an equivalent mass threshold $M_{\rm th} = 10^{13.7}\,h^{-1}\,M_\odot$ and [Planck](../entities/planck.md) priors, the authors evaluate both the systematic bias induced by fitting a projection-free single-Gaussian model to a projected population and the statistical degradation from marginalizing over the eight new blending parameters.[^raw] Tuning the blend fraction to [Millennium Simulation](../entities/millennium.md) optical cluster-finding results (where blending rises from $11\%$ at $z=0.4$ to $22\%$ at $z=1.0$), they show that ignoring projection biases dark energy constraints by several times the forecast uncertainty, while calibrating the blending parameters to $\sim 5\%$ restores nearly projection-free precision.[^raw]

## Key Claims & Measurements
- **Reference survey configuration:** 5000 deg$^2$ (500 pixels of 10 deg$^2$), $z \le 1.1$ in 11 bins ($\Delta z = 0.1$), and 10 observable bins of width $\Delta_{\ln M_{\rm obs}} = 0.2$ above $M_{\rm th} = 10^{13.7}\,h^{-1}\,M_\odot$, assuming a WMAP5 fiducial cosmology ($\Omega_{\rm DE} = 0.742$, $w = -1$, $\sigma_8 = 0.796$) and baseline clean scatter $\sigma_0 = 0.5$ ($\sigma_0^2 = 0.25$).[^raw]
- **Blended fraction calibration:** Optical red-sequence cluster finding in the [Millennium Simulation](../entities/millennium.md) yields a blended cluster fraction rising from $11\%$ at $z = 0.4$ to $22\%$ at $z = 1.0$, which is matched by the mixture model with $\gamma_0 = 0$ and $\gamma_1 = 0.15$.[^raw]
- **Cosmological bias from ignoring projection:** Fitting a projection-free (single-Gaussian) model to data generated with the fiducial projection model induces biases of $\Delta w = 0.1$ and $\Delta \Omega_{\rm DE} = -0.04$, corresponding to $2.4$ and $2.8$ times previous forecast uncertainties, respectively, under [Planck](../entities/planck.md) priors.[^raw]
- **Uncertainty degradation with free blending parameters:** Marginalizing over the eight new projection degrees of freedom with [Planck](../entities/planck.md) priors degrades the forecast uncertainties on $w$ and $\Omega_{\rm DE}$ by a factor of $\sim 2.4$ relative to the projection-free case.[^raw]
- **Impact of priors on blending parameters:** Knowing the eight blending parameters at the $5\%$ ($0.05$) level limits dark energy constraint degradation to $\lesssim 10\%$ relative to projection-free forecasts.[^raw] Applying $0.05$ priors to $\gamma(z)$ alone or to both $\gamma(z)$ and $\ln M_{\rm bias, b}$ limits the degradation in $\sigma(w)$ to factors of $2.0$ and $1.5$, respectively (compared to $2.4$ with all parameters free).[^raw]

## Key Equations & Formalism
- **Clean log-normal mass--observable likelihood:**
  $$p(M_{\rm obs} | M, z) = \frac{1}{\sqrt{2\pi \sigma_{\ln M}^2(M,z)}} \exp\left[-x^2\right], \qquad x \equiv \frac{\ln M_{\rm obs} - \ln M - \ln M_{\rm bias}(M,z)}{\sqrt{2\sigma_{\ln M}^2(M,z)}}$$
  where $\ln M_{\rm bias}(M,z) = B_0 + B_1 \ln(1+z)$ and $\sigma_{\ln M}^2(M,z) = \sigma_0^2 + \sum_{i=1}^{3} s_i z^i$.[^raw]
- **Gaussian mixture model for projection:**
  $$p(M_{\rm obs} | M, z) = \left(1 - \gamma(z)\right) G_{\rm clean} + \gamma(z) G_{\rm blend}$$
  where $G_{\rm clean}$ and $G_{\rm blend}$ are log-normal distributions and $\gamma(z) = \gamma_0 + \gamma_1 \ln(1+z) e^{-z}$ is the blend factor.[^raw]
- **Blended component bias and variance:**
  $$\ln M_{\rm bias, b}(z) = \mu_0 + \alpha \ln(1+z) + \beta (\ln M - \ln M_{\rm th})$$
  $$\sigma_{\ln M, {\rm b}}^2(M,z) = \sigma_{\rm b}^2 + s_z z + s_M (\ln M - \ln M_{\rm th})$$
  with default pessimistic scatter $\sigma_{\rm b}^2 = 2\sigma_0^2$, $\beta = s_z = s_M = 0$, and three evolution pairs $\{\mu_0, \alpha\} \in \{(0.75, 0), (0.5, 0.5), (0.25, 1.0)\}$.[^raw]
- **Sample covariance of cluster counts:**
  $$S_{ij}^{\alpha\beta} = b_{\alpha,i} \overline{N}_{\alpha,i} b_{\beta,j} \overline{N}_{\beta,j} \int \frac{d^3 k}{(2\pi)^3} W_i^*({\bf k}) W_j({\bf k}) \sqrt{P_i(k) P_j(k)}$$
  where $b_{\alpha,i}(z)$ is the mean linear cluster bias using the Sheth--Tormen halo bias fit, $W_i({\bf k})$ is the top-hat pixel/redshift window function, and $P_i(k)$ is the linear matter power spectrum.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | True host halo mass | $h^{-1}\,M_\odot$ |
| $M_{\rm obs}$ | Observed cluster mass proxy (richness) | $h^{-1}\,M_\odot$ |
| $M_{\rm th}$ | Survey observed mass threshold | $10^{13.7}\,h^{-1}\,M_\odot$ |
| $\gamma(z)$ | Blend factor (fraction of halos in blended component) | dimensionless |
| $\gamma_0, \gamma_1$ | Constant and redshift-evolving blend factor parameters | dimensionless |
| $f_{\rm blend}$ | Fraction of detected clusters above $M_{\rm th}$ that are blended | dimensionless |
| $\sigma_0$ | Baseline log-normal mass scatter for clean clusters | dimensionless ($\sigma_0 = 0.5$) |
| $\sigma_{\rm b}$ | Baseline log-normal mass scatter for blended clusters | dimensionless ($\sigma_{\rm b}^2 = 2\sigma_0^2$) |
| $\mu_0, \alpha, \beta$ | Blended component log-mass bias offset, $z$-slope, and $M$-slope | dimensionless |
| $s_z, s_M$ | Linear redshift and log-mass evolution of blended variance | dimensionless |
| $\Omega_{\rm DE}$ | Dark energy density parameter | dimensionless |
| $w$ | Dark energy equation of state parameter | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) and [VISTA](../entities/vista.md) — combined survey geometry (5000 deg$^2$, $z_{\rm max}=1.1$) used to define the reference forecast.[^raw]
- [Millennium Simulation](../entities/millennium.md) — red-sequence cluster-finding results from Cohn et al. (2007) used to tune the blended fraction $\gamma(z)$ and scatter $\sigma_{\rm b}^2$.[^raw]
- [Planck](../entities/planck.md) — Fisher prior matrix applied to all cosmological parameters; also referenced for SZ follow-up of optical [maxBCG](../entities/maxbcg.md) clusters and ESZ double/triple systems.[^raw]
- [WMAP](../entities/wmap.md) — WMAP5 fiducial cosmological parameters.[^raw]
- [CMBfast](../entities/cmbfast.md) — version 4.5.1 used to compute linear matter transfer functions.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — reference survey and ongoing simulation tests of cluster finders.[^raw]
- [Millennium Simulation](../entities/millennium.md) — N-body simulation basis for the $z=0.4$–$1.0$ blended fraction calibration.[^raw]
- [Planck](../entities/planck.md) — CMB priors and SZ cluster observations.[^raw]
- [maxBCG](../entities/maxbcg.md) — [SDSS](../entities/sdss.md) optical cluster catalog used to motivate baseline scatter $\sigma_0 = 0.5$ and empirical $\sim 10\%$ blending.[^raw]
- [SDSS](../entities/sdss.md) — optical survey hosting [maxBCG](../entities/maxbcg.md).[^raw]
- [WMAP](../entities/wmap.md) — source of fiducial cosmological parameters.[^raw]
- [LSST](../entities/rubin-lsst.md), [Euclid](../entities/euclid.md), and [Pan-STARRS](../entities/pan-starrs.md) — upcoming optical/NIR surveys expected to detect hundreds of thousands of clusters.[^raw]
- [XMM-Newton](../entities/xmm-newton.md), [Spitzer](../entities/spitzer.md), [ACT](../entities/act.md), and [SPT](../entities/spt-sz.md) — multi-wavelength X-ray, IR, and SZ facilities/surveys for follow-up and blending characterization.[^raw]

## Concepts Covered
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight blending of distinct halos into single optical clusters.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — cosmological constraints from cluster number counts and sample variance.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — non-Gaussian mixture modeling of $p(M_{\rm obs}|M,z)$.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — optical richness as a mass proxy susceptible to line-of-sight boosts.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — selection and scatter modifications from projected blends.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function convolved with $p(M_{\rm obs}|M,z)$.[^raw]
- [Dark Energy](../concepts/dark-energy.md) and [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — biases and forecast degradations on $\Omega_{\rm DE}$ and $w$.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Fisher matrix forecasting with counts and sample covariance.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) and [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — X-ray/SZ comparisons and follow-up to constrain blending.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — finite color-width cylinder lengths driving redshift-dependent blending.[^raw]

## Limitations & Caveats
- The mixture model is illustrative rather than tuned to a specific survey's full mock sky catalog; survey-specific cluster finders and simulations are required to calibrate $\gamma(z)$ and the blended mass bias/scatter.[^raw]
- The baseline clean scatter $\sigma_0 = 0.5$ (from early [maxBCG](../entities/maxbcg.md) $N_{\rm gal}$) may be conservative compared to improved richness estimators with scatter $\sim 0.2$–$0.3$.[^raw]
- Radial scales for observed and intrinsic richness measures are assumed to be aligned when defining blended versus clean clusters (a cluster is blended if no single halo contributes $\ge M_{\rm obs}/2$).[^raw]
- The exponential factor $e^{-z}$ in $\gamma(z) = \gamma_0 + \gamma_1 \ln(1+z) e^{-z}$ is an ad hoc regularization at high redshift.[^raw]

## Key Figures
- `proj.eps` — Fraction of blended clusters $f_{\rm blend}$ above the survey threshold $M_{\rm th}$ as a function of redshift for $\gamma_1 = 0.05, 0.15, 0.25$ and three $\{\mu_0, \alpha\}$ evolution models, compared against Millennium Simulation data points at $z=0.4, 0.7, 1.0$.[^raw]
- `05priors.eps` — Forecast parameter constraints/errors under $0.05$ priors on blending parameters (detailed caption not included in provided excerpt).[^raw]
- `deltas.eps` — Cosmological parameter biases/shifts induced by assuming a projection-free model (detailed caption not included in provided excerpt).[^raw]
- `shiftedcounts.eps` — Shifted cluster number counts comparing clean and blended components (detailed caption not included in provided excerpt).[^raw]
- `subsetpriors.eps` — Forecast uncertainty in $w$ as a function of priors applied to subsets of the eight blending parameters (detailed caption not included in provided excerpt).[^raw]

[^raw]: Brandon M. S. Erickson (2011). "Influence of Projection in Cluster Cosmology Studies." 2011PhRvD..84j3506E.
