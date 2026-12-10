from .data.agent import agent as data
from .email.agent import agent as email
from .general.agent import agent as general
from .hr.agent import agent as hr
from .it.agent import agent as it
from .rag.agent import agent as rag

AGENTS = {"hr": hr, "it": it, "rag": rag, "data": data, "email": email, "general": general}
