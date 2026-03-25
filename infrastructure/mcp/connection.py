from langchain_mcp_adapters.client import MultiServerMCPClient

from configuration.config import mcp_config


class MCPConnection():
    _instance = None
    _client: MultiServerMCPClient = None

    def __new__(cls):
        if not cls._instance:
            cls._instance = super(MCPConnection, cls).__new__(cls)
            cls._instance._client = MultiServerMCPClient(connections=mcp_config)
        
        return cls._instance
    
    @property
    def get_client(self) -> MultiServerMCPClient:
        return self._client