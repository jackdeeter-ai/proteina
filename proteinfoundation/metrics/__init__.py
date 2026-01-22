# SPDX-FileCopyrightText: Copyright (c) 2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: LicenseRef-NvidiaProprietary
#
# NVIDIA CORPORATION, its affiliates and licensors retain all intellectual
# property and proprietary rights in and to this material, related
# documentation and any modifications thereto. Any use, reproduction,
# disclosure or distribution of this material and related documentation
# without an express license agreement from NVIDIA CORPORATION or
# its affiliates is strictly prohibited.

"""
Protein structure evaluation metrics module.

This module provides metrics for evaluating protein structure generation quality:

- **Distributional metrics** (FID, fJSD): Measure similarity to reference datasets
- **Quality metrics** (Fold Score): Assess structure confidence/quality
- **Designability metrics** (scRMSD): Evaluate via inverse folding pipeline

Main Classes:
    GenerationMetricFactory: Factory for computing multiple metrics on protein batches
    ProteinFrechetInceptionDistance: Fréchet distance between structure distributions
    FoldJensenShannonDivergence: Jensen-Shannon divergence of fold class distributions
    ProteinFoldScore: Inception-style score based on fold predictions

Structure Encoders:
    GearNet: Base geometry-aware graph neural network
    NoTrainBBGearNet: Pre-trained backbone (N, CA, C) encoder
    NoTrainCAGearNet: Pre-trained CA-only encoder

Example:
    >>> from proteinfoundation.metrics import GenerationMetricFactory, generation_metric_from_list
    >>> factory = GenerationMetricFactory(
    ...     metrics=["FID", "fS_C", "fJSD_C"],
    ...     ckpt_path="path/to/gearnet_ca.pth",
    ...     ca_only=True,
    ... )
    >>> metrics = generation_metric_from_list(pdb_list, factory)
"""

# Main factory and utility functions
from proteinfoundation.metrics.metric_factory import (
    GenerationMetricFactory,
    DatasetWrapper,
    generation_metric_from_list,
    update_generation_metric,
)

# Individual metric classes
from proteinfoundation.metrics.fid import ProteinFrechetInceptionDistance
from proteinfoundation.metrics.fJSD import FoldJensenShannonDivergence
from proteinfoundation.metrics.fold_score import ProteinFoldScore

# Structure encoders
from proteinfoundation.metrics.gearnet_utils import (
    GearNet,
    NoTrainBBGearNet,
    NoTrainCAGearNet,
    GeometricRelationalGraphConv,
    Linear,
    MLP,
    rbf,
    clockwise_angle,
    get_index_embedding,
)

# Designability metrics
from proteinfoundation.metrics.designability import (
    scRMSD,
    rmsd_metric,
    run_proteinmpnn,
    run_and_store_esm,
    extract_gen_seqs,
    convert_outputs_to_pdb,
    load_pdb,
    pdb_name_from_path,
)

__all__ = [
    # Factory and utilities
    "GenerationMetricFactory",
    "DatasetWrapper",
    "generation_metric_from_list",
    "update_generation_metric",
    # Metrics
    "ProteinFrechetInceptionDistance",
    "FoldJensenShannonDivergence",
    "ProteinFoldScore",
    # Encoders
    "GearNet",
    "NoTrainBBGearNet",
    "NoTrainCAGearNet",
    "GeometricRelationalGraphConv",
    "Linear",
    "MLP",
    # Encoder utilities
    "rbf",
    "clockwise_angle",
    "get_index_embedding",
    # Designability
    "scRMSD",
    "rmsd_metric",
    "run_proteinmpnn",
    "run_and_store_esm",
    "extract_gen_seqs",
    "convert_outputs_to_pdb",
    "load_pdb",
    "pdb_name_from_path",
]
