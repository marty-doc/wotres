# advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers
- **Objects:** 24
- **Updated:** 2026-12-02 10:57:23

## Objects

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/progression_reward_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseLootboxTokensPacker", 
    "LOOTBOX_TOKEN_PREFIX", 
    "LootboxTokensPacker", 
    "ProgressionBonusUIPacker", 
    "R", 
    "TooltipData", 
    "absolute_import", 
    "getProgressionBonusMapping", 
    "getProgressionBonusPacker", 
    "typing"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_adventController", 
    "_getContentId", 
    "_pack", 
    "getCustomToolTip", 
    "packTooltipPayload"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker.getCustomToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker.packTooltipPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getContentId", 
    "getCustomToolTip"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker.getCustomToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getCustomToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BonusUIPacker"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker.getCustomToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, XML and Game Configuration, User Interface, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.getProgressionBonusMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.getProgressionBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker.packTooltipPayload (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker._pack (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._make (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialArgs (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._asdict (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isSpecial (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._replace (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialAlias (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.tooltip (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers - **IMPORTS** -> typing (Runtime module namespace reference)