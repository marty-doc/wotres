# gui.prebattle_hints

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.prebattle_hints
- **Objects:** 37
- **Updated:** 2026-12-02 11:15:50

## Objects

### gui.prebattle_hints

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prebattle_hints/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "INewbiePrebattleHintsController", 
    "IPrebattleHintsController", 
    "NewbiePrebattleHintsController", 
    "PrebattleHintsController", 
    "controller", 
    "controllersConfig", 
    "newbie_controller"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prebattle_hints.INewbiePrebattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "isEnabled", 
    "onConfirmationWindowShown"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.INewbiePrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.INewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.INewbiePrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.INewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.INewbiePrebattleHintsController.onConfirmationWindowShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.INewbiePrebattleHintsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.IPrebattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.IPrebattleHintsController.addControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, strategy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.IPrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.IPrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.IPrebattleHintsController.isEnabledForCurrentBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.IPrebattleHintsController.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.IPrebattleHintsController.removeControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.IPrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.NewbiePrebattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_NewbiePrebattleHintsController__connMgr", 
    "_NewbiePrebattleHintsController__hintsCtrl", 
    "_NewbiePrebattleHintsController__isUserSettingEnabled", 
    "_NewbiePrebattleHintsController__itemsCache", 
    "_NewbiePrebattleHintsController__onDisconnected", 
    "_NewbiePrebattleHintsController__onItemsCacheSynced", 
    "_NewbiePrebattleHintsController__onLobbyInited", 
    "_NewbiePrebattleHintsController__setDefaultPrefs", 
    "_NewbiePrebattleHintsController__settings", 
    "_NewbiePrebattleHintsController__settingsCache", 
    "fini", 
    "getHintToShow", 
    "hasHintToShow", 
    "isEnabled", 
    "onConfirmationWindowShown", 
    "onShowHintsWindowSuccess"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__isUserSettingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onItemsCacheSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__setDefaultPrefs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.NewbiePrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.NewbiePrebattleHintsController.getHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.NewbiePrebattleHintsController.hasHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.NewbiePrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.NewbiePrebattleHintsController.onConfirmationWindowShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.NewbiePrebattleHintsController.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.NewbiePrebattleHintsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.PrebattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PrebattleHintsController__gameplayLogic", 
    "_PrebattleHintsController__getControlStrategy", 
    "_PrebattleHintsController__handleBattleLoading", 
    "_PrebattleHintsController__onBattleSessionStart", 
    "_PrebattleHintsController__onBattleSessionStop", 
    "_PrebattleHintsController__sessionProvider", 
    "_PrebattleHintsController__showHintsWindow", 
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__getControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__handleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__onBattleSessionStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__onBattleSessionStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__showHintsWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prebattle_hints.PrebattleHintsController.addControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, strategy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.PrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.PrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.PrebattleHintsController.isEnabledForCurrentBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.PrebattleHintsController.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.PrebattleHintsController.removeControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.PrebattleHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prebattle_hints.controllersConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.prebattle_hints.PrebattleHintsController - **INHERITS** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsController (Runtime class __bases__)
- gui.prebattle_hints.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__showHintsWindow (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__getControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.PrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.PrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__onBattleSessionStop (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.PrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__onBattleSessionStart (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.PrebattleHintsController._PrebattleHintsController__handleBattleLoading (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.PrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.PrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.PrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController - **INHERITS** -> skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController (Runtime class __bases__)
- gui.prebattle_hints.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__setDefaultPrefs (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.NewbiePrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onItemsCacheSynced (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onLobbyInited (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.NewbiePrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.NewbiePrebattleHintsController.onConfirmationWindowShown (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__isUserSettingEnabled (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.NewbiePrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.NewbiePrebattleHintsController.getHintToShow (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.NewbiePrebattleHintsController._NewbiePrebattleHintsController__onDisconnected (Runtime class dictionary)
- gui.prebattle_hints.NewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.NewbiePrebattleHintsController.hasHintToShow (Runtime class dictionary)
- gui.prebattle_hints - **IMPORTS** -> gui.prebattle_hints.controller (Runtime module namespace reference)
- gui.prebattle_hints.INewbiePrebattleHintsController - **INHERITS** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy (Runtime class __bases__)
- gui.prebattle_hints.INewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.INewbiePrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.INewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.INewbiePrebattleHintsController.onConfirmationWindowShown (Runtime class dictionary)
- gui.prebattle_hints.INewbiePrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.INewbiePrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.IPrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.IPrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.IPrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.IPrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.IPrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.prebattle_hints.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.IPrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints - **IMPORTS** -> gui.prebattle_hints.newbie_controller (Runtime module namespace reference)