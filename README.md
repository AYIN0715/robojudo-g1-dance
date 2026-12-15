# Unitree G1 Dance — Sim2Sim

Ming Chen · Nanjing University · Undergraduate research

A MuJoCo demonstration of a BeyondMimic motion-tracking policy through RoboJuDo. The launcher holds locomotion/standing for five simulated seconds, requests the built-in policy transition, and relies on upstream RoboJuDo for the return to locomotion. This is **simulation only**, not a verified hardware deployment.

[70-second simulation demonstration](https://github.com/AYIN0715/robojudo-g1-dance/blob/main/mujoco-demo.mp4)

This source-only release makes the existing launcher and configuration patch directly inspectable. It does not claim authorship of RoboJuDo, BeyondMimic, or their upstream controllers. The original policy training process is not included.

## Reproduce

**Machine:** Ubuntu workstation; no SSH; Python 3.11 environment (e.g. `robojudo_sim`); starting directory: this repository root. Do not run the launcher on the G1 onboard computer.

The existing demo reported MuJoCo 3.14.0 and ONNX Runtime 1.30.0, CPU inference.

After downloading the existing [deployment kit](https://github.com/AYIN0715/robojudo-g1-dance/blob/603b62c8edbab7df0c60aeef318176d3e2bd1189/deployment-kit.zip) and confirming usage rights, restore its artifacts:

```bash
python tools/restore_artifacts.py /path/to/deployment-kit.zip
```

Use a fresh upstream checkout so the patch can be verified before applying. The commands below are from the original kit, updated only for the browsable layout.

```bash
KIT="$PWD"
git clone https://github.com/HansZ8/RoboJuDo.git
cd RoboJuDo
git checkout 70144b3ca9e1707d1cfeb2b80104c9b86bbde945
python -m pip install -e .
python submodule_install.py mujoco_viewer
git apply --check "$KIT/patches/robojudo-dance.patch"
git apply "$KIT/patches/robojudo-dance.patch"
mkdir -p assets/models/g1/beyondmimic
cp "$KIT/artifacts/g1_dance_v1_30000.onnx" assets/models/g1/beyondmimic/
python "$KIT/scripts/run_sim_deployment.py"
```

The reference motion embedded in ONNX is used during playback; the NPZ is a separate reference-motion export. No binary model or motion data is tracked in this source-only draft. The upstream simulation assets and locomotion policy come from the pinned checkout. Full training/retargeting code is not present in the original deployment kit.

## CPU-only checks

```bash
python -m unittest discover -s tests -v
```

Tests exercise the artifact restoration and mock the simulation controller to check launch timing and environment rejection; they do not run MuJoCo.

## Attribution

- RoboJuDo, HansZ8 and contributors: [upstream repository](https://github.com/HansZ8/RoboJuDo), pinned as above.
- The patch adapts upstream RoboJuDo configuration. The original CC BY 4.0 notice is preserved in [UPSTREAM-LICENSE](UPSTREAM-LICENSE); changes add a custom dance configuration and policy selection.
- BeyondMimic: [paper](https://arxiv.org/abs/2508.08241).

No new license is assigned to the independent launcher or motion/model files by this restructuring. Confirm the original contributor's permission and applicable licenses before additional redistribution.
