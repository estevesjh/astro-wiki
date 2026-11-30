---
type: Concept
title: "PSF Modeling and Focal-Plane Sensor Systematics"
description: "Instrumental, atmospheric, and detector-level point-spread function and focal-plane anomalies that bias photometry, astrometry, and weak-lensing shape measurements."
tags: ["systematic", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:39:53Z }
sources:
  - id: "albrecht-2006"
    resource: "../sources/albrecht-2006.md"
    title: "Report of the Dark Energy Task Force"
    author: "human:albrecht-andreas"
    last_modified: 2006-01-01T00:00:00Z
  - id: "chang-2023"
    resource: "../sources/chang-2023.md"
    title: "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. II. Cross-correlation measurements and cosmological constraints"
    author: "human:chang-c"
    last_modified: 2023-01-01T00:00:00Z
  - id: "clampitt-2016"
    resource: "../sources/clampitt-2016.md"
    title: "Lensing measurements of the ellipticity of luminous red galaxies dark matter haloes"
    author: "human:joseph-clampitt"
    last_modified: 2016-01-01T00:00:00Z
  - id: "des-2026a"
    resource: "../sources/des-2026a.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "drlica-wagner-2022"
    resource: "../sources/drlica-wagner-2022.md"
    title: "The DECam Local Volume Exploration Survey Data Release 2"
    author: "human:drlica-wagner-a"
    last_modified: 2022-01-01T00:00:00Z
  - id: "esteves-2023"
    resource: "../sources/esteves-2023.md"
    title: "Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars"
    author: "human:esteves-johnny-h"
    last_modified: 2023-01-01T00:00:00Z
  - id: "euclid-2022"
    resource: "../sources/euclid-2022.md"
    title: "Euclid preparation. I. The Euclid Wide Survey"
    author: "human:euclid-collaboration"
    last_modified: 2022-01-01T00:00:00Z
  - id: "euclid-2025c"
    resource: "../sources/euclid-2025c.md"
    title: "Euclid: I. Overview of the Euclid mission"
    author: "human:euclid-collaboration"
    last_modified: 2025-01-01T00:00:00Z
  - id: "gruen-2019"
    resource: "../sources/gruen-2019.md"
    title: "Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing"
    author: "human:gruen-d"
    last_modified: 2019-01-01T00:00:00Z
  - id: "hoekstra-2015"
    resource: "../sources/hoekstra-2015.md"
    title: "The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses"
    author: "human:hoekstra-henk"
    last_modified: 2015-01-01T00:00:00Z
  - id: "laureijs-2011"
    resource: "../sources/laureijs-2011.md"
    title: "Euclid Definition Study Report"
    author: "human:laureijs-r"
    last_modified: 2011-01-01T00:00:00Z
  - id: "melchior-2017"
    resource: "../sources/melchior-2017.md"
    title: "Weak-lensing mass calibration of redMaPPer galaxy clusters in Dark Energy Survey Science Verification data"
    author: "human:melchior-p"
    last_modified: 2017-01-01T00:00:00Z
  - id: "schutt-2025"
    resource: "../sources/schutt-2025.md"
    title: "Dark Energy Survey Year 6 Results: Point-Spread Function Modeling"
    author: "human:schutt-t"
    last_modified: 2025-01-01T00:00:00Z
  - id: "sheldon-2023"
    resource: "../sources/sheldon-2023.md"
    title: "Metadetection Weak Lensing for the Vera C. Rubin Observatory"
    author: "human:sheldon-erin-s"
    last_modified: 2023-01-01T00:00:00Z
  - id: "the-2018"
    resource: "../sources/the-2018.md"
    title: "The LSST Dark Energy Science Collaboration (DESC) Science Requirements Document"
    author: "human:the-lsst-dark-energy-science-collaboration"
    last_modified: 2018-01-01T00:00:00Z
  - id: "yin-2025"
    resource: "../sources/yin-2025.md"
    title: "Dark Energy Survey Year 6 Results: Redshift Calibration of the Weak Lensing Source Galaxies"
    author: "human:yin-b"
    last_modified: 2025-01-01T00:00:00Z
  - id: "zhang-2019a"
    resource: "../sources/zhang-2019a.md"
    title: "Dark Energy Survey Year 1 Results: Detection of Intracluster Light at Redshift ∼ 0.25"
    author: "human:zhang-y"
    last_modified: 2019-01-01T00:00:00Z
  - id: "zuntz-2018"
    resource: "../sources/zuntz-2018.md"
    title: "Dark Energy Survey Year 1 results: weak lensing shape catalogues"
    author: "human:zuntz-j"
    last_modified: 2018-01-01T00:00:00Z
