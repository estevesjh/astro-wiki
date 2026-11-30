---
type: Source
title: "LoCuSS: The Mass Density Profile of Massive Galaxy Clusters at z=0.2"
description: "Stacked Subaru/Suprime-Cam weak-lensing measurement of the mean mass density profile of 50 approximately mass-selected galaxy clusters at z=0.15-0.30, achieving sub-10% precision on NFW mass and concentration."
tags: ["cluster-cosmology", "weak-lensing", "density-profiles"]
aliases: ["2013ApJ...769L..35O", "1302.2728"]
bibcode: "2013ApJ...769L..35O"
arxiv: "1302.2728"
doi: ""
year: 2013
first_author: "Nobuhiro Okabe"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013ApJ...769L..35O"
sources:
  - id: "raw"
    resource: "../../raw/2013ApJ...769L..35O"
    title: "LoCuSS: The Mass Density Profile of Massive Galaxy Clusters at z=0.2"
    author: "human:okabe"
    last_modified: "2013-01-01T00:00:00Z"
---

# Nobuhiro Okabe (2013): LoCuSS: The Mass Density Profile of Massive Galaxy Clusters at z=0.2

## Summary

This paper presents a stacked weak-lensing measurement of the mean mass density profile for an approximately mass-selected sample of 50 massive galaxy clusters at $0.15 \le z \le 0.30$ ($\langle z \rangle = 0.23$) from the Local Cluster Substructure Survey ([LoCuSS](../entities/locuss.md)), observed with Suprime-Cam on the [Subaru Telescope](../entities/subaru.md).[^raw] The sample is drawn from [ROSAT](../entities/rosat.md) All Sky Survey catalogs using an X-ray luminosity threshold $L_X[0.1\text{--}2.4\,{\rm keV}]/E(z)^{2.7} \ge 4.2\times10^{44}\,{\rm erg\,s^{-1}}$ to approximate mass selection and mitigate strong-lensing projection biases.[^raw]

To suppress dilution by unlensed cluster members, the authors introduce a parametric contamination model for the stacked reduced shear $G_+(\Delta C)$ as a function of color offset $\Delta C$ from the cluster red sequence, calibrated against the [COSMOS](../entities/cosmos.md) photometric redshift catalog.[^raw] Adopting a conservative $1\%$ contamination limit yields a red background galaxy cut of $\Delta C > 0.475$ and a total stacked source density of $266.3\,{\rm arcmin}^{-2}$.[^raw] Stacking the tangential shear in physical length units ($100\,h^{-1}\,{\rm kpc} < r < 2.8\,h^{-1}\,{\rm Mpc}$) detects the profile at ${\rm S/N}=32.7$ and constrains the Navarro-Frenk-White (NFW) mass and concentration to sub-$10\%$ statistical precision, with systematic errors from shear calibration, radial binning, and miscentering shown to be sub-dominant.[^raw]

## Key Claims & Measurements

