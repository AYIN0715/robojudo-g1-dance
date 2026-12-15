import importlib.util
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace
from unittest import TestCase
from unittest.mock import patch, Mock

SOURCE = Path(__file__).resolve().parents[1] / "scripts/run_sim_deployment.py"


class LauncherTests(TestCase):
    def setup_launcher(self, is_sim=True):
        robot = ModuleType("robojudo")
        pipe = ModuleType("robojudo.pipeline")
        robot.pipeline = pipe
        config = ModuleType("robojudo.config")
        manager = ModuleType("robojudo.config.config_manager")
        cfg = SimpleNamespace(env=SimpleNamespace(is_sim=is_sim, env_type="MujocoEnv"), pipeline_type="Pipeline")
        manager.ConfigManager = Mock(return_value=SimpleNamespace(get_cfg=lambda: cfg))
        pipeline = SimpleNamespace(dt=0.1, env=SimpleNamespace(viewer=SimpleNamespace(is_alive=True), shutdown=Mock()),
                                   policy_manager=SimpleNamespace(switch_to_mimic=Mock()),
                                   policy_locomotion_mimic_flag=0)
        steps = []
        switched = []
        pipeline.policy_manager.switch_to_mimic.side_effect = lambda: switched.append(len(steps))
        def step():
            steps.append(1)
            if len(steps) == 60:
                pipeline.env.viewer.is_alive = False
        pipeline.step = step
        pipe.Pipeline = Mock(return_value=pipeline)
        with patch.dict(sys.modules, {"robojudo":robot, "robojudo.pipeline":pipe,
                          "robojudo.config":config, "robojudo.config.config_manager":manager}):
            spec = importlib.util.spec_from_file_location("dance_launcher", SOURCE)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
        return module, pipe, switched

    def test_trigger_after_five_simulated_seconds(self):
        module, _, switched = self.setup_launcher()
        with patch.object(module.time, "sleep"):
            module.main()
        self.assertEqual(switched, [50])

    def test_refuse_non_sim(self):
        module, pipe, _ = self.setup_launcher(is_sim=False)
        with self.assertRaises(ValueError):
            module.main()
        pipe.Pipeline.assert_not_called()
