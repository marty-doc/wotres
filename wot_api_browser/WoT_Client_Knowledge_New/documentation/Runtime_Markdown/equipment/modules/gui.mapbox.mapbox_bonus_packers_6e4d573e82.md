# gui.mapbox.mapbox_bonus_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.mapbox.mapbox_bonus_packers
- **Objects:** 18
- **Updated:** 2026-12-02 11:14:34

## Objects

### gui.mapbox.mapbox_bonus_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mapbox/mapbox_bonus_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BlueprintBonusTypes", 
    "BlueprintBonusUIPacker", 
    "BonusUIPacker", 
    "_MapboxBlueprintBonusUIPacker", 
    "first", 
    "getDefaultBonusPackersMap", 
    "getMapboxBonusPacker", 
    "packMapboxRewardModelAndTooltip", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.BlueprintBonusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BLUEPRINTS", 
    "BLUEPRINTS_ANY", 
    "FINAL_BLUEPRINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.getMapboxBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mapbox.mapbox_bonus_packers.packMapboxRewardModelAndTooltip

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

## Relationships

- gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker - **DECLARES_METHOD** -> gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.mapbox.mapbox_bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> gui.mapbox.mapbox_bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BlueprintBonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)