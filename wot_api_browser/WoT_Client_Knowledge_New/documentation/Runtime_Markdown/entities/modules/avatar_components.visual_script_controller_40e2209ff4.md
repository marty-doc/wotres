# avatar_components.visual_script_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/avatar_components.visual_script_controller
- **Objects:** 6
- **Updated:** 2026-12-02 10:57:28

## Objects

### avatar_components.visual_script_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/avatar_components/visual_script_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "VSE", 
    "VisualScriptController", 
    "absolute_import", 
    "pickle"
  ]
}

### avatar_components.visual_script_controller.VisualScriptController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "handleKey", 
    "handleScriptEventFromServer", 
    "onBecomeNonPlayer", 
    "onBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.visual_script_controller.VisualScriptController.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.visual_script_controller.VisualScriptController"
}

### avatar_components.visual_script_controller.VisualScriptController.handleScriptEventFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, params, targetAspects, eventScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.visual_script_controller.VisualScriptController"
}

### avatar_components.visual_script_controller.VisualScriptController.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.visual_script_controller.VisualScriptController"
}

### avatar_components.visual_script_controller.VisualScriptController.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.visual_script_controller.VisualScriptController"
}

## Relationships

- avatar_components.visual_script_controller - **IMPORTS** -> VSE (Runtime module namespace reference)
- avatar_components.visual_script_controller.VisualScriptController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.visual_script_controller.VisualScriptController - **DECLARES_METHOD** -> avatar_components.visual_script_controller.VisualScriptController.handleScriptEventFromServer (Runtime class dictionary)
- avatar_components.visual_script_controller.VisualScriptController - **DECLARES_METHOD** -> avatar_components.visual_script_controller.VisualScriptController.onBecomePlayer (Runtime class dictionary)
- avatar_components.visual_script_controller.VisualScriptController - **DECLARES_METHOD** -> avatar_components.visual_script_controller.VisualScriptController.handleKey (Runtime class dictionary)
- avatar_components.visual_script_controller.VisualScriptController - **DECLARES_METHOD** -> avatar_components.visual_script_controller.VisualScriptController.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.visual_script_controller - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)