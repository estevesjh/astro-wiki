---
type: Source
title: "Arcs from a universal dark-matter halo profile."
description: "Analytical demonstration that the singular Navarro-Frenk-White (NFW) dark-matter halo profile necessarily produces radial gravitational lensing critical curves and arcs, with parameter constraints applied to MS 2137 and Abell 370."
tags: ["strong-lensing", "dark-matter-halos", "galaxy-clusters"]
aliases: ["1996A&A...313..697B", "astro-ph/9602053"]
bibcode: "1996A&A...313..697B"
arxiv: "astro-ph/9602053"
doi: "10.48550/arXiv.astro-ph/9602053"
year: 1996
first_author: "Bartelmann, M."
journal: "A&A"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:48:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/1996A&A...313..697B"
sources:
  - id: "raw"
    resource: "../../raw/1996A&A...313..697B"
    title: "Arcs from a universal dark-matter halo profile."
    author: "human:bartelmann"
    last_modified: "1996-01-01T00:00:00Z"
---

# Bartelmann (1996): Arcs from a universal dark-matter halo profile.

## Summary

Bartelmann (1996) investigates whether the universal, centrally singular dark-matter halo density profile $\rho(x) = \rho_{\mathrm{s}} / [x(1+x)^2]$ found in CDM numerical simulations by Navarro, Frenk, & White (1995a,b) can produce radial gravitational arcs in galaxy clusters, which had previously been thought to require a flat central density core.[^raw] By deriving the exact projected surface-mass density $\Sigma(x)$, convergence $\kappa(x)$, and dimensionless enclosed mass $m(x)$ for the NFW profile, the author proves that the radial eigenvalue $\lambda_{\mathrm{r}} = 1 - (d/dx)(m/x)$ always crosses zero at some finite radius $x_{\mathrm{r}}$ for any choice of $\rho_{\mathrm{s}}$ and $r_{\mathrm{s}}$.[^raw] Moreover, this radial critical curve is shown to be robust against a spatially constant external shear field $\gamma < 1$, which shifts the critical curve locations by $\mathcal{O}(\gamma)$ without destroying them.[^raw]

When both a radial arc and a tangential arc are observed in the same cluster, their radial-to-tangential separation ratio $\alpha \equiv x_{\mathrm{r}}/x_{\mathrm{t}}$ and critical surface-mass density ratio $\sigma \equiv \Sigma_{\mathrm{cr,r}}/\Sigma_{\mathrm{cr,t}}$ determine $x_{\mathrm{t}}$, allowing both $r_{\mathrm{s}}$ and $\rho_{\mathrm{s}}$ to be inferred.[^raw] Applying this formalism to the two clusters with reported radial arcs—MS 2137 ($z_{\mathrm{c}} = 0.315$) and Abell 370 ($z_{\mathrm{c}} = 0.375$)—and adopting a typical simulated cluster scale radius $r_{\mathrm{s}} \sim 250\,h^{-1}\,\mathrm{kpc}$ in an Einstein-de Sitter ($\Omega_0 = 1$) cosmology yields redshift predictions for the arcs that can be tested spectroscopically.[^raw] A potential tension with the NFW profile is that tangential arcs formed well within $r_{\mathrm{s}}$ experience large radial magnifications ($\sim 2\text{--}5$), requiring intrinsically narrow background sources unless cluster substructure increases the arc separation and lowers $\kappa(x_{\mathrm{t}})$.[^raw]

## Key Claims & Measurements

