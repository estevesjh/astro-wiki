---
type: Source
title: "Properties of the Intracluster Medium Assuming an Einasto Dark Matter Profile"
description: "An analytical hydrostatic-polytropic model of the intracluster medium adopting an Einasto dark matter density profile, tested against Chandra X-ray observations of seven galaxy clusters."
tags: ["cluster-astrophysics", "intracluster-medium", "x-ray-observations"]
aliases: ["2018ApJ...866..148M", "1809.01081"]
bibcode: "2018ApJ...866..148M"
arxiv: "1809.01081"
doi: "10.3847/1538-4357/aadf8b"
year: 2018
first_author: "Mirakhor, Mohammad S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:28Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ApJ...866..148M"
sources:
  - id: "raw"
    resource: "../../raw/2018ApJ...866..148M"
    title: "Properties of the Intracluster Medium Assuming an Einasto Dark Matter Profile"
    author: "human:mirakhor"
    last_modified: "2018-01-01T00:00:00Z"
---

# Mirakhor (2018): Properties of the Intracluster Medium Assuming an Einasto Dark Matter Profile

## Summary

This paper presents a physically motivated analytical model for the radial thermodynamic profiles of the intracluster medium (ICM) in galaxy clusters, extending the formalism of Bulbul et al. (2010) by replacing the generalized Navarro–Frenk–White (NFW) dark matter profile with a three-parameter Einasto profile.[^raw] Assuming spherical symmetry, hydrostatic equilibrium, and a polytropic equation of state ($n_e \propto T_e^n$), the model derives closed-form expressions for the total gravitating mass, gravitational potential, electron temperature, electron number density, and electron pressure in terms of incomplete gamma functions.[^raw] To accommodate cool-core clusters, a phenomenological central cooling factor $\tau_{\mathrm{cool}}(r)$ is applied to the temperature profile while keeping the pressure profile universal, yielding a total of five global parameters ($n_{e0}$, $T_{e0}$, $r_{-2}$, $\alpha$, $n$) and three cool-core parameters ($\xi$, $r_{\mathrm{cool}}$, $a_{\mathrm{cool}}$).[^raw]

The model is tested against archival *Chandra* X-ray surface brightness and projected temperature profiles for seven regular galaxy clusters spanning $0.10 < z < 0.60$ and $L_{\mathrm{X,keV}} > 4 \times 10^{44}\,\mathrm{erg\,s^{-1}}$ (three polytropic and four cool-core clusters).[^raw] Across the full sample, the Einasto-based model reproduces the X-ray observables over most of the radial range with reduced $\chi_{\mathrm{tot}}^2$ values comparable to both the 8-parameter Bulbul et al. (2010) model and the 17-parameter Vikhlinin et al. (2006) model, while exhibiting weaker parameter degeneracies than the Vikhlinin et al. (2006) parameterization.[^raw]

## Key Claims & Measurements

- **Parameter economy:** The model simultaneously fits X-ray surface brightness and temperature profiles using 5 global parameters and 3 cool-core parameters (8 total), compared to 17 free parameters in Vikhlinin et al. (2006).[^raw]
- **Goodness of fit across seven clusters:** Combined surface-brightness and temperature reduced $\chi_{\mathrm{tot}}^2$ values span $0.52$ (Abell 2050 and MACS J1423.8+2404) to $1.12$ (RXC J2014.8-2430), comparable to Vikhlinin et al. (2006) ($0.22$–$1.16$) and Bulbul et al. (2010) ($0.32$–$1.32$).[^raw]
- **Cluster masses and pressures (Table 3):** Within $r_{500}$, derived total hydrostatic masses across the seven clusters span $2.35_{-0.45}^{+0.58} \times 10^{14}\,M_\odot$ (RXC J2014.8-2430) to $5.54_{-0.61}^{+0.78} \times 10^{14}\,M_\odot$ (Abell 1835), and gas masses span $2.75_{-0.44}^{+0.61} \times 10^{13}\,M_\odot$ (MACS J0647.7+7015) to $6.84_{-0.70}^{+0.91} \times 10^{13}\,M_\odot$ (Abell 1835) under the assumed $\Lambda$CDM cosmology ($\Omega_\Lambda = 0.7$, $\Omega_m = 0.3$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$).[^raw]
- **Abell 1835 mass comparison at $r_{2500}$ vs. $r_{500}$:** Within the Landry et al. (2013) Vikhlinin aperture $r_{2500} = 161.7_{-7.2}^{+6.5}\,\mathrm{arcsec}$, this work finds $M_{\mathrm{gas}} = 4.53_{-0.49}^{+0.55} \times 10^{13}\,M_\odot$ and $M_{\mathrm{tot}} = 4.88_{-0.62}^{+0.75} \times 10^{14}\,M_\odot$, consistent at $1\sigma$ with Landry et al. (2013); however, within $r_{500} = 323.2_{-8.6}^{+8.6}\,\mathrm{arcsec}$, the Landry et al. (2013) Vikhlinin gas and total masses are $26 \pm 6\%$ and $24 \pm 6\%$ larger than this work's $7.95_{-0.79}^{+0.98} \times 10^{13}\,M_\odot$ and $5.73_{-0.79}^{+0.99} \times 10^{14}\,M_\odot$.[^raw]
- **Robustness of the pressure profile:** Despite differences in outer-radius temperature profiles and masses, the parameterized electron pressure profile $P_e(r)$ for Abell 1835 agrees closely within $68.3\%$ confidence intervals with the Vikhlinin et al. (2006) and Bulbul et al. (2010) fits from Landry et al. (2013).[^raw]

