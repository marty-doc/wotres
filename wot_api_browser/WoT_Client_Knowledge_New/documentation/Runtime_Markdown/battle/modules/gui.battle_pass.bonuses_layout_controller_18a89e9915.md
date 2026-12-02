# gui.battle_pass.bonuses_layout_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.bonuses_layout_controller
- **Objects:** 21
- **Updated:** 2026-12-02 11:04:24

## Objects

### gui.battle_pass.bonuses_layout_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/bonuses_layout_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BonusesHelper", 
    "BonusesLayoutConsts", 
    "BonusesLayoutController", 
    "ResMgr", 
    "_DEFAULT_BIG_ICON", 
    "_DEFAULT_VISIBILITY", 
    "_LEAST_PRIORITY_VALUE", 
    "_PRIORITY_CONFIG_FILE", 
    "_xml", 
    "absolute_import", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BonusesHelper__getSubType", 
    "_BonusesHelper__getValue", 
    "_BonusesHelper__selectGetter", 
    "getParameter", 
    "getTextStrings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__selectGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus, getters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesHelper.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source, parameter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesHelper.getTextStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BIG_ICON_KEY", 
    "BOOL_VALUES", 
    "ID_KEY", 
    "INT_VALUES", 
    "LEVEL_KEY", 
    "MAIN_KEYS", 
    "OVERRIDE_KEY", 
    "PRIORITY_KEY", 
    "RARITY", 
    "VISIBILITY_KEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BonusesLayoutController__loadLayout", 
    "_BonusesLayoutController__parseOverride", 
    "_BonusesLayoutController__parseSection", 
    "getBigIcon", 
    "getIsVisible", 
    "getPriority", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__loadLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__parseOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, storage, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__parseSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, storage, name, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getPriority

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller._DEFAULT_BIG_ICON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

None

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller._DEFAULT_VISIBILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller._LEAST_PRIORITY_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.bonuses_layout_controller._PRIORITY_CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/battle_pass_bonuses_layout.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.bonuses_layout_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_pass.bonuses_layout_controller.BonusesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.bonuses_layout_controller.BonusesHelper - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesHelper.getTextStrings (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesHelper - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesHelper - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesHelper - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesHelper - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesHelper.getParameter (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller - **IMPORTS** -> items._xml (Runtime module namespace reference)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.bonuses_layout_controller - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.battle_pass.bonuses_layout_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__parseSection (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getPriority (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__parseOverride (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__loadLayout (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.init (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getBigIcon (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getIsVisible (Runtime class dictionary)