from typing import List
from pydantic import BaseModel
from typing import Tuple

class BuildData(BaseModel):
    num_eqs: int 
    variables: Tuple[str, ...]
    equations: List[str]