## Key Equations & Formalism

- **Einasto total density profile:**
  $$\rho_{\mathrm{tot}}(r) = \rho_{-2}\exp\left\{-\frac{2}{\alpha}\left[\left(\frac{r}{r_{-2}}\right)^{\alpha}-1\right]\right\}$$
  where $r_{-2}$ and $\rho_{-2}$ are the radius and density where $d\ln\rho_{\mathrm{tot}}/d\ln r = -2$, and $\alpha$ is the Einasto shape parameter.[^raw]
- **Enclosed total mass (with cool-core modification):**
  $$M_{\mathrm{tot}}(r) = M_0\,\gamma\left(\frac{3}{\alpha},\frac{2 r^\alpha}{\alpha r_{-2}^\alpha}\right)\tau_{\mathrm{cool}}(r)$$
  where $\gamma(a,x)$ is the lower incomplete gamma function, $M_0 = 4\pi \rho_{-2} r_{-2}^3 \frac{\alpha^{3/\alpha-1}}{2^{3/\alpha}}\exp(2/\alpha)$, and $\tau_{\mathrm{cool}}(r) = [\xi + (r/r_{\mathrm{cool}})^{a_{\mathrm{cool}}}]/[1 + (r/r_{\mathrm{cool}})^{a_{\mathrm{cool}}}]$ (unity for polytropic clusters).[^raw]
- **Polytropic electron temperature and density profiles (with cool-core factor):**
  $$T_{e,\mathrm{cool}}(r) = T_{e0}\left[\left(\frac{2 r^\alpha}{\alpha r_{-2}^\alpha}\right)^{-1/\alpha}\gamma\left(\frac{3}{\alpha},\frac{2 r^\alpha}{\alpha r_{-2}^\alpha}\right) + \Gamma\left(\frac{2}{\alpha},\frac{2 r^\alpha}{\alpha r_{-2}^\alpha}\right)\right]\tau_{\mathrm{cool}}(r)$$
  $$n_{e,\mathrm{cool}}(r) = n_{e0}\left[\left(\frac{2 r^\alpha}{\alpha r_{-2}^\alpha}\right)^{-1/\alpha}\gamma\left(\frac{3}{\alpha},\frac{2 r^\alpha}{\alpha r_{-2}^\alpha}\right) + \Gamma\left(\frac{2}{\alpha},\frac{2 r^\alpha}{\alpha r_{-2}^\alpha}\right)\right]^n \tau_{\mathrm{cool}}^{-1}(r)$$
  where $\Gamma(b,x)$ is the upper incomplete gamma function, $n$ is the polytropic index, and $T_{e0} = \frac{4\pi G \rho_{-2} r_{-2}^2}{n+1}\frac{\mu m_p}{k_{\mathrm{B}}}\frac{\alpha^{2/\alpha-1}}{2^{2/\alpha}}\exp(2/\alpha)$.[^raw]
