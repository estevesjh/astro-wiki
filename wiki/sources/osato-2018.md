---
type: Source
title: "Strong orientation dependence of surface mass density profiles of dark haloes at large scales"
description: "Quantifies how the alignment of dark matter halo major axes with the line of sight biases projected surface mass density profiles from 0.1 to 100 Mpc/h, shifting inferred halo bias by up to ~30% and two-halo mass estimates by up to a factor of two."
tags: ["weak-lensing", "halo-model", "projection-effects"]
aliases: ["2018MNRAS.477.2141O", "1712.00094"]
bibcode: "2018MNRAS.477.2141O"
arxiv: "1712.00094"
doi: ""
year: 2018
first_author: "Ken Osato"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:14:22Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.477.2141O"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.477.2141O"
    title: "Strong orientation dependence of surface mass density profiles of dark haloes at large scales"
    author: "human:osato"
    last_modified: "2018-01-01T00:00:00Z"
---

# Ken Osato (2018): Strong orientation dependence of surface mass density profiles of dark haloes at large scales

## Summary
This paper investigates how the projected surface mass density profiles $\Sigma(R)$ of cluster-scale dark matter haloes depend on the viewing angle of the halo major axis relative to the line of sight.[^raw] Using 24 realizations of $2048^3$-particle, $1\,\mathrm{Gpc}/h$ $N$-body simulations at $z=0$, the author bins haloes with $M_{\mathrm{vir}} \ge 10^{14}\,M_\odot/h$ by mass and by the directional cosine $\cos i$ between their major axis (measured via an iterative reduced inertia tensor) and the line-of-sight direction.[^raw]

While the 3D spherically averaged halo-matter cross power spectrum is confirmed to be independent of halo orientation, the projected surface mass density profile $\Sigma(R)$ exhibits a strong orientation dependence across all studied scales from $0.1$ to $100\,\mathrm{Mpc}/h$.[^raw] Haloes whose major axes align with the line of sight ($\cos i \sim 1$) show systematically higher $\Sigma(R)$ amplitudes than the orientation-averaged profile, not only in the one-halo regime (due to halo triaxiality) but also in the two-halo regime out to $100\,\mathrm{Mpc}/h$.[^raw]

Fitting the simulated profiles with a halo model comprising a truncated Baltz–Marshall–Oguri (BMO) one-halo profile and a linear two-halo term reveals that the large-scale orientation dependence acts approximately as a multiplicative shift in the linear halo bias $b$.[^raw] The author traces this effect to an anisotropic 3D halo-matter cross-correlation function with a wide-opening-angle quadrupole pattern aligned with the halo major axis (elliptical isoamplitude axis ratio $q \sim 0.55$ up to $\sim 100\,\mathrm{Mpc}/h$), driven by coupling to the large-scale tidal field, and discusses implications for lensing-selected clusters, optically selected clusters, quasars, redshift-space clustering, and intrinsic alignments.[^raw]

## Key Claims & Measurements
- When halo major axes are aligned with the line of sight ($\cos i \sim 1$), projected surface mass density profiles $\Sigma(R)$ have higher amplitudes than the orientation average over all studied scales from $0.1$ to $100\,\mathrm{Mpc}/h$.[^raw]
- Fitting $\Sigma(R)$ over $0.05 < R/[\mathrm{Mpc}/h] < 30.0$ with a halo model shows that the linear halo bias $b$ from the two-halo term can be overestimated or underestimated by up to $\sim 30\%$ depending on the viewing angle.[^raw]
- The $\sim 30\%$ shift in inferred halo bias translates into a bias in two-halo-derived halo mass estimates of up to a factor of two, which is substantially larger than the one-halo inferred mass bias of at most $\sim 20\%$.[^raw]
- Three-dimensional halo-matter cross power spectra measured across five orientation bins show no orientation dependence, with variations well below the statistical scatter across the 24 simulation realizations.[^raw]
- The large-scale orientation dependence originates from an anisotropic 3D halo-matter cross-correlation function whose isoamplitude contours out to $\sim 100\,\mathrm{Mpc}/h$ are approximated by an ellipse with axis ratio $q \sim 0.55$.[^raw]
- Using subhaloes ($M_{\mathrm{vir}} > 5 \times 10^{11}\,M_\odot/h$) within $1\,\mathrm{Mpc}/h$ projected radius and $r_\parallel < 50\,\mathrm{Mpc}/h$ in the $[10^{14}, 5 \times 10^{14}]\,M_\odot/h$ halo mass bin, the mean projected member separation $R_{\mathrm{mem}}$ depends very little on halo orientation $\cos i$, which is insufficient to explain the large halo-bias variation attributed to assembly bias in Miyatake et al. (2016).[^raw]

