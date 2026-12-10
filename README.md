# atomforge-models

Install groups of [atomforge](https://github.com/atomfg/atomforge) model
plugins with one package.

```bash
uv add "atomforge-models[matbench]"     # or: pip install "atomforge-models[matbench]"
```

The package defines no models of its own: its extras only depend on the plugin
packages that do. Each plugin builds its model's own environment the first time
the model is used, so plugins whose models cannot share an environment install
side by side.

## Extras

`matbench` installs the plugins for model families on the
[Matbench Discovery](https://matbench-discovery.materialsproject.org/)
leaderboard:

- `atomforge-chgnet`
- `atomforge-dpa`
- `atomforge-grace`
- `atomforge-m3gnet`
- `atomforge-mace`
- `atomforge-mattersim`
- `atomforge-nequip`
- `atomforge-orb`
- `atomforge-sevennet`
- `atomforge-tace`
- `atomforge-upet`

`all` installs `matbench` plus the plugins for models outside Matbench
Discovery:

- `atomforge-aimnet2` (molecular AIMNet2 models)

Each plugin is bounded to its current minor version (`>=0.1,<0.2`); a new
minor version of a plugin reaches the extras in a release of this package.

`atomforge-fairchem` is not on PyPI yet, so neither extra installs it: its
runtime tests need FairChem's gated checkpoints. Install it from its
repository until it is released.

Which variants each plugin offers, and how they relate to the Matbench
Discovery submissions, is in the plugin's README.

## Licences

This package is licensed under the Apache License 2.0 (see `LICENSE`). It
holds no code of its own: each plugin, and each model it runs, comes under its
own terms, which the plugin's README states. Some models are for
non-commercial use only (GRACE: the Academic Software License).