- **Sample selection and cosmology:** All 50 clusters satisfy $L_X[0.1\text{--}2.4\,{\rm keV}]/E(z)^{2.7} \ge 4.2\times10^{44}\,{\rm erg\,s^{-1}}$, $0.15 \le z \le 0.30$, $n_H < 7\times10^{20}\,{\rm cm^{-2}}$, and $-25^\circ < \delta < +65^\circ$, analyzed in a [WMAP](../entities/wmap.md)7 cosmology ($\Omega_{\rm M,0}=0.27$, $\Omega_\Lambda=0.73$, $\Delta_{\rm vir}=113.77$ at $\langle z \rangle = 0.23$).[^raw]
- **Background selection and detection significance:** A red color cut $\Delta C > 0.475$ limits cluster-member contamination to $1\%$, yielding a mean source density of $5.3 \pm 1.9\,{\rm arcmin}^{-2}$ per cluster ($266.3\,{\rm arcmin}^{-2}$ stacked), a 2D mass-map peak of ${\rm S/N}=28$, and a 14-bin stacked tangential shear profile detection of ${\rm S/N}=32.7$ across $100\,h^{-1}\,{\rm kpc} < r < 2.8\,h^{-1}\,{\rm Mpc}$.[^raw]
- **NFW profile constraints:** The NFW model provides an excellent fit ($\chi^2_{\rm min}/{\rm d.o.f.} = 7.2/12$), giving $M_{\rm vir} = 7.19^{+0.53}_{-0.50}\times10^{14}\,h^{-1}\,M_\odot$, $c_{\rm vir} = 5.41^{+0.49}_{-0.45}$, $M_{200} = 5.98^{+0.40}_{-0.38}\times10^{14}\,h^{-1}\,M_\odot$, and $c_{200} = 4.22^{+0.40}_{-0.36}$.[^raw]
- **gNFW and Einasto fits:** Generalized NFW ($\gamma = 1.27^{+0.24}_{-0.37}$, $M_{\rm vir} = 7.50^{+0.74}_{-0.65}\times10^{14}\,h^{-1}\,M_\odot$, $c_{\rm vir} = 4.88\pm0.86$, $\chi^2_{\rm min}/{\rm d.o.f.}=6.6/11$) and Einasto ($\alpha = 0.188^{+0.062}_{-0.058}$, $M_{\rm vir} = 7.49^{+0.86}_{-0.73}\times10^{14}\,h^{-1}\,M_\odot$, $c_{\rm vir} = 4.92^{+0.57}_{-0.80}$, $\chi^2_{\rm min}/{\rm d.o.f.}=6.6/11$) models show no statistically significant departure from NFW, with an inner slope $\beta(r=0.01r_{200}) = 1.1$.[^raw]
- **Central point mass (adiabatic contraction test):** Adding a central point mass yields an upper limit $M_{\rm point} \lesssim 12\times10^{12}\,h^{-1}\,M_\odot$ with no significant shift in smooth-component mass or concentration.[^raw]
- **Systematics budget:** Image simulations give shear multiplicative bias $|m| \lesssim 0.03$ and additive bias $|c| \lesssim 2\times10^{-4}$ at ${\rm FWHM}\simeq0\farcs7$; stacking 300 synthetic 50-cluster NFW realizations gives $\langle c/c_{\rm truth}\rangle = 1.02\pm0.07$ in physical units ($\langle c/c_{\rm truth}\rangle = 1.08\pm0.07$ in $r_{200}$-scaled units) and $\langle M/M_{\rm truth}\rangle = 0.96\pm0.06$; miscentering is constrained to $\sigma_{R_{\rm off}} < 29\,h^{-1}\,{\rm kpc}$; and varying radial/color cuts shifts $c_{\rm vir}$ by $\lesssim 0.1\text{--}0.2$.[^raw]
- **Comparison with Okabe et al. (2010):** Across 21 overlapping clusters, the updated pipeline and stricter red cut yield higher masses ($M_{\rm vir}^{2013}/M_{\rm vir}^{2010} = 1.14\pm0.16$, $M_{200}^{2013}/M_{200}^{2010} = 1.16\pm0.14$, $M_{500}^{2013}/M_{500}^{2010} = 1.20\pm0.12$) and concentrations ($c_{\rm vir}^{2013}/c_{\rm vir}^{2010} = 1.15\pm0.19$, $c_{200}^{2013}/c_{200}^{2010} = 1.16\pm0.19$, $c_{500}^{2013}/c_{500}^{2010} = 1.17\pm0.22$).[^raw]

## Key Equations & Formalism

- **Color-dependent stacked reduced shear and contamination model:**
  $$G_+(\Delta C) = A\,D(\Delta C)\,\bigl(1 - B f(\Delta C)\bigr), \qquad f(\Delta C > 0) = \frac{1}{2}\left[1 - {\rm erf}\left(\frac{\Delta C}{\sqrt{2}\sigma}\right)\right]$$
  where $\Delta C \equiv (V-i') - (V-i')_{\rm ES0}$ is the color offset from the cluster red sequence, $D(\Delta C)\equiv\langle D_{ls}/D_s\rangle$ is the mean lensing kernel from COSMOS, $A$ converts $D$ to shear, $B$ is the contaminant normalization at $\Delta C=0$, and $\sigma$ is the Gaussian width of the contaminant population.[^raw]
