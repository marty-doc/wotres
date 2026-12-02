# skeletons.gui.prebattle_hints.newbie_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.prebattle_hints.newbie_controller
- **Objects:** 9
- **Updated:** 2026-12-02 11:22:47

## Objects

### skeletons.gui.prebattle_hints.newbie_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/prebattle_hints/newbie_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "INewbiePrebattleHintsController", 
    "IPrebattleHintsControlStrategy", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.onConfirmationWindowShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy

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

### skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.getHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.hasHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController - **INHERITS** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy (Runtime class __bases__)
- skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.fini (Runtime class dictionary)
- skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.onConfirmationWindowShown (Runtime class dictionary)
- skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.isEnabled (Runtime class dictionary)
- skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.getHintToShow (Runtime class dictionary)
- skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.hasHintToShow (Runtime class dictionary)
- skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy - **DECLARES_METHOD** -> skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess (Runtime class dictionary)