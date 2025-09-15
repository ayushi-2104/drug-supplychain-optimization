# src/rl/train_rl.py
from stable_baselines3 import PPO
from src.rl.env import SimpleRoutingEnv

if __name__ == "__main__":
    env = SimpleRoutingEnv(n_vehicles=1, n_requests=5)
    model = PPO("MlpPolicy", env, verbose=1)
    model.learn(10_000)
    model.save("models/ppo_routing")
    print("Saved model")
