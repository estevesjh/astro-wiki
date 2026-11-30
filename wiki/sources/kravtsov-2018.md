---
type: Source
title: "Stellar Mass—Halo Mass Relation and Star Formation Efficiency in High-Mass Halos"
description: "Calibrates the stellar mass–halo mass relation and star formation efficiency in 21 nearby galaxy clusters using deep SDSS/Swope photometry and X-ray mass estimates, finding BCG and total stellar masses 2–4 times larger than previous abundance matching estimates."
tags: ["cluster-cosmology", "stellar-mass-halo-mass", "bcg"]
aliases: ["2018AstL...44....8K", "1401.7329"]
bibcode: "2018AstL...44....8K"
arxiv: "1401.7329"
doi: "10.1134/S1063773717120015"
year: 2018
first_author: "Kravtsov, A. V."
journal: "AstL"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:52Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018AstL...44....8K"
sources:
  - id: "raw"
    resource: "../../raw/2018AstL...44....8K"
    title: "Stellar Mass—Halo Mass Relation and Star Formation Efficiency in High-Mass Halos"
    author: "human:kravtsov"
    last_modified: "2018-01-01T00:00:00Z"
---

# Kravtsov (2018): Stellar Mass—Halo Mass Relation and Star Formation Efficiency in High-Mass Halos

## Summary
This paper investigates the stellar mass–halo mass ($M_{\ast}$–$M$) relation and the efficiency of baryon conversion into stars in high-mass halos using a combined sample of 21 nearby ($z \lesssim 0.1$) galaxy clusters spanning $M_{500} \approx (0.5\text{--}15) \times 10^{14}\,\mathrm{M_\odot}$.[^raw] The sample combines 9 clusters with new stellar mass measurements from re-analyzed SDSS DR8 $g, r, i$ mosaic imaging paired with *Chandra* X-ray masses, and 12 clusters from Gonzalez et al. (2013) with Las Campanas 1 m Swope $I$-band drift-scan photometry and *XMM-Newton* X-ray masses.[^raw] By carefully modeling and subtracting local and global sky backgrounds, the authors recover the low-surface-brightness outer envelopes of brightest cluster galaxies (BCGs) out to $\gtrsim 100\text{--}300\,\mathrm{kpc}$, fitting their profiles with triple Sérsic models.[^raw]

The authors find that standard SDSS photometry and earlier abundance matching or halo occupation distribution (HOD) analyses underestimate BCG stellar masses in massive clusters by a factor of $\sim 2\text{--}4$ because they miss these extended outer profiles.[^raw] When abundance matching is performed using the improved stellar mass function (SMF) calibration of Bernardi et al. (2013), it agrees much better with the direct cluster measurements.[^raw] Including the outer BCG light significantly increases the inferred total stellar mass fraction in clusters, implying that star formation in massive halos is only moderately suppressed compared to $L_{\ast}$ galaxies ($M \approx 10^{12}\,\mathrm{M_\odot}$) and that AGN feedback in galaxy formation models and simulations may be weaker than commonly assumed.[^raw]

