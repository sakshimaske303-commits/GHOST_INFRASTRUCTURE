# legacy

Scripts and outputs of versions 1.0 to 2.2 that the current analysis (v2.3) does not use. They are kept so that
every earlier result in `docs/GI_Development_Log.md` can be traced back to its code. Most of them belong to
claims that were later withdrawn (paper, Section 9).

- Version 1: `compute_isochrones.py`, `test_confound.py`, `verify_confound.py`, `verify_distances.py`,
  `spatial_correlation_test.py`, `threshold_sensitivity.py`, `run_essen_pipeline.py`, the Local Moran's I scripts
  and arrays (`spatial_clustering_lisa*.py`, `*lisa*.npy`), the network-block bootstrap (`network_block_bootstrap*.py`
  and its results), `maps/` (old figures), `src/visualization/` and the old download and boundary scripts.
- Version 2.0 to 2.2: `export_node_access.py`, `plot_settlement_age.py`, `convert_to_geopackage.py`.
- Never used in a result: `download_context_layers.py`, a draft download for a check that was not run.

The analyses of v2.0 to v2.2 themselves (`robustness_v2*.py`) are in `scripts/analysis/`, because v2.3 builds on them.

Run any of these from the repository root, for example `python legacy/threshold_sensitivity.py`. They read the
old inputs in `data/` and write to `outputs/` or to this folder, as they did when they were made. They are not
maintained, and some need the boundary-clipped v1 network files.
