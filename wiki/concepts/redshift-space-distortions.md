---
type: Concept
title: "Redshift-Space Distortions"
description: "Anisotropic clustering patterns induced along the line of sight when galaxy and cluster positions are mapped using observed redshifts rather than true comoving distances, encoding the cosmic growth rate of structure."
tags: ["physical-effect", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:39:54Z }
sources:
  - id: "alam-2017"
    resource: "../sources/alam-2017.md"
    title: "The clustering of galaxies in the completed SDSS-III Baryon Oscillation Spectroscopic Survey: cosmological analysis of the DR12 galaxy sample"
    author: "human:alam-shadab"
    last_modified: 2017-01-01T00:00:00Z
  - id: "amendola-2018"
    resource: "../sources/amendola-2018.md"
    title: "Cosmology and fundamental physics with the Euclid satellite"
    author: "human:amendola-luca"
    last_modified: 2018-01-01T00:00:00Z
  - id: "beutler-2011"
    resource: "../sources/beutler-2011.md"
    title: "The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant"
    author: "human:beutler-florian"
    last_modified: 2011-01-01T00:00:00Z
  - id: "du-mas-des-bourboux-2020"
    resource: "../sources/du-mas-des-bourboux-2020.md"
    title: "The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests"
    author: "human:du-mas-des-bourboux-helion"
    last_modified: 2020-01-01T00:00:00Z
  - id: "eifler-2021"
    resource: "../sources/eifler-2021.md"
    title: "Cosmology with the Roman Space Telescope - multiprobe strategies"
    author: "human:eifler-tim"
    last_modified: 2021-01-01T00:00:00Z
  - id: "fumagalli-2026"
    resource: "../sources/fumagalli-2026.md"
    title: "Euclid: Modelling observational effects in cluster counts and cluster clustering"
    author: "human:fumagalli-a"
    last_modified: 2026-01-01T00:00:00Z
  - id: "lesci-2022b"
    resource: "../sources/lesci-2022b.md"
    title: "AMICO galaxy clusters in KiDS-DR3: Constraints on cosmological parameters and on the normalisation of the mass-richness relation from clustering"
    author: "human:lesci-g-f"
    last_modified: 2022-01-01T00:00:00Z
  - id: "sunayama-2023"
    resource: "../sources/sunayama-2023.md"
    title: "Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters"
    author: "human:sunayama-tomomi"
    last_modified: 2023-01-01T00:00:00Z
---

# Redshift-Space Distortions

## Definition
Redshift-space distortions (RSDs) are observational distortions in the inferred spatial distribution of cosmological tracers—measured through anisotropic clustering statistics such as the redshift-space two-point correlation function (2PCF) or power spectrum—that arise in redshift-space mapping and are modelled alongside geometric **Alcock-Paczynski Effect** (`concepts/alcock-paczynski-effect`, candidate) distortions, infrared (IR) resummation, and photometric redshift (photo-$z$) uncertainties.[^alam-2017][^lesci-2022b][^fumagalli-2026] In full-shape spectroscopic clustering analyses, RSDs provide sensitivity to the linear growth rate of cosmic structure via the parameter combination $f\sigma_8(z)$, enabling tests of General Relativity (GR) and modified gravity.[^alam-2017][^eifler-2021]

## Mathematical Formulation
In the provided literature, RSD analyses centre on the structure-growth observable $f\sigma_8(z)$ and its amplitude relative to flat $\Lambda$CDM, as well as redshift-space correlation functions and projected cross-correlation estimators:

- **Structure-growth parameterisation:** Full-shape anisotropic clustering models extract $f\sigma_8(z)$ alongside the comoving angular-diameter distance $D_M(z)$ and Hubble parameter $H(z)$, and test deviations from GR through a growth-rate rescaling parameter $A_L$.[^alam-2017]
- **Redshift-space 2PCF and power spectrum:** Isotropic and monopole clustering analyses measure the redshift-space two-point correlation function $\xi(s)$[^beutler-2011][^lesci-2022b][^fumagalli-2026]; for photometric cluster samples, the 2D redshift-space power spectrum combines linear Kaiser RSD, an effective cluster bias derived from the **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate), and an exponential Gaussian damping factor accounting for photo-$z$ uncertainties $\sigma_z$ (with $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5}$).[^lesci-2022b]
- **Projected correlation ratio:** When isolating **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) from **Projection Effects** (`concepts/projection-effects`, candidate) at finite line-of-sight (LOS) integration depth $\pi_{\max}$, linear RSD is incorporated into the model for the ratio of projected cluster–galaxy cross-correlations to galaxy auto-correlations, $w_{p,\mathrm{cg}}(R, \pi_{\max}) / w_{p,\mathrm{gg}}(R, \pi_{\max})$, and the anisotropic boost $\alpha_0(\pi_{\max}, d_{\rm proj})$.[^sunayama-2023]

