---
type: Source
title: "Modified gravity constraints from the full shape modeling of clustering measurements from DESI 2024"
description: "Constraints on phenomenological modified gravity parameterizations and effective field theory of dark energy models using DESI DR1 full-shape clustering and BAO measurements combined with CMB, weak lensing, supernova, and BBN datasets."
tags: ["cosmology", "modified-gravity", "full-shape-clustering", "desi"]
aliases: ["2025JCAP...09..053I", "2411.12026"]
bibcode: "2025JCAP...09..053I"
arxiv: "2411.12026"
doi: "10.1088/1475-7516/2025/09/053"
year: 2025
first_author: "Ishak, M."
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025JCAP...09..053I"
sources:
  - id: "raw"
    resource: "../../raw/2025JCAP...09..053I"
    title: "Modified gravity constraints from the full shape modeling of clustering measurements from DESI 2024"
    author: "human:ishak"
    last_modified: "2025-01-01T00:00:00Z"
---

# Ishak (2025): Modified gravity constraints from the full shape modeling of clustering measurements from DESI 2024

## Summary
This paper tests general relativity (GR) on cosmological scales by constraining phenomenological modified gravity (MG) parameterizations and effective field theory (EFT) of dark energy models using Data Release 1 (DR1) of the Dark Energy Spectroscopic Instrument (DESI).[^raw] The primary DESI dataset consists of full-shape (FS) power-spectrum multipole measurements (monopole and quadrupole) from over 4.7 million unique galaxies and quasars across a $\sim 7{,}500\text{ deg}^2$ footprint ($0.1 < z < 2.1$), combined with post-reconstruction Baryon Acoustic Oscillations (BAO) from discrete tracers and the Ly$\alpha$ forest.[^raw] Because the growth of large-scale structure can distinguish gravity theories even when they share an identical expansion history, DESI's full-shape clustering provides a direct probe of gravitational physics.[^raw]

To break degeneracies and constrain both matter-growth ($\mu$) and light-bending ($\Sigma$, or gravitational slip $\eta$) sector modifications, DESI (FS+BAO) is combined with Cosmic Microwave Background (CMB) temperature, polarization, and lensing data from Planck and ACT DR6, Type Ia supernovae from DES-SN5YR, $3\times 2$-pt weak gravitational lensing and galaxy clustering from DES Year 3 (DESY3), and Big Bang Nucleosynthesis (BBN) priors on $\Omega_b h^2$.[^raw] The analysis evaluates both $\Lambda$CDM and dynamical dark energy ($w_0 w_a$CDM) expansion backgrounds, using `ISiTGR` built on `CAMB` and sampled with `cobaya`.[^raw]

In the appendices provided, the paper also validates the full-shape pipeline against ShapeFit (SF+BAO) compression, checks 1-loop perturbation theory kernels (`fkpt` MG kernels versus Einstein-de Sitter kernels), and tests for marginalization projection effects using Maximum A Posteriori (MAP) optimization via `prospect`.[^raw] Across the combined datasets (such as DESI+CMB+DESY5SN+DESY3), the ShapeFit comparison and MAP checks show consistency with GR ($\mu_0 = 0$, $\Sigma_0 = 0$) and confirm that projection-induced shifts on MG parameters remain within $1\sigma$.[^raw]

## Key Claims & Measurements
- **DESI DR1 sample:** Over 4.7 million unique galaxies and QSOs over $\sim 7{,}500\text{ deg}^2$ spanning $0.1 < z < 2.1$, split into six redshift bins across four tracers: 300,017 BGS ($0.1 < z < 0.4$), 2,138,600 LRG ($0.4 < z < 0.6$, $0.6 < z < 0.8$, $0.8 < z < 1.1$), 1,415,707 ELG ($1.1 < z < 1.6$), and 856,652 QSO ($0.8 < z < 2.1$).[^raw]
- **Power spectrum scale cuts:** Monopole ($\ell=0$) and quadrupole ($\ell=2$) measured over $0.02 < k / (h\,\mathrm{Mpc}^{-1}) < 0.2$ with bin width $\Delta k = 0.005\,h\,\mathrm{Mpc}^{-1}$; the hexadecapole ($\ell=4$) is excluded because it did not pass systematics tests.[^raw]
- **BBN prior (non-CMB runs):** $\Omega_b h^2 = 0.02198 \pm 0.00053$ with $N_{\rm eff} = 3.044$ fixed, derived using `PRyMordial`.[^raw]
- **ShapeFit $(\mu_0, \Sigma_0)$ comparison ($\Lambda$CDM background):**
  - DESI (SF+BAO) + CMB(PR3)-nl + DESY5SN: $\mu_0 = 0.10 \pm 0.25$, $\Sigma_0 = 0.363^{+0.12}_{-0.092}$.[^raw]
  - DESI (SF+BAO) + CMB(PR3)-nl + DESY5SN + DESY3: $\mu_0 = -0.10 \pm 0.23$, $\Sigma_0 = 0.039^{+0.043}_{-0.048}$ (consistent with GR).[^raw]
  - DESI (SF+BAO) + CMB(PR3)-l + DESY5SN (with CMB lensing instead of DESY3): $\mu_0 = -0.06 \pm 0.25$, $\Sigma_0 = 0.144 \pm 0.071$.[^raw]
