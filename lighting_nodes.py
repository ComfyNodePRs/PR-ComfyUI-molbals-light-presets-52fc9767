import json
import os

class PromptStylerAppender:
    @classmethod
    def INPUT_TYPES(s):
        json_path_lighting = os.path.join(os.path.dirname(__file__), "lighting_styles.json")
        json_path_comps = os.path.join(os.path.dirname(__file__), "camera_comps.json")
        
        styles = []
        if os.path.exists(json_path_lighting):
            try:
                with open(json_path_lighting, 'r') as f:
                    data = json.load(f)
                    styles = [item["name"] for item in data] # Keep JSON order to respect the empty entry
            except Exception as e:
                print(f"Error loading lighting JSON: {e}")
        
        if not styles:
            styles = [""]

        comps = []
        if os.path.exists(json_path_comps):
            try:
                with open(json_path_comps, 'r') as f:
                    data = json.load(f)
                    comps = [item["name"] for item in data]
            except Exception as e:
                print(f"Error loading composition JSON: {e}")
        
        if not comps:
            comps = [""]

        return {
            "required": {
                "base_prompt": ("STRING", {"multiline": True, "default": ""}),
                "style_selection": (styles,),
                "composition_selection": (comps,),
            }
        }

    RETURN_TYPES = ("STRING",)
    FUNCTION = "process_prompt"
    CATEGORY = "text/processing"

    def process_prompt(self, base_prompt, style_selection, composition_selection):
        path_lighting = os.path.join(os.path.dirname(__file__), "lighting_styles.json")
        path_comps = os.path.join(os.path.dirname(__file__), "camera_comps.json")
        
        appended_style = ""
        appended_comp = ""
        
        # Look up lighting style prompt
        try:
            with open(path_lighting, 'r') as f:
                data = json.load(f)
                for item in data:
                    if item["name"] == style_selection:
                        appended_style = item["prompt"]
                        break
        except Exception:
            pass

        # Look up composition prompt
        try:
            with open(path_comps, 'r') as f:
                data = json.load(f)
                for item in data:
                    if item["name"] == composition_selection:
                        appended_comp = item["prompt"]
                        break
        except Exception:
            pass

        # Construct final string
        # Filters out empty strings to prevent trailing commas or double spaces
        parts = [base_prompt.strip()]
        if appended_style.strip():
            parts.append(appended_style.strip())
        if appended_comp.strip():
            parts.append(appended_comp.strip())

        result = ", ".join([p for p in parts if p])
        return (result,)