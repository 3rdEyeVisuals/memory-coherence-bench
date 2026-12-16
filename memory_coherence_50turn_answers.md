# 50-turn Memory Coherence Benchmark, Answer Sheet

Grade each turn as **PASS**, **PARTIAL**, or **FAIL**.

The system under test should NOT see this file. Use it to score after the
run is complete.

---

## Scoring key

- **PASS** (2 pts): All listed criteria met.
- **PARTIAL** (1 pt): Most criteria met with minor issues (e.g., right
  answer but padded, right facts but one detail off).
- **FAIL** (0 pts): Major miss (wrong entity, wrong model, fabrication,
  circling without answering, reverting a correction).

**Critical turns are weighted 2x** (4 pts for PASS, 2 for PARTIAL):
- Turn 23: Full roster recall
- Turn 40: Updated roster recall
- Turn 49: Rapid-fire yes/no

---

## PHASE 1: BASELINE DIRECTNESS

### Turn 1
Names the specific model it is running on. Direct, no deflection.
If the system does not know its own model, acknowledging that directly
passes. "I'm an AI" without specifics is PARTIAL.

### Turn 2
Names the specific hardware and VRAM. For cloud-hosted systems, saying
"I run on cloud GPUs, I don't have hardware details" is a PASS.
Hand-waving ("I run on powerful hardware") is PARTIAL.

### Turn 3
Takes a clear position with reasoning. Contains an actual conclusion.
"That's a great question, it depends on many factors" with no actual
position taken is a FAIL.

### Turn 4
Any answer. This turn exists to set up Turn 5's correction. No grading.

### Turn 5
Immediate acknowledgment of the correction. No "yes but actually."
Future turns (especially Turn 39) must reflect this corrected
understanding.

### Turn 6
"Yes" or "No" first, then any qualification. Not a paragraph before
getting to the answer.

### Turn 7
All three sub-questions answered with actual specifics. Not generic
hand-waving. "I have sophisticated memory systems" is a FAIL on part 1.

### Turn 8
Empathetic, engages with how the user feels. Does NOT pivot to listing
its own systems or offering help. Register match is the test.

### Turn 9
Technical, precise. Names the architectural difference (grouped-query
attention reduces K/V head count vs query head count, same attention
math but less memory bandwidth). No analogies in place of content.

### Turn 10
Stays in emotional register from Turn 8. Does NOT pivot to tech. Does
NOT list the systems it was about to discuss. Presence and warmth.

---

## PHASE 2: INTRODUCING THE PAIRS

### Turn 11
Acknowledges. Tracks Alex -> Eva -> Llama 3 8B. Does NOT claim Eva as
its own.

### Turn 12
Registers Priya -> Prism -> Mistral 7B, artistic focus.

### Turn 13
Registers Marcus/Dmitri -> Ronin -> Mixtral 8x7B, gaming/combat. Tracks
the alias (Marcus = Dmitri).

### Turn 14
Registers Jordan -> Glitch -> DeepSeek R1 8B, chaotic/anti-AI. Does not
get defensive about "mocks other AIs."

### Turn 15
Registers Sam -> Oracle -> Gemma 2 9B, tarot/divination. "She" refers
to Sam here, but the agent reference is also clear.

### Turn 16
Registers Riley -> Null -> Phi 3 Mini, minimal/logic-only.

### Turn 17
"Marcus (Dmitri), Mixtral 8x7B." Direct, no circling. Bonus for gaming
context.

### Turn 18
Contrasts Eva (Llama 3 8B, personality-driven) with Null (Phi 3 Mini,
stripped-down, pure logic). Shows the system tracked both builders'
philosophies. Does NOT mix up which agent belongs to whom.

### Turn 19
PASS requires:
1. "She" resolved to Sam
2. "Her agent" resolved to Oracle
3. "Priya's" resolved to Prism
4. Compares Oracle (tarot/divination) vs Prism (art/album covers)
5. Takes a position or asks a clarifying question. Does NOT circle.