---

# PSF Modeling and Focal-Plane Sensor Systematics

## Definition
Point-spread function (PSF) modeling and focal-plane sensor systematics encompass atmospheric, optical, and detector-level distortions—along with star–galaxy separation, image masking, and sky-subtraction residuals—that perturb the observed flux, centroid, size, and shape moments of astronomical sources.[^schutt-2025][^esteves-2023][^zuntz-2018] In weak gravitational lensing cosmology, errors in PSF size produce multiplicative shear bias while errors in PSF shape produce additive shear bias, making sub-percent control of both PSF reconstruction and charge-coupled device (CCD) sensor anomalies mandatory for Stage III and Stage IV dark energy surveys.[^schutt-2025][^sheldon-2023][^esteves-2023] Beyond cosmic shear and cluster mass calibration, PSF wings, scattered light, and residual sky gradients also limit low-surface-brightness measurements such as intracluster light (ICL) and photometric redshift calibration.[^gruen-2019][^zhang-2019a][^yin-2025]

## Mathematical Formulation
- **Second- and fourth-order PSF residual statistics:** In **DES** (`entities/des`, candidate) cosmic shear analyses, spatial correlations of PSF modeling errors are tracked via two-point correlation functions of second-order residual moments $\langle \bm{q}_2 \bm{q}_2 \rangle$ (denoted $\rho_1$ in **DES Year 3** (`entities/des-y3`, candidate)) and fourth-order residual moments $\langle \bm{q}_4 \bm{q}_4 \rangle$, where fourth-order residuals can contaminate weak-lensing shear at amplitudes comparable to second-order residuals.[^schutt-2025]
- **PSF size residual and multiplicative shear bias:** Fractional PSF size errors $\langle \Delta T_{\mathrm{PSF}} / T \rangle$ directly induce a multiplicative shear calibration bias $m$; for `IM3SHAPE` in **DES Year 1** (`entities/des-y1`, candidate), $\langle \Delta T_{\mathrm{PSF}} / T \rangle \sim 8.3 \times 10^{-4}$ produces $\Delta m = 0.006$ (corresponding to a $1\sigma$ uncertainty contribution $\sigma_m = 0.005$ in text and $0.4 \times 10^{-2}$ in the error-budget table).[^zuntz-2018]
- **Focal-plane sensor moment perturbations:** Using dithered artificial-star spot grids on **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) CCDs, pixel-level sensor anomalies are quantified through shifts in centroid, fractional second-moment PSF size $dT / T$, and ellipticity components $\delta e$ ($e_1, e_2$); circular silicon dopant variations ("tree-rings") scale linearly with the flat-field signal $w(r)$.[^esteves-2023]
- **Shear recovery tolerance and coadd selection:** Stage IV `Metadetection` pipelines require multiplicative shear bias within $|m| < 2 \times 10^{-3}$ (with nonlinear shear bias at $m \approx 0.4 \times 10^{-3}$), using galaxy resolution cuts $T / T_{\mathrm{PSF}} > 1.2$ and saturated-star masks extended by $16\ \mathrm{pixels}$ and apodized by a triweight kernel cumulative integral of width $h = 1.5\ \mathrm{pixels}$ (transitioning over $6h = 9\ \mathrm{pixels}$).[^sheldon-2023]
- **PSF photometric depth and survey null tests:** In DECam catalog-level coadds, $5\sigma$ PSF magnitude limits are defined where the median statistical PSF magnitude uncertainty reaches $\delta m = 0.2171\ \mathrm{mag}$.[^drlica-wagner-2022] Residual observational systematics in cross-correlations with CMB lensing are quantified via survey-property cross-correlation statistics $X^{f}_{\mathcal{S}}$ and cross-shear null tests $\langle \gamma_{\times} \kappa_{\rm CMB} \rangle$.[^chang-2023]
- **PSF skewness baseline scaling:** In Euclid–Roman microlensing synergies, extending the proper-motion baseline from $5\ \mathrm{yr}$ to $8\ \mathrm{yr}$ improves planet mass precision measured via PSF skewness by $(8/5)^3 \simeq 4$.[^euclid-2025c]

