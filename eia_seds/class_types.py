from typing import TypedDict, List


class Daum(TypedDict):
    period: str
    seriesId: str
    seriesDescription: str
    stateId: str
    stateDescription: str
    value: str
    unit: str


class Response(TypedDict):
    total: str
    dateFormat: str
    frequency: str
    data: List[Daum]
    description: str


class SedsDataFormat(TypedDict):
    response: Response
