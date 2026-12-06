from typing import TypedDict


class WorkExperience(TypedDict):
    company: str
    jobTitle: str
    jobDescription: str | list[str]


class CVData(TypedDict):
    bio: str
    skills: list[str]
    workExperiences: list[WorkExperience]