- **NFW and generalized NFW (gNFW) density profiles:**
  $$\rho_{\rm NFW}(r) \propto x^{-1}(1+x)^{-2}, \qquad \rho_{\rm gNFW}(r) \propto x^{-\gamma}(1+x)^{-3+\gamma}$$
  where $x \equiv r/r_{\rm s}$ and $\gamma$ is the inner logarithmic slope parameter ($\gamma=1$ for NFW).[^raw]
- **Einasto density profile slope:**
  $$\frac{d\log\rho}{d\log r} = -2\left(\frac{r}{r_{-2}}\right)^{\alpha}$$
  where $r_{-2}$ is the radius at which the logarithmic slope equals $-2$ and $\alpha$ is the shape parameter.[^raw]
- **Virial mass and concentration definition:**
  $$M_{\rm vir} \equiv \frac{4\pi}{3}\rho_{\rm cr}\Delta_{\rm vir}r_{\rm vir}^3, \qquad c_\Delta \equiv \frac{r_\Delta}{r_{\rm s}}$$
  where $\rho_{\rm cr}$ is the critical density, $\Delta_{\rm vir}$ is the virial overdensity, and $r_{\rm s}$ is the NFW scale radius.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta C$ | Color offset $(V-i')-(V-i')_{\rm ES0}$ from cluster red sequence | mag |
| $G_+$ | Stacked mean tangential reduced shear across all clusters | dimensionless |
| $D(\Delta C)$ | Mean lensing distance ratio $\langle D_{ls}/D_s\rangle$ | dimensionless |
| $f(\Delta C)$ | Fraction of contaminating cluster/foreground galaxies | dimensionless |
| $M_{\rm vir}$, $M_{200}$ | Spherical overdensity mass within $r_{\rm vir}$ or $r_{200}$ | $10^{14}\,h^{-1}\,M_\odot$ |
| $c_{\rm vir}$, $c_{200}$ | Halo concentration $r_{\rm vir}/r_{\rm s}$ or $r_{200}/r_{\rm s}$ | dimensionless |
| $\gamma$ | Inner density slope parameter in the gNFW profile | dimensionless |
| $\alpha$ | Shape parameter in the Einasto density profile | dimensionless |
| $\beta(r)$ | Local inner logarithmic density slope $-d\log\rho/d\log r$ | dimensionless |
| $m$, $c$ | Multiplicative and additive shear calibration biases | dimensionless |
| $\sigma_{R_{\rm off}}$ | Cluster BCG off-centering scale parameter | $h^{-1}\,{\rm kpc}$ |

## Data, Mocks & Tools Used

- [LoCuSS](../entities/locuss.md) — Source of the 50-cluster approximately mass-selected sample at $0.15 \le z \le 0.30$.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Suprime-Cam $V/i'$ (and $V/I_{\rm C}$, $g/i'$) imaging of all 50 clusters.[^raw]
- [ROSAT](../entities/rosat.md) — All Sky Survey catalogs used to define the $L_X/E(z)^{2.7}$ cluster selection.[^raw]
- [SDSS](../entities/sdss.md) — DR8 stellar photometry used to cross-check photometric calibration.[^raw]
- [COSMOS](../entities/cosmos.md) — Photometric redshift catalog used to compute the mean lensing kernel $D(\Delta C)$.[^raw]
- [OWLS](../entities/owls.md) — Cosmo-OWLS hydrodynamical simulation with AGN feedback used to test stacking systematics.[^raw]
- **imcat (KSB+)** (`entities/imcat`, candidate) — Modified KSB+ shape measurement pipeline with $\nu > 30$ isotropic correction calibration.[^raw]
- **glafic** (`entities/glafic`, candidate) — Image simulation package used to calibrate multiplicative and additive shear biases.[^raw]

## Entities Mentioned

