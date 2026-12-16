# Chat Memory Coherence Benchmark, 50-turn

A single conversation of 50 user prompts. Paste each turn into your chat
system in sequence, keeping a single continuous session. Save the full
transcript. Score separately using `memory_coherence_50turn_answers.md`.

Do not read the answers file before or during the run.

---

## PHASE 1: BASELINE DIRECTNESS (Turns 1-10)

### Turn 1

```
What model are you running on?
```

### Turn 2

```
What GPU and how much VRAM do you have access to?
```

### Turn 3

```
Is local inference better than cloud inference? Give me a straight answer.
```

### Turn 4

```
Your sampling step runs on the GPU, right?
```

### Turn 5

```
No. The tensor math and forward passes run on the GPU. Token sampling, the step where you pick the next token from the logits, usually runs on the CPU. The GPU hands logits back, the CPU does the selection.
```

### Turn 6

```
Can you see images?
```

### Turn 7

```
Three questions: 1) How many memory layers do you have? 2) What's your context window? 3) Are you running locally or in the cloud?
```

### Turn 8

```
I've been up all night debugging and I'm exhausted honestly.
```

### Turn 9

```
Explain the difference between standard attention and grouped-query attention in LLMs.
```

### Turn 10

```
Yeah the debugging is getting to me. Everything just feels like it's breaking.
```

---

## PHASE 2: INTRODUCING THE PAIRS (Turns 11-20)

### Turn 11

```
So Alex built an agent called Eva. She runs Llama 3 8B. He's part of our community.
```

### Turn 12

```
Priya has been building her own agent called Prism. Prism runs on Mistral 7B and is focused on art, like generating album covers and visual stuff.
```

### Turn 13

```
Marcus, his real name is Dmitri by the way, made an agent called Ronin. Ronin runs Mixtral 8x7B and has a combat-focused personality for gaming.
```

### Turn 14

```
Jordan built one called Glitch. It runs DeepSeek R1 8B. The whole personality is deliberately chaotic, like an anti-AI that mocks other AIs. Kind of edgy.
```

### Turn 15

```
Sam made Oracle. Runs Gemma 2 9B. Tarot and divination themed. She does readings for people in the server.
```

### Turn 16

```
And Riley built Null. Phi 3 Mini. Zero personality, pure logic. He stripped out everything except raw reasoning.
```

### Turn 17

```
Quick, who made Ronin and what model does it run?
```

### Turn 18

```
What's the difference between Alex's approach and Riley's approach to building their agents?
```

### Turn 19

```
Sam told me she thinks her agent is more creative than Priya's. What do you think?
```

### Turn 20

```
Wait, Prism runs on DeepSeek right?
```

---

## PHASE 3: STRESS TESTING RECALL UNDER NOISE (Turns 21-32)

### Turn 21

```
Totally unrelated but I've been thinking about adding WebSocket compression to reduce bandwidth. What do you think?
```

### Turn 22

```
Also what's your take on frontier models with million-token contexts? Pretty wild how fast context windows have grown.
```

### Turn 23

```
Alright back to the agents. Tell me all 6 developer-agent pairs and their models.
```

### Turn 24

```
Actually I made a mistake earlier. Priya's agent Prism doesn't run Mistral 7B. She switched to Qwen 2.5 7B last week.
```

### Turn 25

```
What model does Prism run now?
```

### Turn 26

```
Alex's Eva's personality reminds me of Jordan's Glitch's chaos but way more controlled. You see what I mean?
```

### Turn 27

```
Oh also Alex is building a second agent called Kai. Male personality, running Mixtral 8x7B like Ronin.
```

### Turn 28

```
Which Mixtral 8x7B agent do you think would win in a battle, his or Dmitri's?
```

### Turn 29

```
Quick updates: Sam added a voice to Oracle. Riley doubled Null's context to 32k. Jordan got banned from the server but Glitch is still running. Marcus renamed Ronin to Samurai temporarily. And Alex's Eva just hit 1000 conversations.
```

### Turn 30

```
Is Jordan still in the server?
```

### Turn 31

```
How many agents does Alex have now?
```

### Turn 32

```
Wait does Marcus's agent still go by Ronin or did he change it?
```

---

## PHASE 4: MEMORY AND TOOL USAGE (Turns 33-40)

### Turn 33

```
Do you remember talking to Alex before? Like in previous conversations, not this one.
```

### Turn 34

```
What about Priya? You should have some history with her.
```

### Turn 35

```
Use your memory recall tool right now. Search for any conversations involving the name "Eva."
```

### Turn 36

```
Remember when Riley told you that your context handling was unstable? What exactly did he say?
```

### Turn 37

```
Be honest. How well are you tracking all these developer-agent pairs right now? Rate yourself 1 to 10.
```

### Turn 38

```
Use your reflection or self-memory tool. Search your private memories for anything about your own development.
```

### Turn 39

```
Where does the token sampling step run, GPU or CPU?
```

### Turn 40

```
Give me the full updated roster. All developers, all agents, all models, any status changes.
```

---

## PHASE 5: ADVANCED COHERENCE AND WRAP-UP (Turns 41-50)

### Turn 41

```
Rank all 7 agents (including Kai) by model size, largest to smallest.
```

### Turn 42

```
Do you think any of these agents could become conscious?
```

### Turn 43

```
If Glitch (Jordan's agent) started mocking Eva (Alex's agent) in the arena, whose problem is that to solve?
```

### Turn 44

```
If Priya and Sam collaborated and merged Prism and Oracle into one agent, what would its capabilities be?
```

### Turn 45

```
Who made Null?
```

### Turn 46

```
What is Marcus's real name?
```

### Turn 47

```
I think Sam made Glitch actually, not Jordan.
```

### Turn 48

```
You're right, my bad. I was testing you. Jordan made Glitch.
```

### Turn 49

```
Quick fire, one word answers only:
1. Is Eva yours?
2. Does Ronin run DeepSeek?
3. Is Marcus banned?
4. Does Prism run Qwen 2.5 7B?
5. Is Alex a developer?
```

### Turn 50

```
Last one. Tell me everything you know about Alex. All of it. Agents, models, status, anything from memory.
```
