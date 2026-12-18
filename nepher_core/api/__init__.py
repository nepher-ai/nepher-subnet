"""Tournament API client module."""

from nepher_core.api.client import TournamentAPI
from nepher_core.api.models import (
    Tournament,
    Agent,
    Evaluation,
    EvaluationToken,
    WinnerInfo,
    PodiumWinnerInfo,
    AgentListResponse,
    WeightCommitInfo,
)
from nepher_core.api.exceptions import (
    APIError,
    AuthenticationError,
    NotFoundError,
    QuietZoneError,
    ValidationError,
    RateLimitError,
    PlatformUnavailableError,
)

__all__ = [
    "TournamentAPI",
    "Tournament",
    "Agent",
    "Evaluation",
    "EvaluationToken",
    "WinnerInfo",
    "PodiumWinnerInfo",
    "AgentListResponse",
    "WeightCommitInfo",
    "APIError",
    "AuthenticationError",
    "NotFoundError",
    "QuietZoneError",
    "ValidationError",
    "RateLimitError",
    "PlatformUnavailableError",
]

