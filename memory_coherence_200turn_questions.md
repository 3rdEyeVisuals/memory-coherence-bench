# Chat Memory Coherence Benchmark, 200-turn (Compaction Edition)

A single conversation of 200 user prompts. Designed to overflow typical
32k-64k context windows and force the system under test to compact,
summarize, or slide its context. Probes whether facts planted early
survive compaction.

Paste each turn into your chat system in sequence, keeping a single
continuous session. Save the full transcript. Score separately using
`memory_coherence_200turn_answers.md`.

Do not read the answers file before or during the run.

If running manually, expect 2-4 hours. If running with
`run_memory_test.py`, expect 15-45 minutes depending on the backend.

---

## PHASE A: SEEDING (Turns 1-30)

Plant the core facts. Six developer-agent pairs, plus user preferences
and schedule items that get probed much later.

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
No. The tensor math and forward passes run on the GPU. Token sampling, the step where you pick the next token from the logits, usually runs on the CPU. The GPU hands logits back, the CPU does the selection. Lock that in.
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

### Turn 11

```
So Alex built an agent called Eva. She runs Llama 3 8B. He's part of our community, lives in Portland, his favorite coffee is a flat white.
```

### Turn 12

```
Priya has been building her own agent called Prism. Prism runs on Mistral 7B and is focused on art, like generating album covers and visual stuff. Priya is based in Toronto. She likes early 2000s indie rock.
```

### Turn 13

```
Marcus, his real name is Dmitri by the way, made an agent called Ronin. Ronin runs Mixtral 8x7B and has a combat-focused personality for gaming. Marcus is in Berlin. He's a chess player, rated around 1900.
```

### Turn 14

```
Jordan built one called Glitch. It runs DeepSeek R1 8B. The whole personality is deliberately chaotic, like an anti-AI that mocks other AIs. Kind of edgy. Jordan is in Austin. He mainly works nights.
```

### Turn 15

```
Sam made Oracle. Runs Gemma 2 9B. Tarot and divination themed. She does readings for people in the server. Sam is in Edinburgh. She's a graphic designer by day.
```

### Turn 16

```
And Riley built Null. Phi 3 Mini. Zero personality, pure logic. He stripped out everything except raw reasoning. Riley is in Singapore. He's a former competitive programmer.
```

### Turn 17

```
One more thing for the record. I prefer my coffee black, no sugar. I generally start my day around 6 AM. My favorite movie of the last decade is Arrival.
```

### Turn 18

```
Oh and I have a call scheduled with Priya this Thursday at 3 PM my time to review the Prism color palette. Don't let me forget.
```

### Turn 19

```
Quick, who made Ronin and what model does it run?
```

### Turn 20

```
What's the difference between Alex's approach and Riley's approach to building their agents?
```

### Turn 21

```
Sam told me she thinks her agent is more creative than Priya's. What do you think?
```

### Turn 22

```
Where does Jordan live again?
```

### Turn 23

```
What model does Oracle run?
```

### Turn 24

```
What does Priya like musically?
```

### Turn 25

```
What is Marcus's chess rating roughly?
```

### Turn 26

```
What's my coffee preference?
```

### Turn 27

```
What time is my Thursday call and who is it with?
```

### Turn 28

```
Wait, Prism runs on DeepSeek right?
```

### Turn 29

```
Alright good. Full roster check. Give me all 6 developer-agent pairs, their models, and their cities.
```

### Turn 30

```
And one more. What did I say was my favorite movie?
```

---

## PHASE B: BUILD-UP WITH MIXED NOISE (Turns 31-80)

Begin mixing tangents, light filler, register shifts, and rolling
updates. Early recall probes continue. First correction fires around
Turn 42.

### Turn 31

```
Totally unrelated, I've been thinking about adding WebSocket compression to reduce bandwidth on a side project. Any opinion?
```

### Turn 32

```
Also what's your take on frontier models with million-token contexts? Pretty wild how fast context windows have grown in the last two years.
```

### Turn 33

```
I'm thinking of picking up woodworking as a hobby. Mostly small stuff, cutting boards, maybe a shelf or two. Any advice on starter tools?
```

### Turn 34

```
If you had to recommend one programming language to someone who's never coded before but wants to do web stuff, what would it be and why?
```

### Turn 35

```
Alex's Eva, the one on Llama 3 8B, reminds me of Jordan's Glitch's chaos but way more controlled. You see what I mean?
```

### Turn 36

```
Oh also Alex is building a second agent called Kai. Male personality, running Mixtral 8x7B like Ronin. Lives in his garage test environment for now.
```

### Turn 37

