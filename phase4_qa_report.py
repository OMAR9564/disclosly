from dataclasses import dataclass, field
from typing import Literal

Status = Literal["passed", "failed", "skipped"]


@dataclass
class FailureDetail:
    steps: str
    expected: str
    actual: str
    log_line: str


@dataclass
class SectionResult:
    section: str
    status: Status
    note: str = ""
    failures: list[FailureDetail] = field(default_factory=list)


@dataclass
class QAReport:
    os_name: str
    docker_version: str
    provider: Literal["Gemini", "Groq"]
    sections: list[SectionResult]

    def to_github_issue(self) -> str:
        lines = [
            "## Environment",
            f"- **OS:** {self.os_name}",
            f"- **Docker version:** {self.docker_version}",
            f"- **Provider:** {self.provider}",
            "",
            "## Section Results",
        ]
        for item in self.sections:
            note_part = f" — {item.note}" if item.note else ""
            lines.append(f"- **{item.section}:** `{item.status}`{note_part}")

        all_failures = [
            (sec.section, fail)
            for sec in self.sections
            for fail in sec.failures
        ]
        if all_failures:
            lines.extend(["", "## Failures"])
            for sec_name, fail in all_failures:
                lines.extend([
                    f"### {sec_name}",
                    f"- **Steps:** {fail.steps}",
                    f"- **Expected:** {fail.expected}",
                    f"- **Actual:** {fail.actual}",
                    f"- **Log line:** `{fail.log_line}`",
                ])
        return "\n".join(lines)