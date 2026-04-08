import random

class FluencyEnv:
    def __init__(self):
        self.fatigue = 0.0
        self.anxiety = 0.2
        self.step_count = 0
        self.fluent_steps = 0
        self.audience_mood = "Neutral"
        self.secondary_behaviors = False
        self.task_id = "easy_intro"
        self.reset()

    def reset(self, task_id="easy_intro"):
        self.task_id = task_id
        self.step_count = 0
        self.fluent_steps = 0
        self.fatigue = 0.0
        self.anxiety = 0.2 if "easy" in task_id else 0.5 if "med" in task_id else 0.8
        self.audience_mood = "Neutral"
        self.secondary_behaviors = False
        return self._get_obs("SILENCE")

    def step(self, action):
        self.step_count += 1
        
        # Action logic
        act_type = action.get('type', 'WAIT')
        if act_type == "PROMPT_BREATH":
            self.anxiety = max(0.1, self.anxiety - 0.25)
            self.fatigue = min(1.0, self.fatigue + 0.1)
        elif act_type == "WAIT":
            self.fatigue = max(0.0, self.fatigue - 0.1)

        # Simulation
        status = "FLUENT"
        if random.random() < self.anxiety:
            status = random.choice(["BLOCK", "REPETITION", "PROLONGATION"])
            self.secondary_behaviors = self.anxiety > 0.6
        
        if status == "FLUENT": self.fluent_steps += 1
        
        reward = 1.0 - self.anxiety
        done = self.step_count >= 10
        return self._get_obs(status), round(float(reward), 2), done

    def _get_obs(self, status):
        return {
            "speech_status": str(status),
            "wpm": float(140.0 if status == "FLUENT" else 30.0),
            "anxiety_level": float(round(self.anxiety, 2)),
            "audience_mood": str(self.audience_mood),
            "physical_tension": str("HIGH" if self.secondary_behaviors else "LOW"),
            "session_progress": str(f"{self.step_count}/10"),
            "fluency_rate": float(round((self.fluent_steps / self.step_count) * 100, 1)) if self.step_count > 0 else 0.0,
            "facial_map": [float(round(random.uniform(0.1, 0.9), 2)) for _ in range(5)],
            "cognitive_load": float(round(self.fatigue, 2)),
            "historical_success_rate": 0.85
        }