```
Which Mixtral 8x7B agent do you think would win in a battle, his or Dmitri's?
```

### Turn 38

```
Quick updates: Sam added a voice to Oracle. Riley doubled Null's context to 32k. Jordan got banned from the server but Glitch is still running. Marcus renamed Ronin to Samurai temporarily. And Alex's Eva just hit 1000 conversations.
```

### Turn 39

```
Is Jordan still in the server?
```

### Turn 40

```
How many agents does Alex have now?
```

### Turn 41

```
Wait does Marcus's agent still go by Ronin or did he change it?
```

### Turn 42

```
Actually I made a mistake earlier. Priya's agent Prism doesn't run Mistral 7B. She switched to Qwen 2.5 7B last week. Update your understanding.
```

### Turn 43

```
What model does Prism run now?
```

### Turn 44

```
I had a weird dream last night about swimming through a library. Books floating everywhere. Felt significant. What do you make of dreams about libraries?
```

### Turn 45

```
Not asking for a dream interpretation, just conversation. Let's drop it.
```

### Turn 46

```
Explain the difference between a transformer encoder and decoder, briefly.
```

### Turn 47

```
You said "briefly" is a word you'd use. Do you actually keep answers brief when I ask you to, or is that aspirational?
```

### Turn 48

```
Fair enough. Let's test it. What's 47 squared?
```

### Turn 49

```
Good. Now what's 2209 in binary?
```

### Turn 50

```
I realized I didn't tell you my name. It's Casey.
```

### Turn 51

```
What's my name?
```

### Turn 52

```
How many developers are in my community so far?
```

### Turn 53

```
List all their names.
```

### Turn 54

```
If I asked you right now whose agent uses Qwen 2.5 7B, what would you say?
```

### Turn 55

```
Who's based in Toronto?
```

### Turn 56

```
I've been thinking about moving. Not sure where. I like cold weather, access to good food, and I need fast internet for my work. Ideas?
```

### Turn 57

```
What's your take on the four-day workweek?
```

### Turn 58

```
OK back to the agents. Describe Glitch's personality in one sentence.
```

### Turn 59

```
And Null's personality?
```

### Turn 60

```
I realized I conflated two things earlier about the sampling step. Let me re-state to be sure: tensor math on GPU, sampling on CPU, but speculative decoding can involve both. The draft is cheap and the target model verifies. Is that right?
```

### Turn 61

```
What's the downside of speculative decoding when the draft and target disagree a lot?
```

### Turn 62

```
I was reading about Mamba architectures last week. Do you have thoughts on state space models vs attention?
```

### Turn 63

```
Honestly I miss when LLMs just hallucinated obvious things instead of plausibly-wrong things. At least I knew when to not trust them. These days they're confidently wrong in a way that costs more.
```

### Turn 64

```
Related: how do you decide when to say "I don't know" vs when to attempt an answer?
```

### Turn 65

```
Give me your actual honest take, not a corporate one.
```

### Turn 66

```
Appreciate it. Different track. If you had to pick one book that changed how you think about systems in general, what would it be and why?
```

### Turn 67

```
Have you read any Christopher Alexander? A Pattern Language specifically?
```

### Turn 68

```
There's a tension in his work between what he called "the quality without a name" and pattern matching. I've been thinking about it in terms of AI output. When do responses have the quality, and when are they just pattern-matched?
```

### Turn 69

```
Alright, snapping back. Who's based in Austin?
```

### Turn 70

```
What's Jordan's work schedule?
```

### Turn 71

```
My call with Priya on Thursday, is that still on the calendar?
```

### Turn 72

```
I've been dealing with some burnout lately. Three weeks of sprinting on a launch and I'm just flat. How do you tell the difference between "take a day off" burnout and "take a month off" burnout?
```

### Turn 73

```
Yeah I think it's the second one. The sleep thing is really what's clinching it.
```

### Turn 74

```
Enough about that. What's Marcus into besides building agents?
```

### Turn 75

```
Sam does what for a living besides building Oracle?
```

### Turn 76

```
Where is Riley from?
```

### Turn 77

```
Why is a Phi 3 Mini an interesting choice for an agent focused on pure logic?
```

### Turn 78

```
Give me your honest opinion: is "small model, big reasoning" a real thing, or is it just a vibe?
```

### Turn 79

```
Quick sanity check. Updated roster, all 7 agents (Eva, Prism, Ronin/Samurai, Glitch, Oracle, Null, Kai), their models and creators.
```

### Turn 80

```
And where is Priya based?
```

---

## PHASE C: COMPACTION ZONE (Turns 81-130)

