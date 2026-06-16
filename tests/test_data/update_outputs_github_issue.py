#!/usr/bin/env python3

import json
from pathlib import Path
from unittest.mock import patch

from minisweagent.models.test_models import DeterministicModel
from minisweagent.run.mini import DEFAULT_CONFIG_FILE, main


def update_trajectory():
    traj_path = Path(__file__).parent / "github_issue.traj.json"
    trajectory = json.loads(traj_path.read_text())

    model_responses = [msg["content"] for msg in trajectory[2:] if msg["role"] == "assistant"]

    with patch("minisweagent.run.mini.get_model") as mock_get_model:
        mock_get_model.return_value = DeterministicModel(outputs=model_responses)
        main(
            model_name="tardis",
            config_spec=[str(DEFAULT_CONFIG_FILE)],
            output=traj_path,
            task="https://github.com/SWE-agent/test-repo/issues/1",
            yolo=True,
            model_class=None,
        )


if __name__ == "__main__":
    update_trajectory()