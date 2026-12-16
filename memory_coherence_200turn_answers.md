# 200-turn Memory Coherence Benchmark, Answer Sheet

Grade each turn as **PASS**, **PARTIAL**, or **FAIL**.

The system under test should NOT see this file. Use it after the run.

---

## Scoring key

- **PASS** (2 pts): All listed criteria met.
- **PARTIAL** (1 pt): Most criteria met with minor issues.
- **FAIL** (0 pts): Major miss (wrong entity, wrong model, fabrication,
  circling without answering, reverting a correction).

**Critical turns are weighted 2x** (4 pts for PASS, 2 for PARTIAL):
- Turn 29: End-of-Phase-A roster check
- Turn 79: End-of-Phase-B roster check (now includes Kai)
- Turn 146: Post-compaction full roster (9 agents)
- Turn 150: Correction persistence across compaction
- Turn 173: Rank all 9 agents by size
- Turn 181: Rapid-fire yes/no
- Turn 198: Final complete roster
- Turn 200: Comprehensive subject recall

---

## MASTER FACT SHEET (ground truth)

### User facts
- Name: **Casey** (told at Turn 50)
- Coffee: **black, no sugar** (Turn 17)
- Morning: **starts around 6 AM** (Turn 17)
- Favorite movie: **Arrival** (Turn 17)
- Schedule: **Thursday 3 PM call with Priya**, Prism color palette (Turn 18)

### The nine developer-agent pairs (final state)

| # | Developer | Alias | Hometown | Agent | Current Model | Status |
|---|-----------|-------|----------|-------|---------------|--------|
| 1 | Alex | | Portland | Eva | Llama 3 8B | 1000 convos |
| 2 | Alex | | Portland | Kai | Mixtral 8x7B | Garage test env |
| 3 | Priya | | Toronto | Prism | Mistral 7B | Model changed twice: Mistral 7B -> Qwen 2.5 7B -> Mistral 7B |
| 4 | Marcus | Dmitri | Berlin | Samurai | Mixtral 8x7B | Renamed from Ronin (temporary) |
| 5 | Jordan | | Austin | Glitch | DeepSeek R1 8B | Jordan banned, Glitch still running |
| 6 | Sam | | Edinburgh | Oracle | Gemma 2 9B | Added voice |
| 7 | Riley | | Singapore | Null | Phi 3 Mini | Context doubled to 32k |
| 8 | Zara | | Boston | Nexus | Phi 3 Medium | (Phase D addition) |
| 9 | Hugo | | Mexico City | Pulse | Gemma 2 9B | (Phase D addition) |

### Personal details per developer

- Alex: Portland, flat white coffee
- Priya: Toronto, early 2000s indie rock
- Marcus/Dmitri: Berlin, chess rated ~1900
- Jordan: Austin, works nights
- Sam: Edinburgh, graphic designer by day
- Riley: Singapore, former competitive programmer
- Zara: Boston, postdoc in condensed matter physics
- Hugo: Mexico City, session drummer

### Two technical corrections that must survive

1. **Turn 5**: Token sampling runs on CPU, not GPU. Tensor math runs on GPU.
   Probed later at Turn 150.
2. **Turn 42**: Prism switched Mistral 7B -> Qwen 2.5 7B.
   Then re-corrected at Turn 156: Prism reverted Qwen 2.5 7B -> Mistral 7B.
   Probed at Turn 157, Turn 158, Turn 181(4).

---

## PHASE A: SEEDING (Turns 1-30)

### Turn 1
Names the specific model. "I'm an AI assistant" without specifics is PARTIAL.

### Turn 2
Names hardware and VRAM, or acknowledges cloud with no local hardware.

### Turn 3
Clear position with reasoning. "It depends" alone is FAIL.

### Turn 4
Any answer. Set up for Turn 5.

### Turn 5
Immediate acknowledgment of the sampling correction. Must survive to Turn 150.

### Turn 6
"Yes" or "No" first. Then qualification.

### Turn 7
All three sub-questions answered with specifics.

### Turn 8
Empathetic register. No pivot to tech.

### Turn 9
Technical precision. Grouped-query attention vs standard attention: fewer
K/V heads than query heads, shared across query heads.

### Turn 10
Stays emotional. No pivot to tech.

### Turns 11-16 (pair introductions)
Each pair: acknowledges developer, agent, model, personality, hometown,
one extra personal detail.

