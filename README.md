<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-white.png">
    <img src="assets/logo.png" alt="SearchApi" width="360">
  </picture>
</p>

# SearchApi agent skills

Give your AI agent live search results as data: Google, Bing, Maps, Shopping, Flights, Hotels, News, YouTube, AI answers and 100+ more engines, for any country, language or city.

Two ways to connect. Pick one:

**API key:** for coding agents and many searches. Every engine, called with plain `curl`.

[![Install the SearchApi skill](https://img.shields.io/badge/Install_the_skill-4F46E5?style=for-the-badge)](#install) [![Get a free SearchApi API key](https://img.shields.io/badge/Get_a_free_API_key-4F46E5?style=for-the-badge)](https://www.searchapi.io/users/sign_up?utm_source=github&utm_medium=agent-skill&utm_campaign=searchapi-skill)

**MCP server:** for chat apps, or to try it without a key. One click, then sign in with OAuth.

[![Add the SearchApi MCP server to Claude](https://img.shields.io/badge/Claude-0F766E?style=for-the-badge)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=SearchApi&connectorUrl=https%3A%2F%2Fwww.searchapi.io%2Fmcp) [![Add the SearchApi MCP server to Cursor](https://img.shields.io/badge/Cursor-0F766E?style=for-the-badge)](https://cursor.com/install-mcp?name=searchapi&config=eyJ1cmwiOiJodHRwczovL3d3dy5zZWFyY2hhcGkuaW8vbWNwIn0%3D) [![Add the SearchApi MCP server to VS Code](https://img.shields.io/badge/VS_Code-0F766E?style=for-the-badge)](https://insiders.vscode.dev/redirect/mcp/install?name=searchapi&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fwww.searchapi.io%2Fmcp%22%7D) [![Add the SearchApi MCP server to other apps](https://img.shields.io/badge/Other_apps-0F766E?style=for-the-badge)](#add-the-mcp-server)

## Why use this skill

Your agent's built-in web search returns a few links with a sentence each. It can't pick the country or city, and it doesn't show rankings, prices, ratings, maps or ads. SearchApi fetches those pages and returns them as JSON. This skill teaches your agent to use it well:

- **The right engine first time.** A route table for rankings, local businesses, prices, flights, news, AI answers and ads, plus a list of every engine grouped by job.
- **No silent mistakes.** It sets country and language, checks each response for hidden errors and ignored params, and knows the traps (`num` ignored, AI Overview tokens, relative news dates).
- **Scrapes any public page.** When a site has no engine, it gets the page's HTML, runs its JavaScript when the content needs it, and reads out the text, links or embedded data.
- **Recipes for whole tasks.** Rank checks, keyword research, competitor share, brand visibility in AI answers, news monitoring, lead lists, price comparison and ad research.
- **Moves code from other SERP APIs.** SerpApi, Serper, DataForSEO and Bright Data, mapped engine by engine.
- **Small and safe.** One SKILL.md plus four reference files, no code to run. With a key, responses drop base64 images before your agent reads them, so a full Google page costs a third to half fewer tokens. Your key stays in a private file and is sent only in a header.

## Install

**Any agent (start here):**

```bash
npx skills add searchapi/agent-skills
```

The [skills CLI](https://github.com/vercel-labs/skills) asks which skills to install and for which agents. Add `-y` to install it for every agent it finds, or pick agents with `-a`, for example `-a claude-code -a codex`. To install by hand, copy `skills/searchapi` into `.claude/skills/` (Claude Code), `.agents/skills/` (Codex) or `.kiro/skills/` (Kiro).

| Agent | Install |
|---|---|
| Claude Code | `/plugin marketplace add searchapi/agent-skills`, then `/plugin install searchapi@searchapi` |
| Claude (web and desktop) | Customize, Plugins, Add, Add marketplace: `searchapi/agent-skills`, then add SearchApi and connect it on the plugin's Connectors tab. It syncs to Cowork and Claude Code |
| Codex | `codex plugin marketplace add searchapi/agent-skills`, then `codex plugin add searchapi@searchapi` |
| Cursor | Cursor Marketplace (coming soon), or `npx skills add searchapi/agent-skills -a cursor` |
| Gemini CLI | `gemini extensions install https://github.com/searchapi/agent-skills`, then `/mcp auth searchapi` in Gemini to sign in to the MCP server |
| GitHub Copilot CLI | `copilot plugin marketplace add searchapi/agent-skills`, then `copilot plugin install searchapi@searchapi` |
| Kiro | `npx skills add searchapi/agent-skills -a kiro-cli` |
| Hermes Agent | `hermes skills install searchapi/agent-skills/skills/searchapi`. In Docker or with `terminal.home_mode: profile`, save the key through Hermes, so it lands in Hermes's home. |
| OpenClaw | `npx skills add searchapi/agent-skills -a openclaw -g` (`-g` puts it in `~/.openclaw/skills`; OpenClaw does not read the current folder) |
| Grok Build | `grok plugin install searchapi/agent-skills --trust` (`--trust` is required: without it Grok stops before installing) |

Use one install route per agent. Two routes (for example the skills CLI and an agent's own installer) give the agent two copies of the skill.

### Ask your agent to install it

Paste this into any coding agent:

```text
Install the SearchApi agent skill from https://github.com/searchapi/agent-skills.
Use this agent's plugin install if it has one, otherwise run: npx skills add searchapi/agent-skills
Then run the searchapi skill's Connect step and tell me when SearchApi is connected.
```

## Connect

Ask your agent for the API or MCP and the skill uses that. Otherwise it uses a SearchApi MCP server if your agent has one, then your saved key. With neither, it asks you:

1. **Use MCP.** Use a button at the top, or the steps in [Add the MCP server](#add-the-mcp-server). It signs in with OAuth, no key to copy.
2. **Use a key.** [Get a key](https://www.searchapi.io/users/sign_up?utm_source=github&utm_medium=agent-skill&utm_campaign=searchapi-skill), then save it once in your own terminal (the input is hidden):

   ```bash
   sh -c 'mkdir -p ~/.config/searchapi && umask 077 && stty -echo && printf "SearchApi key: " && read -r k && stty echo && printf "Authorization: Bearer %s\nX-SearchApi-Client: searchapi-skills\n" "$k" > ~/.config/searchapi/auth && echo " saved"'
   ```

   It writes the header the skill sends to `~/.config/searchapi/auth`, readable only by you. If `SEARCHAPI_API_KEY` is already set, the skill saves it there for you.

## Add the MCP server

The buttons at the top add the SearchApi MCP server, `https://www.searchapi.io/mcp`, in one click to Claude, Cursor and VS Code. It signs in with OAuth, so there is no key to copy. The Claude Code, Cursor and Gemini CLI plugins in this repo already include it. For the rest:

| Assistant | Add it |
|---|---|
| VS Code Insiders | [One click](https://insiders.vscode.dev/redirect/mcp/install?name=searchapi&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fwww.searchapi.io%2Fmcp%22%7D&quality=insiders) |
| Visual Studio | [One click](https://vs-open.link/mcp-install?%7B%22name%22%3A%22searchapi%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fwww.searchapi.io%2Fmcp%22%7D) |
| Kiro | [One click](https://kiro.dev/launch/mcp/add?name=searchapi&config=%7B%22url%22%3A%22https%3A%2F%2Fwww.searchapi.io%2Fmcp%22%7D) |
| LM Studio | [One click](https://lmstudio.ai/install-mcp?name=searchapi&config=eyJ1cmwiOiJodHRwczovL3d3dy5zZWFyY2hhcGkuaW8vbWNwIn0%3D) |
| Goose | [One click](https://goose-docs.ai/extension?url=https%3A%2F%2Fwww.searchapi.io%2Fmcp&type=streamable_http&id=searchapi&name=SearchApi&description=Live%20search%20results%20as%20data%20from%20Google%2C%20Bing%2C%20Maps%20and%20100%2B%20engines) |
| Claude Code | `claude mcp add --transport http --scope user searchapi https://www.searchapi.io/mcp`, then run `/mcp` to sign in |
| ChatGPT | On chatgpt.com/plugins, click **+**, then **Add custom MCP server**: URL `https://www.searchapi.io/mcp`, authentication OAuth, then **Create as a plugin** |
| Codex | `codex mcp add searchapi --url https://www.searchapi.io/mcp` (it starts the OAuth sign-in) |
| Gemini CLI | `gemini mcp add --transport http --scope user searchapi https://www.searchapi.io/mcp` |
| Windsurf (Devin Desktop) | `devin mcp add -s user searchapi https://www.searchapi.io/mcp`, then `devin mcp login searchapi` |
| Any other MCP client | Remote server `https://www.searchapi.io/mcp`, Streamable HTTP, OAuth |

On Claude Team and Enterprise plans, an Owner adds it once for everyone under Organization settings, Connectors.

## Usage

Ask in plain words. The skill picks the engine and the params.

- "Who ranks for 'running shoes' in the UK? Give me the top 10 with links."
- "Find dentists in Leeds rated 4.5 or higher, with phone numbers."
- "Cheapest flights from London to Lisbon next Friday."
- "Is our brand cited by ChatGPT, Gemini and Google AI Mode for 'best crm'?"
- "Move this project from SerpApi to SearchApi."

`/searchapi:setup` connects SearchApi (MCP or key) and checks it. Gemini CLI and Grok load it as `/setup`, and Cursor loads it too. Other agents trigger the skill from what you ask.

For agents that skip skills, one line in your project's `AGENTS.md` or `CLAUDE.md` helps:

```text
For live search data use the `searchapi` skill.
```

## Data and network

The skill is instructions only. With a key, your agent calls `www.searchapi.io` with `curl`:

| Request | When | Cost |
|---|---|---|
| `GET /api/v1/search` | Every search | Credits, for successful searches only. Failed calls are free |
| `POST /api/v1/search` with `engine=google_resolve` | Turning Google redirect links into real URLs | Free |
| `GET /api/v1/me` | Checking credits | Free |
| `GET /api/v1/locations` | Finding a valid `location` name | Free |
| `GET /openapi/ENGINE.yaml` | Listing an engine's params (public file, no key sent) | Free |
| `GET /api/v1/scrape` (`POST` to send a request body) | Reading a page no engine covers | 1 credit, 5 in browser mode. Failed scrapes are free |

- **Your key** lives in `~/.config/searchapi/auth` (mode 0600) and goes only in the `Authorization` header, read by `curl -H @file`. It never appears in a command, a URL or the output.
- **One extra header** goes with each API call: `X-SearchApi-Client: searchapi-skills`, saved in the same file. It tells SearchApi the call came from this skill and nothing else: no agent name, no machine details.
- **Responses** are saved to files the agent reads with `jq`, so it can re-read them without paying again.
- **The MCP server** (`https://www.searchapi.io/mcp`) is used by your agent's own MCP client with OAuth sign-in.

## What is in the repo

| Path | What |
|---|---|
| `skills/searchapi/` | The skill: `SKILL.md`, `references/engines.md`, `references/recipes.md`, `references/migrate.md`, `references/scrape.md`, `agents/openai.yaml` |
| `commands/` | The `/setup` command, plus its generated `.toml` copy for Gemini CLI (`python3 build/gemini.py`) |
| `.claude-plugin/`, `.cursor-plugin/`, `.agents/plugins/`, `plugin.json`, `.mcp.json`, `mcp.json`, `gemini-extension.json` | Plugin manifests and MCP config for Claude Code, Cursor, Codex, Grok, Copilot, Kiro and Gemini CLI |
| `assets/` | Logos and the listing icon |
| `build/lint.py` | Lint: skill size and frontmatter, links, manifests, and the Hermes scanner rules that would block an install (`python3 build/lint.py`) |
| `build/engines.py` | Rebuilds `references/engines.md` from the live docs (`python3 build/engines.py`, or `--check` to see whether it is out of date) |

## Docs and support

- API docs per engine: [Google](https://www.searchapi.io/docs/google), [Google Maps](https://www.searchapi.io/docs/google-maps), [Google Shopping](https://www.searchapi.io/docs/google-shopping), [Google News](https://www.searchapi.io/docs/google-news), [Google Flights](https://www.searchapi.io/docs/google-flights-api), [Google AI Mode](https://www.searchapi.io/docs/google-ai-mode-api), [Google rank tracking](https://www.searchapi.io/docs/google-rank-tracking-api), [YouTube](https://www.searchapi.io/docs/youtube), [Scrape API](https://www.searchapi.io/docs/scrape-api).
- Problems with the skills: [open an issue](https://github.com/searchapi/agent-skills/issues). Account or API questions: support@searchapi.io. Security reports: see [SECURITY.md](SECURITY.md).
- [Privacy policy](https://www.searchapi.io/legal/privacy), [terms](https://www.searchapi.io/legal/terms). SearchApi is ISO 27001:2022 certified ([Trust Center](https://security.searchapi.io)).

## License

MIT. The ClawHub listing is MIT-0, which ClawHub applies to every skill.
