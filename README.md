---
title: FluencyFlow
emoji: 🗣️
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
tags:
- openenv
- healthcare
- rl-environment
---

# 🗣️ FluencyFlow: The Clinical Speech-AI Environment

### "Traditional AI is great at logic, but mid at empathy. We're fixing that."

**FluencyFlow** is a real-world Reinforcement Learning environment built for the OpenEnv 1.0 spec. It simulates the complex physiological and psychological feedback loops of individuals who stutter, allowing AI agents to learn how to be high-EQ speech coaches.

---

## 🧠 The Problem: The "Anxiety-Block" Loop
Most speech-to-text or coaching AIs assume a linear flow of speech. In the real world, stuttering is non-linear. Anxiety increases physical tension, which leads to speech blocks, which increases anxiety. 

**FluencyFlow** models this "Negative Feedback Loop" using:
* **Non-linear Stress Triggers:** Cognitive load increases as the session progresses.
* **Multimodal Observations:** Agents see more than just text—they receive tension maps, facial micro-expression data, and WPM (Words Per Minute) flux.
* **Physiological Trade-offs:** Taking a breath reduces anxiety but increases "fatigue," forcing the agent to find the optimal coaching balance.

---

## 🚀 Environment Specs

### Observation Space (Multimodal)
| Feature | Type | Description |
| :--- | :--- | :--- |
| `speech_status` | String | FLUENT, BLOCK, REPETITION, PROLONGATION |
| `anxiety_level` | Float | 0.0 (Chill) to 1.0 (Panic) |
| `facial_map` | List[Float] | 5-point micro-expression tension data |
| `cognitive_load`| Float | Internal processing fatigue of the speaker |

### Action Space
* `PROMPT_BREATH`: Reduces anxiety, slightly increases fatigue.
* `GIVE_FEEDBACK`: Boosts progress but may increase tension in "Hard" tasks.
* `ADJUST_AUDIENCE`: Changes audience mood to be more supportive.
* `WAIT`: Passive listening to allow fatigue recovery.

---

## 📈 Tasks & Difficulty
1.  **Easy_Intro (Safe Space):** Low baseline anxiety. High success rate.
2.  **Med_Interview (The Stake):** Moderate anxiety with a "Distracted" audience.
3.  **Hard_Keynote (Main Stage):** High baseline anxiety. Frequent blocks. Requires perfect timing of "Breathing" and "Waiting."

---

## 🛠️ Setup & Usage

### Local Development
1. Clone the repo.
2. Install dependencies: `pip install -r requirements.txt`
3. Start the server: `python main.py`

### Running the Baseline Agent
```bash
export API_BASE_URL="http://localhost:7860"
export MODEL_NAME="gpt-3.5-turbo"
export HF_TOKEN="your_token_here"
python inference.py
