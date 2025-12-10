import os
import json
import folder_paths

# Define the path for the roles file
# We use the current directory of this file
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ROLES_FILE = os.path.join(CURRENT_DIR, "roles.json")

def load_roles():
    if not os.path.exists(ROLES_FILE):
        return {}
    try:
        with open(ROLES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading roles: {e}")
        return {}

def save_roles(roles):
    try:
        with open(ROLES_FILE, 'w', encoding='utf-8') as f:
            json.dump(roles, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error saving roles: {e}")
        return False

class RoleSaver:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "role_name": ("STRING", {"multiline": False, "default": "", "placeholder": "Role Name"}),
                "role_content": ("STRING", {"multiline": True, "default": "", "placeholder": "Paste role prompt here..."}),
                "overwrite_existing": ("BOOLEAN", {"default": False, "label_on": "Overwrite", "label_off": "Protect"}),
                "save_trigger": ("BOOLEAN", {"default": True, "label_on": "Save", "label_off": "Wait"}),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("status",)
    FUNCTION = "save_role"
    CATEGORY = "Role Master"
    OUTPUT_NODE = True

    def save_role(self, role_name, role_content, overwrite_existing, save_trigger):
        if not save_trigger:
            return ("Waiting for save trigger...",)

        role_name = role_name.strip()
        if not role_name or not role_content:
            return ("Error: Name or Content is empty.",)

        roles = load_roles()
        
        if role_name in roles and not overwrite_existing:
            return (f"Error: Role '{role_name}' already exists. Enable overwrite to save.",)
            
        roles[role_name] = role_content
        
        if save_roles(roles):
            return (f"Successfully saved role: {role_name}",)
        else:
            return (f"Failed to save role: {role_name}",)

class RoleLoader:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        roles = load_roles()
        role_list = sorted(list(roles.keys())) if roles else ["None"]
        
        return {
            "required": {
                "role": (role_list,),
                "user_input": ("STRING", {"multiline": True, "default": "", "placeholder": "Input text here..."}),
            },
        }

    RETURN_TYPES = ("STRING", "STRING", "STRING")
    RETURN_NAMES = ("final_prompt", "role_content", "user_input")
    FUNCTION = "process"
    CATEGORY = "Role Master"

    def process(self, role, user_input):
        roles = load_roles()
        role_content = roles.get(role, "")
        
        # Combine role content and user input
        if user_input.strip():
            final_prompt = f"{role_content}\n\n{user_input}"
        else:
            final_prompt = role_content
        
        return (final_prompt, role_content, user_input)

class RoleLoaderTime:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        roles = load_roles()
        # Keep insertion order (Time)
        role_list = list(roles.keys()) if roles else ["None"]
        
        return {
            "required": {
                "role": (role_list,),
                "user_input": ("STRING", {"multiline": True, "default": "", "placeholder": "Input text here..."}),
            },
        }

    RETURN_TYPES = ("STRING", "STRING", "STRING")
    RETURN_NAMES = ("final_prompt", "role_content", "user_input")
    FUNCTION = "process"
    CATEGORY = "Role Master"

    def process(self, role, user_input):
        roles = load_roles()
        role_content = roles.get(role, "")
        
        if user_input.strip():
            final_prompt = f"{role_content}\n\n{user_input}"
        else:
            final_prompt = role_content
        
        return (final_prompt, role_content, user_input)

class RoleDeleter:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        roles = load_roles()
        role_list = sorted(list(roles.keys())) if roles else ["None"]
        
        return {
            "required": {
                "role": (role_list,),
                "delete_trigger": ("BOOLEAN", {"default": False, "label_on": "Delete", "label_off": "Wait"}),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("status",)
    FUNCTION = "delete_role"
    CATEGORY = "Role Master"
    OUTPUT_NODE = True

    def delete_role(self, role, delete_trigger):
        if not delete_trigger:
            return ("Waiting for delete trigger...",)

        if role == "None":
            return ("No role selected.",)

        roles = load_roles()
        if role in roles:
            del roles[role]
            if save_roles(roles):
                return (f"Successfully deleted role: {role}",)
            else:
                return (f"Failed to save changes after deleting: {role}",)
        else:
            return (f"Role not found: {role}",)

# Node class mappings
NODE_CLASS_MAPPINGS = {
    "RoleSaver": RoleSaver,
    "RoleLoader": RoleLoader,
    "RoleLoaderTime": RoleLoaderTime,
    "RoleDeleter": RoleDeleter
}

# Node display name mappings
NODE_DISPLAY_NAME_MAPPINGS = {
    "RoleSaver": "Role Saver",
    "RoleLoader": "Role Loader (A-Z)",
    "RoleLoaderTime": "Role Loader (Time)",
    "RoleDeleter": "Role Deleter"
}
