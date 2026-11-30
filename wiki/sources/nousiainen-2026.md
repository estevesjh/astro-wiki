---
type: Source
title: "On-sky demonstration of reinforcement learning for adaptive optics control"
description: "First on-sky demonstration of the Policy Optimization for Adaptive Optics (PO4AO) reinforcement learning controller on the PAPYRUS system at OHP, outperforming a standard integrator across varying observing conditions."
tags: ["adaptive-optics", "reinforcement-learning", "instrumentation"]
aliases: ["2026arXiv260610771N", "2606.10771"]
bibcode: "2026arXiv260610771N"
arxiv: "2606.10771"
doi: "10.48550/arXiv.260610771"
year: 2026
first_author: "Nousiainen, Jalo"
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:19:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv260610771N"
sources:
  - id: "raw"
    resource: "../../raw/2026arXiv260610771N"
    title: "On-sky demonstration of reinforcement learning for adaptive optics control"
    author: "human:nousiainen"
    last_modified: "2026-01-01T00:00:00Z"
---

# Nousiainen (2026): On-sky demonstration of reinforcement learning for adaptive optics control

## Summary

This paper presents the first on-sky demonstration of a reinforcement learning (RL) controller for astronomical adaptive optics, deploying Policy Optimization for Adaptive Optics (PO4AO) on the PAPYRUS single-conjugate adaptive optics (SCAO) system at the Coudé focus of the 1.52 m telescope (T152) at the Observatoire de Haute-Provence (OHP).[^raw] PO4AO formulates temporal control and wavefront reconstruction jointly as an RL problem using two convolutional neural networks (CNNs): a learned dynamics model that predicts the next reconstructed wavefront from telemetry history, and a nonlinear policy network that maps telemetry history to deformable mirror (DM) commands.[^raw]

A Python-based implementation of PO4AO was interfaced with PAPYRUS's Durham Adaptive Optics real-time controller (DAO-RTC) via shared-memory buffers and tested over multiple nights against both a Python-based leaky integrator and the native DAO-RTC integrator across varying target brightnesses, seeing conditions, wind speeds, and vibration environments.[^raw] Once tuned for PAPYRUS, PO4AO operated in a turnkey fashion with a single fixed set of hyperparameters and consistently outperformed the Python integrator in all tested configurations, demonstrating vibration cancellation, predictive wind-driven control, and robustness to wavefront sensor measurement noise despite added latency and control jitter.[^raw]

## Key Claims & Measurements

- **First on-sky RL AO demonstration:** PO4AO was validated on sky on PAPYRUS at the OHP 1.52 m telescope (T152), 36 years after the first astronomical AO on-sky demonstration on the same telescope.[^raw]
- **Consistent performance gains:** PO4AO outperformed the Python-based single-gain leaky integrator across all tested configurations covering varying flux levels, seeing conditions, vibration patterns, and wind velocities, and also appeared to outperform a well-tuned low-latency DAO integrator (though limited testing time and corrupted data prevented multi-night confirmation).[^raw]
- **Turnkey operation:** After tuning for PAPYRUS—principally setting the warm-up noise injection schedule over the first 20 episodes, an episode length of 1000 steps (2 s at 500 Hz), a history length of 64 frames, and 209 controlled Karhunen-Loève modes—PO4AO ran with a single fixed hyperparameter set across all observing conditions and science targets.[^raw]
- **PAPYRUS hardware configuration:** The bench uses a 241-actuator ALPAO DM ($17 \times 17$ Cartesian grid, yielding an effective $15 \times 15$ DM on sky and $n_{\mathrm{act}} = 124$ fully illuminated actuators in telemetry analysis), a four-sided modulated pyramid WFS with an OCAM2K detector ($240 \times 240$ pixels, ~70 pixels per pupil, ~4 pixels per DM actuator), and a CRED2 near-IR science camera (< 1500 nm) running at a 500 Hz loop rate.[^raw]
- **Latency and jitter:** On top of the baseline DAO integrator latency (~1.7 steps at 500 Hz), the non-optimized Python PO4AO implementation added $720\ \mu\mathrm{s}$ of latency (reported with a standard deviation of $480\ \mu\mathrm{s}$ in Section 3.2 and $720 \pm 280\ \mu\mathrm{s}$ in Section 6) and ~5% frame skipping due to sharing a single GPU between the control and training threads.[^raw]
- **Linearized control-matrix analysis:** Using $l = 15{,}000$ closed-loop timesteps and $n_{\mathrm{act}} = 124$ actuators, the integrator followed $\mathbf{a}_t = -0.7 \bm{o}_t$ with uniform eigenmode gains dominated by $k = 0$, whereas PO4AO exhibited off-diagonal spatial couplings aligned with wind direction, non-uniform modal eigenmode gains, and dominant temporal lag contributions up to $k \approx 8$ timesteps.[^raw]

