"""Separate source-coverage gaps from monitor execution failures."""

from __future__ import annotations

from typing import Any

from .http import SourceFetchError
from .rotation import DeadlineExceeded
from .util import redact


# These exceptions describe source access, source payloads, or the collection
# deadline. They remain coverage gaps and must not be hidden as successful scans.
# Source decoding errors are wrapped in SourceFetchError at the fetch boundary;
# a raw UnicodeError can instead come from storage and must remain an execution error.
COVERAGE_EXCEPTIONS = (SourceFetchError, DeadlineExceeded)


class MonitorConfigurationError(RuntimeError):
    """A missing credential or invalid runtime setting, not a source-access gap."""


def track_execution_error(
    errors: list[dict[str, str]],
    exc: Exception,
    *,
    phase: str,
    context: str,
    secrets: tuple[str, ...] = (),
) -> bool:
    """Record an unexpected internal error; return whether it was recorded.

    Expected source-access failures are deliberately not recorded here. Missing
    credentials, invalid runtime configuration, storage, programming, and other
    unexpected exceptions are recorded so the CLI can still return a failing exit
    code after partial output has been preserved.
    """

    if isinstance(exc, COVERAGE_EXCEPTIONS):
        return False
    errors.append(
        {
            "phase": phase,
            "context": redact(context, secrets),
            "error_type": type(exc).__name__,
            "error": redact(f"{type(exc).__name__}: {exc}", secrets),
        }
    )
    return True


def execution_metadata(errors: list[dict[str, str]], coverage_status: str) -> dict[str, Any]:
    """Return explicit execution and coverage fields for public run summaries."""

    return {
        "execution_status": "error" if errors else "complete",
        "coverage_status": coverage_status,
        "execution_errors": list(errors),
    }