## Key Claims & Measurements
- **Sample and cosmology:** 21 clusters at $z \lesssim 0.1$ with $M_{500} \approx (0.5\text{--}15) \times 10^{14}\,\mathrm{M_\odot}$, analyzed assuming a flat $\Lambda$CDM cosmology ($\Omega_{\rm m} = 0.27$, $\Omega_{\rm b} = 0.0469$, $h = 0.7$, $\sigma_8 = 0.82$, $n_{\rm s} = 0.95$) and a Chabrier (2003) IMF as the default.[^raw]
- **BCG $M_{\ast,\rm BCG}$–$M_{500}$ scaling:** $M_{\ast,\rm BCG} \propto M_{500}^{\alpha_{\rm BCG}}$ with best-fit slope $\alpha_{\rm BCG} \approx 0.4 \pm 0.1$ and intrinsic/measured scatter of $\approx 0.17\text{--}0.2\,\mathrm{dex}$ at fixed $M_{500}$.[^raw]
- **Satellite $M_{\ast,\rm sat}$–$M_{500}$ scaling:** $M_{\ast,\rm sat} \propto M_{500}^{\alpha_{\rm sat}}$ with best-fit slope $\alpha_{\rm sat} \approx 0.8 \pm 0.1$ and scatter of $\approx 0.1\,\mathrm{dex}$.[^raw]
- **Total stellar mass $M_{\ast,\rm tot}$–$M_{500}$ scaling:** $M_{\ast,\rm tot} \propto M_{500}^{\alpha_{\rm tot}}$ with slope $\alpha_{\rm tot} \approx 0.6 \pm 0.1$ and scatter of $0.1\,\mathrm{dex}$, demonstrating that total stellar fraction decreases with increasing cluster mass.[^raw]
- **BCG radial extent and size:** BCG surface brightness profiles are well described by three Sérsic components extending smoothly out to $\gtrsim 100\text{--}300\,\mathrm{kpc}$, with cumulative stellar mass still rising at the outermost reliably measured radius $R_{\rm out}$ (where background uncertainty reaches $33\%$).[^raw] BCG sizes correlate with host halo virial radius, smoothly extending the size–virial radius relation of lower-mass galaxies.[^raw]
- **SDSS background precision:** Residual $r$-band background uncertainties in the SDSS DR8 mosaics are $28.4\,\mathrm{mag\,arcsec^{-2}}$ at $R = 2'$ and $28.8\,\mathrm{mag\,arcsec^{-2}}$ at $R = 4'$.[^raw]
- **Star formation efficiency relative to $L_{\ast}$ peak:** For a universal Chabrier IMF, total stellar fractions in clusters are only a factor of $\sim 3\text{--}5$ lower than the peak stellar fraction at $M \approx 10^{12}\,\mathrm{M_\odot}$; if the IMF becomes progressively more bottom-heavy in massive early-type galaxies, the difference narrows to a factor of $\sim 1.5\text{--}3$.[^raw]
- **Comparison with prior AM/HOD and simulations:** Previous abundance matching and HOD studies (e.g., Leauthaud et al. 2012; Moster et al. 2013; Behroozi et al. 2013) underestimate BCG masses by a factor of $\sim 2\text{--}4$.[^raw] Meanwhile, cosmological simulations (e.g., Martizzi et al. 2013) often define BCG mass within a 3D density threshold $\rho_{\ast} > 2.5 \times 10^5\,\mathrm{M_\odot\,kpc^{-3}}$ ($\approx 40\text{--}60\,\mathrm{kpc}$), missing substantial stellar mass at $> 50\,\mathrm{kpc}$ and predicting nearly linear scaling of stellar mass with cluster mass rather than the observed decreasing stellar fraction.[^raw]

