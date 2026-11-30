---
type: Source
title: "Large-scale bias and the peak background split"
description: "Uses the peak-background split to derive the large-scale Lagrangian and Eulerian halo bias directly from the unconditional halo mass function, introducing a modified Press-Schechter fitting formula that matches GIF simulations across mass and redshift."
tags: ["cosmology", "halo-bias", "halo-mass-function"]
aliases: ["1999MNRAS.308..119S", "astro-ph/9901122"]
bibcode: "1999MNRAS.308..119S"
arxiv: "astro-ph/9901122"
doi: "10.1046/j.1365-8711.1999.02692.x"
year: 1999
first_author: "Sheth, Ravi K."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:13Z }
resource: "https://ui.adsabs.harvard.edu/abs/1999MNRAS.308..119S"
sources:
  - id: "raw"
    resource: "../../raw/1999MNRAS.308..119S"
    title: "Large-scale bias and the peak background split"
    author: "human:sheth"
    last_modified: "1999-01-01T00:00:00Z"
---

# Sheth (1999): Large-scale bias and the peak background split

## Summary
Sheth & Tormen (1999) address the discrepancy between Press–Schechter-based halo bias predictions and N-body simulations, where low-mass haloes ($M < M_*$) are observed to be more strongly clustered (less anti-biased) than standard analytic models predict.[^raw] Using the peak-background split in the large-scale limit, they demonstrate that the conditional mass function reduces to a simple rescaling of the unconditional mass function, meaning that knowledge of the unconditional mass function alone is sufficient to compute the large-scale Lagrangian and Eulerian bias factors without needing full merger histories.[^raw]

To test this relation, the authors measure the unconditional halo mass function and the halo-to-matter power spectrum ratio $b^2(k) \equiv P_{\rm halo}(k)/P_{\rm matter}(k)$ in the GIF simulations across three cosmologies (SCDM, OCDM, and $\Lambda$CDM) and multiple redshifts ($z = 0$ to $4$).[^raw] They introduce a two-parameter modification to the Press–Schechter mass function ($a = 0.707$, $p = 0.3$) that accurately fits the simulated mass functions at all output times, and show that the resulting analytic bias formula reproduces the simulation bias for both low- and high-mass haloes, as well as in the two-epoch case where haloes form at $z_{\rm form} > z_{\rm obs}$.[^raw]

## Key Claims & Measurements
- In the large-scale limit ($|\delta| \ll 1$), the Eulerian linear bias is $b_{\rm Eul} = 1 + b_{\rm Lag}$ and is equivalent whether measured from counts-in-cells, correlation function ratios, or power spectrum ratios $b^2(k) = P_{\rm halo}(k)/P_{\rm matter}(k)$.[^raw]
- The GIF unconditional halo mass function across $z = 0, 0.5, 1, 2, 4$ is approximately universal in $\nu \equiv [\delta_{\rm c}(z)/\sigma(m)]^2$ and is well fit across SCDM, OCDM, and $\Lambda$CDM by a modified Press–Schechter form with $a = 0.707$ and $p = 0.3$ (versus standard Press–Schechter $a = 1$, $p = 0$, $A = 1/2$).[^raw]
- Haloes less massive than the typical collapse mass $M_*(z_{\rm form})$ are more positively biased (less anti-biased) than predicted by the standard Press–Schechter / Mo & White (1996) formula, while haloes more massive than $M_*$ are slightly less biased due to $a = 0.707 < 1$.[^raw]
- The analytic bias relation derived from the GIF mass function fit matches the large-scale bias measured in SCDM ($L = 85\ {\rm Mpc}/h$), OCDM ($L = 141\ {\rm Mpc}/h$), and $\Lambda$CDM ($L = 141\ {\rm Mpc}/h$) simulations both at $z_{\rm obs} = z_{\rm form}$ and in the two-epoch case ($z_{\rm form} = 2, 4$ observed at $z_{\rm obs} = 0$).[^raw]
- For an Einstein–de Sitter universe ($\Omega_0 = 1$, $\Lambda_0 = 0$), the spherical collapse threshold is $\delta_{\rm c}(z) = 1.68647$ with $\sigma(m) \propto (1+z)^{-1}$.[^raw]