- **Projection effects (MAP via `prospect`):** MAP values and marginalized posterior means for $\mu_0$ and $\Sigma_0$ agree within $1\sigma$ when combining DESI + CMB(`LoLLiPoP`-`HiLLiPoP`) + DESY5SN + DESY3, indicating limited projection-induced bias.[^raw]
- **Selected MAP estimates (`tab:mapvalues`):**
  - Flat $\mu_0\Sigma_0$ $\Lambda$CDM with DESI + CMB(PR3)-nl + DESY3: $\Omega_{\rm m} = 0.302$, $\sigma_8 = 0.8057$, $H_0 = 68.34\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\mu_0 = 0.02158$, $\Sigma_0 = 0.05945$.[^raw]
  - Flat $\mu_0\Sigma_0$ $\Lambda$CDM with DESI + CMB(`LoLLiPoP`-`HiLLiPoP`)-nl + DESY3 + DESSNY5: $\Omega_{\rm m} = 0.3068$, $\sigma_8 = 0.8155$, $H_0 = 67.86\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\mu_0 = 0.1013$, $\Sigma_0 = 0.01112$.[^raw]
  - Flat $\mu_0\eta_0$ $\Lambda$CDM with DESI + CMB(`LoLLiPoP`-`HiLLiPoP`)-nl + DESY3 + DESSNY5: $\Omega_{\rm m} = 0.3075$, $\sigma_8 = 0.81$, $H_0 = 67.82\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\mu_0 = 0.05567$, $\eta_0 = -0.06469$.[^raw]
  - Flat $\mu_0\Sigma_0\, w_0 w_a$ with DESI + CMB(`LoLLiPoP`-`HiLLiPoP`)-nl + DESY3 + DESSNY5: $w_0 = -0.7838$, $w_a = -0.7161$, $H_0 = 66.72\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\mu_0 = -0.096$, $\Sigma_0 = 0.0078$.[^raw]
  - Flat $\Lambda$CDM redshift binning with DESI + CMB(PR3)-nl + DESY3 + DES5YSN: $\mu_1 = 1.026$, $\mu_2 = 1.047$, $\Sigma_1 = 1.012$, $\Sigma_2 = 1.022$.[^raw]

## Key Equations & Formalism
- **ShapeFit linear power-spectrum template** (used in the Appendix B comparison against full-shape modeling):
  $$P^\prime_{\rm lin} = P^{\rm fid}_{\rm lin}\exp\left\{\frac{m}{a}\tanh\left[a\ln\left(\frac{k}{k_p}\right)\right]+n\ln\left(\frac{k}{k_p}\right) \right\}$$
  where $P^{\rm fid}_{\rm lin}$ is the fiducial linear power spectrum, $m$ and $n$ are broadband shape parameters (with $n = 0$ fixed due to strong anti-correlation with $m$), $k_p = 0.03\,h^{\rm fid}\,\mathrm{Mpc}^{-1}$ is the pivot scale, and $a = 0.6$.[^raw]

