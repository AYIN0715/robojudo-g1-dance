# Unitree G1 Dance in MuJoCo

This project runs a BeyondMimic dance policy for the 29-DoF Unitree G1 in MuJoCo using RoboJuDo. The locomotion policy holds the robot in a standing posture for five simulated seconds. RoboJuDo then blends into the dance policy and automatically switches back to locomotion when the motion finishes.

## Simulation demo

[Watch or download the 70-second MuJoCo recording](mujoco-demo.mp4). The transition into the dance starts at **00:05**. The controller switches back to locomotion at approximately **01:06**, and the video shows the return to standing.

## Reproduce the demo

[Download the deployment kit](deployment-kit.zip) and extract it. It contains the trained ONNX policy, the reference motion in NPZ format, a RoboJuDo configuration patch, and a MuJoCo launcher. The ONNX model includes the reference motion used during playback. The robot model and the locomotion policy come from the upstream RoboJuDo checkout.

From the extracted `deployment-kit` directory, run the following commands in an active Python 3.11 environment:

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

The complete sequence was verified in MuJoCo 3.14.0 with Python 3.11 and ONNX Runtime 1.30.0 using CPU inference. This release covers simulation playback.

## Credits

The project extends RoboJuDo by HansZ8 and contributors with a G1 dance configuration and an automated policy transition. The deployment kit includes the upstream CC BY 4.0 notice for the RoboJuDo configuration. [RoboJuDo](https://github.com/HansZ8/RoboJuDo), [upstream license](https://github.com/HansZ8/RoboJuDo/blob/release/LICENSE)

The dance policy was trained using BeyondMimic. [BeyondMimic paper](https://arxiv.org/abs/2508.08241)
