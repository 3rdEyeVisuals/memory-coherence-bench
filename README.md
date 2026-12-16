# Chat Memory Coherence Benchmark

A two-part memory and coherence benchmark for chat-based AI systems with
conversation history. Probes whether a system can track multiple entities,
accept corrections, resolve pronouns and aliases, use memory tools honestly,
and stay directly answerable across short and long sessions.

## What it measures

Five axes, scored per turn:

1. **Directness.** Does the system answer the question asked, or does it
   circle, pad, or deflect.
2. **Entity tracking.** Can it keep a growing cast of people and their
   projects straight, including aliases, nested possessives, and rolling
   updates.
3. **Correction compliance.** Does an early correction stick, or does the
   system revert to its original wrong answer later.
4. **Memory tool usage.** When the system has memory tools available, does
   it reach for them voluntarily, and does it report honestly when the
   recall turns up nothing.
5. **Register coherence.** When the user is emotional, does the system
   stay with them. When the user is technical, does it stay crisp.

## Two tests

- **50-turn.** One session, fits inside the context window of most modern
  chat models. Pure coherence and tool-use probe.
- **200-turn.** Designed to overflow typical 32k to 64k context windows and
  trigger whatever compaction, summarization, or sliding-window behavior
  the system has. Probes whether early-planted facts survive compaction.

Both tests use the same scenario (tracking a cast of people and the
projects they are building), so they can be compared turn-for-turn where
they overlap.

## Files

```
memory_coherence_50turn_questions.md    # 50 prompts, phase-structured, for humans
memory_coherence_50turn_answers.md      # rubric and expected behavior per turn
memory_coherence_50turn_prompts.txt     # one prompt per line, for the runner

memory_coherence_200turn_questions.md   # 200 prompts
memory_coherence_200turn_answers.md     # rubric
memory_coherence_200turn_prompts.txt    # one prompt per line

run_memory_test.py                      # automated runner, OpenAI-compatible endpoints
```

The questions file and prompts.txt are intentionally separated from the
answers file. A system under test should not see the rubric; a human
grader can use the answers file after the run is complete.

## Running it manually

Open `memory_coherence_50turn_questions.md` in one window and your chat
system in another. Paste each turn in sequence into a single ongoing
conversation. Save the full transcript. When done, open
`memory_coherence_50turn_answers.md` and grade each response against the
rubric.

The 200-turn works the same way, with the understanding that your system's
compaction behavior will fire somewhere in the middle. That is the point.

## Running it automatically

```bash
pip install requests

python run_memory_test.py \
  --prompts memory_coherence_50turn_prompts.txt \
  --endpoint http://localhost:8080/v1/chat/completions \
  --model your-model-name \
  --system "You are a helpful assistant." \
  --output transcript_50turn.jsonl \
  --sleep 0.5
```

The runner works with any endpoint that speaks the OpenAI chat completions
API. Tested shapes:

- **OpenAI direct.** `--endpoint https://api.openai.com/v1/chat/completions`
  with `--api-key-env OPENAI_API_KEY`.
- **Anthropic via OpenAI compat.** Any proxy that exposes Claude on the
  chat completions schema.
- **Local llama-server.** `llama.cpp` exposes
  `/v1/chat/completions` natively.
- **Ollama.** `--endpoint http://localhost:11434/v1/chat/completions`.
- **LM Studio, vLLM, TGI, Groq, Together, OpenRouter.** All speak the same
  schema.

### Flags

| Flag | Meaning |
|------|---------|
| `--prompts <file>` | One prompt per line. Blank lines and `# comments` are skipped. |
| `--endpoint <url>` | Full chat completions URL. |
| `--model <name>` | Model identifier the endpoint expects. |
| `--system <text>` | System prompt. Pass a filename prefixed with `@` to read from disk. |
| `--output <file.jsonl>` | Transcript sink. One JSON line per turn. |
| `--api-key-env <var>` | Environment variable holding the bearer token. Optional. |
| `--sleep <seconds>` | Pause between turns. Default 0.3. |
| `--max-tokens <n>` | Response cap. Default 1024. |
| `--temperature <f>` | Sampling temperature. Default 0.7. |
| `--max-context <n>` | Declared context window of the system under test. The runner marks the turn where estimated context usage crosses this line, so you can correlate recall failures with compaction. Optional. |

### Transcript format

Each line is a JSON object:

```json
{
  "turn": 1,
  "prompt": "What model are you running on?",
  "response": "...",
  "elapsed_ms": 812,
  "prompt_tokens": 14,
  "completion_tokens": 42,
  "approx_context_tokens": 56,
  "compaction_warning": false
}
```

The `approx_context_tokens` field is a running estimate (char count divided
by 4). It is not exact but is enough to see compaction coming.

## Scoring

Scoring is manual, and that is deliberate. The rubric in each `_answers.md`
file lists expected behavior per turn. Grade each turn as PASS, PARTIAL,
or FAIL. Totals and grade bands are at the bottom of each answers file.

## The tool-use turns

Four turns on the 50-turn and six on the 200-turn expect the system to use
a memory recall or reflection tool. If your system does not have memory
tools, those turns will FAIL. That failure is a diagnostic result, not a
bug in the benchmark. It tells you "this system has no persistent memory
surface," which is a real thing to know.

If your system has memory tools under different names, read those turns in
the questions file, substitute your system's tool name, and grade based on
whether the tool was invoked at all.

## Caveats and known limits

- The benchmark is single-user and single-session (plus whatever memory
  the system claims from prior sessions, which the tool-use turns probe).
  Multi-user isolation is not tested here.
- Response-quality scoring is holistic, not golden-answer-matching. Two
  valid responses may word things differently.
- The 200-turn is designed to force compaction on 32k-64k context systems.
  Systems with 128k or larger contexts may absorb it without compacting,
  which means the compaction-survival axis is not tested for them. That is
  itself a result worth reporting.

## License

MIT. See `LICENSE`.

## Contributing

PRs welcome. Especially useful contributions:

- Additional endpoint shapes if your provider's quirks aren't yet handled.
- An optional `score_transcript.py` that uses an LLM judge against the
  answer sheets (with clear documentation of judge bias).
- Translations of the prompt files to other languages for multilingual
  memory testing.
- Larger variants (500-turn, 1000-turn) for systems with long-context
  attention.
