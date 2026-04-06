# src/socenv/environment.py
import uuid
from openenv_core.env_server import Environment
from .models import SOCAction, SOCObservation, SOCState
from .tasks import TASKS
from .alert_data import ALERTS, TOOL_RESPONSES


class SOCEnvironment(Environment):

    def __init__(self):
        self._task_id = "task_easy"
        self._episode_id = ""
        self._step_count = 0
        self._investigation_log = []
        self._current_alert = None

    def reset(self) -> SOCObservation:
        self._episode_id = str(uuid.uuid4())
        self._step_count = 0
        self._investigation_log = []
        self._current_alert = ALERTS[TASKS[self._task_id]["alert_id"]]
        return SOCObservation(
            alert=self._current_alert,
            tool_result=None,
            available_actions=[
                "lookup_ip", "query_logs",
                "correlate_alerts", "check_threat_intel",
                "classify",
            ],
            step_count=0,
            done=False,
            reward=0.0,
            message=(
                f"[{self._task_id.upper()}] New alert received. "
                "Investigate then classify as true_positive or false_positive."
            ),
        )

    def step(self, action: SOCAction) -> SOCObservation:
        self._step_count += 1
        if action.action_type == "classify":
            return self._handle_classify(action)
        return self._handle_investigation(action)

    @property
    def state(self) -> SOCState:
        return SOCState(
            episode_id=self._episode_id,
            step_count=self._step_count,
            task_id=self._task_id,
            current_alert_id=(
                self._current_alert["id"] if self._current_alert else ""
            ),
        )

    def set_task(self, task_id: str):
        if task_id not in TASKS:
            raise ValueError(f"Unknown task: {task_id}")
        self._task_id = task_id

    def _handle_classify(self, action: SOCAction) -> SOCObservation:
        verdict = action.parameters.get("verdict", "")
        grader  = TASKS[self._task_id]["grader"]
        score, done, message = grader(
            verdict, self._investigation_log, self._step_count
        )
        if self._step_count > 8:
            score = max(0.0, score - 0.05)
        return SOCObservation(
            alert=self._current_alert,
            tool_result=None,
            available_actions=[],
            step_count=self._step_count,
            done=True,
            reward=score,
            message=message,
        )

    def _handle_investigation(self, action: SOCAction) -> SOCObservation:
        key    = self._build_tool_key(action)
        result = TOOL_RESPONSES.get(key, "No data found.")
        self._investigation_log.append({
            "action": action.action_type,
            "params": action.parameters,
            "result": result,
        })
        partial = 0.05 if result != "No data found." else 0.0
        return SOCObservation(
            alert=self._current_alert,
            tool_result=str(result),
            available_actions=[
                "lookup_ip", "query_logs",
                "correlate_alerts", "check_threat_intel",
                "classify",
            ],
            step_count=self._step_count,
            done=False,
            reward=partial,
            message=f"'{action.action_type}' returned results. Keep investigating or classify.",
        )

    def _build_tool_key(self, action: SOCAction) -> str:
        p = action.parameters
        if action.action_type == "lookup_ip":
            return f"lookup_ip::{p.get('ip', '')}"
        return f"{action.action_type}::{self._current_alert['id']}"
