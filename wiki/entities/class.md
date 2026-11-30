---
type: Entity
title: "CLASS"
description: "Cosmological Boltzmann solver integrated into hierarchical Bayesian inference frameworks such as Cobaya for theory predictions."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:22:39Z }
sources:
  - id: "torrado-2021"
    resource: "../sources/torrado-2021.md"
    title: "Cobaya: code for Bayesian analysis of hierarchical physical models"
    author: "human:torrado-jesus"
    last_modified: 2021-01-01T00:00:00Z
---

# CLASS

## Overview
CLASS is a cosmological Boltzmann solver used to supply theoretical predictions in cosmological parameter estimation and posterior analysis.[^torrado-2021] Within **Cobaya** (`entities/cobaya`, candidate), a general-purpose Python framework for **Bayesian Inference** (`concepts/bayesian-inference`, candidate) in hierarchical physical models, CLASS is supported via choice-agnostic interfaces and automated installers alongside [CAMB](../entities/camb.md).[^torrado-2021]

## Key Facts
- **Subtype:** code[^torrado-2021]
- **Domain:** cosmology[^torrado-2021]
- **Key Specifications:** Cosmological Boltzmann solver supported by **Cobaya** (`entities/cobaya`, candidate) through choice-agnostic theory interfaces and automated installers, allowing external Python packages to plug in theory or likelihood classes without modifying Cobaya's source code.[^torrado-2021]

## Relevance
In hierarchical cosmological pipelines, Boltzmann solvers such as CLASS form the computationally slower theory component relative to fast experimental nuisance likelihood calculations.[^torrado-2021] Through **Cobaya** (`entities/cobaya`, candidate), CLASS can be placed inside an automatically constructed non-circular dependency graph that groups parameters into dependency blocks, caches intermediate outputs, and exploits fast-slow oversampling or dragging with hybrid OpenMP/MPI parallelization.[^torrado-2021]

## Related
- [CAMB](../entities/camb.md) — peer cosmological Boltzmann solver supported alongside CLASS in **Cobaya** (`entities/cobaya`, candidate)[^torrado-2021]
- **Cobaya** (`entities/cobaya`, candidate) — Python Bayesian analysis framework providing automated installers and choice-agnostic interfaces for CLASS[^torrado-2021]
- **Bayesian Inference** (`concepts/bayesian-inference`, candidate) — hierarchical parameter estimation, posterior maximization, and importance reweighting methodology using CLASS theory components[^torrado-2021]

## Source History
- [torrado-2021](../sources/torrado-2021.md) — Describes **Cobaya** (`entities/cobaya`, candidate) shipping with choice-agnostic interfaces and automated installers for the cosmological Boltzmann solvers CLASS and [CAMB](../entities/camb.md).[^torrado-2021]

[^torrado-2021]: Cobaya: code for Bayesian analysis of hierarchical physical models. human:torrado-jesus. 2021.