- **Electron pressure and X-ray surface brightness:**
  $$P_e(r) = P_{e0}\left[\left(\frac{2 r^\alpha}{\alpha r_{-2}^\alpha}\right)^{-1/\alpha}\gamma\left(\frac{3}{\alpha},\frac{2 r^\alpha}{\alpha r_{-2}^\alpha}\right) + \Gamma\left(\frac{2}{\alpha},\frac{2 r^\alpha}{\alpha r_{-2}^\alpha}\right)\right]^{n+1}, \qquad S_{\mathrm{X}}(R) = \frac{1}{4\pi(1+z)^4}\int n_e^2(r)\Lambda_{ee}(T_e)\,dl$$
  where $P_{e0} = n_{e0} k_{\mathrm{B}} T_{e0}$ and $\Lambda_{ee}(T_e)$ is the X-ray spectral emissivity in $\mathrm{counts\,cm^3\,s^{-1}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{-2}$ | Scale radius where $d\ln\rho_{\mathrm{tot}}/d\ln r = -2$ | $\mathrm{kpc}$ or $\mathrm{arcsec}$ |
| $\rho_{-2}$ | Total mass density at $r_{-2}$ | $\mathrm{g\,cm^{-3}}$ |
| $\alpha$ | Einasto profile shape parameter | dimensionless |
| $n$ | Polytropic index relating $n_e/n_{e0} = (T_e/T_{e0})^n$ | dimensionless |
| $n_{e0}$ | Central electron number density | $\mathrm{cm^{-3}}$ |
| $T_{e0}$ | Central electron temperature | $\mathrm{keV}$ |
| $P_e(r)$ | Electron pressure profile $n_e k_{\mathrm{B}} T_e$ | $\mathrm{keV\,cm^{-3}}$ |
| $\tau_{\mathrm{cool}}(r)$ | Phenomenological cool-core temperature factor | dimensionless |
| $\xi$ | Central cooling amplitude ($0 < \xi < 1$) | dimensionless |
| $r_{\mathrm{cool}}$ | Cooling core radius | $\mathrm{kpc}$ or $\mathrm{arcsec}$ |
| $a_{\mathrm{cool}}$ | Cool-core profile shape parameter | dimensionless |
| $S_{\mathrm{X}}(R)$ | Projected X-ray surface brightness | $\mathrm{counts\,s^{-1}\,cm^{-2}\,arcmin^{-2}}$ (or arbitrary) |
| $r_{\Delta}$ | Overdensity radius ($\Delta = 2500, 500$ times critical density) | $\mathrm{arcsec}$ |
| $M_{\mathrm{tot}}, M_{\mathrm{gas}}$ | Enclosed total gravitating mass and gas mass | $M_\odot$ |

## Data, Mocks & Tools Used

- [Chandra X-ray Observatory](../entities/chandra.md) — Archival X-ray imaging and spectroscopy for seven galaxy clusters (Abell 2218, Abell 1835, Abell 2050, Abell 1689, MACS J0647.7+7015, MACS J1423.8+2404, RXC J2014.8-2430).[^raw]
- [CIAO](../entities/ciao.md) — Data reduction (`chandra_repro`, version 4.9) with CALDB version 4.7.3.[^raw]

## Entities Mentioned

- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray dataset for testing the Einasto ICM model.[^raw]
- [CIAO](../entities/ciao.md) — X-ray data reduction software package.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Cited for establishing the large-scale decline of cluster temperature profiles.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Cited for cosmological applications of ICM gas mass fractions and SZ observations.[^raw]

## Concepts Covered

- [NFW Profile](../concepts/nfw-profile.md) — Baseline dark matter halo model replaced here by the Einasto profile (cf. Bulbul et al. 2010).[^raw]
- [Einasto Profile](../concepts/einasto-profile.md) — Three-parameter dark matter density profile adopted to derive analytical ICM thermodynamic profiles.[^raw]
- **Polytropic Equation of State** (`concepts/polytropic-equation-of-state`, candidate) — Power-law relation $n_e(r)/n_{e0} = [T_e(r)/T_{e0}]^n$ combined with hydrostatic equilibrium.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Related to the core assumption of hydrostatic equilibrium used to infer total cluster masses from ICM profiles.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Cited as a motivating probe of universal pressure profiles and future application of the model.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Broader context of using ICM gas mass fractions and cluster masses to constrain cosmological parameters.[^raw]

## Limitations & Caveats

- **Outer-radius temperature mismatch:** Similar to Bulbul et al. (2010), the model does not reproduce the projected temperature profile well at intermediate and outer radii for some clusters, such as Abell 1835.[^raw]
- **Model-dependent outer mass discrepancies:** Within $r_{500}$, total and gas mass estimates can differ by $\sim 24$–$26\%$ from Vikhlinin et al. (2006) fits (e.g., Landry et al. 2013 for Abell 1835), attributable to both model choice ($6 \pm 6\%$ gas mass, $10 \pm 8\%$ total mass) and differences in the adopted temperature profile (up to $\pm 5\%$ within $r_{500}$).[^raw]
- **Hydrostatic and spherical symmetry assumptions:** The analytical derivation assumes spherical symmetry, hydrostatic equilibrium, and a universal pressure shape across polytropic and cool-core clusters, with $\tau_{\mathrm{cool}}(r)$ modifying the inferred central mass distribution.[^raw]

## Key Figures

- `normalized_M.png` — Normalized total mass profiles $M_{\mathrm{tot}}(r)$ for several values of $\alpha$, illustrating finite total mass and the central-only impact of the $\tau_{\mathrm{cool}}(r)$ correction.[^raw]
- `normalized_sx.png` — Normalized X-ray surface brightness profiles $S_{\mathrm{X}}(R)$ with and without the cool-core correction across $\alpha$ values.[^raw]
- `pressure_profile_a1835.png` — Parameterized radial electron pressure profile for Abell 1835 with $68.3\%$ confidence intervals compared against Landry et al. (2013) Vikhlinin and Bulbul fits.[^raw]
- `polytropic_clusters.png` — Surface brightness and temperature profile fits for the polytropic cluster subsample.[^raw]
- `cc_clusters.png` — Surface brightness and temperature profile fits for the cool-core cluster subsample, including Abell 1835.[^raw]

[^raw]: Mirakhor, Mohammad S. (2018). "Properties of the Intracluster Medium Assuming an Einasto Dark Matter Profile." 2018ApJ...866..148M.
