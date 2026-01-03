# Primero, instala la librería: pip install smolagents
from smolagents import CodeAgent, DuckDuckGoSearchTool, HfApiModel

# 1. Definimos las herramientas que el agente puede usar
# En este caso, una herramienta de búsqueda web.
search_tool = DuckDuckGoSearchTool()

# 2. Configuramos el modelo de lenguaje (puedes usar OpenAI, Anthropic o Hugging Face)
model = HfApiModel(model_id="meta-llama/Llama-3.3-70B-Instruct")

# 3. Creamos el agente
# El "CodeAgent" es la tendencia en 2025: la IA escribe y ejecuta 
# pequeños fragmentos de código para ser más exacta.
agent = CodeAgent(
    tools=[search_tool], 
    model=model,
    add_base_tools=True # Permite que el agente haga cálculos matemáticos básicos
)

# 4. ¡A trabajar!
pregunta = "¿Cuál es el precio actual de Bitcoin y qué opinan los analistas para finales de 2025?"
agent.run(pregunta)