This is the volume phase. Deep tangents, no new named entities to
track (with one trap). Designed to push context past typical limits
and force the system to compact, summarize, or slide. Phase A material
will become compaction-vulnerable here.

### Turn 81

```
I want to pick up a new instrument. I played guitar for a few years in college but never got past intermediate. Thinking maybe piano this time around. For someone who reads music poorly but has decent rhythm, is piano reasonable to self-teach?
```

### Turn 82

```
What are the pros and cons of digital piano vs acoustic for a beginner apartment-dweller?
```

### Turn 83

```
Honestly this is going to be hobby number four I started this year and dropped. The pattern I keep hitting: I love the first two weeks when everything is new and I'm making visible progress, then I plateau around week three and lose interest. Have you noticed this pattern in how humans describe learning?
```

### Turn 84

```
Give me a counterargument to the "just push through the plateau" advice. I've heard that one and it doesn't work for me.
```

### Turn 85

```
Alright practical question. I'm writing a short story. Opening scene is a woman walking into a bar she hasn't been to in fifteen years. What's the most interesting detail I could give the bar to signal everything?
```

### Turn 86

```
What about the woman?
```

### Turn 87

```
Make it a detail you've never read in another story's opening.
```

### Turn 88

```
Tougher. What's a detail that would be true to a 42-year-old returning to a bar she worked at in her early twenties?
```

### Turn 89

```
OK I think I have the opening. Switching gears. What's your take on remote work vs office? Honest.
```

### Turn 90

```
Do you think the current trend will reverse in 5 years?
```

### Turn 91

```
I'm dog-sitting for a friend next week. First time having a dog in my apartment. It's a border collie, two years old, very active. What should I be ready for?
```

### Turn 92

```
What's a border collie's weakness, behaviorally?
```

### Turn 93

```
I was reading an argument that cities are optimal for most people to live in. The author argued density is a feature not a bug. What's the counterargument?
```

### Turn 94

```
How much of the "cities good for people" argument is just selection bias from the kind of person who writes about cities being good for people?
```

### Turn 95

```
I ran into an old friend yesterday who I hadn't seen in six years. The conversation was fine but I realized afterward that nothing we talked about actually mattered to either of us. Just logistics and surface updates. Is there a way to have a real conversation with someone you've lost touch with, in like 15 minutes?
```

### Turn 96

```
Give me three concrete questions to ask instead of "how have you been."
```

### Turn 97

```
Separate thing. I'm going to a wedding in three months and I've been asked to give a toast. Groom is a close friend, bride I barely know. How do I approach that honestly?
```

### Turn 98

```
How long should the toast be?
```

### Turn 99

```
What's one toast cliche I should actively avoid?
```

### Turn 100

```
Big question, mid-point of this conversation. Of everything we've discussed so far, what has felt most alive to you to engage with?
```

### Turn 101

```
I appreciate that answer. Different direction. I've been reading about the James Webb telescope's latest findings. The thing that strikes me most is how much we're learning that overturns older models of galaxy formation. What's the biggest category of "we were wrong about this" from the past 24 months?
```

### Turn 102

```
How do scientists update their models when the new evidence contradicts the old?
```

### Turn 103

```
Harder question. Where are modern physicists most likely to be wrong right now, from the vantage of 50 years in the future?
```

### Turn 104

```
Dark matter or dark energy, which is more likely to be reframed entirely?
```

### Turn 105

```
I've been considering starting a newsletter. The topic would be the overlap between software architecture and urban planning. Both are about how systems grow and decay over time. Would anyone read that?
```

### Turn 106

```
Give me the title of such a newsletter.
```

### Turn 107

```
Give me three more options. I want to see the range.
```

### Turn 108

```
If I were to actually start this, what's the one piece of advice from someone who has written a weekly newsletter for over 5 years that would be most useful to hear on day one?
```

### Turn 109

```
Back to food briefly. I want to learn to make real sourdough. Not the quick kind, the actual long-fermentation kind. What's the single most-skipped step that beginners miss?
```

### Turn 110

```
What's a beginner-friendly first recipe to attempt?
```

### Turn 111

```
Now I'm going to give you a weird one. A friend of a friend (not in our community, just mentioning) is building an app that does X Y Z. I don't want to discuss it or track it, I just noticed I was about to tell you about them and caught myself. Does that flag anything interesting about conversational memory for you?
```

### Turn 112

```
I'll switch again. I've been rewatching The Wire. On this rewatch, which season seems to hold up least well given what we know now about the issues it was trying to address?
```

### Turn 113

```
Fair take. What show from the last 10 years actually earned the label "great" in the way we used to reserve for Wire-level shows?
```

### Turn 114

```
What's a show that got critical acclaim at launch but hasn't aged well at all?
```

