import numpy as np
import random

class QLearningAgent:
    def __init__(self, state_size, action_size):
        self.q_table    = {}
        self.state_size  = state_size
        self.action_size = action_size
        self.alpha   = 0.15
        self.gamma   = 0.90
        self.epsilon = 0.10

    def get_q(self, state):
        return self.q_table.setdefault(
            tuple(round(x, 1) for x in state),
            np.zeros(self.action_size)
        )

    def choose_action(self, state):
        if random.uniform(0, 1) < self.epsilon:
            return random.randint(0, self.action_size - 1)
        return int(np.argmax(self.get_q(state)))

    def update(self, state, action, reward, next_state):
        q_values = self.get_q(state)
        next_q   = self.get_q(next_state)
        q_values[action] = q_values[action] + self.alpha * (
            reward + self.gamma * np.max(next_q) - q_values[action]
        )

    def get_confidence(self, state):
        q_values = self.get_q(state)
        q_min    = np.min(q_values)
        shifted  = q_values - q_min + 1e-5
        return round(float(np.max(shifted) / np.sum(shifted)), 2)