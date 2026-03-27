from http.client import responses

from agent_config import create_model
from strands import Agent

model = create_model()
agent = Agent(model=model)

response = agent("Olá! quem é você e o que você pode fazer?")
print(response)