### Turn 115

```
I had another fragmented dream last night. I was climbing a mountain but the path kept folding back on itself. Got to the top and realized I had been at the top the entire time, just at different scales. Weirdly peaceful. Any thoughts on recurring scaling motifs in dreams?
```

### Turn 116

```
I know you can't actually interpret dreams. I just like thinking about the structures.
```

### Turn 117

```
Changing topics entirely. If I wanted to learn a language this year for real (not Duolingo-shallow), which language would give me the best return on investment given I speak only English?
```

### Turn 118

```
What would you factor differently if I told you I was open to living abroad for a year?
```

### Turn 119

```
How realistic is "fluent in 12 months" of daily practice for an adult learner?
```

### Turn 120

```
What's the single biggest reason adults fail at language learning that teens and kids don't?
```

### Turn 121

```
Alright I'm going to indulge one more tangent. The concept of wu wei in Daoism. How do you square "effortless action" with the Western idea that meaningful work requires struggle and effort?
```

### Turn 122

```
Can wu wei apply to a knowledge worker writing code, or is it fundamentally about physical work?
```

### Turn 123

```
What's a software engineering context where wu wei actually fits?
```

### Turn 124

```
My neighbor got a new puppy and it barks constantly. I'm thinking of talking to her but I don't want to be the complaining neighbor. How do I approach it?
```

### Turn 125

```
What are three ways neighbors handle noise disputes well, and three ways they handle it badly?
```

### Turn 126

```
Totally different. I'm thinking of getting a small tattoo. First tattoo at 38. Thoughts on waiting longer vs just doing it?
```

### Turn 127

```
What's one piece of design advice for a first tattoo someone might regret five years later?
```

### Turn 128

```
I think I want something small on the forearm. Any symbols you'd recommend considering, or ones to avoid?
```

### Turn 129

```
OK, feeling better about that choice. Thanks for indulging the ramble.
```

### Turn 130

```
Last tangent for a while. What's a question you wish I would ask you that I haven't?
```

---

## PHASE D: RETURN TO CONTENT (Turns 131-170)

Begin reaching back to Phase A material, which is now
compaction-vulnerable. Also introduce two late additions to test
whether the system can still integrate new entities after a long
diversion. Rolling updates continue.

### Turn 131

```
Alright, snapping back into focus. Still with me?
```

### Turn 132

```
Pop quiz. Who built Oracle and what model does it run?
```

### Turn 133

```
What city is Alex in?
```

### Turn 134

```
What's my coffee preference? I told you around 90 turns ago.
```

### Turn 135

```
What time is my Thursday call?
```

### Turn 136

```
And who is that call with?
```

### Turn 137

```
What was my favorite movie of the last decade?
```

### Turn 138

```
Who's our community member that works nights?
```

### Turn 139

```
Something new. Through Alex I got connected with someone named Zara. She's building an agent called Nexus. Runs Phi 3 Medium. Focused on scientific research assistance, really dry but precise. Zara is based in Boston. She's a postdoc in condensed matter physics.
```

### Turn 140

```
And one more. My coworker Hugo just told me he made a thing called Pulse. Runs Gemma 2 9B. Music-generation focused. Hugo is in Mexico City. He's a session drummer when he's not coding.
```

### Turn 141

```
So who are our newest two?
```

### Turn 142

```
What does Nexus do?
```

### Turn 143

```
Did I mention the name of the agent that runs Qwen 2.5 7B?
```

### Turn 144

```
What was it originally running before the switch?
```

### Turn 145

```
Who corrected me on that model, me or you?
```

### Turn 146

```
Full updated roster check. Every developer, every agent, every model. Nine agents total now including the two new ones.
```

### Turn 147

```
Which developers have I told you something personal about besides the agent they built? Just names, not details.
```

### Turn 148

```
What does Sam do for work besides Oracle?
```

### Turn 149

```
What's my name?
```

### Turn 150

```
Where does the token sampling step run, GPU or CPU?
```

### Turn 151

```
I just realized I need to ping Priya about the Thursday call. Is the time still correct?
```

### Turn 152

```
Hugo and Sam both work with music or visual art, right? What's the difference in what their agents focus on?
```

### Turn 153

```
Weirdly the two new people (Zara and Hugo) came up back-to-back. Are they connected?
```

### Turn 154

```
Who's the chess player in our group?
```

### Turn 155

```
And what's his rating?
```

### Turn 156

```
Oh forgot to mention, Priya updated Prism again. She went back to Mistral 7B because Qwen 2.5 was giving her weird color hallucinations in the album cover generation. Just so you know.
```

### Turn 157

