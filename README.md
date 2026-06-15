# mini-SWE-agent — The 100 line AI agent that's actually useful

<div align="center">

[![Slack](https://img.shields.io/badge/Slack-4A154B?style=for-the-badge&logo=slack&logoColor=white)](https://join.slack.com/t/swe-bench/shared_invite/zt-36pj9bu5s-o3_yXPZbaH2wVnxnss1EkQ)
[![GitHub Release](https://img.shields.io/github/v/release/swe-agent/mini-swe-agent?style=for-the-badge&logo=github&label=GitHub&labelColor=black&color=green)](https://github.com/SWE-agent/mini-swe-agent)
[![PyPI - Version](https://img.shields.io/pypi/v/mini-swe-agent?style=for-the-badge&logo=python&logoColor=white&labelColor=black&color=deeppink)](https://pypi.org/project/mini-swe-agent/)
[![Codecov](https://img.shields.io/codecov/c/github/swe-agent/mini-swe-agent?style=flat-square)](https://codecov.io/gh/SWE-agent/mini-swe-agent)

</div>

> **Warning:** This is mini-SWE-agent v2. Read the [migration guide](https://mini-swe-agent.com/latest/advanced/v2_migration/). For the previous version, see the [v1 documentation](https://mini-swe-agent.com/v1/) or the [v1 branch](https://github.com/SWE-agent/mini-swe-agent/tree/v1).

## Overview

In 2024, [SWE-bench](https://swebench.com) and [SWE-agent](https://swe-agent.com) helped kickstart the coding agent revolution. We now ask: **What if our agent was 100× simpler, and still worked nearly as well?**

`mini` is:

- **Widely adopted**: Used by Meta, NVIDIA, Essential AI, IBM, Nebius, Anyscale, Princeton University, Stanford University, and many more.
- **Minimal**: Just [100 lines of Python](https://github.com/SWE-agent/mini-swe-agent/blob/main/src/minisweagent/agents/default.py) (+100 total for the [environment](https://github.com/SWE-agent/mini-swe-agent/blob/main/src/minisweagent/environments/local.py), [model](https://github.com/SWE-agent/mini-swe-agent/blob/main/src/minisweagent/models/litellm_model.py), and [run script](https://github.com/SWE-agent/mini-swe-agent/blob/main/src/minisweagent/run/hello_world.py)) — no fancy dependencies!
- **Performant**: Scores >74% on the [SWE-bench verified benchmark](https://www.swebench.com/); starts much faster than Claude Code.
- **Deployable**: Supports local environments, Docker/Podman, Singularity/Apptainer, Bubblewrap, Contree, and more.
- **Compatible**: Supports all models via LiteLLM, OpenRouter, Portkey, and more. Supports `/completion` and `/response` endpoints, interleaved thinking, etc.
- Built by the Princeton & Stanford team behind [SWE-bench](https://swebench.com), [SWE-agent](https://swe-agent.com), and more.

## Why mini-SWE-agent for research?

[SWE-agent](https://swe-agent.com/latest/) jump-started the development of AI agents in 2024. One year later, much of the tooling complexity is no longer needed to build a useful agent.

The `mini` agent:

- **Does not have any tools other than bash** — it doesn't even use the tool-calling interface of the LMs. This means you can run it with literally any model. When running in sandboxed environments you also don't need to install a single package — all it needs is bash.
- **Has a completely linear history** — every step of the agent just appends to the messages. There's no difference between the trajectory and the messages passed to the LM. Great for debugging and fine-tuning.
- **Executes actions with `subprocess.run`** — every action is completely independent (as opposed to keeping a stateful shell session running). This makes it trivial to execute actions in sandboxes (just switch out `subprocess.run` with `docker exec`) and to scale up effortlessly. See the [FAQ](https://mini-swe-agent.com/latest/faq/#why-no-shell-session) for why this matters.

This makes it perfect as a baseline system and for putting the language model (rather than the agent scaffold) at the center of attention. See the results on the [SWE-bench (bash only)](https://www.swebench.com/) leaderboard.

## Why mini-SWE-agent as a tool?

Some agents are overfitted research artifacts. Others are UI-heavy frontend monsters. `mini` wants to be a hackable tool, not a black box.

- **Simple** enough to understand at a glance
- **Convenient** enough to use in daily workflows
- **Flexible** to extend

Unlike other agents (including our own [SWE-agent](https://swe-agent.com/latest/)), it is radically simpler because it:

- **Has no tools other than bash** — instead of implementing custom tools for every specific thing the agent might want to do, the focus is fully on the LM utilizing the shell to its full potential. Want it to open a PR? Just tell the LM to figure it out.
- **Executes actions with `subprocess.run`** — every action is completely independent. See [the FAQ](https://mini-swe-agent.com/latest/faq/#why-no-shell-session) for why this is a big deal for stability.
- **Has a completely linear history** — every step appends to the messages passed to the LM. Great for debugging and understanding what the LM is prompted with.

## mini-SWE-agent vs SWE-agent

You should use **mini-swe-agent** (your default choice) if:

- You want a quick command line tool that works locally
- You want an agent with a very simple control flow
- You want even faster, simpler and more stable sandboxing and benchmark evaluations
- You are doing fine-tuning or reinforcement learning and don't want to overfit to a specific agent scaffold

You should use **swe-agent** if:

- You want to experiment with different sets of tools, each with their own interface
- You want to experiment with different history processors

**What you get with both:**

- Excellent performance on SWE-Bench
- A trajectory browser

## Quick links

| Resource | Link |
|---|---|
| CLI (`mini`) | [Usage guide](https://mini-swe-agent.com/latest/usage/mini/) |
| Batch inference | [SWE-bench runner](https://mini-swe-agent.com/latest/usage/swebench/) |
| Trajectory browser | [Inspector](https://mini-swe-agent.com/latest/usage/inspector/) |
| Python bindings | [Cookbook](https://mini-swe-agent.com/latest/advanced/cookbook/) |
| Installation & Quick Start | [Quickstart](https://mini-swe-agent.com/latest/quickstart/) |
| FAQ | [Frequently asked questions](https://mini-swe-agent.com/latest/faq/) |
| Configuration | [YAML configuration](https://mini-swe-agent.com/latest/advanced/yaml_configuration/) |

### Python API example

```python
from minisweagent.agents.default import DefaultAgent
from minisweagent.models.litellm_model import LitellmModel
from minisweagent.environments.local import LocalEnvironment

agent = DefaultAgent(
    LitellmModel(model_name="..."),
    LocalEnvironment(),
)
agent.run("Write a sudoku game")
```

## News

- **Nov 2025**: [Gemini 3 Pro reaches 74% on SWE-bench verified with mini-swe-agent!](https://x.com/KLieret/status/1991164693839270372)
- **Aug 2025**: [New blogpost: Randomly switching between GPT-5 and Sonnet 4 boosts performance](https://www.swebench.com/post-250820-mini-roulette.html)
- [Run mini-swe-agent on ProgramBench](https://mini-swe-agent.com/latest/usage/programbench/)
- [New tutorial on building minimal AI agents](https://minimal-agent.com/)

Check the [GitHub releases](https://github.com/SWE-agent/mini-swe-agent/releases) for the latest updates.

## License

This project is licensed under the MIT License — see [LICENSE.md](LICENSE.md) for details.