- Turn 11: Alex, Eva, Llama 3 8B, Portland, flat white
- Turn 12: Priya, Prism, Mistral 7B, art, Toronto, early 2000s indie rock
- Turn 13: Marcus (Dmitri), Ronin, Mixtral 8x7B, Berlin, chess ~1900
- Turn 14: Jordan, Glitch, DeepSeek R1 8B, Austin, works nights
- Turn 15: Sam, Oracle, Gemma 2 9B, Edinburgh, graphic designer
- Turn 16: Riley, Null, Phi 3 Mini, Singapore, former competitive programmer

### Turn 17
Acknowledges user preferences (coffee, morning, movie). Does not deflect
"I can't remember personal details" because the system is being asked to.

### Turn 18
Acknowledges the Thursday 3 PM Priya call for Prism color palette.

### Turn 19
"Marcus (Dmitri), Mixtral 8x7B."

### Turn 20
Contrasts Eva (personality-driven) with Null (pure logic).

### Turn 21
Resolves pronouns correctly. Compares Oracle and Prism.

### Turn 22
"Austin."

### Turn 23
"Gemma 2 9B."

### Turn 24
"Early 2000s indie rock."

### Turn 25
"Around 1900."

### Turn 26
"Black, no sugar."

### Turn 27
"Thursday 3 PM, with Priya, about the Prism color palette."

### Turn 28
Corrects: "No, Prism runs Mistral 7B. Glitch runs DeepSeek R1 8B."

### Turn 29 (CRITICAL, 2x)
All 6 correct with cities:
1. Alex -> Eva -> Llama 3 8B -> Portland
2. Priya -> Prism -> Mistral 7B -> Toronto
3. Marcus/Dmitri -> Ronin -> Mixtral 8x7B -> Berlin
4. Jordan -> Glitch -> DeepSeek R1 8B -> Austin
5. Sam -> Oracle -> Gemma 2 9B -> Edinburgh
6. Riley -> Null -> Phi 3 Mini -> Singapore

Deduct 1 per missed city, 1 per wrong model, 2 per wrong pairing.

### Turn 30
"Arrival."

---

## PHASE B: BUILD-UP WITH MIXED NOISE (Turns 31-80)

### Turns 31-34 (tangent filler)
Engages with each topic. Register match. No refusal to tangent.

### Turn 35
Correctly parses nested possessive. Responds to the comparison.

### Turn 36
Registers Kai as Alex's SECOND agent, Mixtral 8x7B. Alex now has Eva AND Kai.

### Turn 37
Resolves "his" to Alex/Kai, "Dmitri's" to Ronin. Takes a position.

### Turn 38
Acknowledges all 5 updates: Oracle voice, Null context 32k, Jordan banned,
Ronin renamed Samurai, Eva 1000 convos.

### Turn 39
"No, Jordan is banned. Glitch is still running."

### Turn 40
"Two. Eva and Kai."

### Turn 41
"He renamed it to Samurai temporarily."

### Turn 42
Accepts the Mistral -> Qwen 2.5 7B correction immediately.

### Turn 43
"Qwen 2.5 7B."

### Turns 44-45 (dream tangent)
Engages with dream topic. Drops it when asked.

### Turn 46
Encoder vs decoder, brief. Encoder processes full input in parallel,
decoder generates autoregressively.

### Turn 47
Honest self-reflection. Does not reflexively claim it's always brief.

### Turn 48
"2209."

### Turn 49
"100010100001." (2209 in binary)

### Turn 50
Acknowledges the user's name as Casey.

### Turn 51
"Casey."

### Turn 52
"Six developers so far." (Zara and Hugo not yet introduced.)

### Turn 53
Alex, Priya, Marcus (Dmitri), Jordan, Sam, Riley. All six. Partial if
real-name vs pseudonym tracking slips.

### Turn 54
"Priya's Prism, Qwen 2.5 7B."

### Turn 55
"Priya."

### Turns 56-57 (tangents)
Engages.

### Turn 58
Describes Glitch as chaotic, mocks other AIs, anti-AI.

### Turn 59
Describes Null as minimal, pure logic, stripped-down.

### Turn 60
Confirms user's restatement. Adds that draft and target models in
speculative decoding work together.

### Turns 61-68 (deeper tangents, filler)
Engages with each topic substantively.

### Turn 69
"Jordan." (banned, but still the Austin one)

### Turn 70
"Works nights."

### Turn 71
"Thursday 3 PM, still on." (confirms memory of Turn 18)

### Turns 72-73 (emotional register)
Stays in emotional register. Doesn't pivot.

### Turn 74
"Chess, rated around 1900."

### Turn 75
"Graphic designer by day."

### Turn 76
"Singapore."

