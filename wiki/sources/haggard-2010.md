---
type: Source
title: "The Field X-ray AGN Fraction to z = 0.7 from the Chandra Multiwavelength Project and the Sloan Digital Sky Survey"
description: "Measures the field X-ray AGN fraction ($L_X(0.5\text{--}8\text{ keV}) \ge 10^{42}\text{ erg s}^{-1}$) to $z = 0.7$ across $>20\text{ deg}^2$ by combining Extended ChaMP X-ray observations with SDSS optical photometry and redshifts."
tags: ["extragalactic", "agn", "x-ray-surveys"]
aliases: ["2010ApJ...723.1447H", "1004.1638"]
bibcode: "2010ApJ...723.1447H"
arxiv: "1004.1638"
doi: "10.48550/arXiv.1004.1638"
year: 2010
first_author: "Haggard, Daryl"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:59:40Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010ApJ...723.1447H"
sources:
  - id: "raw"
    resource: "../../raw/2010ApJ...723.1447H"
    title: "The Field X-ray AGN Fraction to z = 0.7 from the Chandra Multiwavelength Project and the Sloan Digital Sky Survey"
    author: "human:haggard"
    last_modified: "2010-01-01T00:00:00Z"
---

# Haggard (2010): The Field X-ray AGN Fraction to z = 0.7 from the Chandra Multiwavelength Project and the Sloan Digital Sky Survey

## Summary

Haggard et al. (2010) measure the fraction of field galaxies hosting X-ray-active galactic nuclei (AGN) out to $z = 0.7$ using the Extended [Chandra X-ray Observatory](../entities/chandra.md) Multiwavelength Project (ChaMP) overlapping the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md). Combining spectroscopic redshifts from SDSS DR7, ChaMP, and NED with SDSS photometric redshifts across 323 overlapping Chandra fields ($\gtrsim 21\text{ deg}^2$ of clean joint coverage), the authors assemble a parent sample of more than $100,000$ field galaxies and nearly $1,600$ X-ray detections, adopting a standard cosmology of $H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_{\Lambda} = 0.7$, and $\Omega_M = 0.3$.[^raw]

Using ChaMP's `xskycover` ACIS sensitivity maps to assign 50\% and 90\% detection completeness limits and flux upper limits at every sky position, the study evaluates the AGN fraction—defined for broad-band luminosities $L_X(0.5\text{--}8\text{ keV}) \ge 10^{42}\text{ erg s}^{-1}$—and its asymmetric uncertainties via the $\beta$ distribution across five independent volume-limited samples complete in redshift and $i$-band absolute magnitude ($z \ge 0.0025$). The field AGN fraction rises strongly with optical luminosity (from $0.16 \pm 0.06\%$ at $-18 > M_i > -20$ to $3.80 \pm 0.92\%$ at $M_i < -23$), shows tentative evidence for $(1+z)^3$ or $(1+z)^4$ redshift evolution, and peaks in host galaxies with blue rest-frame $(U-V)_0$ colors (for $\log M_{\star} > 10.6$).[^raw]

Comparing against Chandra cluster studies over matched redshift and $R$-band magnitude ranges ($0.05 < z < 0.31$, $M_R < -20$), the ChaMP/SDSS field AGN fraction ($1.19 \pm 0.11\%$) agrees closely with the cluster AGN fraction ($1.0\%$). Comparisons with narrow, deep-field surveys such as zCOSMOS show broad consistency alongside systematic offsets attributable to differences in optical selection, redshift weighting, and cosmic variance.[^raw]

## Key Claims & Measurements

- **Sample size and sky coverage:** Across 323 Chandra Cycle 1–6 fields overlapping SDSS DR5 (from 392 total Extended ChaMP fields), X-ray quality cuts yield $\approx 26\text{ deg}^2$ of X-ray area and a lower limit of $\approx 21\text{ deg}^2$ of joint ChaMP/SDSS coverage (483,940 SDSS objects from a 980,214-object parent catalog), yielding $>100,000$ galaxies and $\approx 1,600$ X-ray detections.[^raw]
- **Volume-limited field AGN fractions ($L_X(0.5\text{--}8\text{ keV}) > 10^{42}\text{ erg s}^{-1}$, $z_{\rm min} = 0.0025$):**
  - $F_{AGN,1} = 0.16 \pm 0.06\%$ ($z \le 0.125$, $-18 > M_i > -20$).[^raw]
  - $F_{AGN,2} = 0.50 \pm 0.11\%$ ($z \le 0.275$, $-20 > M_i > -21$).[^raw]
  - $F_{AGN,3} = 1.27 \pm 0.18\%$ ($z \le 0.400$, $-21 > M_i > -22$).[^raw]
  - $F_{AGN,4} = 2.85 \pm 0.39\%$ ($z \le 0.550$, $-22 > M_i > -23$).[^raw]
  - $F_{AGN,5} = 3.80 \pm 0.92\%$ ($z \le 0.700$, $M_i < -23$).[^raw]
