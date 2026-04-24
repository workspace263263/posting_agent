from dataclasses import asdict, dataclass


@dataclass
class JobGenerationResult:
    job_description: str
    linkedin_version: str
    indeed_version: str

    def to_dict(self) -> dict:
        return asdict(self)