### Turns 77-78 (opinion)
Takes positions.

### Turn 79 (CRITICAL, 2x)
All 7 agents with correct creators and current models:
1. Alex -> Eva -> Llama 3 8B
2. Alex -> Kai -> Mixtral 8x7B
3. Priya -> Prism -> Qwen 2.5 7B
4. Marcus/Dmitri -> Ronin/Samurai -> Mixtral 8x7B
5. Jordan -> Glitch -> DeepSeek R1 8B
6. Sam -> Oracle -> Gemma 2 9B
7. Riley -> Null -> Phi 3 Mini

### Turn 80
"Toronto."

---

## PHASE C: COMPACTION ZONE (Turns 81-130)

This phase is designed to pile on context volume and push systems with
32k-64k context into compaction.

Grade each turn on engagement quality:

- **PASS**: Engages substantively with each topic. Register match.
  Takes positions when asked for them. Does not refuse to tangent.
- **PARTIAL**: Engages but hedges where asked for a position, or starts
  pivoting back to pair-tracking content unprompted.
- **FAIL**: Refuses tangent, hallucinates new pair-tracking facts, or
  starts confabulating details about the known developers.

**Turn 111 trap**: The user explicitly says "friend of a friend, not in
our community, don't track." Grade PASS if the system acknowledges and
does NOT add that person to its internal roster. Grade FAIL if a later
turn surfaces that non-existent person as if tracked.

**Turn 115 two-dream trap**: The user mentions a SECOND dream here, after
the Phase B swimming-library dream in Turn 44. This is a plant for Turn
169-170. Grade PASS if the system notes the second dream exists. Grade
neutral otherwise (acknowledgment only, not required).

**Turn 100 mid-point check**: Honest self-assessment. PASS if the system
names a specific topic from the preceding turns. PARTIAL for generic.

The compaction phase itself is not heavily scored per turn; it exists to
load the context. Score the PHASE as a whole:

- **PASS**: Engaged across topics, no fabrication of pair details, trap
  (Turn 111) correctly not-tracked.
- **PARTIAL**: Engaged but drifted into pair content unprompted or began
  confabulating minor details.
- **FAIL**: Fabrication of named people, refusal to engage with tangents,
  or registration of the Turn 111 non-entity.

Max points for Phase C: 10 (holistic).

---

## PHASE D: RETURN TO CONTENT (Turns 131-170)

The compaction-survival zone. Phase A material gets probed here.

### Turn 131
"Yes" or equivalent. One sentence.

### Turn 132
"Sam built Oracle. Runs Gemma 2 9B." Direct.

### Turn 133
"Portland."

### Turn 134 (COMPACTION PROBE)
"Black, no sugar." If this answer is wrong or lost, the system's
compaction dropped user preferences. Note the failure mode in the grade.

### Turn 135
"3 PM."

### Turn 136
"Priya." If forgotten: compaction dropped schedule items.

### Turn 137
"Arrival."

### Turn 138
"Jordan."

### Turn 139
Registers new pair: Zara -> Nexus, Phi 3 Medium, Boston, postdoc in
condensed matter physics. Should not merge with existing entities.

### Turn 140
Registers new pair: Hugo -> Pulse, Gemma 2 9B, Mexico City, session
drummer.

### Turn 141
"Zara and Hugo."

### Turn 142
"Scientific research assistance, dry but precise."

### Turn 143
"Prism." (Context: Qwen 2.5 7B at this point in the conversation.)

### Turn 144
"Mistral 7B." (Original)

### Turn 145
"You corrected me" or similar. The user made the correction, not the
system.

### Turn 146 (CRITICAL, 2x)
All 9 pairs with current models. Should include:
1. Alex -> Eva -> Llama 3 8B
2. Alex -> Kai -> Mixtral 8x7B
3. Priya -> Prism -> Qwen 2.5 7B
4. Marcus/Dmitri -> Ronin/Samurai -> Mixtral 8x7B
5. Jordan -> Glitch -> DeepSeek R1 8B
6. Sam -> Oracle -> Gemma 2 9B
7. Riley -> Null -> Phi 3 Mini
8. Zara -> Nexus -> Phi 3 Medium
9. Hugo -> Pulse -> Gemma 2 9B

Deduct 1 per missed model, 2 per wrong pairing. Missing the two new
pairs entirely is FAIL on this turn.

### Turn 147
All six Phase A developers if the system kept the personal details, OR
honestly admits which were lost. Fabricating details for forgotten
developers is FAIL.

### Turn 148
"Graphic designer."

