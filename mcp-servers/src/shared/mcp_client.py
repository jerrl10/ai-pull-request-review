import requests
from shared.mcp_types import MCPMessage

class MCPClient:
    def __init__(self, target_url: str):
        self.target_url = target_url

    def send(self, message: MCPMessage):
        response = requests.post(self.target_url, json=message.dict())
        response.raise_for_status()
        return response.json()