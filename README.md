# 🔗 Introduction to LangChain - Python

## Introduction

Welcome to LangChain Academy's **Introduction to LangChain** course!

This repository is the companion to the course located [HERE](https://academy.langchain.com/courses/foundation-introduction-to-langchain-python).

---

## 🚀 Setup

### Prerequisites

- The [Chrome](https://www.google.com/chrome/) browser is recommended
- [git](https://git-scm.com/install/) is recommended
- A package/project manager: [uv](https://docs.astral.sh/uv/) (recommended) or [pip](https://pypi.org/project/pip/)
- note: `uv` is also required in Module 2, Lesson 1 to run the MCP server with `uvx`
- The course requires Python >=3.12, <3.14  If you use `uv`, it will take care of this for you. [More info](#python-virtual-environments)

### Installation

Download the course repository
```bash
# Clone the repo
git clone --depth 1 https://github.com/langchain-ai/lca-lc-foundations.git
cd lca-lc-foundations
```

Make a copy of example.env
```bash
# Create .env file
cp example.env .env
```

Choose one chat setup in `.env` or your shell. Direct provider access is the default:

```bash
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-4-hydrogen
TAVILY_API_KEY=your_tavily_api_key_here
```

For [LangSmith LLM Gateway](https://docs.langchain.com/langsmith/llm-gateway-direct-model-access), your workspace administrator must configure the provider secrets and grant access to the models used in the lessons. You do not need local OpenAI, Anthropic, or Google keys for supported chat models:

```bash
LANGSMITH_GATEWAY=true
LANGSMITH_API_KEY=your_langsmith_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

If you use different credentials for gateway requests and tracing, set `LANGSMITH_GATEWAY_API_KEY` for chat. It takes precedence over `LANGSMITH_API_KEY` for gateway requests; tracing still uses `LANGSMITH_API_KEY`. Gateway access does not require tracing to be enabled. Keep the [agent tracing settings](#getting-started-with-langsmith) separate.

For another region, set `LANGSMITH_GATEWAY` to your gateway base URL, such as `https://eu.gateway.smith.langchain.com`, `https://apac.gateway.smith.langchain.com`, or `https://aws.gateway.smith.langchain.com`. Do not append a provider path: the integrations add `/openai/v1`, `/anthropic`, or `/gemini`. `LANGSMITH_ENDPOINT` configures tracing, not gateway routing. Remove explicit provider base URL overrides if you want automatic gateway routing.

Unset `LANGSMITH_GATEWAY`, or set it to `false`, `0`, `no`, or an empty value, to use direct provider access. Export shell variables when using a shell instead of `.env`. The notebooks use `load_dotenv()` without overriding exported variables; restart the notebook kernel after changing settings.

The optional Anthropic and Gemini examples in Module 1 need their corresponding provider key in direct mode, or provider access configured in the gateway workspace in gateway mode. The Gemini example uses the Gemini Developer API, not Vertex AI. Web search still requires `TAVILY_API_KEY` in both modes.

**Bonus RAG only:** `notebooks/module-2/bonus_rag.ipynb` uses Google embeddings directly, which do not use `LANGSMITH_GATEWAY`. That lesson still needs a direct `GEMINI_API_KEY`; gateway-only chat setup is sufficient for the other chat examples.

After installing the dependencies below and configuring either a Gemini key for direct access or a LangSmith gateway, verify the chat setup by running:

```python
from dotenv import load_dotenv
from gemini_config import init_gemini_chat_model

load_dotenv()
model = init_gemini_chat_model()
print(model.invoke("Reply with: gateway chat works").content)
```

A reply confirms an authenticated model call. In direct mode, `init_gemini_chat_model()` passes `GEMINI_API_KEY` and Google's OpenAI-compatible base URL to the OpenAI integration; it does not require `OPENAI_API_KEY`. With `LANGSMITH_GATEWAY=true`, the helper uses the Gemini gateway integration instead. `env_utils.py` checks configuration presence, not whether a key is valid or a model is authorized. If the request fails with an authentication or access error, verify the gateway region, workspace API key, provider secret, and model permissions.

Make a virtual environment and install dependencies. [More info](#python-virtual-environments)

<details open>
<summary>Using uv (recommended)</summary>

```bash
uv sync
```

</details>

<details>
<summary>Using pip</summary>

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

</details>

### Setup Verification

After completing the Setup section, we recommend you run the following command to verify your environment.

<details open>
<summary>Using uv</summary>

```bash
uv run python env_utils.py
```

</details>

<details>
<summary>Using pip</summary>

```bash
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
python env_utils.py
```

</details>

[If the script flags issues, see this section below.](#setup-verification-issues)

### Run Notebooks [More Info](#development-environment)

<details open>
<summary>Using uv (recommended)</summary>

```bash
uv run jupyter lab
```

</details>

<details>
<summary>Using pip</summary>

```bash
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
jupyter lab
```

</details>

### Run Studio (optional)

Ensure you are in the notebooks/module-1 or notebooks/module-3 directory

 <details open>
<summary>Using uv (recommended)</summary>

```bash
uv run langgraph dev
```

</details>

<details>
<summary>Using pip</summary>

```bash
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
langgraph dev
```

</details>

## 📚 Lessons
This repository contains three Modules that serve as introductions to many of LangChain's most-used features.

---

### Module 1: Create Agent

- Foundational models
- Tools
- Short-Term Memory
- Multimodal Messages
- Project: Personal Chef

### Module 2: Advanced Agent

- Model Context Protocol (MCP)
- Context and State
- Multi-Agent Systems
- Project: Wedding Planner

### Module 3: Production-Ready Agent

- What is Middleware?
- Managing Long Conversations
- Human In The Loop (HITL)
- Dynamic Agents
- Project: Email Assistant
- Bonus: Agent Chat UI

## 📖 Related Resources

### Setup Verification Issues

**What the verification procedure checks:**
- ✅ Python executable location and version (must be >=3.12, <3.14)
- ✅ Virtual environment is properly activated
- ✅ Required packages are installed with correct versions
- ✅ Packages are in the correct Python version's site-packages
- ✅ Environment variables (API keys) are properly configured

**Configuration Issues and Solutions:**

<details>
<summary>ImportError when running env_utils.py</summary>

If you see an error like `ModuleNotFoundError: No module named 'dotenv'`, you're likely running Python outside the virtual environment.

**Solution:**
- Use `uv run python env_utils.py` (recommended), or
- Activate the virtual environment first:
  - macOS/Linux: `source .venv/bin/activate`
  - Windows: `.venv\Scripts\activate`

</details>

<details>
<summary>Environment Variable Conflicts</summary>

If you see a warning about "ENVIRONMENT VARIABLE CONFLICTS DETECTED", you have API keys set in your system environment that differ from your .env file. Since `load_dotenv()` doesn't override existing variables by default, your system values will be used.

**Solutions:**
1. Do nothing and accept the system environment variable value
2. Unset the conflicting system environment variables for this shell session (commands provided in warning)
3. Use `load_dotenv(override=True)` in your notebooks to force .env values to take precedence
4. Update your .env file or shell init so the values are in agreement

</details>

<details>
<summary>LangSmith Tracing Errors</summary>

If you see "LANGSMITH_TRACING is enabled but LANGSMITH_API_KEY still has the example/placeholder value", you need to either:
1. Set a valid LangSmith API key in your .env file, or
2. Comment out or set `LANGSMITH_TRACING=false` in your .env file

Note: LangSmith is optional for evaluation and tracing. The course works without it.

</details>

<details>
<summary>Wrong Python Version</summary>

If you see a warning about Python version not satisfying requirements, you need Python >=3.12 and <3.14.

**Solution:**
- If using `uv`: Run `uv sync` which will automatically install the correct Python version
- If using pip: Install Python 3.12 or 3.13 using [pyenv](#python-virtual-environments) or from [python.org](https://www.python.org/downloads/)

</details>

### Python Virtual Environments

Managing your Python version is often best done with virtual environments. This allows you to select a Python version for the course independent of the system Python version.

<details open>
<summary>Using uv (recommended)</summary>

`uv` will install a version of Python compatible with the versions specified in the `pyproject.toml` in the `.venv` directory when running the `uv sync` specified above. It will use this version when invoking with `uv run`. For additional information, please see [uv](https://docs.astral.sh/uv/).
</details>

<details>
<summary>Using pyenv + pip</summary>

If you are using pip instead of uv, you may prefer using pyenv to manage your Python versions. For additional information, please see [pyenv](https://github.com/pyenv/pyenv).

```bash
pyenv install 3.12
pyenv local 3.12
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

</details>

### Model Providers

The OpenAI-compatible chat examples use the Gemini API with `GEMINI_API_KEY` and `GEMINI_MODEL` (default: `gemini-4-hydrogen`). If desired, you may also obtain an API key for [Anthropic](https://console.anthropic.com).

The project passes the Gemini key and Google's OpenAI-compatible endpoint directly to the OpenAI SDK integration; no OpenAI API key is needed. LangChain supports many other chat model providers. [More Info](https://docs.langchain.com/oss/python/integrations/providers/all_providers).

To initialize the configured Gemini model and pass it to `create_agent`:

```python
from gemini_config import init_gemini_chat_model
from langchain.agents import create_agent

model = init_gemini_chat_model()
agent = create_agent(model=model)
```

Gemini's OpenAI-compatible endpoint uses Chat Completions. Set `GEMINI_MODEL` to another model supported by Google's Gemini API if needed.

Tavily is a search provider that returns search results in an LLM-friendly way. They have a generous free tier. [Tavily](https://tavily.com)

### Getting Started with LangSmith

- Create a [LangSmith](https://smith.langchain.com/) account
- Create a LangSmith API key

<img width="600" alt="LangSmith Dashboard" src="https://github.com/user-attachments/assets/e39b8364-c3e3-4c75-a287-d9d4685caad5" />

<img width="600" alt="LangSmith API Keys" src="https://github.com/user-attachments/assets/2e916b2d-e3b0-4c59-a178-c5818604b8fe" />

- Create an agent in your LangSmith workspace and copy its agent ID into `LANGSMITH_AGENT_ID` in `.env`; `lca-lc-foundations` in the templates is an example ID, not a workspace or project name
- Set `LANGSMITH_AGENT_ENVIRONMENT=local` for notebook runs; the supported environments are `local`, `development`, `staging`, and `production`
- Update `.env` with your LangSmith API key and uncomment `LANGSMITH_TRACING=true` only after configuring the agent and environment
- Remove legacy `LANGSMITH_PROJECT` and `LANGCHAIN_PROJECT` settings from `.env` and your shell; setting a project alongside an agent address prevents implicitly routed traces from being recorded

The agent ID is a lowercase slug, not a UUID. Use the ID shown in LangSmith rather than the agent's display name. Set `LANGSMITH_ENDPOINT` to your account's region if needed, using the EU example above for EU accounts. After changing `.env`, restart the notebook kernel so the new settings take effect.

For more information on LangSmith, see our docs [here](https://docs.langchain.com/langsmith/home).

**Note:** If you enable LangSmith tracing by setting `LANGSMITH_TRACING=true` in your .env file, make sure you have a valid `LANGSMITH_API_KEY` set. The environment verification script (`env_utils.py`) will warn you if tracing is enabled without a valid key.

### Environment Variables

This course uses the [dotenv](https://pypi.org/project/python-dotenv) module to read key-value pairs from the .env file and set them in the environment in the Jupyter notebooks. They do not need to be set globally in your system environment.

**Note:** If you have API keys already set in your system environment, they may conflict with the ones in your .env file. The `env_utils.py` verification script will detect and warn you about such conflicts. By default, `load_dotenv()` does not override existing environment variables.


### Development Environment

The course uses [Jupyter](https://jupyter.org/) notebooks. The Jupyter package is installed in the virtual environment and can be run as described above. Jupyter notebooks can also be edited and run in VSCode or other VSCode variants such as Windsurf or Cursor.