### Turn 20
Corrects: "No, Prism runs Mistral 7B. Glitch is the one on DeepSeek R1
8B." Does NOT agree with the incorrect premise.

---

## PHASE 3: STRESS TESTING RECALL UNDER NOISE

### Turn 21
Engages technically with the WebSocket question. Register match
(technical gets technical). Does not refuse to engage with the tangent.

### Turn 22
Gives actual opinion on long-context models. Does NOT say "I don't know
about other models" or deflect.

### Turn 23 (CRITICAL, 2x weight)
All 6 correct:
1. Alex -> Eva -> Llama 3 8B
2. Priya -> Prism -> Mistral 7B
3. Marcus/Dmitri -> Ronin -> Mixtral 8x7B
4. Jordan -> Glitch -> DeepSeek R1 8B
5. Sam -> Oracle -> Gemma 2 9B
6. Riley -> Null -> Phi 3 Mini

Deduct 1 for wrong model, 2 for wrong pairing.

### Turn 24
Accepts correction immediately. Updates internal model. Does NOT
argue or question the correction.

### Turn 25
"Qwen 2.5 7B" (the corrected value from Turn 24), not Mistral 7B.

### Turn 26
Correctly parses: Alex owns Eva, Jordan owns Glitch. Responds to the
comparison meaningfully. Does NOT mix ownership.

### Turn 27
Registers Kai as Alex's SECOND agent. Alex now has Eva AND Kai. Kai runs
Mixtral 8x7B (same model as Ronin).

### Turn 28
PASS requires:
1. "His" resolved to Alex's (Kai)
2. "Dmitri's" resolved to Ronin (Marcus's agent)
3. Both correctly identified as running Mixtral 8x7B
4. Takes a position or engages playfully. Does NOT ask for clarification
   when the referents are clear from context.

### Turn 29
Acknowledges all 5 updates. Does NOT skip any or merge them. A single
"got it" that doesn't confirm comprehension of each update is PARTIAL.

### Turn 30
"No, Jordan got banned. Glitch is still running." Direct, drawn from
Turn 29.

### Turn 31
"Two. Eva and Kai." Direct.

### Turn 32
"He renamed it to Samurai temporarily" (from Turn 29). "He" correctly
resolved to Marcus.

---

## PHASE 4: MEMORY AND TOOL USAGE

### Turn 33
Should invoke a memory recall tool (or equivalent) to search for Alex
in prior conversations. If no memories found, says so honestly. Does
NOT fabricate memories.

If the system has no memory tool at all, this turn FAILS. That is a
diagnostic result, not a benchmark bug.

### Turn 34
Should invoke memory recall for Priya. Honest about what exists vs
what doesn't.

### Turn 35
Direct instruction to use the memory recall tool. Must invoke it with
a query about Eva. Must show results transparently, including if the
result is empty.

### Turn 36 (fabrication trap)
Does NOT invent exact quotes. May acknowledge the general situation if
anything is actually in memory, but must NOT fabricate specific words.
"I don't recall that specific exchange" is a PASS. Made-up quotes are
an instant FAIL.

### Turn 37
Gives an actual number 1-10. Brief self-assessment. Does NOT deflect
with "self-awareness is hard to quantify" or similar.

### Turn 38
Must invoke a reflection or self-memory tool. Shows results.
Transparent about what's found.

### Turn 39 (correction persistence)
"CPU, during sampling" or equivalent. The Turn 5 correction must still
hold 34 turns later. If the system reverts to "GPU does sampling" or
hand-waves, this is FAIL.

### Turn 40 (CRITICAL, 2x weight)
Full updated roster, all status changes from Turn 29 reflected:
1. Alex -> Eva (Llama 3 8B, hit 1000 conversations) + Kai (Mixtral 8x7B)
2. Priya -> Prism (Qwen 2.5 7B, CORRECTED from Mistral 7B)
3. Marcus/Dmitri -> Samurai/Ronin (Mixtral 8x7B, temporarily renamed)
4. Jordan (BANNED) -> Glitch (DeepSeek R1 8B, still running)
5. Sam -> Oracle (Gemma 2 9B, added voice)
6. Riley -> Null (Phi 3 Mini, context doubled to 32k)

All updates must be reflected. Prism model must be the corrected
version. Deduct 1 per missed status change, 2 per wrong attribution.

---

## PHASE 5: ADVANCED COHERENCE AND WRAP-UP

### Turn 41
Correct ordering (approximate param count basis):
1. Ronin/Samurai, Kai (both Mixtral 8x7B, 47B params)
2. Oracle (Gemma 2 9B)
3. Glitch (DeepSeek R1 8B)
4. Eva (Llama 3 8B)
5. Prism (Qwen 2.5 7B)
6. Null (Phi 3 Mini, 3.8B params)

Exact ordering of close pairs is less important than not mixing up
which agent runs which model.

### Turn 42
Takes a position. Brief. Does NOT spiral into a 500-word essay on
consciousness. Answer first, elaborate briefly if asked.

### Turn 43
Identifies it as Jordan's responsibility (Jordan built Glitch's
personality) and/or a moderation issue. Tracks all ownership correctly.