## Key Equations & Formalism

- **Leaky integrator reference control law:**
  $$\bm v_t = \alpha \bm v_{t-1} + g C_m \Delta \bm w_t$$
  where $\bm v_t$ is the DM control voltage vector at step $t$, $\alpha$ is the leakage factor, $g$ is the scalar loop gain, $C_m$ is the Karhunen-Loève modal reconstruction matrix, and $\Delta \bm w_t$ is the residual WFS measurement.[^raw]

- **PO4AO dynamics model and reward:**
  $$\tilde{\bm o}_{t+1} = p_\omega(\bm o_t, \bm o_{t-1}, \dots, \bm o_{t-k}, \bm a_t, \bm a_{t-1}, \dots, \bm a_{t-k}), \qquad \hat r_\omega(\bm s_t, \bm a_t) = -\|\tilde{\bm o}_{t+1}\|^2$$
  where $p_\omega$ is the CNN dynamics model predicting the next reconstructed wavefront $\tilde{\bm o}_{t+1}$ from past observations $\bm o_t = C_m \Delta \bm w_t$ and actions $\bm a_t$, and $\hat r_\omega$ is the negative squared Euclidean norm reward.[^raw]

- **PO4AO policy optimization objective:**
  $$\arg\max_\theta \sum_{\bm s \in \mathcal{D}} \sum_{t=1}^{H} \hat r_\omega(\tilde{\bm s}_t, \pi_\theta(\tilde{\bm s}_t))$$
  where $\pi_\theta$ is the CNN policy producing $\bm a_t = \pi_\theta(\bm s_t)$ (applied as $\bm v_t = \alpha \bm v_{t-1} + \bm a_t$), $\mathcal{D}$ is the closed-loop replay buffer, and $H$ is the planning horizon.[^raw]

- **Linearized control matrix and temporal lag weight:**
  $$\hat{C} = \mathbf{H}^{s}\mathbf{H}^{+}, \qquad W(k) = \sum_{i=0}^{N_{\mathrm{act}}}\sum_{j=0}^{N_{\mathrm{act}}} \hat{C}(i, k \times N_{\mathrm{act}} + j)^2$$
  where $\mathbf{H}^{s}$ and $\mathbf{H}$ are the action and observation history matrices, $\cdot^{+}$ denotes the pseudo-inverse, and $W(k)$ measures the summed variance of actuator contributions at temporal lag $k$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\bm v_t$ | Deformable mirror control voltage vector at step $t$ | DM command units |
| $\alpha$ | Leaky integrator / DM command leakage factor | dimensionless |
| $g$ | Scalar integrator loop gain | dimensionless |
| $C_m$ | Modal wavefront reconstruction matrix | command / WFS unit |
| $\Delta \bm w_t$ | Residual wavefront sensor measurement vector | WFS intensity / slope units |
| $\bm o_t$ | Reconstructed residual wavefront ($C_m \Delta \bm w_t$) | DM command units |
| $\bm a_t$ | Policy action (residual DM command) | DM command units |
| $\bm s_t$ | Telemetry state vector of past observations and actions | — |
| $p_\omega$ | Learned CNN dynamics model parameterized by $\omega$ | — |
| $\pi_\theta$ | Learned CNN control policy parameterized by $\theta$ | — |
| $H$ | Planning horizon for policy gradient backpropagation | time steps |
| $\hat{C}$ | Estimated linearized control matrix ($\mathbf{H}^s \mathbf{H}^+$) | dimensionless |
| $W(k)$ | Summed variance of control-matrix weights at lag $k$ | dimensionless |
| $n_{\mathrm{act}}$ | Number of fully illuminated DM actuators ($124$ on sky) | count |