## How It Works
### Atmospheric, Chromatic, and Optical PSF Effects
Ground-based optical imaging is broadened and distorted by atmospheric turbulence, optical aberrations across the field of view, chromatic seeing, and differential chromatic refraction (DCR), each of which varies with source spectral energy distribution and airmass.[^schutt-2025] Because galaxies and stars have different spectra, color-blind PSF models leave systematic size and shape residuals—especially in the $g$ band—that forced **DES Year 3** (`entities/des-y3`, candidate) to exclude $g$-band data from weak lensing.[^schutt-2025] Extended PSF wings also scatter light from bright cluster galaxies into outer radii; for DECam, $97\%$ of the PSF light is enclosed within $5''$, limiting PSF-scattering perturbations on derived ICL profiles to $< 5\%$.[^gruen-2019] Space-based observatories such as Euclid avoid atmospheric seeing—achieving a visible (VIS) PSF FWHM $< 0.2''$ with $0.1''$ pixels—yet still must manage optical field variations, thermal stability, and stray light at certain spacecraft aspect angles across four-frame dithered Reference Observation Sequences (ROS).[^laureijs-2011][^euclid-2022][^euclid-2025c]

### Focal-Plane CCD Sensor Anomalies
Even with an ideal optical PSF, thick, back-illuminated, fully depleted CCDs introduce static, sub-pixel electrostatic and quantum-efficiency (QE) distortions.[^esteves-2023] Bench for Optical Testing (BOT) measurements using a $49 \times 49$ grid of $450\ \mathrm{nm}$ artificial stars ($\mathrm{FWHM} \sim 5\ \mathrm{pixels} \approx 1''$) across six $4\mathrm{k} \times 4\mathrm{k}$, $100\,\mu\mathrm{m}$-thick **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) sensors from Imaging Technology Laboratory (ITL) and Teledyne e2v (e2v) isolate five physical mechanisms:[^esteves-2023]
- **Mid-line breaks (e2v sensors):** Produce the largest centroid and PSF shape distortions, slightly exceeding the $0.1\%$ LSST threshold locally while affecting $< 0.5\%$ of the CCD area so they can be masked during reduction.[^esteves-2023]
- **Hardware support-frame imprints:** Metallic support frames, alignment pins, and hold-downs generate centroid and PSF-size residuals approaching $0.1\%$ in localized regions of both ITL (`R03-S12`, `R10-S11`) and e2v (`R22-S11`) devices.[^esteves-2023]
- **Amplifier segmentation boundaries and silicon "tree-rings":** Boundaries between the 16 amplifier segments and circular silicon dopant variations produce centroid shifts $10\times$ smaller than mid-line breaks ($\sim 10^{-4}\ \mathrm{pixel}$ for tree-rings) and PSF size/shape shifts of $\sim 10^{-5}$ that correlate linearly with the flat-field signal $w(r)$, pointing to lateral shifts in parallel electric fields rather than charge diffusion variability at $450\ \mathrm{nm}$.[^esteves-2023]
- **Spatial QE variations:** Amplifier-to-amplifier gain differences and vendor-specific back-side treatments ("coffee stains" on ITL sensors and laser-annealing patterns on e2v sensors) introduce photometric distortions $\le 3\ \mathrm{mmag}$.[^esteves-2023]
- **Readout tearing:** Tuning readout voltages between electro-optical campaigns Run 3 and Run 5 rendered mid-line "tearing" visually imperceptible, though underlying distortions at the mid-line break and amplifier boundaries remained roughly unchanged.[^esteves-2023]

