# Design Spec: dlamp and dlamp-data Project Merger

**Date**: 2026-03-19
**Status**: Draft (Pending Review)

## 1. Goal

Combine `dlamp` and `dlamp-data` into a single, unified, `uv`-managed Python project following modern standard practices.

## 2. Architecture

The project will use the `src` layout for better package isolation and clean distribution.

### Proposed Structure

```text
dlamp/
├── pyproject.toml         # Unified dependencies and project metadata
├── README.md              # Combined project documentation
├── config/                # Shared configurations (Pangu, ERA5, etc.)
├── assets/                # Shared data assets and masks
├── tests/                 # Unified test suite
└── src/
    └── dlamp/             # Main package namespace
        ├── __init__.py
        ├── data/          # Integrated dlamp-data sub-package
        │   ├── __init__.py
        │   ├── loader/
        │   ├── preproc/
        │   └── registry/
        ├── models/        # Core models (from dlamp)
        ├── datasets/      # Dataset handlers (from dlamp)
        ├── managers/      # High-level managers (from dlamp)
        ├── utils/         # Utility functions (from dlamp)
        └── visual/        # Visualization tools (from dlamp)
```

## 3. Components

### 3.1 `dlamp` Core

Existing modules from `dlamp.xml` will be shifted into the `src/dlamp/` namespace.

- `src/datasets/` -> `src/dlamp/datasets/`
- `src/models/` -> `src/dlamp/models/`
- `src/managers/` -> `src/dlamp/managers/`
- `src/utils/` -> `src/dlamp/utils/`
- `visual/` -> `src/dlamp/visual/`
- `inference/` -> `src/dlamp/inference/`

### 3.2 `dlamp-data` Integration

Modules from `dlamp-data.xml` will be integrated as a sub-package.

- `src/loader/` -> `src/dlamp/data/loader/`
- `src/preproc/` -> `src/dlamp/data/preproc/`
- `src/registry/` -> `src/dlamp/data/registry/`
- Top-level scripts (`data_regridder.py`, `DLAMPreproc.py`) will be audited; if they are CLIs, they may stay in root or move to a `scripts/` or `src/dlamp/cli/` module.

### 3.3 Dependency Management

`pyproject.toml` will be updated to include dependencies from both projects:

- **Core ML**: `torch`, `torchvision`, `lightning`, `einops`, `pydantic`.
- **Data Engineering**: `xarray`, `netCDF4`, `cdsapi`, `cfgrib`, `eccodes`, `geopandas`, `rasterio`.
- **Infrastructure**: `hydra-core`, `omegaconf`, `wandb`, `mlflow`.

## 4. Verification Plan

- **Import Check**: Vefiry `import dlamp` and `import dlamp.data` work correctly.
- **Unit Tests**: Run existing tests (updated for new import paths).
- **Basic Pipeline**: Execute a trial run of data downloading -> preparation -> model initialization.