## How It Works
Full-shape anisotropic galaxy clustering models separate dynamical RSD structure-growth information from geometric background expansion.[^alam-2017] Measuring the Alcock–Paczynski effect on sub-BAO scales breaks the degeneracy between $D_M(z)$ and $H(z)$, sharpening both distance and $f\sigma_8(z)$ constraints compared to post-reconstruction **Baryon Acoustic Oscillations** (`concepts/baryon-acoustic-oscillations`, candidate) measurements alone.[^alam-2017]

In photometric galaxy cluster surveys, RSD operates alongside larger observational uncertainties—most notably photo-$z$ errors $\sigma_z$ and scatter in the **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate).[^lesci-2022b][^fumagalli-2026] In the 2PCF monopole of cluster samples, photo-$z$ uncertainties dominate the total redshift distortion via exponential Gaussian damping, whereas linear Kaiser RSD, IR resummation, and geometric distortions enter as secondary corrections.[^lesci-2022b][^fumagalli-2026] Even when secondary to photo-$z$ errors in the clustering Figure of Merit (FoM), omitting RSDs and photo-$z$ uncertainties from cluster number-count covariance matrices biases the inferred posterior amplitudes.[^fumagalli-2026] Furthermore, in projected cluster–galaxy cross-correlations integrated out to finite $\pi_{\max}$, linear RSD must be accounted for so that it is not conflated with the projection-induced anisotropic 2-halo boost $\alpha_0(\pi_{\max}, d_{\rm proj})$, which grows with $\pi_{\max}$ and saturates once $\pi_{\max}$ exceeds the cluster finder's projection depth $d_{\rm proj}$.[^sunayama-2023]

## Key Points
- **Precision growth-rate constraints:** Completed spectroscopic galaxy surveys measure $f\sigma_8(z)$ to $\le 9.2\%$ in individual redshift slices and constrain a bulk shift in $f\sigma_8$ relative to flat $\Lambda$CDM to $6\%$ ($A_L = 0.96 \pm 0.06$), affirming GR.[^alam-2017]
- **Dominance of photo-$z$ errors over RSD in cluster 2PCF:** For **Euclid** (`entities/euclid`, candidate)-like cluster clustering, photo-$z$ uncertainties reduce the cosmological FoM by $< 10\%$ for $\sigma_{z0} = 0.005$ and by $20$--$30\%$ for $\sigma_{z0} = 0.01$, whereas secondary redshift distortions—RSDs, IR resummation, and geometric distortions—affect the FoM by $\lesssim 5\%$ for clustering alone and $\sim 10\%$ in a full-probe combination.[^fumagalli-2026]
- **Covariance sensitivity:** Neglecting RSDs and photo-$z$ uncertainties when constructing cluster number-count covariances biases posterior parameter amplitudes, even though number counts and the 2PCF monopole exhibit no significant cross-correlation (Pearson correlation factor consistent with zero).[^fumagalli-2026]
- **Multi-probe synergy:** Combining spectroscopic RSD+BAO with imaging probes (cosmic shear, galaxy clustering, galaxy-galaxy lensing, cluster counts, and cluster weak lensing) and Type Ia supernovae substantially increases dark energy constraining power—raising the **Roman Space Telescope** (`entities/roman`, candidate) High Latitude Survey FoM from $8.19$ (RSD+BAO alone) to $300.11$ without external datasets.[^eifler-2021]
- **Disentangling RSD from optical projection boosts:** Accounting for linear RSD at finite $\pi_{\max}$ enables unbiased recovery of the projection-induced anisotropic clustering boost $\alpha \approx 20\%$ in mock and **SDSS** (`entities/sdss`, candidate) **redMaPPer** (`entities/redmapper`, candidate) clusters.[^sunayama-2023]

