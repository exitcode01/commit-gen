from openai import AsyncOpenAI
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIModel

from .config import get_api_key, get_model
from .models import ConventionalCommit
from .tools import get_branch_name, get_recent_commits, get_staged_diff

SYSTEM_PROMPT = """\
You are a git commit message generator. You follow the Conventional Commits specification strictly.

Workflow — always follow this order:
1. Call get_staged_diff to understand what changed
2. Call get_branch_name for feature/fix context
3. Call get_recent_commits to match the project's existing commit style
4. Return a structured commit message

Type guide:
- feat: new user-facing feature
- fix: bug fix
- refactor: restructure without behavior change
- chore: maintenance, deps, tooling
- docs: documentation only
- test: add or fix tests
- style: formatting, whitespace (no logic change)
- ci: pipeline / CI config
- perf: performance improvement
- revert: revert a previous commit

Rules:
- description: imperative mood, max 72 chars ("add" not "added", "fix" not "fixed")
- scope: the affected module/directory; omit if the change is broad
- breaking_change: set if a public API is removed, renamed, or incompatibly changed
- body: explain WHY, not WHAT — omit if obvious
"""


def create_agent() -> Agent:
    client = AsyncOpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=get_api_key(),
        default_headers={
            "HTTP-Referer": "https://github.com/commit-gen",
            "X-Title": "commit-gen",
        },
    )
    model = OpenAIModel(get_model(), openai_client=client)

    return Agent(
        model=model,
        result_type=ConventionalCommit,
        system_prompt=SYSTEM_PROMPT,
        tools=[get_staged_diff, get_recent_commits, get_branch_name],
    )