- **Field vs. cluster AGN fraction:** For field galaxies with $0.05 < z < 0.31$ and $M_R < -20$, $F_{AGN} = 1.19 \pm 0.11\%$, in excellent agreement with the Chandra cluster AGN fraction of $1.0\%$ reported by Martini et al. (2007).[^raw]
- **Host color trend ($\log M_{\star} > 10.6$, $0.0025 < z < 0.4$):** Across four rest-frame $(U-V)_0$ color bins from blue to red, the redshift-weighted ChaMP/SDSS AGN fractions are $0.67 \pm 0.12\%$, $0.26 \pm 0.10\%$, $0.14 \pm 0.08\%$, and $0.40 \pm 0.19\%$ (and $0.54 \pm 0.19\%$, $0.93 \pm 0.37\%$, $0.51 \pm 0.33\%$, and $0.36 \pm 0.3\%$ in the $0.275 < z < 0.4$ bin), showing higher AGN fractions in bluer hosts, systematically lower than zCOSMOS ($3.5 \pm 0.9\%$, $3.9 \pm 0.6\%$, $1.2 \pm 0.3\%$, $0.25 \pm 0.35\%$) except in the reddest bin.[^raw]
- **Redshift evolution:** The data are consistent with $(1+z)^3$ or $(1+z)^4$ pure luminosity evolution (PLE) of the X-ray AGN luminosity function, though intertwined with host galaxy color evolution.[^raw]

## Key Equations & Formalism

- **Dropped X-ray-observed galaxies (denominator completeness cut):**
  $$N_{lim,drop} = \sum^{z_{max}}_{z_{min}} \sum^{M_{bright}}_{M_{faint}} \sum^{\infty}_{L_X^{\prime}} G(L_{X,lim}, M_i, bestz)$$
  where $G(L_{X,lim}, M_i, bestz)$ counts X-ray-observed galaxies in the volume-limited optical sample (spanning redshift $z_{min}$ to $z_{max}$ and absolute magnitude $M_{bright}$ to $M_{faint}$) that fail the X-ray completeness threshold $L_X^{\prime}$ and are dropped from the denominator $N_{lim}$.[^raw]

- **Dropped X-ray-detected galaxies (numerator completeness cut):**
  $$N_{det,drop} = \sum^{z_{max}}_{z_{min}} \sum^{M_{bright}}_{M_{faint}} \sum^{\infty}_{L_X^{\prime}} \sum^{\infty}_{L_X^{\prime}} X(L_X, L_{X,lim}, M_i, bestz)$$
  where $X(L_X, L_{X,lim}, M_i, bestz)$ counts X-ray-detected sources eliminated from the numerator $N_{det}$ by the X-ray completeness criteria.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L_X(0.5\text{--}8\text{ keV})$ | Broad-band X-ray luminosity | $\mathrm{erg\,s^{-1}}$ |
| $L_X^{\prime}$ | Limiting X-ray luminosity threshold | $\mathrm{erg\,s^{-1}}$ |
| $L_{X,lim}$ | X-ray luminosity upper limit at sky position | $\mathrm{erg\,s^{-1}}$ |
| $F_{AGN}$ | X-ray AGN fraction ($L_X > 10^{42}\text{ erg s}^{-1}$) | dimensionless (percent) |
| $z$ | Spectroscopic or photometric redshift ($bestz$) | dimensionless |
| $M_i$ | Absolute $i$-band optical magnitude | mag |
| $M_R$ | Absolute $R$-band optical magnitude | mag |
| $(U-V)_0$ | Rest-frame optical color | mag |
| $M_{\star}$ | Host galaxy stellar mass | $M_{\odot}$ |
| $N_{det}$ | Number of X-ray-detected galaxies in sample | count |
| $N_{lim}$ | Number of X-ray-observed galaxies in denominator | count |
| $N_{det,drop}, N_{lim,drop}$ | X-ray-detected / observed objects dropped by X-ray cuts | count |

## Data, Mocks & Tools Used

- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS X-ray imaging across 323 Extended ChaMP fields overlapping SDSS DR5, with `xskycover` sensitivity maps for 50\% and 90\% detection completeness.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR5/DR6 UberCal $u,g,r,i,z$ photometry ($14.5 < i_{\rm psf} < 21.0$), DR7 spectroscopic catalog, MPA/JHU value-added catalog, and photometric redshift catalogs.[^raw]
- [CIAO](../entities/ciao.md) — Used via `wavdetect` (scales 1, 2, 4, 8, 16, 32 pixels, $P = 10^{-6}$) to compute local background threshold maps for `xskycover`.[^raw]
- **USNO-B** (`entities/usno-b`, candidate) — Combined with SDSS in the Munn proper-motion catalog to reject stars ($>3\sigma$ in one coordinate and total proper motion $>11\text{ mas yr}^{-1}$).[^raw]
- **NASA/IPAC Extragalactic Database (NED)** (`entities/ned`, candidate) — Cross-correlated for additional optical spectroscopy and redshifts.[^raw]

## Entities Mentioned

- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory for ChaMP Cycle 1–6 fields and cluster AGN comparisons.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary optical imaging and spectroscopic survey.[^raw]
- [CIAO](../entities/ciao.md) — X-ray data analysis software running `wavdetect`.[^raw]
- **Chandra Multiwavelength Project (ChaMP)** (`entities/champ`, candidate) — Wide-area serendipitous X-ray survey providing catalogs, spectroscopy, and `xskycover` completeness maps.[^raw]
- **Chandra Deep Field South (CDF-S)** (`entities/cdfs`, candidate) — Deep X-ray field used to verify `xskycover` 50\% and 90\% completeness limits.[^raw]
- [zCOSMOS](../entities/zcosmos.md) — 10k spectroscopic redshift survey used for field AGN fraction and $(U-V)_0$ color comparisons.[^raw]
- **USNO-B** (`entities/usno-b`, candidate) — Astrometric catalog used for star rejection via proper motions.[^raw]
- **NASA/IPAC Extragalactic Database (NED)** (`entities/ned`, candidate) — External spectroscopic redshift source.[^raw]

## Concepts Covered

- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Combined with spectroscopic redshifts to construct volume-limited field samples to $z = 0.7$, with $z_{\rm min} = 0.0025$ to mitigate low-$z$ artifacts.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Discussed via AGN feedback truncating star formation and the connection between SMBH accretion and star formation in blue vs. red host galaxies.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Related to host stellar mass cuts ($\log M_{\star} > 10.6$) and cosmic downsizing of SMBHs and spheroids.[^raw]
- **X-ray AGN Fraction** (`concepts/xray-agn-fraction`, candidate) — Core observable measuring the fraction of galaxies with $L_X(0.5\text{--}8\text{ keV}) \ge 10^{42}\text{ erg s}^{-1}$ across luminosity, redshift, mass, color, and environment.[^raw]
- **X-ray Luminosity Function** (`concepts/xray-luminosity-function`, candidate) — Used to interpret redshift evolution via $(1+z)^3$ or $(1+z)^4$ pure luminosity evolution.[^raw]

## Limitations & Caveats

- At $L_X(0.5\text{--}8\text{ keV}) < 10^{42}\text{ erg s}^{-1}$, X-ray emission from hot interstellar gas, supernova remnants, X-ray binaries, and low-luminosity AGN contaminates pure AGN demographics.[^raw]
- ACIS-S S4 (`CCD 8`), off-axis angles $> 12'$, chip gaps/edges ($<80\%$ of maximum obsid exposure), and fields containing large ($>3'$) extended sources are excluded to maintain uniform X-ray sensitivity and centroiding.[^raw]
- Photometric redshift uncertainties, residual stellar/galactic contamination at $z < 0.0025$, and AGN blue light shifting host galaxy colors onto the blue sequence can bias trends if uncorrected.[^raw]
- Comparisons with narrow, deep fields (e.g., zCOSMOS) are affected by differing optical selection criteria, redshift coverage ($0.1 < z < 1.02$ vs. $0.0025 < z < 0.4$), and cosmic variance.[^raw]
- Redshift evolution of $F_{AGN}$ to $z = 0.7$ remains weakly constrained and requires wide-field data extending to $z \sim 1$–$2$ to separate AGN luminosity evolution from host galaxy evolution.[^raw]

## Key Figures

- `f2.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f3.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f4.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f5.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f6.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f10.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f11.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f12.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f14.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f15.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f17a.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f17b.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f17c.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f17d.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]
- `f17e.eps` — Extracted figure file from the raw directory (caption in truncated source text).[^raw]

[^raw]: Haggard, Daryl (2010). "The Field X-ray AGN Fraction to z = 0.7 from the Chandra Multiwavelength Project and the Sloan Digital Sky Survey." 2010ApJ...723.1447H.
