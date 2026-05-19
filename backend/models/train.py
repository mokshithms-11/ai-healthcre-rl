import random
from models.rl_model import QLearningAgent
from models.environment import PatientEnvironment

def train_agent(episodes=30000):
    agent = QLearningAgent(state_size=28, action_size=11)
    env   = PatientEnvironment()

    for ep in range(episodes):
        profile = ep % 9

        # ── Profile 0: Healthy ───────────────────────────────────
        if profile == 0:
            state = (
                float(random.randint(18, 40)),
                float(random.randint(0, 1)),
                float(random.uniform(50, 80)),
                float(random.uniform(160, 182)),
                float(random.uniform(18, 25)),
                0.0, float(random.randint(0,1)),
                float(random.randint(2, 3)),
                0.0, 0.0, 0.0, 0.0,
                float(random.randint(0, 1)),
                float(random.randint(60, 80)),
                float(random.randint(110, 125)),
                float(random.randint(70, 82)),
                float(random.uniform(97, 100)),
                float(random.uniform(97, 99.4)),
                float(random.randint(14, 18)),
                float(random.uniform(75, 110)),
                float(random.uniform(4.5, 5.7)),
                float(random.uniform(0.6, 1.1)),
                float(random.uniform(10, 30)),
                float(random.uniform(13, 17)),
                float(random.uniform(4500, 9000)),
                0.0, 0.0,
                float(random.uniform(0, 30)),
            )

        # ── Profile 1: Mild Fever ────────────────────────────────
        elif profile == 1:
            state = (
                float(random.randint(18, 60)),
                float(random.randint(0, 1)),
                float(random.uniform(55, 90)),
                float(random.uniform(155, 185)),
                float(random.uniform(20, 30)),
                float(random.randint(0, 1)),
                float(random.randint(0, 1)),
                float(random.randint(1, 3)),
                float(random.randint(0, 2)),
                float(random.randint(0, 2)),
                0.0, 0.0,
                float(random.randint(0, 2)),
                float(random.randint(80, 100)),
                float(random.randint(110, 130)),
                float(random.randint(70, 85)),
                float(random.uniform(96, 99)),
                float(random.uniform(100.4, 102.0)),  # mild fever
                float(random.randint(14, 20)),
                float(random.uniform(80, 110)),
                float(random.uniform(4.5, 6.0)),
                float(random.uniform(0.7, 1.2)),
                float(random.uniform(15, 35)),
                float(random.uniform(12, 16)),
                float(random.uniform(9000, 12000)),   # mildly elevated WBC
                float(random.randint(0, 2)),
                float(random.randint(0, 1)),
                float(random.uniform(0, 30)),
            )

        # ── Profile 2: Moderate Infection ────────────────────────
        elif profile == 2:
            state = (
                float(random.randint(20, 65)),
                float(random.randint(0, 1)),
                float(random.uniform(55, 95)),
                float(random.uniform(155, 185)),
                float(random.uniform(20, 32)),
                float(random.randint(0, 2)),
                float(random.randint(0, 2)),
                float(random.randint(1, 3)),
                float(random.randint(1, 3)),
                float(random.randint(1, 3)),
                0.0, 0.0,
                float(random.randint(0, 2)),
                float(random.randint(85, 105)),
                float(random.randint(115, 135)),
                float(random.randint(72, 88)),
                float(random.uniform(95, 98)),
                float(random.uniform(101.0, 103.5)),  # moderate fever
                float(random.randint(16, 22)),
                float(random.uniform(85, 120)),
                float(random.uniform(4.5, 6.2)),
                float(random.uniform(0.8, 1.3)),
                float(random.uniform(20, 45)),
                float(random.uniform(11, 16)),
                float(random.uniform(12000, 16000)),  # HIGH WBC
                float(random.randint(0, 3)),
                float(random.randint(0, 2)),
                float(random.uniform(0, 60)),
            )

        # ── Profile 3: Mild Diabetes ──────────────────────────────
        elif profile == 3:
            state = (
                float(random.randint(35, 65)),
                float(random.randint(0, 1)),
                float(random.uniform(65, 100)),
                float(random.uniform(155, 182)),
                float(random.uniform(25, 33)),
                float(random.randint(0, 2)),
                float(random.randint(0, 2)),
                float(random.randint(0, 2)),
                float(random.randint(1, 3)),
                float(random.randint(1, 3)),
                0.0, 0.0,
                float(random.randint(1, 3)),
                float(random.randint(72, 90)),
                float(random.randint(125, 142)),
                float(random.randint(78, 92)),
                float(random.uniform(96, 99)),
                float(random.uniform(97.0, 99.4)),   # normal temp
                float(random.randint(14, 18)),
                float(random.uniform(140, 200)),      # mild high glucose
                float(random.uniform(6.5, 8.0)),      # mild high HbA1c
                float(random.uniform(0.7, 1.3)),
                float(random.uniform(20, 45)),
                float(random.uniform(11, 15)),
                float(random.uniform(5000, 9000)),    # normal WBC
                float(random.randint(1, 4)),
                float(random.randint(0, 2)),
                float(random.uniform(30, 180)),
            )

        # ── Profile 4: Moderate Diabetes ─────────────────────────
        elif profile == 4:
            state = (
                float(random.randint(40, 70)),
                float(random.randint(0, 1)),
                float(random.uniform(70, 110)),
                float(random.uniform(155, 182)),
                float(random.uniform(28, 38)),
                float(random.randint(0, 2)),
                float(random.randint(0, 2)),
                float(random.randint(0, 2)),
                float(random.randint(2, 5)),
                float(random.randint(2, 5)),
                0.0, 0.0,
                float(random.randint(1, 3)),
                float(random.randint(78, 95)),
                float(random.randint(130, 155)),
                float(random.randint(82, 98)),
                float(random.uniform(95, 99)),
                float(random.uniform(97.0, 99.4)),
                float(random.randint(14, 20)),
                float(random.uniform(200, 280)),      # high glucose
                float(random.uniform(8.0, 10.5)),     # high HbA1c
                float(random.uniform(0.8, 1.5)),
                float(random.uniform(25, 60)),
                float(random.uniform(10, 15)),
                float(random.uniform(5000, 9500)),
                float(random.randint(2, 6)),
                float(random.randint(1, 3)),
                float(random.uniform(60, 270)),
            )

        # ── Profile 5: Severe Diabetes ────────────────────────────
        elif profile == 5:
            state = (
                float(random.randint(45, 75)),
                float(random.randint(0, 1)),
                float(random.uniform(75, 120)),
                float(random.uniform(155, 182)),
                float(random.uniform(30, 42)),
                float(random.randint(1, 2)),
                float(random.randint(0, 2)),
                float(random.randint(0, 1)),
                float(random.randint(3, 6)),
                float(random.randint(3, 6)),
                0.0, 0.0,
                float(random.randint(2, 4)),
                float(random.randint(82, 100)),
                float(random.randint(140, 168)),
                float(random.randint(88, 105)),
                float(random.uniform(94, 98)),
                float(random.uniform(97.0, 99.4)),
                float(random.randint(16, 22)),
                float(random.uniform(280, 380)),      # very high glucose
                float(random.uniform(10.0, 13.5)),    # very high HbA1c
                float(random.uniform(1.2, 2.0)),
                float(random.uniform(30, 75)),
                float(random.uniform(9, 14)),
                float(random.uniform(5500, 10000)),
                float(random.randint(3, 8)),
                float(random.randint(1, 4)),
                float(random.uniform(90, 365)),
            )

        # ── Profile 6: Hypertension ───────────────────────────────
        elif profile == 6:
            state = (
                float(random.randint(40, 75)),
                float(random.randint(0, 1)),
                float(random.uniform(70, 110)),
                float(random.uniform(155, 182)),
                float(random.uniform(26, 38)),
                float(random.randint(0, 2)),
                float(random.randint(0, 2)),
                float(random.randint(0, 2)),
                float(random.randint(1, 4)),
                float(random.randint(1, 4)),
                0.0, 0.0,
                float(random.randint(1, 3)),
                float(random.randint(78, 95)),
                float(random.uniform(140, 185)),      # HIGH BP
                float(random.uniform(90, 115)),       # HIGH BP dia
                float(random.uniform(95, 99)),
                float(random.uniform(97.0, 99.4)),
                float(random.randint(14, 20)),
                float(random.uniform(90, 130)),
                float(random.uniform(5.0, 6.5)),
                float(random.uniform(0.8, 1.4)),
                float(random.uniform(20, 50)),
                float(random.uniform(12, 16)),
                float(random.uniform(5000, 9500)),
                float(random.randint(1, 5)),
                float(random.randint(0, 3)),
                float(random.uniform(30, 270)),
            )

        # ── Profile 7: Respiratory ────────────────────────────────
        elif profile == 7:
            state = (
                float(random.randint(18, 65)),
                float(random.randint(0, 1)),
                float(random.uniform(50, 90)),
                float(random.uniform(155, 185)),
                float(random.uniform(18, 32)),
                float(random.randint(0, 2)),
                float(random.randint(0, 1)),
                float(random.randint(1, 3)),
                float(random.randint(0, 3)),
                float(random.randint(0, 3)),
                0.0, 0.0,
                float(random.randint(0, 2)),
                float(random.randint(90, 115)),
                float(random.randint(115, 140)),
                float(random.randint(72, 92)),
                float(random.uniform(88, 93)),        # LOW SpO2
                float(random.uniform(98.0, 101.0)),
                float(random.uniform(22, 30)),        # HIGH resp rate
                float(random.uniform(80, 120)),
                float(random.uniform(4.5, 6.5)),
                float(random.uniform(0.7, 1.3)),
                float(random.uniform(15, 40)),
                float(random.uniform(11, 16)),
                float(random.uniform(6000, 12000)),
                float(random.randint(1, 4)),
                float(random.randint(0, 2)),
                float(random.uniform(0, 90)),
            )

        # ── Profile 8: Critical ───────────────────────────────────
        else:
            state = (
                float(random.randint(50, 85)),
                float(random.randint(0, 1)),
                float(random.uniform(65, 120)),
                float(random.uniform(155, 182)),
                float(random.uniform(28, 45)),
                float(random.randint(1, 2)),
                float(random.randint(1, 3)),
                0.0,
                float(random.randint(4, 7)),
                float(random.randint(4, 7)),
                0.0, 0.0,
                float(random.randint(2, 5)),
                float(random.randint(100, 135)),
                float(random.uniform(185, 220)),      # CRITICAL BP
                float(random.uniform(115, 140)),
                float(random.uniform(84, 89)),        # CRITICAL SpO2
                float(random.uniform(103.5, 106.0)),  # CRITICAL fever
                float(random.uniform(26, 35)),
                float(random.uniform(320, 420)),      # CRITICAL glucose
                float(random.uniform(11.0, 14.0)),
                float(random.uniform(2.5, 4.0)),      # CRITICAL creatinine
                float(random.uniform(60, 100)),
                float(random.uniform(7, 12)),
                float(random.uniform(16000, 22000)),  # CRITICAL WBC
                float(random.randint(6, 12)),
                float(random.randint(3, 6)),
                float(random.uniform(180, 365)),
            )

        state = env.reset(state)

        for _ in range(30):
            action     = agent.choose_action(state)
            next_state, reward = env.step(action)
            agent.update(state, action, reward, next_state)
            state      = next_state

    print("✅ RL Agent Training Complete")
    return agent