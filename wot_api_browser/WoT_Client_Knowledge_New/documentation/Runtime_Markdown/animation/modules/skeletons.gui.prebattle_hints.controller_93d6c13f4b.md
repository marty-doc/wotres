# skeletons.gui.prebattle_hints.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.prebattle_hints.controller
- **Objects:** 12
- **Updated:** 2026-12-02 11:22:47

## Objects

### skeletons.gui.prebattle_hints.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/prebattle_hints/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IPrebattleHintsControlStrategy", 
    "IPrebattleHintsController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getHintToShow", 
    "hasHintToShow", 
    "onShowHintsWindowSuccess"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.getHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.hasHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.addControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, strategy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.isEnabledForCurrentBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.removeControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.fini (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.addControlStrategy (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.isEnabled (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.getHintToShow (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.hasHintToShow (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller - **IMPORTS** -> typing (Runtime module namespace reference)