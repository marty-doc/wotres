# story_mode.gui.shared.packers.bonus

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.shared.packers.bonus
- **Objects:** 34
- **Updated:** 2026-12-02 11:23:02

## Objects

### story_mode.gui.shared.packers.bonus

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/shared/packers/bonus.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BonusUIPacker", 
    "ItemBonusUIPacker", 
    "ItemsBonusFormatter", 
    "SMItemBonusUIPacker", 
    "SMItemsBonusFormatter", 
    "absolute_import", 
    "getDefaultBonusPackersMap", 
    "getDefaultFormattersMap", 
    "getSMBonusPacker", 
    "getSMBonusPackersMap", 
    "getSMFormattersMap", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.BonusUIPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.BonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_itemsSortFunction", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._itemsSortFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel", 
    "_getHighlightIcon", 
    "_getHighlightType", 
    "_getImages", 
    "_getItems", 
    "_getOverlayIcon", 
    "_getOverlayType", 
    "_getUserName", 
    "getTooltip"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getOverlayIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_itemsSortFunction"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker._itemsSortFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getItems"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.ItemsBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter._getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.getDefaultFormattersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.getSMBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.getSMBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.packers.bonus.getSMFormattersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.ItemsBonusFormatter (Runtime class __bases__)
- story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter._getItems (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._pack (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.shared.packers.bonus.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.packers.bonus.BonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.BonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.BonusUIPacker.getToolTip (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.BonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.BonusUIPacker.getContentId (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.BonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.BonusUIPacker.getPackers (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.BonusUIPacker - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.BonusUIPacker.pack (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemsBonusFormatter.getTooltip (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._format (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getUserName (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getItems (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getHighlightIcon (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter - **DECLARES_METHOD** -> story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getImages (Runtime class dictionary)