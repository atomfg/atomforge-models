# atomforge-models

Install groups of [atomforge](https://github.com/atomfg/atomforge) model
plugins with one package.

```bash
uv add "atomforge-models[matbench]"     # or: pip install "atomforge-models[matbench]"
```

The `matbench` extra installs AtomForge plugins for model families that appear
on, or are closely related to, the
[Matbench Discovery](https://matbench-discovery.materialsproject.org/)
leaderboard. The package itself does not define model entry points; it only
depends on the plugin packages that do.

## Available Extras

| Extra | What it installs |
| --- | --- |
| `matbench` | Matbench Discovery-relevant AtomForge model plugins |
| `all` | `matbench` plus plugins for models outside Matbench Discovery (`atomforge-aimnet2`, molecular AIMNet2 models) |

Each plugin is bounded to its current minor version (`>=0.1,<0.2`); a new
minor version of a plugin reaches the extras in a release of this package.

`atomforge-fairchem` is not on PyPI yet, so neither extra installs it:
its runtime tests need FairChem's gated checkpoints. Install it from its
repository until it is released.

`matbench` is a Python package extra. That is why the install command uses the
standard `package[extra]` syntax. `uv` dependency groups are useful for local
development, but they are not installable as `package[group]` by downstream
users.

## Matbench Discovery Support

This table tracks the model submission files currently listed in the
[Matbench Discovery `models/` directory](https://github.com/janosh/matbench-discovery/tree/main/matbench_discovery/models).
Rows marked "partial" mean AtomForge has a plugin for the model family, but the
exact Matbench submission variant has not yet been pinned or contract-tested as
a named AtomForge spec.

| Matbench Discovery model | AtomForge plugin status | AtomForge package |
| --- | --- | --- |
| `alchembert` | No | |
| `alignn` | No | |
| `alignn-ff` | No | |
| `allegro-MP-L-0.1` | Yes | `atomforge-nequip` |
| `allegro-OAM-L-0.1` | Yes | `atomforge-nequip` |
| `alphanet-mptrj` | No | |
| `alphanet-v1-oam` | No | |
| `bowsr` | No | |
| `cgcnn` | No | |
| `cgcnn+p` | No | |
| `chgnet-0.3.0` | Yes | `atomforge-chgnet` |
| `dpa-3.1-3m-ft` | Partial | `atomforge-dpa` |
| `dpa-3.1-mptrj` | Partial | `atomforge-dpa` |
| `dpa-4.0-pro-mptrj` | Partial | `atomforge-dpa` |
| `dpa-4.0.1-pro-mptrj` | Partial | `atomforge-dpa` |
| `dpa-4.1-air-oam` | Partial | `atomforge-dpa` |
| `dpa-4.1-max-oam` | Partial | `atomforge-dpa` |
| `dpa-4.1-max-oam-pft` | Partial | `atomforge-dpa` |
| `dpa-4.1c-air-oam` | Partial | `atomforge-dpa` |
| `dpa3-v1-mptrj` | Partial | `atomforge-dpa` |
| `dpa3-v1-openlam` | Partial | `atomforge-dpa` |
| `dpa3-v2-mptrj` | Partial | `atomforge-dpa` |
| `dpa3-v2-openlam` | Partial | `atomforge-dpa` |
| `eSEN-30m-mp` | Yes (not on PyPI yet) | `atomforge-fairchem` |
| `eSEN-30m-oam` | Yes (not on PyPI yet) | `atomforge-fairchem` |
| `eqV2-m-omat-salex-mp` | Yes (not on PyPI yet) | `atomforge-fairchem` |
| `eqV2-s-dens-mp` | Yes (not on PyPI yet) | `atomforge-fairchem` |
| `eqnorm-mptrj` | No | |
| `equflash-29M-oam` | No | |
| `equiformer_v3_mp` | No | |
| `equiformer_v3_oam` | No | |
| `esnet` | No | |
| `gnome` | No | |
| `grace-1l-oam` | No | |
| `grace-2l-mptrj` | No | |
| `grace-2l-oam` | No | |
| `grace-2l-oam-l` | Partial | `atomforge-grace` |
| `hienet` | No | |
| `m3gnet` | Yes | `atomforge-m3gnet` |
| `mace-mp-0` | Partial | `atomforge-mace` |
| `mace-mpa-0` | Partial | `atomforge-mace` |
| `matris-10m-mp` | No | |
| `matris-10m-oam` | No | |
| `matris-v050-mptrj` | No | |
| `mattersim-v1-5M` | Yes | `atomforge-mattersim` |
| `megnet` | No | |
| `nequip-MP-L-0.1` | Yes | `atomforge-nequip` |
| `nequip-OAM-L-0.1` | Yes | `atomforge-nequip` |
| `nequip-OAM-XL-0.1` | Yes | `atomforge-nequip` |
| `nequix-mp-1` | No | |
| `nequix-mp-1-pft` | No | |
| `orb-v2` | Yes | `atomforge-orb` |
| `orb-v2-mptrj` | Yes | `atomforge-orb` |
| `orb-v3` | Yes | `atomforge-orb` |
| `pet-oam-xl-1.0.0` | Yes | `atomforge-upet` |
| `sevennet-0` | Yes | `atomforge-sevennet` |
| `sevennet-l3i5` | Yes | `atomforge-sevennet` |
| `sevennet-mf-ompa` | Yes | `atomforge-sevennet` |
| `sevennet-omni-i12` | Yes | `atomforge-sevennet` |
| `tace-oam-l` | Yes | `atomforge-tace` |
| `tace-v1-oam-m` | No | |
| `voronoi-rf` | No | |
| `wrenformer` | No | |

`atomforge-fairchem` includes separate AtomForge model kinds for current
FairChem UMA models and legacy FairChem eSEN/eqV2 Matbench submissions. Those
generations use isolated FairChem environments because their FairChem APIs and
dependency lines are incompatible.

`atomforge-grace` covers the current GRACE foundation models (kind `grace`). tensorpotential treats `GRACE-2L-OAM-L` as an alias of
`GRACE-2L-OMAT-large-ft-AM`, hence "partial" for `grace-2l-oam-l`. The older
`grace-1l-oam` and `grace-2l-oam` models are not included: tensorpotential
publishes them in fp64 only and marks them for retirement. tensorpotential
0.6.2.1 has no `grace-2l-mptrj` model.

`atomforge-dpa` covers the pretrained checkpoints in DeePMD-kit's own registry
(DPA-3.1, DPA-3.2, DPA-3.3, DPA3-Omol and DPA4-OMat24, kind `dpa`), hence
"partial" for every DPA submission: each of them uses its own checkpoint,
published on figshare or Bohrium rather than in the registry, and the DPA-4.1
submissions need a development version of DeePMD-kit.

`atomforge-upet` covers every PET model of the upet package (kind `upet`),
including `pet-oam-xl-1.0.0`; `atomforge-mattersim` covers MatterSim v1 1M
and 5M (kind `mattersim-v1`). `atomforge-aimnet2` is in `all` only: AIMNet2
models are molecular and not on Matbench Discovery.

The Matbench Discovery leaderboard changes over time. If a new model appears,
add a row here and include the matching AtomForge plugin package once support is
available.

## Licences

This package is licensed under the Apache License 2.0 (see `LICENSE`). It
holds no code of its own: each plugin, and each model it runs, comes under its
own terms, which the plugin's README states. Some models are for
non-commercial use only (GRACE: the Academic Software License).