- **Guaranteed existence of radial critical curves:** Because $(d/dx)(m/x) \to \infty$ as $x \to 0$ and $(d/dx)(m/x) \to 0$ as $x \to \infty$ continuously, the singular NFW profile ($\rho \propto r^{-1}$ as $r \to 0$) necessarily possesses both a radial critical curve ($\lambda_{\mathrm{r}} = 0$ at $x_{\mathrm{r}}$) and a tangential critical curve ($\lambda_{\mathrm{t}} = 0$ at $x_{\mathrm{t}}$) for any $\rho_{\mathrm{s}}$ and $r_{\mathrm{s}}$.[^raw]
- **Stability under external shear:** Adding a first-order external shear $\gamma < 1$ shifts the radial and tangential critical curves by $\Delta x_{\mathrm{r}} = \gamma \cos 2\theta / \lambda_{\mathrm{r}}'(x_{\mathrm{r}})$ and $\Delta x_{\mathrm{t}} = -\gamma \cos 2\theta / \lambda_{\mathrm{t}}'(x_{\mathrm{t}})$ (of order $\gamma$), but cannot eliminate the radial critical curve.[^raw]
- **MS 2137 constraints:** At $z_{\mathrm{c}} = 0.315$, the radial and tangential arcs lie at $r_{\mathrm{r}} = 5''.0$ and $r_{\mathrm{t}} = 15''.5$ ($45\,h^{-1}\,\mathrm{kpc}$), giving $\alpha = 0.32$.[^raw] Assuming $r_{\mathrm{s}} \sim 250\,h^{-1}\,\mathrm{kpc}$ ($\sim 20\%$ of $r_{200}$) gives $x_{\mathrm{t}} \sim 0.2$ and $1 \lesssim \sigma \lesssim 1.2$, predicting that both arcs lie at very similar redshifts or at $z_{\mathrm{r,t}} \gtrsim 1$.[^raw]
- **Abell 370 constraints:** For the subcluster at $z_{\mathrm{c}} = 0.375$, $r_{\mathrm{t}} \simeq 10''$ ($\simeq 32\,h^{-1}\,\mathrm{kpc}$) and $\alpha \simeq 0.7$.[^raw] Adopting $r_{\mathrm{s}} \sim 250\,h^{-1}\,\mathrm{kpc}$ gives $x_{\mathrm{t}} \simeq 0.13$ ($\kappa_{\mathrm{s}} \sim 0.2$) and $0.6 \lesssim \sigma \lesssim 0.8$, requiring $z_{\mathrm{t}} \lesssim 0.7$ (consistent with the spectroscopic $z_{\mathrm{t}} = 0.724$) and $z_{\mathrm{r}} \sim 1.5$ (qualitatively consistent with lens-model $z_{\mathrm{r}} = 1.3 \pm 0.2$).[^raw]
- **Abell 370 NFW parameters:** With $z_{\mathrm{c}} = 0.375$, $z_{\mathrm{t}} = 0.724$, and $\Omega_0 = 1$, $\Sigma_{\mathrm{cr}} = 1.41\,h\,\mathrm{g\,cm^{-2}}$, yielding $\Sigma_{\mathrm{s}} \equiv \rho_{\mathrm{s}} r_{\mathrm{s}} \sim 0.28\,h\,\mathrm{g\,cm^{-2}}$, characteristic overdensity $\delta_{\mathrm{c}} \sim 2 \times 10^4$, and concentration $c \equiv r_{200}/r_{\mathrm{s}} \sim 7$.[^raw]
- **Radial magnification of tangential arcs:** For $x_{\mathrm{t}} \sim 0.2$ in MS 2137 ($\lambda_{\mathrm{r}}(x_{\mathrm{t}}) \sim 0.5$), the radial magnification is $\sim 2$, requiring a source radial width $\lesssim 0''.4$ (or $\lesssim 1''$ for the $2''$ faint halo at $0''.8$ seeing); for $x_{\mathrm{t}} \sim 0.13$ in A 370, the radial magnification is $\sim 2.5$ (source size $\sim 0''.6$); and for typical tangential arcs well inside $r_{\mathrm{s}}$, radial magnifications of $\sim 3\text{--}5$ imply source sizes $\sim 0''.2\text{--}0''.3$.[^raw]

## Key Equations & Formalism

- **Universal NFW density profile:**
  $$\rho(x) = \frac{\rho_{\mathrm{s}}}{x(1+x)^2}$$
  where $x \equiv r / r_{\mathrm{s}}$ is the dimensionless radius in units of the scale radius $r_{\mathrm{s}}$, and $\rho_{\mathrm{s}}$ is the characteristic density.[^raw]

- **Projected surface-mass density and convergence:**
  $$\Sigma(x) = \frac{2\rho_{\mathrm{s}} r_{\mathrm{s}}}{x^2 - 1} f(x), \qquad \kappa(x) = 2\kappa_{\mathrm{s}} \frac{f(x)}{x^2 - 1}$$
  where $\kappa_{\mathrm{s}} \equiv \rho_{\mathrm{s}} r_{\mathrm{s}} \Sigma_{\mathrm{cr}}^{-1}$, $\Sigma_{\mathrm{cr}} = \frac{c^2}{4\pi G} \frac{D_{\mathrm{s}}}{D_{\mathrm{d}} D_{\mathrm{ds}}}$, and $f(x)$ is the piecewise analytic projection function ($f(1) = 0$).[^raw]

- **Dimensionless enclosed mass and Jacobian eigenvalues:**
  $$m(x) = 4\kappa_{\mathrm{s}} g(x), \qquad \lambda_{\mathrm{r}} = 1 - \frac{d}{dx}\frac{m}{x}, \qquad \lambda_{\mathrm{t}} = 1 - \frac{m}{x^2}$$
  where $m(x) \equiv 2\int_0^x dy\,y\kappa(y)$ and radial/tangential critical curves satisfy $\lambda_{\mathrm{r}} = 0$ and $\lambda_{\mathrm{t}} = 0$, respectively.[^raw]

