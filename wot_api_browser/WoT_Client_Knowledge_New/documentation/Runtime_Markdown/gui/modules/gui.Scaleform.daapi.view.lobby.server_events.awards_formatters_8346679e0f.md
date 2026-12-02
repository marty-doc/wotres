# gui.Scaleform.daapi.view.lobby.server_events.awards_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.server_events.awards_formatters
- **Objects:** 78
- **Updated:** 2026-12-02 11:01:52

## Objects

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AwardsPacker", 
    "BattlePassPointsFormatter", 
    "BattlePassStyleProgressFormatter", 
    "BattlePassTextBonusesPacker", 
    "BlueprintsBonusSubtypes", 
    "BlueprintsFormatter", 
    "BonusesHelper", 
    "CrewBookFormatter", 
    "CrewSkinFormatter", 
    "CustomizationsFormatter", 
    "DossierFormatter", 
    "NAMES", 
    "NEW_STYLE_FORMATTED_BONUSES", 
    "NewStyleBonusComposer", 
    "NewStyleBonusFormatter", 
    "OldStyleAwardsPacker", 
    "OldStyleBonusFormatter", 
    "OldStyleBonusesFormatter", 
    "QuestsBonusComposer", 
    "R", 
    "SIMPLE_BONUSES_MAX_ITEMS", 
    "SimpleBonusFormatter", 
    "TextBonusFormatter", 
    "VehiclesFormatter", 
    "_DISPLAYED_AWARDS_COUNT", 
    "_EMPTY_STRING", 
    "_END_LINE_SEPARATOR", 
    "_joinUpToMax", 
    "absolute_import", 
    "backport", 
    "formatBlueprint", 
    "formatters", 
    "getFormattersMap", 
    "getPostBattleAwardsPacker", 
    "getTextFormattersMap", 
    "localizeSkinName", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format", 
    "getFormatters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker._getBonusFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.getFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "accumulateBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "accumulateBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.AwardsPacker"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker._getBonusFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsBonusSubtypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FINAL_FRAGMENT", 
    "NATION_FRAGMENT", 
    "RANDOM_FRAGMENT", 
    "RANDOM_NATIONAL_FRAGMENT", 
    "UNIVERSAL_FRAGMENT", 
    "USE_CONGRATS", 
    "VEHICLE_FRAGMENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ORDER", 
    "accumulateBonuses", 
    "extractFormattedBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.extractFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper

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

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__selectGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus, getters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper.getParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, source, parameter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper.getTextStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_formatBook", 
    "accumulateBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter._formatBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, book, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_formatCrewSkin", 
    "accumulateBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter._formatCrewSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, skin, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "accumulateBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "accumulateBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.LootBoxBonusComposer"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "accumulateBonuses", 
    "extractFormattedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter.extractFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.AwardsPacker"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker._getBonusFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "accumulateBonuses", 
    "extractFormattedBonuses", 
    "getOrder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.extractFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getFormattedBonuses"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter.getFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_packBonus", 
    "_packBonuses", 
    "addFormatter", 
    "getFormattedBonuses", 
    "getPreformattedBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.addFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.getFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.getPreformattedBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SIMPLE_BONUSES_MAX_ITEMS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "accumulateBonuses", 
    "extractFormattedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter.extractFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "accumulateBonuses", 
    "extractFormattedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter.extractFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "accumulateBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter.accumulateBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters._DISPLAYED_AWARDS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters._EMPTY_STRING

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters._END_LINE_SEPARATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

,

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters._joinUpToMax

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.formatBlueprint

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getFormattersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getPostBattleAwardsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getTextFormattersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.localizeSkinName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewSkin)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.getFormatters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker._getBonusFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.LootBoxBonusComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter._formatBook (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.extractFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter.extractFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.extractFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter.extractFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker - **INHERITS** -> gui.server_events.awards_formatters.AwardsPacker (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker._getBonusFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter._formatCrewSkin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter.extractFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer._packBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.getFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.addFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.getPreformattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer._packBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker - **INHERITS** -> gui.server_events.awards_formatters.AwardsPacker (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker._getBonusFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper.getTextStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper.getParameter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter - **INHERITS** -> gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter.getFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsBonusSubtypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)