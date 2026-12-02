# gui.limited_ui.lui_tutorial_hints

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.limited_ui.lui_tutorial_hints
- **Objects:** 17
- **Updated:** 2026-12-02 11:14:24

## Objects

### gui.limited_ui.lui_tutorial_hints

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/limited_ui/lui_tutorial_hints.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ILimitedUIController", 
    "LUI_RULES", 
    "LimitedUIHintChecker", 
    "dependency"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tutorial_hints.ILimitedUIController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliasId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker"
}

**Additional Topics:** User Interface

## Relationships

- gui.limited_ui.lui_tutorial_hints - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isInited (Runtime property descriptor)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.version (Runtime property descriptor)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.limited_ui.lui_tutorial_hints.ILimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_tutorial_hints.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker - **DECLARES_METHOD** -> gui.limited_ui.lui_tutorial_hints.LimitedUIHintChecker.check (Runtime class dictionary)