## Key Equations & Formalism
- Modified Press–Schechter (GIF) unconditional mass function in terms of peak height $\nu \equiv [\delta_{\rm c}(z)/\sigma(m)]^2$:
  $$\nu\,f(\nu) = A\,\left(1 + \frac{1}{\nu'^{p}}\right)\,\left(\frac{\nu'}{2}\right)^{1/2}\,\frac{{\rm e}^{-\nu'/2}}{\sqrt{\pi}}$$
  where $\nu' = a\,\nu$ with $a = 0.707$, $p = 0.3$, and $A$ is fixed by requiring $\int f(\nu)\,{\rm d}\nu = 1$.[^raw]
- Peak-background split Lagrangian halo overdensity and linear Lagrangian bias:
  $$\delta^{\rm L}_{\rm h}(1|0) \approx \left[a\nu_1 - 1 + \frac{2p}{1 + (a\nu_1)^p}\right]\,\frac{\delta_0}{\delta_1} = b^{\rm GIF}_{\rm Lag}(m_1,\delta_1)\,\delta_0$$
  where $\delta_1 \equiv \delta_{\rm c}(\Omega_1)$ and $\nu_1 \equiv (\delta_1/\sigma_1)^2$.[^raw]
- Large-scale Eulerian halo bias factor:
  $$b^{\rm GIF}_{\rm Eul}(m_1,\delta_1) = 1 + \frac{a\nu_1 - 1}{\delta_1} + \frac{2p/\delta_1}{1 + (a\nu_1)^p}$$
  which reduces to the Cole & Kaiser (1989) and Mo & White (1996) formula when $a = 1$ and $p = 0$.[^raw]
- Two-epoch generalization for haloes formed at $z_{\rm form}$ and observed at $z_{\rm obs} < z_{\rm form}$:
  $$\nu_1 \equiv \frac{\delta^2_{\rm c}(\Omega_{\rm form})}{\sigma^2(m)}, \qquad \delta_1 \equiv \frac{D(z_{\rm obs})}{D(z_{\rm form})}\,\delta_{\rm c}(\Omega_{\rm form})$$
  where $D(z)$ is the linear theory growth factor and $\sigma(m)$ is linearly extrapolated to $z_{\rm form}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $n(m,\delta)$ | Unconditional halo mass function per unit mass | $(h^3\,{\rm Mpc}^{-3}\,M_\odot^{-1})$ or comoving number density per ${\rm d}m$ |
| $\bar\rho$ | Mean comoving background matter density | mass / comoving volume |
| $\nu$ | Dimensionless peak-height parameter, $[\delta_{\rm c}(z)/\sigma(m)]^2$ | dimensionless |
| $\delta_{\rm c}(z)$ | Critical linear overdensity for spherical collapse at redshift $z$ | dimensionless ($\approx 1.68647$ for $\Omega_0=1$) |
| $\sigma(m)$ | Linear-theory rms mass fluctuation in spheres of mean mass $m$ | dimensionless |
| $a, p, A$ | Shape and normalization parameters of the modified mass function | dimensionless ($a=0.707$, $p=0.3$) |
| $b_{\rm Lag}, b_{\rm Eul}$ | Large-scale linear Lagrangian and Eulerian halo bias factors | dimensionless ($b_{\rm Eul} = 1 + b_{\rm Lag}$) |
| $b(k)$ | Square root of halo-to-matter power spectrum ratio, $\sqrt{P_{\rm halo}(k)/P_{\rm matter}(k)}$ | dimensionless |
| $D(z)$ | Linear-theory density perturbation growth factor | dimensionless |
| $z_{\rm form}, z_{\rm obs}$ | Halo formation (identification) redshift and observation redshift | dimensionless |

## Data, Mocks & Tools Used
- **GIF Simulations** (`entities/gif`, candidate) — $256^3$-particle N-body runs in SCDM ($\Omega_0=1$, $h=0.5$, $L=85\ {\rm Mpc}/h$), OCDM ($\Omega_0=0.3$, $h=0.7$, $L=141\ {\rm Mpc}/h$), and $\Lambda$CDM ($\Omega_0=0.3$, $\Omega_\Lambda=0.7$, $h=0.7$, $L=141\ {\rm Mpc}/h$).[^raw]
- **Spherical Overdensity Group Finder** (`entities/spherical-overdensity`, candidate) — Used to identify dark matter haloes (minimum 20 particles, mass bins increasing by factors of 2 with lower limit $10 \times 2^m$ particles) in the GIF outputs.[^raw]

## Entities Mentioned
- **GIF Simulations** (`entities/gif`, candidate) — N-body simulation suite used to measure halo mass functions and power-spectrum bias.[^raw]
- **Virgo Consortium** (`entities/virgo-consortium`, candidate) — Collaboration that made the GIF simulations available.[^raw]

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — Introduces the modified Press–Schechter (Sheth–Tormen) parameterization for $\nu f(\nu)$ and tests its universality across $z = 0$–$4$.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Models large-scale linear Lagrangian and Eulerian halo bias $b_{\rm Eul} = 1 + b_{\rm Lag}$ as a function of halo mass and redshift.[^raw]
- **Peak-Background Split** (`concepts/peak-background-split`, candidate) — Core analytic method relating the conditional mass function on large scales to derivatives of the unconditional mass function.[^raw]
- **Spherical Collapse Model** (`concepts/spherical-collapse`, candidate) — Provides $\delta_{\rm c}(z)$ and the Eulerian-to-Lagrangian mapping $\delta_0(\delta)$ in the large-scale limit.[^raw]

## Limitations & Caveats
- The derivation assumes the large-scale linear limit ($|\delta| \ll 1$) and neglects the effects of stochasticity and nonlinearity in the halo bias relation.[^raw]
- On the largest scales probed by the GIF boxes, $b(k)$ still exhibits weak $k$-dependence (especially when $b(k)$ differs significantly from unity or when $z_{\rm form} > z_{\rm obs}$), so estimating the asymptotic large-scale bias via a linear least-squares fit to the 12 lowest-$k$ points at $k = 2\pi/L$ can slightly under- or overestimate the true $k \to 0$ limit.[^raw]
- The paper provides an empirical fit to the simulated unconditional mass function rather than a first-principles derivation of its shape, noting that reproducing the GIF mass function within excursion-set barrier crossing requires a mass-dependent (moving) collapse barrier rather than a constant spherical-collapse barrier.[^raw]
- The universality of fixed $a = 0.707$ and $p = 0.3$ across the three tested cosmologies is attributed in part to the similarity of their initial power spectrum shapes and may not hold identically for arbitrary initial spectra.[^raw]

## Key Figures
- `pbsf1.eps` — Square root of the halo-to-matter power spectrum ratio $b(k)$ at $z_{\rm obs} = z_{\rm form} \in \{0, 2, 4\}$ across mass bins in SCDM, OCDM, and $\Lambda$CDM.[^raw]
- `pbsf2.eps` — Unconditional halo mass functions $\nu f(\nu)$ from $z = 0, 0.5, 1, 2, 4$ in the GIF simulations compared against Press–Schechter, Zeldovich approximation, and the modified fitting formula.[^raw]
- `pbsf3.eps` — Large-scale Eulerian bias $b_{\rm Eul}$ at $z_{\rm obs} = z_{\rm form} \in \{0, 1, 2, 4\}$ compared against predictions from the GIF, Press–Schechter, and Zeldovich mass functions.[^raw]
- `pbsf4.eps` — Rescaled bias $\delta_1 b_{\rm Lag}$ as a function of $\nu$ across all formation redshifts and cosmologies, demonstrating universal scaling comparable to $\nu f(\nu)$.[^raw]
- `pbsf5.eps` — Halo-to-matter power spectrum ratio $b(k)$ for haloes formed at $z_{\rm form} = 4$ and $z_{\rm form} = 2$ and observed at $z_{\rm obs} = 0$.[^raw]
- `pbsf6.eps` — Large-scale Eulerian bias at $z_{\rm obs} = 0$ for haloes formed at $z_{\rm form} > 0$, compared against the two-epoch GIF, Press–Schechter, and Zeldovich predictions.[^raw]

[^raw]: Sheth, Ravi K. (1999). "Large-scale bias and the peak background split." 1999MNRAS.308..119S.