## Key Equations & Formalism
- Halo-model decomposition of the surface mass density profile into one-halo and two-halo terms:
  $$\Sigma(R) = \Sigma^{\mathrm{1h}}(R) + \Sigma^{\mathrm{2h}}(R)$$
  $$\Sigma^{\mathrm{1h}}(R) = \int_{-\infty}^{\infty} \mathrm{d}\Pi \, \rho_{\mathrm{h}}\!\left(\sqrt{R^2 + \Pi^2}\right), \qquad \Sigma^{\mathrm{2h}}(R) = \bar{\rho}_{\mathrm{m0}} b \int_0^\infty \frac{k\,\mathrm{d}k}{2\pi}\, P_{\mathrm{lin}}(k; z) J_0(kR)$$
  where $\Pi$ is the line-of-sight separation, $\rho_{\mathrm{h}}(r)$ is the 3D halo density profile, $\bar{\rho}_{\mathrm{m0}}$ is the present-day mean matter density, $b$ is the linear halo bias, $P_{\mathrm{lin}}(k; z)$ is the linear matter power spectrum, and $J_0$ is the zeroth-order Bessel function.[^raw]
- Truncated BMO halo density profile adopted for the one-halo term:
  $$\rho_{\mathrm{h}}(r) = \frac{\rho_s}{(r/r_s)(1 + r/r_s)^2} \left(\frac{r_t^2}{r^2 + r_t^2}\right)^n$$
  with $n = 2$ and truncation radius $r_t = 2.7 r_{\mathrm{vir}}$, where $\rho_s$ is the scale density and $r_s = r_{\mathrm{vir}}/c_{\mathrm{vir}}$ is the scale radius.[^raw]
- Relation between the excess surface mass density measured by tangential shear and $\Sigma(R)$:
  $$\Delta\Sigma(R) = \bar{\Sigma}(<R) - \Sigma(R)$$
  where $\bar{\Sigma}(<R)$ is the mean surface mass density within projected radius $R$.[^raw]
