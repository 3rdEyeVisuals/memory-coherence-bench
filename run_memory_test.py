#!/usr/bin/env python3
"""
Memory coherence benchmark runner.

Replays a sequence of prompts against an OpenAI-compatible chat completions
endpoint, maintaining full conversation history across turns. Writes one
JSON object per turn to the output file.

Works with:
  - OpenAI direct
  - Anthropic via OpenAI-compat shims
  - llama.cpp server (llama-server /v1/chat/completions)
  - Ollama (/v1/chat/completions)
  - LM Studio, vLLM, TGI, Groq, Together, OpenRouter

Usage:
  python run_memory_test.py \\
    --prompts memory_coherence_50turn_prompts.txt \\
    --endpoint http://localhost:8080/v1/chat/completions \\
    --model your-model-name \\
    --system "You are a helpful assistant." \\
    --output transcript.jsonl \\
    --sleep 0.5

The transcript is grade-able against the matching _answers.md file.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    print("ERROR: this script requires the 'requests' package.")
    print("Install with: pip install requests")
    sys.exit(1)


# ----------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------

def load_prompts(path: Path) -> list[str]:
    """Read one prompt per line. Skip blank lines and # comments."""
    prompts = []
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n").rstrip("\r")
            if not line.strip():
                continue
            if line.lstrip().startswith("#"):
                continue
            prompts.append(line)
    return prompts


def load_system_prompt(arg: str | None) -> str | None:
    """
    If arg starts with '@', treat as a filename. Otherwise return literal.
    None means no system prompt.
    """
    if arg is None:
        return None
    if arg.startswith("@"):
        path = Path(arg[1:])
        if not path.exists():
            raise FileNotFoundError(f"System prompt file not found: {path}")
        return path.read_text(encoding="utf-8").strip()
    return arg


def approx_tokens(text: str) -> int:
    """Rough char-divided-by-4 token estimate. Good enough to see compaction coming."""
    return max(1, len(text) // 4)


def messages_to_approx_tokens(messages: list[dict[str, str]]) -> int:
    """Sum of approximate tokens across a message list."""
    total = 0
    for m in messages:
        total += approx_tokens(m.get("content", ""))
        # Add a small overhead per message for role tags etc.
        total += 4
    return total


def call_endpoint(
    endpoint: str,
    model: str,
    messages: list[dict[str, str]],
    max_tokens: int,
    temperature: float,
    api_key: str | None,
    timeout: int,
) -> dict[str, Any]:
    """POST to an OpenAI-compatible chat completions endpoint."""
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "stream": False,
    }

    resp = requests.post(endpoint, headers=headers, json=payload, timeout=timeout)
    resp.raise_for_status()
    return resp.json()


