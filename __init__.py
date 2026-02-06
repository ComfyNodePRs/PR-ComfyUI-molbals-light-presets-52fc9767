from .lighting_nodes import PromptStylerAppender

NODE_CLASS_MAPPINGS = {
    "PromptStylerAppender": PromptStylerAppender
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptStylerAppender": "Prompt Style Appender"
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]