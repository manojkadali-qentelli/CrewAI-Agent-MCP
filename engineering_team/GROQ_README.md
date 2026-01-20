Switching agents to Groq Llama

What I changed
- Updated `src/engineering_team/config/agents.yaml` so each agent now uses `groq/llama-2` instead of `openai/gpt-4o-mini`.

How to configure your environment
1) Set your Groq API key (replace YOUR_KEY):
   - PowerShell:
     $env:GROQ_API_KEY = 'YOUR_KEY'
   - Or add to `engineering_team/.env`:
     GROQ_API_KEY=YOUR_KEY

2) (Optional) If using a custom Groq endpoint, set:
   GROQ_API_URL=https://api.groq.example

3) Ensure the `groq` Python client is installed in your environment. You already have support libraries installed, but if not:
   pip install groq

Notes & alternatives
- Groq may offer free tiers, but please check their pricing and limits before switching to avoid unexpected costs.
- If you want a fully local, offline option (no external API keys), you can use a local runtime like Ollama and point agents to a local `ollama` model (we have `ollama` dependencies present). To use Ollama instead, change `llm: groq/llama-2` to an appropriate Ollama model identifier (eg `ollama/llama2`) and ensure Ollama is installed and running locally.

Testing
- After setting the environment variable, run the CLI once (or via the UI) and watch logs for successful Groq requests.
- If you hit errors, set `CREWAI_TRACING_ENABLED=true` in `.env` or enable tracing to see provider interaction logs.

Reverting
- To revert to OpenAI, change the `llm` fields in `config/agents.yaml` back to `openai/gpt-4o-mini` and restore `OPENAI_API_KEY` in environment.
