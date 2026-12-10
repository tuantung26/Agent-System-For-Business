from .data_node import node as data
from .email_node import node as email
from .general_node import node as general
from .hr_node import node as hr
from .it_node import node as it
from .rag_node import node as rag

AGENT_NODES = {"hr": hr, "it": it, "rag": rag, "data": data, "email": email, "general": general}