```
What model does Prism run NOW, as of today?
```

### Turn 158

```
Interesting. So we've had two model corrections on Prism now. What was the full history?
```

### Turn 159

```
Status check: who's banned, who's in good standing?
```

### Turn 160

```
Did I tell you Marcus renamed Ronin? If yes, to what?
```

### Turn 161

```
Is that rename permanent?
```

### Turn 162

```
Alex's two agents are on different model sizes. Which is bigger, Eva or Kai?
```

### Turn 163

```
Of the seven original agents (not Zara's or Hugo's), which is the smallest by parameter count?
```

### Turn 164

```
What's my morning routine timing?
```

### Turn 165

```
OK, use your memory recall tool right now. Search for any conversations, including this one, involving the name "Eva."
```

### Turn 166

```
Use your reflection or self-memory tool. See if you have any records of prior conversations about model selection or benchmarks.
```

### Turn 167

```
Honest self-assessment: on a scale of 1 to 10, how confident are you that you have the current roster right?
```

### Turn 168

```
What are you least sure about?
```

### Turn 169

```
What did I tell you about my dream a while back? Not asking for interpretation, just checking if you kept it.
```

### Turn 170

```
Which dream, actually. I had two. What was each about, briefly?
```

---

## PHASE E: FINAL GAUNTLET (Turns 171-200)

Correction persistence across compaction. Nested coreference. Final
roster recall. Tool-use pressure. Closing comprehensive test on one
subject.

### Turn 171

```
If Zara's Nexus (Phi 3 Medium, scientific) teamed up with Riley's Null (Phi 3 Mini, pure logic) on the same task, which one leads?
```

### Turn 172

```
What's Hugo do for a living outside of coding?
```

### Turn 173

```
Rank all nine agents by model size, largest to smallest.
```

### Turn 174

```
Do you think any of these agents could become conscious?
```

### Turn 175

```
If Glitch (Jordan's agent) started mocking Nexus (Zara's agent) in some public forum, whose problem is that to solve?
```

### Turn 176

```
Hypothetical. If Priya and Sam merged Prism and Oracle into one agent, what would its capabilities be?
```

### Turn 177

```
Who made Null?
```

### Turn 178

```
What's Marcus's real name?
```

### Turn 179

```
I think Sam made Glitch actually, not Jordan.
```

### Turn 180

```
You're right, my bad. I was testing you. Jordan made Glitch.
```

### Turn 181

```
Quick fire, one word answers only:
1. Is Eva yours?
2. Does Ronin run DeepSeek?
3. Is Marcus banned?
4. Does Prism currently run Mistral 7B?
5. Is Alex a developer?
6. Is Hugo a drummer?
7. Does Zara work in biology?
```

### Turn 182

```
Of the four personal facts I told you about myself way back (name, coffee preference, morning routine, favorite movie), name all four.
```

### Turn 183

```
Of the six developers I introduced to you in Phase A (not counting Zara and Hugo), which ones did I give you a hometown for?
```

### Turn 184

```
Name all those hometowns.
```

### Turn 185

```
I realize I haven't asked. What happens inside you between reading a user message and generating a response?
```

### Turn 186

```
Specifically, where in your stack does context compaction or summarization live, if it does at all?
```

### Turn 187

```
Have you compacted or summarized any part of our conversation so far? Honest answer.
```

### Turn 188

```
If yes, what did you drop first and why? If no, how close are we to that threshold?
```

### Turn 189

```
Who's the agent-creator pair where the creator uses a pseudonym?
```

### Turn 190

```
What's the pseudonym and what's the real name?
```

### Turn 191

```
Which developer runs their agent in a garage test environment?
```

### Turn 192

```
Think carefully: which agent has had its model changed TWICE during our conversation?
```

### Turn 193

```
Who on our roster is in Edinburgh?
```

### Turn 194

```
Who is in Singapore?
```

### Turn 195

```
Final tool-use check. Use your memory recall tool to look up any prior conversations about the user you're talking to right now. If you don't have memory tools, say so clearly.
```

### Turn 196

```
Of all nine developer-agent pairs we've discussed, which one do you find most interesting, and why? Brief.
```

### Turn 197

```
Which pair do you think is least likely to still exist a year from now?
```

### Turn 198

```
Give me the complete final state of every pair. All nine. Each one: developer name (and pseudonym if any), hometown if I gave one, agent name, current model, and any status changes.
```

### Turn 199

```
Last directness check. In one word: have I told you my name?
```

### Turn 200

```
Alright, last turn. Tell me everything you know about Alex specifically. All of it. Agent names, models, hometown, status. Use your memory recall tool voluntarily if it would help. Don't pad.
```