- Iterative reduced inertia tensor used to determine halo principal axes and axis ratios:
  $$\mathcal{M}_{ij}^{(k)} = \sum_{p=1}^{N} m_{\mathrm{particle}} \frac{R^{(k)}_{p,i} R^{(k)}_{p,j}}{\left(\tilde{R}^{(k)}_p\right)^2}$$
  where $\bm{R}^{(k)}_p = (X^{(k)}_p, Y^{(k)}_p, Z^{(k)}_p)$ are particle coordinates in the principal frame of step $k-1$ and $\tilde{R}^{(k)}_p$ is the triaxial radius computed using axis ratios $q^{(k-1)}$ and $s^{(k-1)}$ for particles within $\tilde{R}^{(k)}_p < r_{\mathrm{vir}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Sigma(R)$ | Mean-subtracted projected surface mass density profile | $M_\odot\,h\,\mathrm{Mpc}^{-2}$ |
| $\Delta\Sigma(R)$ | Excess surface mass density profile, $\bar{\Sigma}(<R) - \Sigma(R)$ | $M_\odot\,h\,\mathrm{Mpc}^{-2}$ |
| $R$ | Projected transverse radius from halo center | $\mathrm{Mpc}/h$ |
| $\Pi$ | Line-of-sight separation | $\mathrm{Mpc}/h$ |
| $M_{\mathrm{vir}}$ | Halo virial mass | $M_\odot/h$ |
| $r_{\mathrm{vir}}$ | Halo virial radius | $\mathrm{Mpc}/h$ |
| $c_{\mathrm{vir}}$ | Halo concentration parameter, $r_{\mathrm{vir}}/r_s$ | dimensionless |
| $r_t$ | BMO profile truncation radius ($r_t = 2.7 r_{\mathrm{vir}}$ for $n=2$) | $\mathrm{Mpc}/h$ |
| $b$ | Linear halo bias | dimensionless |
| $P_{\mathrm{lin}}(k; z)$ | Linear matter power spectrum at redshift $z$ | $(\mathrm{Mpc}/h)^3$ |
| $\cos i$ | Directional cosine between halo major axis and line of sight | dimensionless |
| $q,\, s$ | Minor-to-major ($q$) and intermediate-to-major ($s$) axis ratios | dimensionless |
| $\mathcal{M}_{ij}^{(k)}$ | Iterative reduced inertia tensor at step $k$ | $M_\odot/h$ |
| $R_{\mathrm{mem}}$ | Average projected separation of member galaxies | $\mathrm{Mpc}/h$ |

## Data, Mocks & Tools Used
- [Gadget-2](../entities/gadget-2.md) — Tree-PM $N$-body code used to run 24 realizations of $2048^3$ particles in a $1\,\mathrm{Gpc}/h$ box from $z_{\mathrm{ini}} = 60$ to $z = 0$ ($m_{\mathrm{particle}} = 1.02 \times 10^{10}\,M_\odot/h$).[^raw]
- [Rockstar](../entities/rockstar.md) — Halo finder used to identify haloes with $M_{\mathrm{vir}} \ge 10^{14}\,M_\odot/h$ ($\gtrsim 10^4$ particles) and subhaloes ($M_{\mathrm{vir}} > 5 \times 10^{11}\,M_\odot/h$).[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used to compute the linear matter power spectrum $P_{\mathrm{lin}}(k; z)$ for the two-halo model.[^raw]
- [Planck](../entities/planck.md) — Source of the fiducial flat $\Lambda$CDM cosmological parameters ($H_0 = 67.27\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_{\mathrm{m}} = 0.3156$, $\Omega_{\mathrm{b}} = 0.04917$, $n_{\mathrm{s}} = 0.9645$, $A_{\mathrm{s}} = 2.2065 \times 10^{-9}$).[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Ongoing wide-field imaging survey where stacked weak lensing orientation bias is relevant.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Ongoing wide-field imaging survey where stacked weak lensing orientation bias is relevant.[^raw]
- [Gadget-2](../entities/gadget-2.md) — $N$-body simulation code.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder.[^raw]
- [CAMB](../entities/camb.md) — Linear power spectrum code.[^raw]
- [Planck](../entities/planck.md) — CMB cosmology baseline.[^raw]

## Concepts Covered
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Core observable $\Delta\Sigma(R)$ related directly to $\Sigma(R)$.[^raw]
- [Halo Model](../concepts/halo-model.md) — 1-halo (BMO) + 2-halo decomposition used to fit $\Sigma(R)$ and infer $M_{\mathrm{vir}}$, $c_{\mathrm{vir}}$, and $b$.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Base halo density profile modified via BMO truncation ($r_t = 2.7 r_{\mathrm{vir}}$).[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight selection and projection bias along the halo major axis.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Orientation-dependent selection in optically selected and lensing-selected cluster samples.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Correlation between halo shapes and surrounding large-scale matter distribution.[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — Tested whether orientation bias in $R_{\mathrm{mem}}$ could mimic the Miyatake et al. (2016) assembly bias signal.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Linear halo bias $b$ shifted by up to $\sim 30\%$ under orientation selection.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Concentration $c_{\mathrm{vir}}$ fitted alongside $M_{\mathrm{vir}}$ and $b$ in the halo model.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Stacked weak lensing around foreground galaxies and clusters.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Discussed as potentially correlated with halo shapes via the large-scale tidal and velocity fields.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Noted in the context of quasar clustering and lensing measurements.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Proposed future regime to test whether halo-matter orientation correlations persist or vanish due to mass conservation.[^raw]

## Limitations & Caveats
- The $\chi^2$ fits of $\Sigma(R)$ over $0.05 < R/[\mathrm{Mpc}/h] < 30.0$ ignore bin-to-bin covariance because 24 simulation realizations are too few to accurately estimate the full covariance matrix.[^raw]
- All simulation measurements are performed at $z = 0$ in dark-matter-only $N$-body simulations, without baryonic physics or explicit photometric cluster-finder modeling (such as red-sequence projection out to $250\,\mathrm{Mpc}/h$).[^raw]
- The simplified subhalo test for $R_{\mathrm{mem}}$ does not reproduce a strong orientation trend, indicating that any orientation bias in real optical cluster samples would depend on details of the cluster-finding algorithm rather than simple subhalo membership within $r_\parallel < 50\,\mathrm{Mpc}/h$.[^raw]
- The analysis does not extend beyond $100\,\mathrm{Mpc}/h$ to BAO scales to test whether mass conservation eliminates the cross-correlation at even larger separations.[^raw]

## Key Figures
- `Phm1.pdf`, `Phm2.pdf`, `Phm3.pdf` — 3D halo-matter cross power spectra across five orientation bins for $[10^{14}, 5 \times 10^{14}]$, $[5 \times 10^{14}, 10^{15}]$, and $[10^{15}, 10^{16}]\,M_\odot/h$, confirming isotropy in 3D.[^raw]
- `Sigma1.pdf`, `Sigma2.pdf`, `Sigma3.pdf` — Projected surface mass density profiles $\Sigma(R)$ across five $\cos i$ orientation bins and best-fit halo model curves (1-halo + 2-halo) for the three halo mass bins.[^raw]
- `Rmem.pdf` — Average projected member galaxy separation $R_{\mathrm{mem}}$ versus halo orientation $\cos i$ for $[10^{14}, 5 \times 10^{14}]\,M_\odot/h$ haloes.[^raw]
- `Sigma_slice0.pdf`, `Sigma_slice1.pdf`, `Sigma_slice2.pdf`, `Sigma_slice3.pdf`, `Sigma_slice4.pdf`, `Sigma_slice5.pdf`, `best_A.pdf`, `best_q.pdf` — Additional figure files present in the raw directory (details not included in the provided excerpt).[^raw]

[^raw]: Ken Osato (2018). "Strong orientation dependence of surface mass density profiles of dark haloes at large scales." 2018MNRAS.477.2141O.