## Key Equations & Formalism
- **Residual local background model** subtracted during BCG profile extraction:
  $$f(R) = C_0 + C_2 R^2$$
  where $R$ is the projected radial distance from the BCG center, and $C_0, C_2$ are fit at $R \gtrsim 600\text{--}1400\,\mathrm{pixels}$ ($\gtrsim 4\text{--}9'$) before interpolating to $\lesssim 3.5'$ (linear/bilinear terms average out azimuthally).[^raw]
- **Apparent-to-absolute magnitude conversion** for SDSS $g, r, i$ bands:
  $$m - M = A + K(z) + EC(z) + DM(z, M, L, h)$$
  where $A$ is Galactic extinction from Schlegel et al. (1998), $K(z)$ is the $K$-correction from `kcorrect` v4.1.4, $DM$ is the distance modulus, and $EC(z)$ is the evolutionary correction $EC(g, r, i) \approx (-1.6, -1.3, -1.1)z$ from Bell et al. (2003).[^raw]
- **Power-law stellar mass–halo mass scalings** calibrated at $z \lesssim 0.1$:
  $$M_{\ast,\rm BCG} \propto M_{500}^{\alpha_{\rm BCG}}, \quad M_{\ast,\rm sat} \propto M_{500}^{\alpha_{\rm sat}}, \quad M_{\ast,\rm tot} \propto M_{500}^{\alpha_{\rm tot}}$$
  with $\alpha_{\rm BCG} \approx 0.4 \pm 0.1$, $\alpha_{\rm sat} \approx 0.8 \pm 0.1$, and $\alpha_{\rm tot} \approx 0.6 \pm 0.1$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Total cluster mass within $R_{500}$ | $\mathrm{M_\odot}$ (critical overdensity $\Delta = 500$) |
| $R_{500}$ | Cluster radius enclosing mean density $500\rho_{\rm cr}(z)$ | $\mathrm{Mpc}$ or $\mathrm{kpc}$ |
| $M_{200}$ | Total halo mass within $R_{200}$ | $\mathrm{M_\odot}$ (critical overdensity $\Delta = 200$) |
| $M_{\ast,\rm BCG}$ | Stellar mass of the brightest cluster galaxy (BCG) | $\mathrm{M_\odot}$ (Chabrier 2003 IMF default) |
| $M_{\ast,\rm sat}$ | Total stellar mass in satellite galaxies | $\mathrm{M_\odot}$ |
| $M_{\ast,\rm tot}$ | Total stellar mass in cluster galaxies ($M_{\ast,\rm BCG} + M_{\ast,\rm sat}$) | $\mathrm{M_\odot}$ |
| $\alpha_{\rm BCG}$ | Power-law slope of $M_{\ast,\rm BCG}$–$M_{500}$ relation | dimensionless |
| $\alpha_{\rm sat}$ | Power-law slope of $M_{\ast,\rm sat}$–$M_{500}$ relation | dimensionless |
| $\alpha_{\rm tot}$ | Power-law slope of $M_{\ast,\rm tot}$–$M_{500}$ relation | dimensionless |
| $Y_{\rm X}$ | X-ray mass proxy ($M_{\rm g} T_{\rm X}$) | $\mathrm{M_\odot\,keV}$ |
| $\rho_{\ast}$ | 3D stellar mass density | $\mathrm{M_\odot\,kpc^{-3}}$ |
| $R_{\rm out}$ | Outer radius where BCG background uncertainty reaches $33\%$ | $\mathrm{kpc}$ or $\mathrm{arcmin}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 $g, r, i$ raw drift-scan images used to construct $\approx 38.6' \times 42'$ mosaics for 9 clusters (including Abell 1991, MKW 4, RXJ 1159+5531, Abell 2142, MKW 3s).[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observations used to derive $Y_{\rm X}$ and total cluster masses $M_{500}$ for the 9 SDSS clusters.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray temperatures within $(0.15\text{--}0.5)\,R_{500}$ used by Gonzalez et al. (2013) to derive $M_{500}$ for the 12-cluster subsample.[^raw]
- [WMAP](../entities/wmap.md) — Combined cosmological parameter constraints adopted as the fiducial $\Lambda$CDM cosmology.[^raw]
- **Las Campanas 1 m Swope Telescope** (`entities/swope`, candidate) — $I$-band drift-scan observations from Gonzalez et al. (2005, 2013) for 12 clusters.[^raw]
- **`kcorrect` v4.1.4** (`entities/kcorrect`, candidate) — Used to compute individual galaxy $K$-corrections from SDSS $u, g, r, i, z$ `model` magnitudes.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary optical imaging dataset for the 9 new cluster stellar mass measurements and comparison against standard `model` photometry.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Source of $Y_{\rm X}$-based $M_{500}$ measurements for the 9-cluster sample.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Source of X-ray $M_{500}$ measurements for the 12 Gonzalez et al. (2013) clusters.[^raw]
- [WMAP](../entities/wmap.md) — Benchmark cosmology alongside BAO, SNe, and cluster abundance constraints.[^raw]

## Concepts Covered
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Triple-Sérsic surface brightness modeling out to $\gtrsim 100\text{--}300\,\mathrm{kpc}$, $M_{\ast,\rm BCG}$–$M_{500}$ scaling, and BCG size–virial radius relation.[^raw]
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — Extended outer stellar envelope of BCGs contributing $\sim 20\text{--}40\%$ of total cluster stellar mass within the virial radius.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Impact of SDSS photometry errors on the high-mass end of the SMF and abundance matching (Bernardi et al. 2013 vs. earlier SMFs).[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Comparison with Leauthaud et al. (2012) HOD stellar fractions at $M_{500} \gtrsim 10^{14}\,\mathrm{M_\odot}$.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Implications of higher BCG/total stellar fractions for AGN feedback strength in semi-analytic models and hydrodynamical simulations.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Use of X-ray mass proxies ($Y_{\rm X}$) and cluster baryon/stellar budgets to test galaxy formation models.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Discussed as a potential source of mass-overestimation bias in richness-selected cluster samples (e.g., Budzynski et al. 2014).[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Used in abundance matching against the galaxy stellar mass function.[^raw]

## Limitations & Caveats
- **IMF systematic uncertainty:** Fiducial stellar masses assume a universal Chabrier (2003) IMF; a progressively more bottom-heavy IMF in massive early-type galaxies would increase stellar mass fractions in clusters by an additional factor, narrowing the gap with $L_{\ast}$ halos to $\sim 1.5\text{--}3$.[^raw]
- **Aperture and definition sensitivity:** BCG cumulative stellar mass continues to grow at the outermost reliably measured radius $R_{\rm out}$ in most clusters, and comparisons with simulations depend sensitively on how central stellar mass is defined (e.g., 3D density threshold $\rho_{\ast} > 2.5 \times 10^5\,\mathrm{M_\odot\,kpc^{-3}}$ vs. apertures $> 50\,\mathrm{kpc}$).[^raw]
- **X-ray temperature calibration offset:** Gonzalez et al. (2013) *XMM-Newton* $M_{500}$ values are offset low by $\approx 8\%$ on average relative to *Chandra* masses from Vikhlinin et al. (2006) due to instrumental temperature calibration differences, though this offset is mass-independent and too small to alter the main conclusions.[^raw]
- **Sample selection:** The 9-cluster SDSS sample avoids highly disturbed systems where spherical symmetry cannot be assumed for X-ray mass estimation.[^raw]

## Key Figures
- `msmh_martizzi.pdf` — Compares BCG stellar masses versus $M_{500}$ from this study and G13 (both total extended masses and masses within $50\,\mathrm{kpc}$ / $\rho_{\ast} > 2.5 \times 10^5\,\mathrm{M_\odot\,kpc^{-3}}$) against AGN-feedback simulations by Martizzi et al. (2013) and abundance matching curves using the Bernardi et al. (2013) SMF.[^raw]
- Additional figure files present in the raw archive (not captioned in the provided excerpt): `bcgcompl.pdf`, `bcgcompspro.pdf`, `bcgpror2.pdf`, `fbcg.pdf`, `fmsleaum500.pdf`, `fscen_m200.pdf`, `fscen_m200_varimf.pdf`, `fstot_m200.pdf`, `fstot_m200_varimf.pdf`, `msmh_d200c.pdf`, `msmh_high2.pdf`, `msmh_sat_high2.pdf`, `msmh_tot_high2.pdf`, `msmhcomp.pdf`.[^raw]

[^raw]: Kravtsov, A. V. (2018). "Stellar Mass—Halo Mass Relation and Star Formation Efficiency in High-Mass Halos." 2018AstL...44....8K.
