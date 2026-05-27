from typing import Literal
from pydantic import BaseModel, Field

CommitType = Literal[
    "feat", "fix", "refactor", "chore",
    "docs", "test", "style", "ci", "perf", "revert"
]

class ConventionalCommit(BaseModel):
    type: CommitType
    scope: str | None = Field(default=None)
    description: str = Field(max_length=72)
    body: str | None = Field(default=None)
    breaking_change: str | None = Field(default=None)

    def format(self) -> str:
        header = self.type
        if self.scope:
            header += f"({self.scope})"
        if self.breaking_change:
            header += "!"
        header += f": {self.description}"

        parts = [header]
        if self.body:
            parts.append(f"\n{self.body}")
        if self.breaking_change:
            parts.append(f"\nBREAKING CHANGE: {self.breaking_change}")
        return "\n".join(parts)