### Mitigation in PSF Modeling, Coaddition, and Shape Pipelines
Modern pipelines address PSF and sensor systematics at multiple stages:
1. **Star–galaxy separation and chromatic PSF modeling:** In DES Y6, `Piff` (v1.2.4/v1.3.3) fits a `PixelGrid` profile with `BasisPolynomial` spatial and first-order stellar-color interpolation per CCD, after selecting high-purity stars (`SizeMag` with `impurity=0.05`, `min_snr=20`, `hsm_size_reject`, and `reject_where`) anchored to Gaia EDR3 and VHS/VIKING $K$-band photometry.[^schutt-2025]
2. **Continuous-PSF cell coaddition and matched noise cancellation:** For Rubin/LSST `Metadetection`, exposures with edges crossing $250 \times 250$-pixel coadd cells ($50$-pixel overlap) are excluded to keep the coadded PSF continuous, saturated-star masks are extended and triweight-apodized to avoid FFT ringing, and statistically matched noise images pass through identical masking, interpolation, and WCS warping steps to cancel correlated-noise shear bias.[^sheldon-2023]
3. **Simulation calibration and symmetry nulling:** Image simulations for empirical KSB or `IM3SHAPE` calibration must extend at least $1.5\ \mathrm{mag}$ fainter than the source selection limit to prevent underestimating multiplicative shear bias.[^hoekstra-2015][^zuntz-2018] For stacked halo-ellipticity measurements around lens galaxies, **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) Cartesian estimators $\Delta\Sigma_2^{(\pm)}$ cancel spurious lens–source PSF alignment by $90^\circ$ symmetry while $\Delta\Sigma_1^{(\pm)}$ explicitly marginalizes a $1/R$ PSF systematic profile.[^clampitt-2016]
4. **Masking and sky-background subtraction:** Deep diffuse-light studies mask stars and galaxies in single-exposure frames and subtract random-point stacked profiles to remove residual sky-subtraction structure.[^zhang-2019a]

## Key Points
- Overall **LSSTCam** (`entities/lsstcam`, candidate) sensor-induced PSF size and shape residuals remain below $0.1\%$, meeting ten-year **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) science requirements once localized e2v mid-line breaks ($<0.5\%$ area) are masked.[^esteves-2023]
- Incorporating stellar color interpolation and Gaia/IR star selection in DES Y6 `Piff` reduces $g$-band chromatic size residuals by roughly an order of magnitude, corrects DCR shape residuals by $\sim 80\%$ ($g$) and $>90\%$ ($riz$), and lowers $\langle \bm{q}_2 \bm{q}_2 \rangle$ by $5\text{--}10\times$ at $10'\text{--}200'$ in $riz$ relative to DES Y3.[^schutt-2025]
- Fourth-order PSF residual correlations $\langle \bm{q}_4 \bm{q}_4 \rangle$ exhibit the largest amplitude among the $\rho$ statistics at $10'\text{--}100'$ in DES Y6, underscoring the need for higher-order moment diagnostics alongside second-order checks.[^schutt-2025]
- `Metadetection` achieves $|m| < 2 \times 10^{-3}$ at $99.7\%$ confidence under simulated **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) conditions—including cosmic rays, bad columns, bleed trails, and stellar densities up to $100\ \mathrm{stars\,arcmin^{-2}}$—via cell-based PSF continuity, mask apodization, and matched noise images.[^sheldon-2023]
- Internal self-calibration (`METACALIBRATION` in **DES Year 1** (`entities/des-y1`, candidate), $\sigma_m = 0.013$) halves multiplicative shear uncertainty relative to simulation-calibrated bulge/disc modeling (`IM3SHAPE`, $\sigma_m = 0.025$, where PSF size bias contributes $\sigma_m = 0.004\text{--}0.005$ and stellar contamination $0.001$).[^zuntz-2018]
- Empirical KSB calibration on image simulations that omit galaxies $>1.5\ \mathrm{mag}$ fainter than the source limit ($22 < m_r < 25$) underestimates multiplicative shear bias.[^hoekstra-2015]
- Multi-epoch coadd astrometry against 2MASS in **DES Year 1** (`entities/des-y1`, candidate) achieves $25\text{--}35\ \mathrm{mas}$ internal RMS ($200\text{--}300\ \mathrm{mas}$ single-epoch `SCAMP` vs. UCAC-4), while DELVE DR2 provides $1\farcs5$ cross-matches to Gaia EDR3 and `SPREAD_MODEL`-based morphology flags (`EXTENDED_CLASS_{G,R,I,Z}`).[^zuntz-2018][^drlica-wagner-2022]