## Measurement & Model Evolution
- **2026:** Incorporated RSDs together with photo-$z$ uncertainties ($\sigma_{z0} = 0.005, 0.01$), IR resummation, geometric distortions, and mass-richness scatter into joint **Euclid** (`entities/euclid`, candidate)-like cluster number counts, 2PCF monopole clustering, and weak-lensing mass calibration validated on 1000 **PINOCCHIO** (`entities/pinocchio`, candidate) light cones; demonstrated that RSDs contribute $\lesssim 5\%$ to the clustering-only FoM and $\sim 10\%$ to the full-probe FoM, while omitting RSDs and photo-$z$ errors in the number-count covariance biases posterior amplitudes.[^fumagalli-2026]
- **2023:** Modelled linear RSD at finite $\pi_{\max}$ in $w_{p,\mathrm{cg}}(R, \pi_{\max}) / w_{p,\mathrm{gg}}(R, \pi_{\max})$ across $19$ $N$-body HOD mock catalogs and $8{,}648$ spectroscopic **SDSS** (`entities/sdss`, candidate) DR8 **redMaPPer** (`entities/redmapper`, candidate) clusters cross-correlated with BOSS DR12 LOWZ galaxies ($10\,h^{-1}\mathrm{Mpc} \le R \le 42\,h^{-1}\mathrm{Mpc}$), isolating an anisotropic projection boost of $\alpha \approx 20\%$ ($\alpha = 55 \pm 15\%$ at $30 \le \lambda \le 40$).[^sunayama-2023]
- **2022:** Modelled the 2D redshift-space power spectrum with linear Kaiser RSD, effective cluster bias, and exponential Gaussian photo-$z$ damping for $4{,}934$ AMICO clusters in **KiDS-DR3** (`entities/kids-dr3`, candidate) ($z \in [0.10, 0.30]$ and $[0.35, 0.60]$, $r \in [5, 80]\,h^{-1}\mathrm{Mpc}$), obtaining $\Omega_{\rm m}$, $\sigma_8$, and $S_8$ constraints consistent within $1\sigma$ with WMAP and **Planck** (`entities/planck`, candidate) CMB results as well as clustering-only constraints on the mass-richness normalisation $\alpha$.[^lesci-2022b]
- **2021:** Forecasted spectroscopic RSD+BAO constraints from $\mathrm{H}\alpha$+$\mathrm{[N_{II}]}$ and $\mathrm{[O_{III}]}$ emission-line galaxies in the $2000\,\mathrm{deg}^2$ WFIRST (**Roman Space Telescope** (`entities/roman`, candidate)) High Latitude Spectroscopic Survey via Fisher matrices, finding an RSD+BAO FoM of $8.19$ and a combined multi-probe dark energy FoM of $300.11$.[^eifler-2021]
- **2020:** Completed **SDSS-IV** (`entities/sdss`, candidate) **eBOSS** (`entities/eboss`, candidate) DR16 3D correlation measurements at $z \approx 2.4$ using $\sim 210{,}000$ $\mathrm{Ly}\alpha$ forest spectra and tracer quasars, constraining $D_H(z_{\mathrm{eff}})/r_d = 8.99 \pm 0.19$ and $D_M(z_{\mathrm{eff}})/r_d = 37.5 \pm 1.1$ within $1.5\sigma$ of **Planck** (`entities/planck`, candidate) (2016) flat $\Lambda$CDM, reducing variance by a factor of $0.5$ relative to DR12 *(superseding earlier DR12 and DR14 $\mathrm{Ly}\alpha$ analyses)*.[^du-mas-des-bourboux-2020]
- **2018:** Outlined the **Euclid** (`entities/euclid`, candidate) mission framework to measure nearly $10^8$ galaxy redshifts across $\ge 15\,000\,\mathrm{deg}^2$ and reconstruct galaxy clustering out to $z = 2$ to test dark energy and modified gravity *(subsequently extended for cluster clustering and RSD+photo-$z$ observational modelling in [fumagalli-2026](../sources/fumagalli-2026.md))*.[^amendola-2018]
- **2017:** Delivered the **SDSS-III** (`entities/sdss`, candidate) **BOSS** (`entities/boss`, candidate) DR12 consensus likelihood combining three post-reconstruction BAO and four full-shape anisotropic clustering RSD+AP analyses over $1.2$ million galaxies ($9329\ \mathrm{deg}^2$, $z_{\rm eff} = 0.38, 0.51, 0.61$), constraining $f\sigma_8(z)$ to $\le 9.2\%$ per bin, $A_L = 0.96 \pm 0.06$, $H(z)$ to $<2.4\%$, and $D_M(z)$ to $<1.5\%$ per bin.[^alam-2017]
- **2011:** Measured the large-scale redshift-space correlation function $\xi(s)$ of $75{,}117$ galaxies in the **6dF Galaxy Survey** (`entities/6dfgs`, candidate) ($z_{\rm eff} = 0.106$, $V_{\rm eff} = 0.08h^{-3}\;\mathrm{Gpc}^3$), detecting the BAO peak at $2.4\sigma$ and constraining $D_V(z_{\rm eff}) = 456 \pm 27\;\mathrm{Mpc}$ and $H_0 = 67 \pm 3.2\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$ *(an early isotropic $\xi(s)$ redshift-space measurement superseded in precision and anisotropic full-shape RSD modeling by larger spectroscopic surveys such as [alam-2017](../sources/alam-2017.md))*.[^beutler-2011]

