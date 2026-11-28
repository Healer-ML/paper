"""Small, license-safe reference modules for cross-modal retrieval research."""

from .noisy_correspondence import (
    compatibility_target_contrastive_loss,
    confidence_weighted_contrastive_loss,
    drift_corrected_similarity,
    partition_pairs,
)

__all__ = [
    "compatibility_target_contrastive_loss,
    confidence_weighted_contrastive_loss",
    "drift_corrected_similarity",
    "partition_pairs",
]

