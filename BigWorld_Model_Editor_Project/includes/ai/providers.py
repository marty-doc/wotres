# -*- coding: utf-8 -*-
"""Network adapters for Ollama and OpenAI-compatible chat APIs; stdlib only."""
from __future__ import print_function
import os
import json

try:
    import urllib2
    from urllib2 import Request, urlopen, HTTPError, URLError
except ImportError:
    import urllib.request as urllib2
    from urllib.request import Request, urlopen
    from urllib.error import HTTPError, URLError


# The 3B model runs on CPU on many supported PCs. Allow a long response time.
LOCAL_TIMEOUT = int(os.environ.get("BWME_LOCAL_TIMEOUT", "600"))
ONLINE_TIMEOUT = int(os.environ.get("BWME_ONLINE_TIMEOUT", "180"))


def _json_request(url, payload, headers=None, timeout=90):
    data = json.dumps(payload, ensure_ascii=True)
    if not isinstance(data, bytes):
        data = data.encode("utf-8")
    request = Request(url, data=data)
    request.add_header("Content-Type", "application/json")
    for key, value in (headers or {}).items():
        request.add_header(key, value)
    try:
        response = urlopen(request, timeout=timeout)
        try:
            raw = response.read()
        finally:
            response.close()
    except HTTPError as error:
        try:
            detail = error.read()
        except Exception:
            detail = ""
        raise RuntimeError("HTTP %s: %s" % (getattr(error, "code", "?"), detail[:1200]))
    except URLError as error:
        raise RuntimeError("Connection failed: %s" % error)
    except Exception as error:
        raise RuntimeError("Request failed after %s seconds: %s" % (timeout, error))
    try:
        return json.loads(raw.decode("utf-8") if not isinstance(raw, type(u"")) else raw)
    except Exception as error:
        raise RuntimeError("Invalid JSON response: %s" % error)


class OllamaProvider(object):
    def __init__(self, model=None, endpoint=None):
        self.model = model or os.environ.get("BWME_OLLAMA_MODEL", "qwen2.5-coder:3b")
        self.endpoint = (endpoint or os.environ.get(
            "BWME_OLLAMA_URL", "http://127.0.0.1:11434")).rstrip("/")

    def list_models(self):
        # Lightweight model discovery; does not trigger model loading.
        try:
            if hasattr(urllib2, "urlopen"):
                response = urllib2.urlopen(self.endpoint + "/api/tags", timeout=10)
            else:
                response = urlopen(self.endpoint + "/api/tags", timeout=10)
            try:
                raw = response.read()
            finally:
                response.close()
            data = json.loads(raw.decode("utf-8") if not isinstance(raw, type(u"")) else raw)
            return [item.get("name", "") for item in data.get("models", [])]
        except Exception as error:
            raise RuntimeError("Cannot reach Ollama at %s: %s" % (self.endpoint, error))

    def chat(self, messages):
        available = self.list_models()
        if self.model not in available:
            raise RuntimeError(
                "Ollama model '%s' is not installed. Installed models: %s" %
                (self.model, ", ".join(available) if available else "(none)")
            )
        result = _json_request(self.endpoint + "/api/chat", {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "keep_alive": "10m",
            "options": {
                "num_ctx": 4096,
                "num_predict": 512,
                "temperature": 0.1
            }
        }, timeout=LOCAL_TIMEOUT)
        answer = (result.get("message") or {}).get("content", "")
        if not answer:
            raise RuntimeError("Ollama returned an empty response.")
        return answer


class OpenAICompatibleProvider(object):
    """Cloud LLM provider. Requires a valid API key and internet connection."""
    def __init__(self):
        self.api_key = os.environ.get("OPENAI_API_KEY", "").strip()
        self.endpoint = os.environ.get(
            "BWME_OPENAI_BASE_URL", "https://api.openai.com/v1/chat/completions").strip()
        self.model = os.environ.get("BWME_OPENAI_MODEL", "gpt-4.1-mini").strip()

    def is_configured(self):
        return bool(self.api_key)

    def chat(self, messages):
        if not self.api_key:
            raise RuntimeError(
                "Online AI is not configured. Set the OPENAI_API_KEY environment variable "
                "and restart BigWorld Model Editor. API usage may be billed separately."
            )
        result = _json_request(self.endpoint, {
            "model": self.model,
            "messages": messages,
            "temperature": 0.2,
            "max_tokens": 700
        }, headers={"Authorization": "Bearer " + self.api_key},
           timeout=ONLINE_TIMEOUT)
        choices = result.get("choices") or []
        if not choices:
            raise RuntimeError("Online provider returned no choices.")
        message = choices[0].get("message") or {}
        answer = message.get("content", "")
        if not answer:
            raise RuntimeError("Online provider returned an empty response.")
        return answer