## Applications
- **Tests of General Relativity and Modified Gravity:** Full-shape anisotropic RSD measurements of $f\sigma_8(z)$ and $A_L$ in spectroscopic galaxy surveys such as BOSS DR12, **Euclid** (`entities/euclid`, candidate), and **Roman Space Telescope** (`entities/roman`, candidate) test whether cosmic structure growth follows GR in flat $\Lambda$CDM or exhibits deviations from modified gravity and dynamical dark energy.[^alam-2017][^amendola-2018][^eifler-2021]
- **Multi-Probe Dark Energy Forecasts:** Combining spectroscopic RSD+BAO constraints with cosmic shear, photometric galaxy clustering, galaxy-galaxy lensing, cluster counts, cluster weak lensing, and SNIa breaks parameter degeneracies and yields a cumulative FoM of $300.11$ in **Roman Space Telescope** (`entities/roman`, candidate) HLS simulations.[^eifler-2021]
- **Galaxy Cluster Clustering and Mass Calibration:** Modelling linear Kaiser RSD alongside photo-$z$ damping in the 2PCF monopole allows cluster clustering in **KiDS-DR3** (`entities/kids-dr3`, candidate) and **Euclid** (`entities/euclid`, candidate) to constrain $\Omega_{\rm m}$, $\sigma_8$, $S_8$, and the **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) normalisation $\alpha$, boosting the joint FoM by $> 300\%$ when combined with cluster counts and weak-lensing masses.[^lesci-2022b][^fumagalli-2026]
- **Isolating Optical Cluster Projection Bias:** Incorporating linear RSD at finite $\pi_{\max}$ into projected cluster–galaxy cross-correlations $w_{p,\mathrm{cg}}(R, \pi_{\max}) / w_{p,\mathrm{gg}}(R, \pi_{\max})$ enables a cosmology-independent measurement of the **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) boost caused by **Projection Effects** (`concepts/projection-effects`, candidate).[^sunayama-2023]

## Related Concepts
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — incorporates RSD in cluster 2PCF modelling and number-count covariances alongside mass calibration.[^lesci-2022b][^fumagalli-2026]
- **Projection Effects** (`concepts/projection-effects`, candidate) — creates an anisotropic LOS clustering boost that must be separated from linear RSD in projected cross-correlations.[^sunayama-2023]
- **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) — measured in cluster–galaxy cross-correlations after accounting for linear RSD at finite $\pi_{\max}$ (see also [Projection Effects Biases Optical Selection Bias](../relationships/projection-effects-biases-optical-selection-bias.md)).[^sunayama-2023]
- **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) — supplies the effective cluster bias and scatter entering redshift-space cluster clustering models.[^lesci-2022b][^fumagalli-2026]
- **Baryon Acoustic Oscillations** (`concepts/baryon-acoustic-oscillations`, candidate) — measured alongside RSD in redshift-space correlation functions and combined into consensus distance–growth likelihoods.[^beutler-2011][^alam-2017][^du-mas-des-bourboux-2020][^eifler-2021]
- **Alcock-Paczynski Effect** (`concepts/alcock-paczynski-effect`, candidate) — complements RSD in full-shape anisotropic clustering by breaking the $D_M(z)$–$H(z)$ degeneracy on sub-BAO scales.[^alam-2017]

