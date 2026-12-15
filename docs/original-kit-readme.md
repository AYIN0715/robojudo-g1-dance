> Historical instructions for the original ZIP layout, preserved for provenance. For the restructured release, use [the current README](../README.md).

# G1 Dance · RoboJuDo Sim2Sim

Use RoboJuDo commit `70144b3ca9e1707d1cfeb2b80104c9b86bbde945`. The patch registers the G1 MuJoCo dance configuration. The launcher runs the locomotion policy for five simulated seconds, then requests RoboJuDo's built-in transition to the BeyondMimic policy. The pipeline switches back to locomotion when the motion finishes.

From the extracted kit directory, set `KIT` to its absolute path. In an active Python 3.11 environment, run the following commands.

```bash
KIT="$PWD"
git clone https://github.com/HansZ8/RoboJuDo.git
cd RoboJuDo
git checkout 70144b3ca9e1707d1cfeb2b80104c9b86bbde945
python -m pip install -e .
python submodule_install.py mujoco_viewer
git apply "$KIT/robojudo-dance.patch"
cp "$KIT/g1_dance_v1_30000.onnx" assets/models/g1/beyondmimic/
python "$KIT/run_sim_deployment.py"
```

The recording used MuJoCo 3.14.0 and ONNX Runtime 1.30.0. The deployment policy reads reference motion embedded in the ONNX model. The NPZ in this kit is the separate reference-motion export.

The patch adapts the configuration in RoboJuDo, copyright HansZ8. See [UPSTREAM-LICENSE](UPSTREAM-LICENSE) and the [upstream RoboJuDo repository](https://github.com/HansZ8/RoboJuDo). The kit uses upstream simulation assets and the upstream locomotion policy from that checkout.