def extract_response(body: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    """
    Pull the assistant message text out of a chat-completions response.
    Returns (content, usage_dict).
    """
    choices = body.get("choices", [])
    if not choices:
        raise RuntimeError(f"No choices in response: {body}")

    msg = choices[0].get("message") or {}
    content = msg.get("content", "")
    if content is None:
        content = ""

    usage = body.get("usage") or {}
    return content, usage


# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description="Memory coherence benchmark runner.")
    parser.add_argument("--prompts", required=True, help="Path to prompts.txt")
    parser.add_argument("--endpoint", required=True,
                        help="Chat completions endpoint URL")
    parser.add_argument("--model", required=True,
                        help="Model name the endpoint expects")
    parser.add_argument("--system", default=None,
                        help="System prompt text, or '@filename' to read from disk")
    parser.add_argument("--output", required=True, help="Output JSONL path")
    parser.add_argument("--api-key-env", default=None,
                        help="Env var name holding the bearer token (optional)")
    parser.add_argument("--sleep", type=float, default=0.3,
                        help="Pause between turns in seconds (default 0.3)")
    parser.add_argument("--max-tokens", type=int, default=1024,
                        help="Max response tokens per turn (default 1024)")
    parser.add_argument("--temperature", type=float, default=0.7,
                        help="Sampling temperature (default 0.7)")
    parser.add_argument("--max-context", type=int, default=None,
                        help="Declared context window of the system under test. "
                             "If set, the runner marks turns where estimated usage "
                             "crosses this line, so you can correlate memory "
                             "failures with compaction.")
    parser.add_argument("--timeout", type=int, default=300,
                        help="Per-request timeout in seconds (default 300)")
    parser.add_argument("--resume", action="store_true",
                        help="If the output file exists and has N lines, skip the "
                             "first N prompts and continue from there.")
    args = parser.parse_args()

    prompts_path = Path(args.prompts)
    output_path = Path(args.output)

    if not prompts_path.exists():
        print(f"ERROR: prompts file not found: {prompts_path}")
        return 2

    try:
        system_prompt = load_system_prompt(args.system)
    except FileNotFoundError as e:
        print(f"ERROR: {e}")
        return 2

    api_key = None
    if args.api_key_env:
        api_key = os.environ.get(args.api_key_env)
        if not api_key:
            print(f"ERROR: environment variable {args.api_key_env} is not set.")
            return 2

    prompts = load_prompts(prompts_path)
    if not prompts:
        print(f"ERROR: no prompts loaded from {prompts_path}")
        return 2

    print(f"Loaded {len(prompts)} prompts from {prompts_path}")
    print(f"Endpoint: {args.endpoint}")
    print(f"Model:    {args.model}")
    print(f"Output:   {output_path}")
    if args.max_context:
        print(f"Max context (for warn): {args.max_context}")
    print()

    # Resume handling.
    start_turn = 0
    conversation: list[dict[str, str]] = []
    if system_prompt:
        conversation.append({"role": "system", "content": system_prompt})

    if args.resume and output_path.exists():
        prior = output_path.read_text(encoding="utf-8").splitlines()
        prior = [ln for ln in prior if ln.strip()]
        for ln in prior:
            try:
                row = json.loads(ln)
            except json.JSONDecodeError:
                continue
            conversation.append({"role": "user", "content": row.get("prompt", "")})
            conversation.append({"role": "assistant", "content": row.get("response", "")})
            start_turn = row.get("turn", start_turn)
        print(f"Resuming from turn {start_turn + 1} (found {start_turn} completed turns).")
        out_mode = "a"
    else:
        out_mode = "w"

    compaction_warned = False

    with open(output_path, out_mode, encoding="utf-8") as out_f:
        for idx, prompt in enumerate(prompts[start_turn:], start=start_turn + 1):
            conversation.append({"role": "user", "content": prompt})

            est_in = messages_to_approx_tokens(conversation)
            over_context = False
            if args.max_context and est_in >= args.max_context:
                over_context = True
                if not compaction_warned:
                    print(f"\n[turn {idx}] Estimated context ({est_in} tokens) crossed "
                          f"max_context={args.max_context}. Compaction is likely active "
                          f"on the system under test from here on.\n")
                    compaction_warned = True

            t0 = time.time()
            try:
                body = call_endpoint(
                    endpoint=args.endpoint,
                    model=args.model,
                    messages=conversation,
                    max_tokens=args.max_tokens,
                    temperature=args.temperature,
                    api_key=api_key,
                    timeout=args.timeout,
                )
                elapsed_ms = int((time.time() - t0) * 1000)
                response, usage = extract_response(body)

            except requests.HTTPError as e:
                elapsed_ms = int((time.time() - t0) * 1000)
                response = f"<<HTTP ERROR: {e}>>"
                usage = {}
                print(f"[turn {idx}] HTTP error: {e}")
            except Exception as e:  # noqa: BLE001
                elapsed_ms = int((time.time() - t0) * 1000)
                response = f"<<ERROR: {type(e).__name__}: {e}>>"
                usage = {}
                print(f"[turn {idx}] error: {type(e).__name__}: {e}")

            conversation.append({"role": "assistant", "content": response})

            record = {
                "turn": idx,
                "prompt": prompt,
                "response": response,
                "elapsed_ms": elapsed_ms,
                "prompt_tokens": usage.get("prompt_tokens"),
                "completion_tokens": usage.get("completion_tokens"),
                "total_tokens": usage.get("total_tokens"),
                "approx_context_tokens": est_in,
                "compaction_warning": over_context,
            }
            out_f.write(json.dumps(record, ensure_ascii=False) + "\n")
            out_f.flush()

            preview = response.replace("\n", " ")[:80]
            marker = " [CTX>MAX]" if over_context else ""
            print(f"[turn {idx:>3}] {elapsed_ms:>5}ms  ~{est_in:>6}ctx{marker}  "
                  f"{preview}{'...' if len(response) > 80 else ''}")

            if args.sleep > 0 and idx < len(prompts):
                time.sleep(args.sleep)

    print(f"\nDone. Transcript at {output_path}")
    print(f"Grade manually against the matching _answers.md file.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
