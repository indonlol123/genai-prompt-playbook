"""GenAI Prompt Playbook: penyusun prompt terstruktur."""

from .prompt import PromptSpec, susun_prompt
from .template import TEMPLATE, ambil_template

__all__ = ["PromptSpec", "susun_prompt", "TEMPLATE", "ambil_template"]
