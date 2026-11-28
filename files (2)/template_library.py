"""A tiny prompt-template library: templates with {placeholders} + reusable personas."""
from string import Formatter


class PromptTemplate:
    """A text template with {placeholders}, e.g. 'Explain {topic} to a {level} student.'"""

    def __init__(self, template: str):
        self.template = template

    @property
    def fields(self):
        """Names of all placeholders in the template."""
        names = [name for _, name, _, _ in Formatter().parse(self.template) if name]
        return list(dict.fromkeys(names))  # remove duplicates, keep order

    def render(self, **values) -> str:
        missing = [f for f in self.fields if f not in values]
        if missing:
            raise ValueError(f"Missing values for placeholders: {missing}")
        return self.template.format(**values)


class Persona:
    """An AI persona = a system prompt (who the AI is) + a user template (what we ask)."""

    def __init__(self, name: str, description: str, system_prompt: str, user_template: str):
        self.name = name
        self.description = description
        self.system_prompt = system_prompt.strip()
        self.user_template = PromptTemplate(user_template)


class PromptLibrary:
    """Stores personas and builds ready-to-send prompts."""

    def __init__(self):
        self._personas = {}

    def register(self, persona: Persona):
        self._personas[persona.name] = persona

    def list_personas(self):
        return list(self._personas.keys())

    def get(self, name: str) -> Persona:
        if name not in self._personas:
            raise KeyError(f"Unknown persona '{name}'. Available: {self.list_personas()}")
        return self._personas[name]

    def build(self, name: str, **values) -> dict:
        """Return {'system': ..., 'user': ...} ready to send to an LLM."""
        persona = self.get(name)
        return {
            "system": persona.system_prompt,
            "user": persona.user_template.render(**values),
        }