## Source History
- [beutler-2011](../sources/beutler-2011.md) — Measured the large-scale redshift-space two-point correlation function $\xi(s)$ in **6dFGS** (`entities/6dfgs`, candidate) at $z_{\rm eff} = 0.106$, detecting the BAO peak and constraining $D_V(z_{\rm eff})$ and $H_0$.[^beutler-2011]
- [alam-2017](../sources/alam-2017.md) — Synthesized post-reconstruction BAO and full-shape anisotropic RSD+AP analyses of **SDSS-III** (`entities/sdss`, candidate) **BOSS** (`entities/boss`, candidate) DR12, constraining $f\sigma_8(z)$ and $A_L = 0.96 \pm 0.06$.[^alam-2017]
- [amendola-2018](../sources/amendola-2018.md) — Reviewed **Euclid** (`entities/euclid`, candidate) mission capabilities and statistical frameworks for testing dark energy and modified gravity using nearly $10^8$ galaxy redshifts out to $z=2$.[^amendola-2018]
- [du-mas-des-bourboux-2020](../sources/du-mas-des-bourboux-2020.md) — Delivered the final **SDSS-IV** (`entities/sdss`, candidate) **eBOSS** (`entities/eboss`, candidate) DR16 3D $\mathrm{Ly}\alpha$ auto- and cross-correlation BAO constraints on $D_H/r_d$ and $D_M/r_d$ at $z \approx 2.4$.[^du-mas-des-bourboux-2020]
- [eifler-2021](../sources/eifler-2021.md) — Simulated multi-probe cosmological constraints for the **Roman Space Telescope** (`entities/roman`, candidate) HLS, combining Fisher-matrix spectroscopic RSD+BAO forecasts with imaging probes and SNIa.[^eifler-2021]
- [lesci-2022b](../sources/lesci-2022b.md) — Applied a 2D redshift-space power spectrum model with linear Kaiser RSD and Gaussian photo-$z$ damping to AMICO clusters in **KiDS-DR3** (`entities/kids-dr3`, candidate) to constrain $\Omega_{\rm m}$, $\sigma_8$, $S_8$, and mass-richness normalisation.[^lesci-2022b]
- [sunayama-2023](../sources/sunayama-2023.md) — Included linear RSD at finite $\pi_{\max}$ when extracting the projection-induced anisotropic 2-halo boost in **SDSS** (`entities/sdss`, candidate) **redMaPPer** (`entities/redmapper`, candidate) clusters.[^sunayama-2023]
- [fumagalli-2026](../sources/fumagalli-2026.md) — Quantified the impact of RSDs, IR resummation, geometric distortions, and photo-$z$ errors on **Euclid** (`entities/euclid`, candidate)-like cluster number counts, 2PCF monopole clustering, and covariance matrices.[^fumagalli-2026]

[^alam-2017]: The clustering of galaxies in the completed SDSS-III Baryon Oscillation Spectroscopic Survey: cosmological analysis of the DR12 galaxy sample. Alam, Shadab. 2017.
[^amendola-2018]: Cosmology and fundamental physics with the Euclid satellite. Amendola, Luca. 2018.
[^beutler-2011]: The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant. Beutler, Florian. 2011.
[^du-mas-des-bourboux-2020]: The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests. du Mas des Bourboux, Hélion. 2020.
[^eifler-2021]: Cosmology with the Roman Space Telescope - multiprobe strategies. Eifler, Tim. 2021.
[^fumagalli-2026]: Euclid: Modelling observational effects in cluster counts and cluster clustering. Fumagalli, A. 2026.
[^lesci-2022b]: AMICO galaxy clusters in KiDS-DR3: Constraints on cosmological parameters and on the normalisation of the mass-richness relation from clustering. Lesci, G. F. 2022.
[^sunayama-2023]: Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters. Sunayama, Tomomi. 2023.