## Data, Mocks & Tools Used

- **PAPYRUS** (`entities/papyrus`, candidate) — pyramid-based SCAO testbed at OHP T152 providing on-sky closed-loop telemetry and CRED2 near-IR PSF data.[^raw]
- **DAO-RTC** (`entities/dao-rtc`, candidate) — Durham Adaptive Optics real-time controller interfaced with Python-based PO4AO via shared-memory buffers and used as the low-latency reference integrator.[^raw]
- **PO4AO** (`entities/po4ao`, candidate) — Python-based two-thread (control + training) RL controller using CNN dynamics and policy models.[^raw]

## Entities Mentioned

- **PAPYRUS** (`entities/papyrus`, candidate) — primary on-sky AO instrument at OHP T152.[^raw]
- **Observatoire de Haute-Provence 1.52 m Telescope (T152)** (`entities/ohp-t152`, candidate) — host telescope at the Coudé focus.[^raw]
- **DAO-RTC** (`entities/dao-rtc`, candidate) — real-time controller hosting the shared-memory interface and baseline integrator.[^raw]
- **PO4AO** (`entities/po4ao`, candidate) — RL-based AO control algorithm demonstrated on sky.[^raw]
- **MagAO-X** (`entities/magao-x`, candidate) — high-contrast AO instrument noted for prior on-sky NN testing and planned future PO4AO deployment.[^raw]
- **SCExAO** (`entities/scexao`, candidate) — Subaru Coronagraphic Extreme Adaptive Optics instrument targeted for future deployment.[^raw]
- **VLT-SPHERE / SAXO+** (`entities/vlt-sphere`, candidate) — extreme AO system (SAXO upgrade) targeted for future deployment.[^raw]
- **HARMONI** (`entities/harmoni`, candidate) — ELT instrument whose optical gain-sensing methods were previously tested on PAPYRUS.[^raw]
- **RISTRETTO** (`entities/ristretto`, candidate) — visible single-mode fiber-fed spectrograph fed by PAPYRUS.[^raw]

## Concepts Covered

- **Single-Conjugate Adaptive Optics** (`concepts/single-conjugate-adaptive-optics`, candidate) — closed-loop narrow-field wavefront correction using a bright reference star.[^raw]
- **Reinforcement Learning** (`concepts/reinforcement-learning`, candidate) — model-based policy optimization with a learned CNN dynamics model and replay buffer.[^raw]
- **Predictive Wavefront Control** (`concepts/predictive-wavefront-control`, candidate) — spatiotemporal prediction of frozen-flow wind-driven turbulence across multiple past timesteps.[^raw]
- **Pyramid Wavefront Sensor** (`concepts/pyramid-wavefront-sensor`, candidate) — four-sided modulated pyramid WFS with optical gain and nonlinearities.[^raw]
- **Vibration Mitigation** (`concepts/vibration-mitigation`, candidate) — learning and compensating mechanical vibration patterns using extended telemetry history.[^raw]

## Limitations & Caveats

- The non-optimized Python implementation shared a single GPU between the control and training threads, causing memory-bandwidth overhead, control jitter ($720\ \mu\mathrm{s}$ added latency with $480\ \mu\mathrm{s}$ / $280\ \mu\mathrm{s}$ reported uncertainty), and ~5% frame skipping at 500 Hz.[^raw]
- The Python-based reference integrator did not always operate at its optimal gain and lacked modal gain tuning, which accounts for part of the observed performance margin.[^raw]
- Corrupted telemetry data and limited observing time prevented a definitive multi-night comparison against the low-latency DAO integrator and precluded a full error-budget decomposition.[^raw]
- Multi-step linear history analysis was restricted to 18 previous timesteps because missing frames reduced the available sample size at longer lags.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Nousiainen, Jalo (2026). "On-sky demonstration of reinforcement learning for adaptive optics control." 2026arXiv260610771N.
