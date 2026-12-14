
from langgraph.graph import StateGraph, START, END

from app.ai.state import ComuniLabState
from app.ai.agents import diagnosticar, diseñar, auditar


# 1. Crear el constructor del grafo
builder = StateGraph(ComuniLabState)


# 2. Registrar los tres agentes como nodos
builder.add_node("diagnosticador", diagnosticar)
builder.add_node("diseñador", diseñar)
builder.add_node("auditor", auditar)


# 3. Conectar los nodos en orden
builder.add_edge(START, "diagnosticador")
builder.add_edge("diagnosticador", "diseñador")
builder.add_edge("diseñador", "auditor")
builder.add_edge("auditor", END)


# 4. Compilar el grafo
comunilab_graph = builder.compile()
