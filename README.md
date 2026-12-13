# Unitree G1 舞蹈 · RoboJuDo 仿真部署

这个项目在 MuJoCo 中运行一套 Unitree G1 29 自由度舞蹈策略。启动后，机器人先由 locomotion 策略保持站立五秒，再通过 RoboJuDo 的插值过渡切换到 BeyondMimic。舞蹈结束后，部署流程自动切回 locomotion。

## 仿真视频

[观看或下载完整 MuJoCo 录像](mujoco-demo.mp4)。时长 70 秒，按仿真时间播放。约 00:05 开始从站立向舞蹈过渡，约 01:06 切回 locomotion，片尾保留了恢复站立的过程。

## 复现

[下载部署包](deployment-kit.zip)。解压后参照其中的 `README.md`。部署包包含本项目的 RoboJuDo 配置补丁、MuJoCo 启动脚本、训练后的 ONNX 策略、参考动作 NPZ 和上游许可。从对应版本的 RoboJuDo 获取机器人模型及 locomotion 策略。

验证环境为 Python 3.11、MuJoCo 3.14.0、ONNX Runtime 1.30.0，使用 CPU 推理。这份演示记录的是 Sim2Sim。

## 项目来源

部署框架来自 HansZ8 等贡献者的 RoboJuDo。本项目在其 `70144b3` 提交上增加 G1 舞蹈配置和自动切换启动流程。部署包保留上游 CC BY 4.0 许可。 [RoboJuDo](https://github.com/HansZ8/RoboJuDo) · [上游许可](https://github.com/HansZ8/RoboJuDo/blob/release/LICENSE)

舞蹈策略使用 BeyondMimic 训练，通过 ONNX 在 RoboJuDo 中运行。 [BeyondMimic 论文](https://arxiv.org/abs/2508.08241)