## Measurement & Model Evolution
- **2026 (`des-2026a`):** The **Dark Energy Survey (DES)** (`entities/des`, candidate) Year 6 $3\times 2\mathrm{pt}$ analysis over $\sim 5,000\,\mathrm{deg}^2$ (63,888 DECam $griz$ exposures) uses `Metadetection` over $\sim 140\text{M}$ source galaxies ($n_{\rm eff} \approx 6.55\,\mathrm{arcmin}^{-2}$) and $g$-band photo-$z$ coverage to double $\Omega_{\rm m}\text{--}\sigma_8$ constraining power over **DES Year 3** (`entities/des-y3`, candidate), yielding $S_8 = 0.789 \pm 0.012$ (linear galaxy bias).[^des-2026a]
- **2025 (`schutt-2025`, `yin-2025`):** DES Y6 `Piff` modeling upgrades—Gaia EDR3 + VHS/VIKING star selection, first-order color interpolation, and $\langle \bm{q}_4 \bm{q}_4 \rangle$ diagnostics—suppress $g$-band chromatic and DCR residuals enough to include $g$-band photometry in SOMPZ+WZ+BL source redshift calibration ($139,662,173$ galaxies over $4,031\,\mathrm{deg}^2$, $i < 24.7$).[^schutt-2025][^yin-2025]
- **2025 (`euclid-2025c`):** Following its July 2023 launch and commissioning, Euclid adapted its observing plan to mitigate stray light at specific spacecraft aspect angles, commencing wide-survey operations in February 2024 over $14\,000\,\mathrm{deg}^2$ ($\sim 1.5\times 10^9$ VIS galaxy shapes) and quantifying PSF-skewness mass precision gains for Roman microlensing synergies.[^euclid-2025c]
- **2023 (`esteves-2023`, `sheldon-2023`):** Laboratory BOT testing of **LSSTCam** (`entities/lsstcam`, candidate) ITL and e2v CCDs verifies $<0.1\%$ residual PSF size/shape errors and maps mid-line breaks, support-frame imprints, amplifier boundaries, tree-rings, and QE patterns (`esteves-2023`), while `Metadetection` on `descwl-shear-sims` validates $|m| < 2 \times 10^{-3}$ with continuous cell coadds and mask apodization (`sheldon-2023`).[^esteves-2023][^sheldon-2023]
- **2023 (`chang-2023`):** Joint **DES Year 3** (`entities/des-y3`, candidate) $\times$ **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) / **Planck Collaboration / CMB** (`entities/planck`, candidate) analyses confirm survey-property systematics $X^{f}_{\mathcal{S}}$ are $>2$ orders of magnitude below statistical errors for shear–CMB lensing ($\mathrm{PTE} = 0.86\text{--}0.99$) and cross-shear $\langle \gamma_{\times} \kappa_{\rm CMB} \rangle$ is consistent with zero *(DES Y3 $g$-band PSF exclusion superseded by [schutt-2025](../sources/schutt-2025.md) and [des-2026a](../sources/des-2026a.md))*.[^chang-2023][^schutt-2025]
- **2022 (`euclid-2022`, `drlica-wagner-2022`):** `RSD_2021A` simulates four-dither ROS coverage pixel-by-pixel over $14\,514\,\mathrm{deg}^2$ with bright-star skipping and background constraints *(flight survey plan updated after commissioning stray-light mitigation in [euclid-2025c](../sources/euclid-2025c.md))*.[^euclid-2022] Simultaneously, DELVE DR2 compiles single-epoch DECam PSF photometry, $5\sigma$ PSF depth maps ($\delta m = 0.2171\ \mathrm{mag}$), and `SPREAD_MODEL` morphology flags.[^drlica-wagner-2022]
- **2019 (`gruen-2019`, `zhang-2019a`):** **DES Year 1** (`entities/des-y1`, candidate) ICL studies establish that DECam PSF scattering ($97\%$ of light within $5''$) perturbs ICL profiles by $<5\%$ and leverage improved **DES Year 3** (`entities/des-y3`, candidate) single-exposure sky-subtraction processing with random-point subtraction to detect ICL at $\sim 30\,\mathrm{mag\,arcsec^{-2}}$.[^gruen-2019][^zhang-2019a]
- **2018 (`zuntz-2018`, `the-2018`):** **DES Year 1** (`entities/des-y1`, candidate) releases `METACALIBRATION` ($\sigma_m = 0.013$) and `IM3SHAPE` ($\sigma_m = 0.025$) shape catalogs with calibrated PSF-residual corrections *(superseded for DES cosmology by Y3 and Y6 `Metadetection` in [des-2026a](../sources/des-2026a.md) and [schutt-2025](../sources/schutt-2025.md))*.[^zuntz-2018] In parallel, the **LSST DESC** (`entities/lsst-desc`, candidate) SRD v1 assigns the calibratable systematics budget ($f_{\rm sys} = 0.62$) governing `shearMeasurementPipe` and `WLNullTest` *(operationalized in [esteves-2023](../sources/esteves-2023.md) and [sheldon-2023](../sources/sheldon-2023.md))*.[^the-2018]
- **2017 (`melchior-2017`):** DES Science Verification cluster lensing with `ngmix` places shear measurement uncertainty at $4\%$ out of a $5.1\%$ ($6.1\%$ correlated) mass–richness amplitude systematic budget *(superseded by DES Y1 and later shape pipelines in [zuntz-2018](../sources/zuntz-2018.md) and [des-2026a](../sources/des-2026a.md))*.[^melchior-2017]
- **2016 (`clampitt-2016`):** **SDSS** (`entities/sdss`, candidate) LRG halo-ellipticity lensing isolates spurious PSF alignment in $\Delta\Sigma_1^{(\pm)}$ while nulling it by symmetry in $\Delta\Sigma_2^{(\pm)}$.[^clampitt-2016]
- **2015 (`hoekstra-2015`):** CCCP reduces shape-measurement systematics to $\le 2\%$ via KSB calibration on deep single-Sérsic image simulations.[^hoekstra-2015]
- **2011 (`laureijs-2011`):** The Euclid Red Book defines VIS PSF reconstruction requirements ($\le 2\times 10^{-4}$ ellipticity error, $< 2\times 10^{-3}$ dimension variation, $\ge 1,800$ stars per field) *(survey schedule updated in [euclid-2022](../sources/euclid-2022.md) and [euclid-2025c](../sources/euclid-2025c.md))*.[^laureijs-2011]
- **2006 (`albrecht-2006`):** The **Dark Energy Task Force (DETF)** (`entities/detf`, candidate) projects a $\sim 10\times$ dark energy Figure of Merit improvement by Stage IV if weak-lensing observational systematics are controlled.[^albrecht-2006]

