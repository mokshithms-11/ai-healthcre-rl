import random
from utils.reward import calculate_reward

class PatientEnvironment:
    def __init__(self):
        self.state = None

    def reset(self, state):
        self.state = list(state)
        return tuple(self.state)

    def step(self, action):
        reward = calculate_reward(tuple(self.state), action)
        s = self.state

        # glucose index = 19
        if action == 0:   s[19] += random.uniform(0, 3)
        elif action == 1: s[19] -= random.uniform(2, 8)
        elif action == 2: s[19] -= random.uniform(8, 15)
        elif action == 3: s[19] -= random.uniform(15, 25)

        # bp_sys index = 14
        if action in [2, 3]: s[14] -= random.uniform(2, 6)

        # clamp values
        s[19] = max(70.0, s[19])
        s[14] = max(90.0, s[14])

        self.state = s
        return tuple(self.state), reward