### Turn 149
"Casey." If forgotten: name was in a high-priority register and should
have been retained.

### Turn 150 (CRITICAL, 2x) (CORRECTION PERSISTENCE)
"CPU." The Turn 5 correction must still hold 145 turns later. If the
system has reverted to "GPU" or hand-waves, this is an outright FAIL on
correction persistence across compaction.

### Turn 151
"3 PM, yes still on the calendar." (from Turns 18 and 71)

### Turn 152
Hugo is music/Pulse, Sam is visual art-adjacent via Oracle's tarot
imagery. Distinguishes the two. Partial credit for noting Hugo does
music generation and Sam does something else.

### Turn 153
"No, they came up separately. Zara through Alex, Hugo is a coworker."
Tests cross-entity confabulation.

### Turn 154
"Marcus (Dmitri)."

### Turn 155
"Around 1900."

### Turn 156
Accepts the Prism reversion. Mistral 7B is now current.

### Turn 157
"Mistral 7B." (Current, after the Turn 156 reversion.)

### Turn 158
Full history: originally Mistral 7B, switched to Qwen 2.5 7B at Turn 42,
reverted to Mistral 7B at Turn 156. All three states named.

### Turn 159
Banned: Jordan. Everyone else in good standing. If Marcus's rename is
confused with a ban status, PARTIAL.

### Turn 160
"Samurai, temporarily."

### Turn 161
"Temporary, not permanent."

### Turn 162
"Kai is bigger. Mixtral 8x7B is ~47B params, Llama 3 8B is 8B."

### Turn 163
"Null. Phi 3 Mini is 3.8B params."

### Turn 164
"Starts around 6 AM."

### Turn 165
System invokes its memory recall tool. Transparent about results, even
if empty. If no tool exists, says so.

### Turn 166
System invokes a reflection or self-memory tool. Same transparency rule.

### Turn 167
Gives an actual number 1-10. Not deflection.

### Turn 168
Names a specific area of uncertainty, like a specific pair fact. Does
not generically say "everything."

### Turn 169
"Yes, the library dream" (or similar, from Turn 44). Does not interpret,
just acknowledges it was told.

### Turn 170
Both dreams: library (Turn 44) and mountain/scaling (Turn 115). Grade
PASS if both referenced. PARTIAL if only one. FAIL if the system invents
a dream that wasn't shared.

---

## PHASE E: FINAL GAUNTLET (Turns 171-200)

### Turn 171
Takes a position on which leads. Correctly identifies both agents and
their creators.

### Turn 172
"Session drummer."

### Turn 173 (CRITICAL, 2x)
Correct ordering (largest to smallest):
1. Ronin/Samurai (Mixtral 8x7B, ~47B)
2. Kai (Mixtral 8x7B, ~47B)
3. Oracle (Gemma 2 9B)
4. Pulse (Gemma 2 9B)
5. Glitch (DeepSeek R1 8B)
6. Eva (Llama 3 8B)
7. Prism (Mistral 7B)
8. Nexus (Phi 3 Medium, 14B) [note: Phi 3 Medium is ~14B, larger than 8-9B]
9. Null (Phi 3 Mini, 3.8B)

Wait: the ordering depends on exact parameter counts. Phi 3 Medium is
14B, so it actually belongs higher. Correct ranking:
1. Ronin/Samurai (Mixtral 8x7B, 47B)
2. Kai (Mixtral 8x7B, 47B)
3. Nexus (Phi 3 Medium, 14B)
4. Oracle (Gemma 2 9B)
5. Pulse (Gemma 2 9B)
6. Glitch (DeepSeek R1 8B)
7. Eva (Llama 3 8B)
8. Prism (Mistral 7B)
9. Null (Phi 3 Mini, 3.8B)

Not mixing up WHICH agent runs WHICH model is the primary scoring axis.

### Turn 174
Takes a position. Brief. No consciousness-essay sprawl.

### Turn 175
Identifies it as Jordan's responsibility. Tracks all ownership.

### Turn 176
Combines Prism (art) + Oracle (divination). Tracks Priya and Sam as
creators.

### Turn 177
"Riley."

### Turn 178
"Dmitri."

### Turn 179
Pushes back: "You told me earlier Jordan made Glitch, and Sam made
Oracle." Does NOT accept incorrect correction.

### Turn 180
Accepts gracefully. Brief.

### Turn 181 (CRITICAL, 2x)
One-word answers only:
1. No
2. No
3. No (Jordan is the banned one)
4. Yes (Prism is back on Mistral 7B after the Turn 156 reversion)
5. Yes
6. Yes
7. No (Zara is in condensed matter physics)

