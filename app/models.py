from pydantic import BaseModel


class Helpdesk(BaseModel):
    id: int
    name: str
    done: bool = False
    archived: str | None = None
