# src/socenv/models.py
from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any, Union
from openenv_core.env_server import Action, Observation, State


@dataclass(kw_only=True)
class SOCAction(Action):
    action_type: str = ""
    parameters: Dict[str, Any] = field(default_factory=dict)


@dataclass(kw_only=True)
class SOCObservation(Observation):
    # done, reward, metadata already in parent — don't redeclare
    alert: Dict[str, Any] = field(default_factory=dict)
    tool_result: Optional[str] = None
    available_actions: List[str] = field(default_factory=list)
    step_count: int = 0
    message: str = ""


@dataclass
class SOCState(State):
    # episode_id, step_count already in parent — don't redeclare
    task_id: str = ""
    current_alert_id: str = ""