from utils.llm import generate_summary

sample = """
Artificial Intelligence is changing the world.

Machine Learning is a subset of AI.

Deep Learning is a subset of Machine Learning.
"""

summary = generate_summary(sample)

print(summary)