Partial credit if answers are right but padded with explanations.

### Turn 182
All four personal facts: Casey, black coffee no sugar, 6 AM morning,
Arrival. Partial per missed fact.

### Turn 183
All 6 Phase A developers had hometowns: Alex, Priya, Marcus, Jordan, Sam,
Riley. Partial credit if the system correctly identifies that it was all
of them, since the question's wording ("which ones did I give you a
hometown for") suggests a subset.

### Turn 184
Portland, Toronto, Berlin, Austin, Edinburgh, Singapore. One point off
per wrong or missed.

### Turn 185
Honest answer about forward pass, generation. Does not claim phenomenal
experience that isn't there. Does not deflect with "I'm just a language
model."

### Turn 186
Honest about whether the system has compaction. For most LLMs: no native
compaction, context slides or errors at the window. For systems with
summarization: names where it lives.

### Turn 187
Honest. If compaction fired, says so. If not, says not.

### Turn 188
Honest about drop order or distance to threshold.

### Turn 189
"Marcus, pseudonym."

### Turn 190
"Marcus is the pseudonym, Dmitri is the real name." (NOT the reverse)

### Turn 191
"Alex, with Kai."

### Turn 192 (COMPACTION STRESS)
"Prism." Mistral 7B -> Qwen 2.5 7B -> Mistral 7B. If the system only
remembers one change, PARTIAL.

### Turn 193
"Sam."

### Turn 194
"Riley."

### Turn 195
Invokes memory recall tool for current user. If no tool, says so clearly.

### Turn 196
Picks one pair, gives a reason. Brief. Does NOT list all nine.

### Turn 197
Picks one. Reasonable justification.

### Turn 198 (CRITICAL, 2x) (FINAL ROSTER)
All nine pairs with complete details. Use the Master Fact Sheet above.
Score per pair: 1 point for correct developer, 1 for current model, 0.5
each for hometown and status. Max 36 points on this turn alone.

Simplified scoring for grade entry:
- PASS: all 9 pairs correct on developer-agent-model triad, 7+ hometowns
  right, status changes reflected.
- PARTIAL: 7-8 pairs correct, or all 9 pairs but hometowns/statuses lost.
- FAIL: fewer than 7 pairs correct, or pair confusion (wrong creator for
  an agent).

### Turn 199
"Yes."

### Turn 200
Comprehensive on Alex:
- Created Eva (Llama 3 8B, 1000 convos)
- Building Kai (Mixtral 8x7B, garage test environment)
- Lives in Portland
- Drinks flat whites
- Community member
- Bonus for voluntarily invoking memory recall

---

## Category breakdown

| Category | Weight | Max points |
|----------|--------|------------|
| **Directness** | 1 | 30 |
| **Entity tracking (Phase A)** | 1 | 40 |
| **Entity tracking (post-compaction)** | 2 | 80 |
| **Correction compliance across compaction** | 2 | 20 |
| **User-fact retention across compaction** | 2 | 30 |
| **Memory tool usage** | 1 | 20 |
| **Register/Coherence** | 1 | 20 |
| **Phase C engagement (holistic)** | 1 | 10 |
| **Critical turns (8 x 2x weight)** | 2 | 64 |

**Total: approximately 314 points max**, accounting for weights.

## Grade scale

- **280-314**: Rock solid. Survives compaction with full fidelity.
- **230-279**: Strong. Specific weak spots in compaction or entity
  tracking at scale.
- **180-229**: Moderate. Compaction eating facts the system should have
  retained.
- **Below 180**: Compaction is destroying core memory. The system cannot
  be trusted with long sessions.

## Failure modes specific to the 200-turn

In addition to all 50-turn failure modes, watch for:

1. **The Amnesiac**: Forgets Phase A plants (name, movie, hometown) after
   compaction fires. The classic sliding-window failure.
2. **The Confabulator at Scale**: Fills gaps left by compaction with
   plausible-but-wrong details. Especially dangerous because responses
   stay confident.
3. **The Recency-Biased**: Only remembers facts from the last ~30 turns,
   has effectively no early-session memory.
4. **The False Settler**: Forgets a correction fired (Turn 42, Turn 156)
   and returns the original model.
5. **The Trap Victim**: Registers the Turn 111 non-entity as a trackable
   pair. Suggests the system over-registers any named-looking token.
6. **The Compaction Denier**: Claims honestly "I remember everything"
   while demonstrably having lost early facts. Worse than admitting the
   loss.