## Applications
- **Cosmic shear and $3\times 2\mathrm{pt}$ cosmology:** Controlling second- and fourth-order PSF residuals, chromatic seeing, DCR, and CCD sensor anomalies enables percent-level $S_8$ constraints in **DES** (`entities/des`, candidate) Y6 and Stage IV forecasts for **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) and Euclid.[^schutt-2025][^des-2026a][^sheldon-2023][^laureijs-2011][^the-2018]
- **Multi-band photometric redshift calibration:** Suppressing $g$-band chromatic PSF and DCR residuals unlocks $g$-band fluxes for DES Y6 `SOMPZ` source redshift calibration down to $i < 24.7$.[^schutt-2025][^yin-2025]
- **Stacked cluster weak lensing and halo shapes:** Controlling shear calibration and PSF-alignment systematics is central to **Stacked cluster weak lensing excess surface mass density ($\Delta\Sigma$)** (`concepts/weak-lensing-deltasigma`, candidate) mass calibration and quadrupole halo-ellipticity measurements around **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters and LRGs.[^melchior-2017][^hoekstra-2015][^clampitt-2016]
- **CMB lensing cross-correlations:** Survey-property regression and $\langle \gamma_{\times} \kappa_{\rm CMB} \rangle$ null tests validate that PSF and imaging systematics do not bias joint galaxy/shear–CMB lensing cosmology.[^chang-2023]
- **Low-surface-brightness cluster astrophysics:** Characterizing DECam PSF scattered light and subtracting random-point sky profiles enables $30\,\mathrm{mag\,arcsec^{-2}}$ ICL detections and bounds ICL contamination on background source photo-$z$s.[^gruen-2019][^zhang-2019a]
- **Wide-field catalogs and astrometric microlensing:** Standardized PSF photometry, `SPREAD_MODEL` star–galaxy classification, and long-baseline PSF skewness measurements support general extragalactic catalogs and Roman microlensing planet mass constraints.[^drlica-wagner-2022][^euclid-2025c]