- **Joint radial–tangential arc constraint:**
  $$\sigma \equiv \frac{\Sigma_{\mathrm{cr,r}}}{\Sigma_{\mathrm{cr,t}}} = \left(\frac{g'(\alpha x_{\mathrm{t}})}{\alpha x_{\mathrm{t}}} - \frac{g(\alpha x_{\mathrm{t}})}{(\alpha x_{\mathrm{t}})^2}\right) \frac{x_{\mathrm{t}}^2}{g(x_{\mathrm{t}})}$$
  where $\alpha \equiv x_{\mathrm{r}} / x_{\mathrm{t}}$ is the observable ratio of radial-to-tangential arc separations, enabling $x_{\mathrm{t}}$ (and hence $r_{\mathrm{s}}$ and $\rho_{\mathrm{s}}$) to be solved when arc redshifts are known.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{\mathrm{s}}$ | NFW halo scale radius | $h^{-1}\,\mathrm{kpc}$ |
| $x$ | Dimensionless radius $r / r_{\mathrm{s}}$ | dimensionless |
| $\rho_{\mathrm{s}}$ | Characteristic NFW density | $\mathrm{g\,cm^{-3}}$ or $M_\odot\,\mathrm{kpc}^{-3}$ |
| $\Sigma(x)$ | Projected surface-mass density | $\mathrm{g\,cm^{-2}}$ |
| $\Sigma_{\mathrm{cr}}$ | Critical surface-mass density for lensing | $h\,\mathrm{g\,cm^{-2}}$ |
| $\kappa(x)$ | Dimensionless convergence $\Sigma(x)/\Sigma_{\mathrm{cr}}$ | dimensionless |
| $\kappa_{\mathrm{s}}$ | Characteristic convergence $\rho_{\mathrm{s}} r_{\mathrm{s}} \Sigma_{\mathrm{cr}}^{-1}$ | dimensionless |
| $m(x)$ | Dimensionless enclosed mass within $x$ | dimensionless |
| $\lambda_{\mathrm{r}}, \lambda_{\mathrm{t}}$ | Radial and tangential Jacobian eigenvalues | dimensionless |
| $x_{\mathrm{r}}, x_{\mathrm{t}}$ | Dimensionless radii of radial and tangential critical curves | dimensionless |
| $\gamma$ | External gravitational shear amplitude | dimensionless |
| $\alpha$ | Ratio of radial to tangential arc radii $x_{\mathrm{r}} / x_{\mathrm{t}}$ | dimensionless |
| $\sigma$ | Ratio of critical surface-mass densities $\Sigma_{\mathrm{cr,r}} / \Sigma_{\mathrm{cr,t}}$ | dimensionless |
| $c$ | Halo concentration parameter $r_{200} / r_{\mathrm{s}}$ | dimensionless |

## Data, Mocks & Tools Used

- **MS 2137** (`entities/ms-2137`, candidate) — Galaxy cluster at $z_{\mathrm{c}} = 0.315$ hosting the first detected radial arc ($r_{\mathrm{r}} = 5''.0$) and a giant tangential arc ($r_{\mathrm{t}} = 15''.5$).[^raw]
- **Abell 370** (`entities/abell-370`, candidate) — Bimodal galaxy cluster at $z_{\mathrm{c}} = 0.375$ hosting a radial arc and the first discovered giant tangential arc ($z_{\mathrm{t}} = 0.724$, $r_{\mathrm{t}} \simeq 10''$).[^raw]

## Entities Mentioned

- **MS 2137** (`entities/ms-2137`, candidate) — Cluster lens at $z_{\mathrm{c}} = 0.315$ used to test NFW arc redshift predictions.[^raw]
- **Abell 370** (`entities/abell-370`, candidate) — Bimodal cluster lens at $z_{\mathrm{c}} = 0.375$ used to test NFW arc redshift predictions and estimate $\delta_{\mathrm{c}}$ and $c$.[^raw]

## Concepts Covered

- [NFW Profile](../concepts/nfw-profile.md) — Analytical lensing properties ($\Sigma$, $\kappa$, $m$, and critical curves) of the universal $\rho \propto x^{-1}(1+x)^{-2}$ halo profile.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Use of simulation-motivated $r_{\mathrm{s}} \sim 0.2 r_{200}$ ($\sim 250\,h^{-1}\,\mathrm{kpc}$) and $c \sim 7$ for cluster-mass halos.[^raw]
- **Strong Gravitational Lensing** (`concepts/strong-lensing`, candidate) — Formation of radial and tangential critical curves and giant arcs by cluster-scale potentials.[^raw]

## Limitations & Caveats

- Arc redshifts are unmeasured for both arcs in MS 2137 and for the radial arc in Abell 370, preventing direct, model-independent determination of $r_{\mathrm{s}}$ and $\rho_{\mathrm{s}}$ without assuming simulation-motivated $r_{\mathrm{s}} \sim 250\,h^{-1}\,\mathrm{kpc}$.[^raw]
- Cosmological distance ratios are evaluated assuming an Einstein-de Sitter ($\Omega_0 = 1$) universe.[^raw]
- Contributions from a central cluster galaxy (which can shift the radial critical curve) are neglected, and Abell 370 is modeled using a single subcluster clump despite its observed bimodality.[^raw]
- Tangential arcs located well within $r_{\mathrm{s}}$ are radially magnified by factors of $\sim 2\text{--}5$, requiring very narrow intrinsic radial source sizes ($\sim 0''.2\text{--}0''.6$) unless cluster substructure increases arc radii and reduces $\kappa(x_{\mathrm{t}})$.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Bartelmann, M. (1996). "Arcs from a universal dark-matter halo profile.." 1996A&A...313..697B.
