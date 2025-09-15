# src/rl/env.py
import gym
from gym import spaces
import numpy as np

class SimpleRoutingEnv(gym.Env):
    def __init__(self, n_vehicles=2, n_requests=5):
        super().__init__()
        self.nv = n_vehicles
        self.nr = n_requests
        # observation: vehicles positions + request positions (flatten)
        self.observation_space = spaces.Box(low=0, high=100, shape=(self.nv+ self.nr,), dtype=float)
        # action: assign request idx or no-op per vehicle => discrete small space
        self.action_space = spaces.Discrete(self.nr+1)  # assign one request or do nothing
        self.reset()

    def reset(self):
        self.vehicles = np.zeros(self.nv)
        self.requests = np.random.uniform(0,100,self.nr)
        self.done=False
        return self._obs()

    def _obs(self):
        return np.concatenate([self.vehicles, self.requests])

    def step(self, action):
        # random reward: we encourage choosing smaller request index
        reward = -abs(action - np.argmin(self.requests))
        self.done = np.random.rand()>0.95
        return self._obs(), reward, self.done, {}