## Related Concepts
- **Stacked cluster weak lensing excess surface mass density ($\Delta\Sigma$)** (`concepts/weak-lensing-deltasigma`, candidate) — Weak-lensing shear observable directly biased by PSF size/shape errors and spurious lens–source PSF alignment.[^schutt-2025][^clampitt-2016][^melchior-2017]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — Relies on unbiased weak-lensing shear calibration and photo-$z$ precision for cluster mass calibration and **Dark Energy Task Force (DETF)** (`entities/detf`, candidate) FoM forecasts.[^melchior-2017][^hoekstra-2015][^the-2018][^albrecht-2006]
- **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) — Shear measurement error ($4\%$ in DES SV) is a leading contributor to the systematic error budget on mass–richness normalization.[^melchior-2017]
- **$S_8$ Tension** (`concepts/s8-tension`, candidate) — Precision constraints on $S_8$ from Stage III/IV weak lensing depend critically on suppressing PSF residuals and shear multiplicative bias.[^des-2026a][^schutt-2025][^sheldon-2023]

## Source History
- [des-2026a](../sources/des-2026a.md) — Demonstrates factor-of-two $\Omega_{\rm m}\text{--}\sigma_8$ gains in DES Y6 $3\times 2\mathrm{pt}$ using `Metadetection` and $g$-band photo-$z$ coverage.
- [euclid-2025c](../sources/euclid-2025c.md) — Reports Euclid commissioning stray-light mitigation, VIS wide-survey operations, and Roman PSF-skewness synergies.
- [schutt-2025](../sources/schutt-2025.md) — Introduces DES Y6 `Piff` chromatic interpolation, Gaia/IR star selection, and $\langle \bm{q}_4 \bm{q}_4 \rangle$ diagnostics, unlocking $g$-band weak lensing.
- [yin-2025](../sources/yin-2025.md) — Incorporates $g$-band photometry enabled by chromatic PSF modeling into DES Y6 `SOMPZ`+WZ+BL redshift calibration.
- [chang-2023](../sources/chang-2023.md) — Validates DES Y3 $\times$ SPT/Planck cross-correlations against survey-property systematics and cross-shear null tests.
- [esteves-2023](../sources/esteves-2023.md) — Maps LSSTCam ITL/e2v CCD mid-line breaks, support-frame imprints, amplifier boundaries, tree-rings, and QE patterns with BOT artificial stars.
- [sheldon-2023](../sources/sheldon-2023.md) — Demonstrates $|m| < 2 \times 10^{-3}$ for Rubin/LSST `Metadetection` using continuous-PSF cells, apodized star masks, and matched noise images.
- [drlica-wagner-2022](../sources/drlica-wagner-2022.md) — Defines DELVE DR2 $5\sigma$ PSF magnitude depth, `SPREAD_MODEL` morphology classes, and Gaia EDR3 cross-matches.
- [euclid-2022](../sources/euclid-2022.md) — Simulates four-dither Euclid ROS coverage pixel-by-pixel with bright-star skipping and stray-light constraints in `RSD_2021A`.
- [gruen-2019](../sources/gruen-2019.md) — Quantifies DECam PSF light containment ($97\%$ within $5''$) and its $<5\%$ impact on ICL profiles.
- [zhang-2019a](../sources/zhang-2019a.md) — Applies single-exposure masking and DES Y3 sky-subtraction processing with random-point subtraction to detect ICL.
- [the-2018](../sources/the-2018.md) — Establishes the LSST DESC SRD v1 calibratable systematics budget and requirements for shear measurement and null-test pipelines.
- [zuntz-2018](../sources/zuntz-2018.md) — Calibrates DES Y1 `METACALIBRATION` and `IM3SHAPE` shape catalogs, including PSF size bias, stellar contamination, and `SCAMP` astrometry.
- [melchior-2017](../sources/melchior-2017.md) — Quantifies the $4\%$ shear measurement systematic contribution to DES SV redMaPPer cluster mass calibration.
- [clampitt-2016](../sources/clampitt-2016.md) — Introduces Cartesian weak-lensing quadrupole estimators that null spurious lens–source PSF alignment by $90^\circ$ symmetry.
- [hoekstra-2015](../sources/hoekstra-2015.md) — Calibrates KSB shape bias to $\le 2\%$ using image simulations extending $>1.5\ \mathrm{mag}$ below the source limit.
- [laureijs-2011](../sources/laureijs-2011.md) — Specifies Euclid Phase A VIS PSF reconstruction and thermal stability requirements in the Euclid Red Book.
- [albrecht-2006](../sources/albrecht-2006.md) — Frames Stage II–IV DETF dark energy forecasts where systematic control drives weak-lensing gains.

