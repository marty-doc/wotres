# gui.Scaleform.daapi.view.common.settings.mixins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.common.settings.mixins
- **Objects:** 5
- **Updated:** 2026-12-02 11:00:56

## Objects

### gui.Scaleform.daapi.view.common.settings.mixins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/common/settings/mixins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LayerVisibilityMixin", 
    "WindowLayer", 
    "_LAYERS", 
    "absolute_import", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin"
}

### gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin"
}

### gui.Scaleform.daapi.view.common.settings.mixins.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.common.settings.mixins.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.mixins - **IMPORTS** -> typing (Runtime module namespace reference)