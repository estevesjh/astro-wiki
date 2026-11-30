"""Provider-agnostic LLM client for Astro LLM Wiki, defaulting to Antigravity CLI (`agy`).

Environment variables:
  LLM_PROVIDER   "agy" (default), "anthropic", or "openai"
  LLM_MODEL      model id (default: "gemini-4-hydrogen-medium" for agy)
  AGY_TIMEOUT    seconds per CLI call (default: 240)
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import time

DEFAULT_AGY_MODEL = "gemini-4-hydrogen-medium"


class LLMError(RuntimeError):
    """Raised when the LLM call fails or returns unusable output."""


def provider() -> str:
    return os.environ.get("LLM_PROVIDER", "agy").strip().lower()


def model_id(override: str | None = None) -> str:
    if override:
        return override
    if os.environ.get("LLM_MODEL"):
        return os.environ["LLM_MODEL"].strip()
    if provider() == "agy":
        return DEFAULT_AGY_MODEL
    if provider() == "anthropic":
        return "claude-opus-5-5"
    return "gpt-4o"


def _strip_outer_fences(text: str) -> str:
    s = text.strip()
    m = re.match(r"^```(?:markdown|md|yaml|json)?\s*\n(.*)\n```\s*$", s, re.DOTALL)
    if m:
        return m.group(1).strip()
    return s


def _call_agy(system: str, user: str, model: str, timeout_s: int) -> str:
    full_prompt = f"{system}\n\n---\n\n{user}"
    cmd = [
        "agy",
        "-p",
        full_prompt,
        "--model",
        model,
        "--output-format",
        "text",
        "--disable-slash-commands",
        "--print-timeout",
        f"{timeout_s}s",
    ]
    last_err = ""
    for attempt in range(3):
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout_s + 30,
            check=False,
        )
        out = (proc.stdout or "").strip()
        if proc.returncode == 0 and out:
            return _strip_outer_fences(out)
        last_err = f"rc={proc.returncode} stderr={proc.stderr[:400]} stdout={out[:200]}"
        time.sleep(2 * (attempt + 1))
    raise LLMError(f"agy failed after 3 attempts ({model}): {last_err}")


def complete(system: str, user: str, *, model: str | None = None, timeout_s: int | None = None) -> str:
    m = model_id(model)
    t = timeout_s or int(os.environ.get("AGY_TIMEOUT", "240"))
    prov = provider()
    if prov == "agy":
        return _call_agy(system, user, m, t)
    raise LLMError(f"Unsupported LLM_PROVIDER={prov!r}; expected 'agy'.")


def complete_json(system: str, user: str, *, model: str | None = None, timeout_s: int | None = None):
    raw = complete(system, user, model=model, timeout_s=timeout_s)
    cleaned = _strip_outer_fences(raw)
    # Try direct parse, else locate first JSON array or object
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        m = re.search(r"(\[.*\]|\{.*\})", cleaned, re.DOTALL)
        if m:
            try:
                return json.loads(m.group(1))
            except json.JSONDecodeError as exc:
                raise LLMError(f"Invalid JSON from model: {exc}\nSnippet: {cleaned[:500]}") from exc
        raise LLMError(f"No JSON object/array found in model output:\n{cleaned[:500]}")