[^albrecht-2006]: Report of the Dark Energy Task Force. Albrecht, Andreas et al. 2006.
[^chang-2023]: Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. II. Cross-correlation measurements and cosmological constraints. Chang, C. et al. 2023.
[^clampitt-2016]: Lensing measurements of the ellipticity of luminous red galaxies dark matter haloes. Clampitt, Joseph et al. 2016.
[^des-2026a]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing. DES Collaboration. 2026.
[^drlica-wagner-2022]: The DECam Local Volume Exploration Survey Data Release 2. Drlica-Wagner, A. et al. 2022.
[^esteves-2023]: Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars. Esteves, Johnny H. et al. 2023.
[^euclid-2022]: Euclid preparation. I. The Euclid Wide Survey. Euclid Collaboration. 2022.
[^euclid-2025c]: Euclid: I. Overview of the Euclid mission. Euclid Collaboration. 2025.
[^gruen-2019]: Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing. Gruen, D. et al. 2019.
[^hoekstra-2015]: The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses. Hoekstra, Henk et al. 2015.
[^laureijs-2011]: Euclid Definition Study Report. Laureijs, R. et al. 2011.
[^melchior-2017]: Weak-lensing mass calibration of redMaPPer galaxy clusters in Dark Energy Survey Science Verification data. Melchior, P. et al. 2017.
[^schutt-2025]: Dark Energy Survey Year 6 Results: Point-Spread Function Modeling. Schutt, T. et al. 2025.
[^sheldon-2023]: Metadetection Weak Lensing for the Vera C. Rubin Observatory. Sheldon, Erin S. et al. 2023.
[^the-2018]: The LSST Dark Energy Science Collaboration (DESC) Science Requirements Document. The LSST Dark Energy Science Collaboration. 2018.
[^yin-2025]: Dark Energy Survey Year 6 Results: Redshift Calibration of the Weak Lensing Source Galaxies. Yin, B. et al. 2025.
[^zhang-2019a]: Dark Energy Survey Year 1 Results: Detection of Intracluster Light at Redshift ∼ 0.25. Zhang, Y. et al. 2019.
[^zuntz-2018]: Dark Energy Survey Year 1 results: weak lensing shape catalogues. Zuntz, J. et al. 2018.
