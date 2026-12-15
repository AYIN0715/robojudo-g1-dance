"""Run a simulated G1 standing-to-dance-to-standing sequence in RoboJuDo."""
import math
import time

import robojudo.pipeline
from robojudo.config.config_manager import ConfigManager


def main():
    cfg = ConfigManager(config_name="g1_locomimic_dance").get_cfg()
    if not cfg.env.is_sim or cfg.env.env_type != "MujocoEnv":
        raise ValueError("This launcher requires the MuJoCo environment.")

    pipeline = getattr(robojudo.pipeline, cfg.pipeline_type)(cfg=cfg)
    viewer = pipeline.env.viewer
    hold_steps = math.ceil(5.0 / pipeline.dt - 1e-9)
    try:
        step = 0
        while viewer.is_alive:
            start = time.perf_counter()
            if step == hold_steps:
                pipeline.policy_locomotion_mimic_flag = 1
                pipeline.policy_manager.switch_to_mimic()
            pipeline.step()
            step += 1
            remaining = pipeline.dt - (time.perf_counter() - start)
            if remaining > 0:
                time.sleep(remaining)
    finally:
        if viewer.is_alive:
            pipeline.env.shutdown()


if __name__ == "__main__":
    main()