*(Note: The main-text equations defining the $(\mu, \Sigma, \eta)$ phenomenological parameterizations and EFT $\alpha$-basis reside in the truncated middle sections of the source text.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mu_0$ | Present-day modified gravity parameter modifying matter clustering / Poisson equation | dimensionless ($\mu_0 = 0$ in GR) |
| $\Sigma_0$ | Present-day modified gravity parameter modifying gravitational lensing potential | dimensionless ($\Sigma_0 = 0$ in GR) |
| $\eta_0$ | Present-day gravitational slip parameter | dimensionless ($\eta_0 = 0$ in GR) |
| $w_0, w_a$ | Dark energy equation-of-state parameters | dimensionless ($w_0 = -1, w_a = 0$ in $\Lambda$CDM) |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\Omega_{\rm m}$ | Present-day total matter density parameter | dimensionless |
| $\Omega_b h^2$ | Physical baryon density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude in $8\,h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $k$ | Comoving Fourier wavenumber | $h\,\mathrm{Mpc}^{-1}$ |
| $P^\prime_{\rm lin}$ | ShapeFit-rescaled linear matter power spectrum | $(h^{-1}\mathrm{Mpc})^3$ |
| $m, n$ | ShapeFit broadband power-spectrum shape parameters | dimensionless |
| $R - 1$ | Gelman-Rubin MCMC convergence diagnostic | dimensionless |

## Data, Mocks & Tools Used
- [DESI](../entities/desi.md) — DR1 full-shape galaxy/quasar clustering ($0.1 < z < 2.1$) and post-reconstruction + Ly$\alpha$ BAO likelihoods.[^raw]
- [Planck](../entities/planck.md) — Planck 2018 PR3 (`plik`, `Commander`, `SimAll`), PR4 `NPIPE` CMB lensing, `Camspec`, and `LoLLiPoP`-`HiLLiPoP` likelihoods.[^raw]
- [ACT](../entities/act.md) — ACT DR6 CMB lensing (`actplanck_baseline`) combined with Planck PR4 lensing.[^raw]
- [DES Y3](../entities/des-y3.md) — $3\times 2$-pt weak lensing and galaxy clustering with linear scale cuts and `use_Weyl=true`.[^raw]
- **DES-SN5YR** (`entities/des-sn5yr`, candidate) — 194 low-$z$ and 1,635 photometrically classified Type Ia supernovae ($0.025 < z < 1.3$).[^raw]
- [CAMB](../entities/camb.md) — Underlying Boltzmann solver for `ISiTGR`.[^raw]
- **ISiTGR** (`entities/isitgr`, candidate) — Integrated Software in Testing General Relativity, used for functional, binned, and hybrid MG parameterizations.[^raw]
- [cobaya](../entities/cobaya.md) — Bayesian cosmological inference and Metropolis-Hastings MCMC framework.[^raw]
- **velocileptors** (`entities/velocileptors`, candidate) — Eulerian perturbation theory code for full-shape power-spectrum modeling.[^raw]
- **pypower** (`entities/pypower`, candidate) — Yamamoto estimator implementation for power-spectrum multipoles.[^raw]
- **desilike** (`entities/desilike`, candidate) — DESI likelihood package integrated with `cobaya`.[^raw]
- **prospect** (`entities/prospect`, candidate) — Simulated annealing optimizer used for MAP estimates to assess projection effects.[^raw]

## Entities Mentioned
- [DESI](../entities/desi.md) — Primary spectroscopic galaxy, quasar, and Ly$\alpha$ forest survey (DR1).[^raw]
- [Planck](../entities/planck.md) — CMB temperature, polarization, and lensing dataset.[^raw]
- [ACT](../entities/act.md) — Ground-based CMB lensing dataset (DR6).[^raw]
- [DES](../entities/des.md) — Dark Energy Survey collaboration providing SN Ia and $3\times 2$-pt datasets.[^raw]
- [DES Y3](../entities/des-y3.md) — Weak lensing and galaxy clustering $3\times 2$-pt dataset.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code wrapped by `ISiTGR`.[^raw]
- **ISiTGR** (`entities/isitgr`, candidate) — Modified gravity Boltzmann solver extension.[^raw]
- [cobaya](../entities/cobaya.md) — MCMC cosmological inference framework.[^raw]
- **velocileptors** (`entities/velocileptors`, candidate) — Perturbation theory full-shape modeling code.[^raw]
- **pypower** (`entities/pypower`, candidate) — Power-spectrum multipole estimator.[^raw]
- **prospect** (`entities/prospect`, candidate) — MAP optimization package.[^raw]

## Concepts Covered
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Post-reconstruction galaxy/QSO and Ly$\alpha$ BAO distance measurements combined with full-shape clustering.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Imprinted in the power-spectrum monopole and quadrupole multipoles to probe structure growth.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Extended $w_0 w_a$CDM expansion background tested alongside modified gravity parameters.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Included via DES Y3 $3\times 2$-pt weak gravitational lensing to constrain $\Sigma_0$.[^raw]
- **Modified Gravity** (`concepts/modified-gravity`, candidate) — Phenomenological $(\mu, \Sigma, \eta)$ and EFT $\alpha$-basis deviations from General Relativity.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Planck PR4 + ACT DR6 $C_\ell^{\phi\phi}$ constraining the lensing potential.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC posterior sampling and MAP projection-effect diagnostics.[^raw]
- **Full-Shape Power Spectrum** (`concepts/full-shape-power-spectrum`, candidate) — Perturbation-theory modeling of power-spectrum multipoles versus ShapeFit compression.[^raw]

## Limitations & Caveats
- The hexadecapole ($\ell=4$) of the DESI DR1 power spectrum did not pass systematics tests and is excluded from the cosmological fits.[^raw]
- ShapeFit compression (Appendix B) was not designed or validated for modified gravity theories, so ShapeFit-derived MG constraints require extra caution.[^raw]
- Full-shape EFT nuisance parameters introduce degeneracy directions that can cause marginalization projection effects in extended models, though MAP tests show biases remain within $1\sigma$ for the combined datasets.[^raw]
- EFT $\alpha$-basis MCMC chains converge more slowly than $\mu$–$\Sigma$ chains, requiring a relaxed convergence threshold of $R - 1 \le 0.1$ (versus $R - 1 \le 0.01$ or $0.03$).[^raw]
- In the truncated excerpt available here, main-body posterior tables and EFT $\alpha$-basis parameter constraints are not present; only ShapeFit comparison constraints and MAP table values from the appendices are directly observed.[^raw]

## Key Figures
- `EdSvsMG.pdf` — Ratio of 1-loop power-spectrum multipoles ($\ell=0, 2, 4$) computed with full MG kernels (`fkpt`) versus Einstein-de Sitter kernels for $\mu_0 = 0.5$ ($c_1 = \lambda = 0$).[^raw]
- `SF_DES_MG_mu0_Sigma0.pdf` — 68% and 95% credible contours in the $\mu_0$–$\Sigma_0$ plane comparing DESI (SF+BAO) + CMB(PR3) + DESY5SN (with/without CMB lensing and DESY3) against DESI (FS+BAO) dotted contours.[^raw]
- `LCDM_1D_cM.pdf` — 1D posterior constraints on EFT parameter $c_M$ in a $\Lambda$CDM background.[^raw]
- `LCDM_2D_cM_vs_cB.pdf` — 2D posterior contours in the $c_M$–$c_B$ EFT parameter plane in a $\Lambda$CDM background.[^raw]
- `Omega_Pmax_sub.pdf` — Subset posterior contours involving matter/expansion parameters and $P_{\max}$ or prior-range tests.[^raw]
- `Omega_sub.pdf` — Subset posterior contours in $\Lambda$CDM background.[^raw]
- `Omega_sub_w0wa.pdf` — Subset posterior contours in a $w_0 w_a$CDM background.[^raw]
- `Sigma0WiskerPlot.pdf` — Whisker summary plot of $\Sigma_0$ constraints across dataset combinations.[^raw]
- `mu0WiskerPlot.pdf` — Whisker summary plot of $\mu_0$ constraints across dataset combinations.[^raw]
- `muSigmaAllw0wa.pdf` — $\mu_0$–$\Sigma_0$ constraints across all dataset combinations in a $w_0 w_a$CDM background.[^raw]
- `muSigmaBinDESIDESSNY5CMB.pdf` — Redshift-binned $\mu(z)$–$\Sigma(z)$ constraints from DESI + DES-SN5YR + CMB.[^raw]
- `muSigmaCMBl.pdf` — $\mu_0$–$\Sigma_0$ constraints from CMB with lensing.[^raw]
- `muSigmaCMBlDESI.pdf` — $\mu_0$–$\Sigma_0$ constraints from DESI + CMB with lensing.[^raw]
- `muSigmaCMBnl.pdf` — $\mu_0$–$\Sigma_0$ constraints from CMB without lensing.[^raw]
- `muSigmaCMBnlDESI.pdf` — $\mu_0$–$\Sigma_0$ constraints from DESI + CMB without lensing.[^raw]

[^raw]: Ishak, M. (2025). "Modified gravity constraints from the full shape modeling of clustering measurements from DESI 2024." 2025JCAP...09..053I.
