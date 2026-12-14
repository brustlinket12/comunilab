from typing import TypedDict


class ComuniLabState(TypedDict, total=False):
    context: dict
    evidence: list
    diagnosis: dict
    action_plan: dict
    audit: dict