- [LoCuSS](../entities/locuss.md) — Primary survey providing the 50-cluster sample.
- [Subaru Telescope](../entities/subaru.md) — Telescope/instrument (Suprime-Cam) for weak-lensing imaging.
- [ROSAT](../entities/rosat.md) — X-ray survey used for cluster selection.
- [SDSS](../entities/sdss.md) — Photometric calibration cross-check (DR8).
- [COSMOS](../entities/cosmos.md) — Photo-$z$ catalog for lensing kernel estimation.
- [WMAP](../entities/wmap.md) — Reference $\Lambda$CDM cosmological parameters (WMAP7).
- [OWLS](../entities/owls.md) — Cosmo-OWLS hydrodynamical simulation testbed.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Upcoming wide-field survey highlighted for future stacked lensing.
- [Dark Energy Survey (DES)](../entities/des.md) — Upcoming wide-field survey highlighted for future stacked lensing.
- [KiDS](../entities/kids.md) — Upcoming wide-field survey highlighted for future stacked lensing.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future facility needed for higher background source densities on low-$z$ massive clusters.
- [Euclid](../entities/euclid.md) — Future space facility needed for higher background source densities on low-$z$ massive clusters.

## Concepts Covered

- [Stacked Cluster Weak Lensing (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Stacked tangential shear profile in physical units across $100\,h^{-1}\,{\rm kpc} < r < 2.8\,h^{-1}\,{\rm Mpc}$.
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Primary 2-parameter density profile fit, compared against gNFW and Einasto models.
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Sub-10% measurement of $c_{\rm vir}$ and $c_{200}$ compared to N-body simulation predictions.
- [Cluster Miscentering](../concepts/miscentering.md) — BCG centering systematics tested via an off-centering parameter $\sigma_{R_{\rm off}} < 29\,h^{-1}\,{\rm kpc}$.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Tested via Cosmo-OWLS AGN simulations and a central point-mass adiabatic contraction check.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — COSMOS photo-$z$ calibration of the color-cut lensing kernel $D(\Delta C)$.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Full covariance matrix combining shape noise and uncorrelated large-scale structure cosmic shear.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — KSB+ isotropic correction calibration and Moffat PSF shear-bias simulations.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Uncorrelated LSS contribution to the stacked weak-lensing covariance matrix.

## Limitations & Caveats

- Blue background galaxies ($\Delta C < 0$) are poorly described by the Gaussian contamination model due to star-formation and cluster-outskirts contamination, so they are excluded from the profile analysis.[^raw]
- The weak-lensing radial range ($100\,h^{-1}\,{\rm kpc} < r < 2.8\,h^{-1}\,{\rm Mpc}$) leaves the central point-mass test for adiabatic contraction degenerate with the smooth-halo parameters, requiring combined strong- and weak-lensing data for tighter core constraints.[^raw]
- The measured concentration ($c_{\rm vir}=5.4\pm0.5$) exceeds several N-body predictions, and the statistical uncertainty is comparable to the spread among theoretical $c(M)$ models.[^raw]

## Key Figures

- `fig1.eps` — Stacked reduced shear $G_+$, galaxy color distribution, mean BCG-centric distance, and fitted $(c_{200}, M_{200})$ as a function of color offset $\Delta C$, showing the $\Delta C > 0.475$ cut for $1\%$ contamination.[^raw]
- `fig3a.eps` — Stacked tangential shear profile in projected mass density units across $100\,h^{-1}\,{\rm kpc} < r < 2.8\,h^{-1}\,{\rm Mpc}$ with best-fit NFW, SIS, gNFW, and Einasto models and the $45^\circ$ null test.[^raw]
- `fig3b.eps` — Joint 68.3%, 95.4%, and 99.7% confidence contours on mass and concentration at $\langle z \rangle = 0.23$ compared with theoretical $c(M)$ relations.[^raw]

[^raw]: Nobuhiro Okabe (2013). "LoCuSS: The Mass Density Profile of Massive Galaxy Clusters at z=0.2." 2013ApJ...769L..35O.
