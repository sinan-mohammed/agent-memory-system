from agent.agent_controller import Agent

agent = Agent()

# High-value study memories
agent.run_task("User struggles with gradient descent")
agent.run_task("User finds backpropagation confusing")

# Low-value / mastered topics
agent.run_task("User mastered linear regression", low_value=True)
agent.run_task("User memorized basic Python syntax", low_value=True)

# Trigger autonomous forgetting
agent.memory_manager.cleanup()

print("Study assistant run complete. Check logs.")
