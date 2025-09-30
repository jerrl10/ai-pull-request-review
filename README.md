# MCP PR Review Assistant

An AI-powered Pull Request review assistant built with the Model Context Protocol (MCP). This system automatically reviews GitHub pull requests and posts the results to Slack using Google's Gemini AI and various MCP servers.

## 🏗️ Architecture

This project consists of two main components:

### 1. **MCP Servers** (`mcp-servers/`)
A collection of MCP servers that provide tools and prompts for interacting with various services:
- **GitHub Server**: Proxies GitHub Copilot MCP API for PR operations
- **Slack Server**: Manages Slack messaging capabilities
- **Agent Scope Server**: Provides PR review prompts
- **Tool Registry**: Aggregates all servers into a unified registry

### 2. **MCP Host** (`mcp-host/`)
The orchestration layer that:
- Connects to MCP servers via the tool registry
- Uses Google Gemini AI for intelligent PR review
- Exposes a webhook endpoint for GitHub integration
- Routes review results to Slack

## 🚀 Features

- **Automated PR Reviews**: Automatically triggered when a PR is opened
- **Multi-Tool Integration**: Seamlessly combines GitHub, Slack, and AI capabilities
- **Intelligent Analysis**: Uses Gemini 2.5 Flash for context-aware reviews
- **Observability**: Built-in Opik integration for tracking and debugging
- **Modular Design**: Easy to extend with additional MCP servers

## 📋 Prerequisites

- Python 3.9+
- [uv](https://github.com/astral-sh/uv) package manager
- GitHub account with OAuth app configured
- Slack workspace with bot configured
- Google Gemini API key
- (Optional) Opik API key for observability

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Set Up MCP Servers

```bash
cd mcp-servers
make install
```

Create a `.env` file in `mcp-servers/`:
```env
# Slack Configuration
SLACK_CLIENT_ID=your_slack_client_id
SLACK_CLIENT_SECRET=your_slack_client_secret
SLACK_BOT_TOKEN=your_slack_bot_token

# GitHub Configuration
GITHUB_CLIENT_ID=your_github_client_id
GITHUB_CLIENT_SECRET=your_github_client_secret
GITHUB_ACCESS_TOKEN=your_github_access_token

# Registry Configuration
REGISTRY_PORT=8000

# Opik Configuration (optional)
OPIK_API_KEY=your_opik_api_key
OPIK_PROJECT=pr_reviewer_servers
```

### 3. Set Up MCP Host

```bash
cd mcp-host
make install
```

Create a `.env` file in `mcp-host/`:
```env
# Gemini Configuration
GEMINI_API_KEY=your_gemini_api_key

# Slack Configuration
SLACK_CHANNEL_ID=your_slack_channel_id

# Tool Registry
TOOL_REGISTRY_URL=http://localhost:8000

# Opik Configuration (optional)
OPIK_API_KEY=your_opik_api_key
OPIK_PROJECT=pr_reviewer_host
```

## 🎯 Usage

### Running the System

#### 1. Start the MCP Servers (Tool Registry)

In one terminal:
```bash
cd mcp-servers
make run
```

This starts the tool registry server on `http://localhost:8000` (or the configured `REGISTRY_PORT`).

#### 2. Start the MCP Host (Webhook Server)

In another terminal:
```bash
cd mcp-host
make run
```

This starts the FastAPI webhook server on `http://0.0.0.0:5001`.

### GitHub Webhook Configuration

1. Go to your GitHub repository settings
2. Navigate to Webhooks → Add webhook
3. Set the Payload URL to: `http://your-server:5001/webhook`
4. Content type: `application/json`
5. Select "Let me select individual events" and check "Pull requests"
6. Save the webhook

### How It Works

1. A pull request is opened in your GitHub repository
2. GitHub sends a webhook event to the MCP Host
3. The host retrieves the PR review prompt from the Agent Scope server
4. Gemini AI analyzes the PR using GitHub tools to fetch PR details, diffs, files, and reviews
5. The AI generates a comprehensive review
6. The review is posted to the configured Slack channel

## 🧪 Testing

### Test Individual MCP Servers

```bash
cd mcp-servers

# Test tool registry
make test

# Test individual servers
make test-github
make test-slack
make test-agent-scope
```

### Run Individual Servers (for debugging)

```bash
# Run GitHub server standalone
make run-github

# Run Slack server standalone
make run-slack

# Run Agent Scope server standalone
make run-agent-scope
```

## 📦 Available MCP Tools

### GitHub Tools
- `get_pull_request`: Fetch PR details
- `get_pull_request_comments`: Get PR comments
- `get_pull_request_diff`: Retrieve PR diff
- `get_pull_request_files`: List changed files
- `get_pull_request_reviews`: Get existing reviews
- `get_pull_request_status`: Check PR status

### Slack Tools
- `get_last_messages`: Fetch recent messages from a channel
- `post_message`: Send a message to a channel

### Agent Scope Prompts
- `pr_review_prompt`: Formatted prompt for PR reviews

## 🔧 Development

### Project Structure

```
.
├── mcp-servers/              # MCP server implementations
│   ├── src/
│   │   ├── servers/          # Individual MCP servers
│   │   ├── clients/          # Service clients (Slack, etc.)
│   │   ├── shared/           # Shared MCP utilities
│   │   ├── utils/            # Utility functions
│   │   ├── config.py         # Configuration management
│   │   └── main.py           # Server entry point
│   ├── tests/                # Server tests
│   ├── pyproject.toml        # Server dependencies
│   └── Makefile              # Server commands
│
└── mcp-host/                 # MCP host/orchestrator
    ├── src/
    │   ├── api/              # FastAPI webhook handlers
    │   ├── host/             # MCP host implementation
    │   ├── utils/            # Utility functions
    │   └── config.py         # Configuration management
    ├── pyproject.toml        # Host dependencies
    └── Makefile              # Host commands
```

### Adding New MCP Servers

1. Create a new server file in `mcp-servers/src/servers/`
2. Define tools using the `@mcp.tool()` decorator
3. Register the server in `tool_registry.py`
4. Add appropriate tests

### Type Checking

```bash
# Check types for servers
cd mcp-servers
make typecheck

# Check types for host
cd mcp-host
make typecheck
```

## 🔑 Key Dependencies

### MCP Servers
- `fastmcp`: FastMCP framework for building MCP servers
- `mcp`: Core MCP protocol library
- `loguru`: Logging
- `pydantic`: Configuration and validation
- `opik`: Observability and tracking

### MCP Host
- `fastapi`: Web framework for webhooks
- `google-genai`: Google Gemini AI client
- `mcp-python`: MCP client library
- `httpx`/`aiohttp`: HTTP clients
- `opik`: Observability and tracking

## 📊 Observability

This project integrates with [Opik](https://www.comet.com/site/products/opik/) for comprehensive observability:

- Track LLM calls and responses
- Monitor tool executions
- Debug prompt flows
- Analyze performance metrics

Configure Opik by setting `OPIK_API_KEY` in your `.env` files.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📝 License

[Add your license information here]

## 🙏 Acknowledgments

- Built with [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)
- Powered by [Google Gemini AI](https://deepmind.google/technologies/gemini/)
- Uses [GitHub Copilot MCP API](https://docs.github.com/en/copilot)
- Observability by [Opik](https://www.comet.com/site/products/opik/)

## 📧 Support

For questions or issues, please open an issue on the GitHub repository.
