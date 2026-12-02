# gui.Scaleform.framework.ScopeTemplates

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.ScopeTemplates
- **Objects:** 18
- **Updated:** 2026-12-02 11:03:22

## Objects

### gui.Scaleform.framework.ScopeTemplates

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/ScopeTemplates.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DEFAULT_SCOPE", 
    "DYNAMIC_SCOPE", 
    "GLOBAL_SCOPE", 
    "GlobalScope", 
    "LOBBY_SUB_SCOPE", 
    "LOBBY_TOP_SUB_SCOPE", 
    "MultipleScope", 
    "SCOPE_TYPE", 
    "SimpleScope", 
    "SoftException", 
    "TOP_WINDOW_SCOPE", 
    "VIEW_SCOPE", 
    "VIEW_TYPES_TO_SCOPES", 
    "WINDOW_SCOPE", 
    "WINDOW_VIEWED_MULTISCOPE", 
    "WindowLayer", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.DYNAMIC_SCOPE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.framework.ScopeTemplates.GlobalScope"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.GLOBAL_SCOPE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.framework.ScopeTemplates.GlobalScope"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.GlobalScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRecommendedScopeData"
  ], 
  "bases": [
    "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.GlobalScope.getRecommendedScopeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.GlobalScope"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.MultipleScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.SCOPE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT", 
    "DYNAMIC", 
    "FULLSCREEN", 
    "GLOBAL", 
    "LOBBY_SUB", 
    "LOBBY_TOP_SUB", 
    "TOP_WINDOW", 
    "VIEW", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_VIEWED_MULTISCOPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.SimpleScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_SimpleScope__dependencedScopes", 
    "_SimpleScope__parentScope", 
    "_SimpleScope__scopeType", 
    "_setParentScope", 
    "addDependencedScope", 
    "getRecommendedScopeData", 
    "getScopeType", 
    "isInScope", 
    "isOwnerFor", 
    "searchOwnersFor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.SimpleScope._setParentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.addDependencedScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, simpleScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.getRecommendedScopeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.getScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.isInScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scopeType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.isOwnerFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.searchOwnersFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.ScopeTemplates.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.ScopeTemplates.WINDOW_VIEWED_MULTISCOPE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.framework.ScopeTemplates.MultipleScope"
}

### gui.Scaleform.framework.ScopeTemplates.WindowLayer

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

- gui.Scaleform.framework.ScopeTemplates.SimpleScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeTemplates.SimpleScope.getScopeType (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeTemplates.SimpleScope.searchOwnersFor (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeTemplates.SimpleScope.isInScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeTemplates.SimpleScope.getRecommendedScopeData (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeTemplates.SimpleScope.isOwnerFor (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeTemplates.SimpleScope.addDependencedScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeTemplates.SimpleScope._setParentScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates.SCOPE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.framework.ScopeTemplates.GlobalScope (Instance found in module global namespace)
- gui.Scaleform.framework.ScopeTemplates - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.framework.ScopeTemplates.GlobalScope (Instance found in module global namespace)
- gui.Scaleform.framework.ScopeTemplates.GlobalScope - **INHERITS** -> gui.Scaleform.framework.ScopeTemplates.SimpleScope (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates.GlobalScope - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeTemplates.GlobalScope.getRecommendedScopeData (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.MultipleScope - **INHERITS** -> gui.Scaleform.framework.ScopeTemplates.SimpleScope (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.framework.ScopeTemplates.MultipleScope (Instance found in module global namespace)