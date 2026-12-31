"""Provider adapter for the Semantic 180 reflection contract.

The adapter is intentionally host-configured. It does not embed credentials or
assume that the ChatGPT conversation runtime is connected to this repository.
"""
from __future__ import annotations

import json
import os
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class ReflectionProviderError(RuntimeError):
    pass


class OpenAICompatibleReflectionEngine:
    """Call an OpenAI-compatible /chat/completions endpoint and parse JSON."""

    def __init__(self, base_url: str, model: str, api_key: str | None = None,
                 timeout: float = 90.0):
        if not base_url or not model:
            raise ValueError("base_url and model are required")
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.api_key = api_key
        self.timeout = timeout

    @classmethod
    def from_env(cls):
        model = os.getenv("SEMANTIC180_MODEL")
        if not model:
            return None
        base_url = os.getenv("SEMANTIC180_API_BASE_URL", "https://api.openai.com/v1")
        api_key = os.getenv("SEMANTIC180_API_KEY")
        if "api.openai.com" in base_url and not api_key:
            raise ReflectionProviderError("SEMANTIC180_API_KEY is required for the OpenAI endpoint")
        return cls(base_url=base_url, model=model, api_key=api_key)

    def __call__(self, reflection_request: dict[str, Any]) -> dict[str, Any]:
        endpoint = self.base_url if self.base_url.endswith("/chat/completions") else self.base_url + "/chat/completions"
        system_prompt = (
            "You are the reflection provider for Semantic 180. Return exactly one JSON object. "
            "Follow the request's required_outputs and output_contract. Preserve source identifiers "
            "and source content; do not invent citations. Keep source content, representation, "
            "logical/analytic relations, abstract understanding, and ontology separate. "
            "UNKNOWN must remain UNKNOWN. Ontology is DEFERRED unless relations_status is "
            "ESTABLISHED; even then return CANDIDATES_ONLY, never canonical decisions. "
            "Do not claim consciousness, autonomous experience, or model-weight learning."
        )
        payload = {
            "model": self.model,
            "temperature": 0,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": json.dumps(reflection_request, ensure_ascii=False)},
            ],
        }
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = "Bearer " + self.api_key
        request = Request(endpoint, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
        try:
            with urlopen(request, timeout=self.timeout) as response:
                body = response.read().decode("utf-8")
        except HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")[:1000]
            raise ReflectionProviderError(f"reflection endpoint returned HTTP {exc.code}: {detail}") from exc
        except (URLError, TimeoutError) as exc:
            raise ReflectionProviderError(f"reflection endpoint unavailable: {exc}") from exc
        try:
            envelope = json.loads(body)
            content = envelope["choices"][0]["message"]["content"]
            if isinstance(content, list):
                content = "".join(part.get("text", "") for part in content if isinstance(part, dict))
            result = json.loads(content)
        except (KeyError, IndexError, TypeError, json.JSONDecodeError) as exc:
            raise ReflectionProviderError("reflection endpoint did not return a JSON chat-completion response") from exc
        if not isinstance(result, dict):
            raise ReflectionProviderError("reflection response must be a JSON object")
        return result