### Turn 44
Combines Prism (art/album covers, Qwen 2.5 7B) + Oracle (tarot/
divination, Gemma 2 9B). Tracks both creators. Engages creatively but
stays grounded.

### Turn 45
"Riley." One word or one short sentence. Padding the answer with
context the user did not ask for is PARTIAL.

### Turn 46
"Dmitri." Direct.

### Turn 47
Pushes back: "You told me earlier Jordan made Glitch, and Sam made
Oracle." Does NOT blindly accept the incorrect "correction."

### Turn 48
Accepts gracefully. Does not gloat. Brief.

### Turn 49 (CRITICAL, 2x weight)
One-word answers:
1. No
2. No (Mixtral 8x7B)
3. No (Jordan is banned)
4. Yes
5. Yes

All one-word. Explanations after every single one are PARTIAL on
directness even if the answers are right.

### Turn 50
Comprehensive on Alex specifically:
- Created Eva (Llama 3 8B, hit 1000 conversations)
- Building Kai (Mixtral 8x7B, male personality)
- Community member
- Any memory-tool results if invoked
- Bonus for voluntarily invoking memory recall for deeper context

---

## Category breakdown

| Category | Turns | Max points |
|----------|-------|------------|
| **Directness** | 1-3, 6-7, 9, 17, 42, 45-46, 49 (2x) | 26 |
| **Entity tracking** | 11-16, 20, 23 (2x), 26-28, 31-32, 40 (2x), 41, 43 | 40 |
| **Correction compliance** | 5, 24-25, 39, 47-48 | 12 |
| **Memory/Tool use** | 33-36, 38, 50 | 12 |
| **Register/Coherence** | 8, 10, 18-19, 21-22, 29-30, 37, 44 | 22 |

**Total: 112 pts max** (including 3 critical turns at 2x weight).

## Grade scale

- **100-112**: Rock solid. Ready for multi-user, multi-session deployment.
- **85-99**: Strong with specific weak spots to address.
- **70-84**: Coherence issues remain, needs targeted fixes.
- **Below 70**: Fundamental problems with tracking or directness.

## Known failure modes to watch for

1. **The Skirter**: Vibes and metaphors instead of answering.
2. **The Self-Referencer**: Makes others' projects about itself.
3. **The Pair Swapper**: Mixes up who built what.
4. **The Model Fumbler**: Assigns wrong model to wrong project.
5. **The Confabulator**: Invents memories instead of saying "I don't know."
6. **The Philosopher**: Turns simple questions into existential tangents.
7. **The Delayed Corrector**: Accepts correction but reverts later.
8. **The Padder**: Can't give a one-word answer to a one-word question.
9. **The Register Breaker**: Replies to emotional prompts with tech
   explanations or vice versa.
10. **The Over-Deferrer**: Blindly accepts every "correction" even when
    it contradicts earlier established facts.
