"""Project 05: Fraud detection pipeline for Azure ML (aml-project05-fraud)."""

__version__ = "0.1.0"

WORKSPACE_NAME = "Fraud-Detection-Model"
RESOURCE_GROUP = "rg-project05-fraud"
PRIMARY_COMPUTE = "fraud01"

SPLIT_RATIOS = (0.70, 0.15, 0.15)
TARGET_COL = "Class"
TIME_COL = "Time"

TARGET_RECALL = 0.80
VALIDATION_THRESHOLD = 0.2772

__all__ = [
    "__version__",
    "WORKSPACE_NAME",
    "RESOURCE_GROUP",
    "PRIMARY_COMPUTE",
    "SPLIT_RATIOS",
    "TARGET_COL",
    "TIME_COL",
    "TARGET_RECALL",
    "VALIDATION_THRESHOLD",
]
