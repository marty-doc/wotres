# holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers
- **Objects:** 74
- **Updated:** 2026-12-02 11:19:22

## Objects

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BaseBonusUIPacker", 
    "BonusUIPacker", 
    "CurrentHOConstants", 
    "CurrentToyInfo", 
    "HOCurrency", 
    "HOLootBoxCurrenciesBonusUIPacker", 
    "HOLootBoxSimpleBonusUIPacker", 
    "HOToyBonusUIPacker", 
    "HO_RANDOM_RESOURCE", 
    "HO_TOYS", 
    "HO_TREE_COLORS", 
    "LootBoxCurrenciesBonusUIPacker", 
    "LootBoxSimpleBonusUIPacker", 
    "R", 
    "RandomHOToysPacker", 
    "SimpleBonusUIPacker", 
    "TooltipData", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "defaultdict", 
    "getDefaultBonusPackersMap", 
    "getHolidayOpsLootBoxesBonusPacker", 
    "getLootBoxesBonusPackerMap", 
    "getPreparedBonusModel", 
    "makeTooltip"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker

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

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentHOConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_CurrentToyInfo__sortPriority", 
    "getSortPriority", 
    "getToyObject"
  ], 
  "bases": [
    "holiday_ops.toy_info._BackportToyInfo"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo.getSortPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo.getToyObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOCurrency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_packers.LootBoxCurrenciesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_packers.LootBoxSimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_HOToyBonusUIPacker__eventName", 
    "_HOToyBonusUIPacker__mergeToys", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus", 
    "init"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._HOToyBonusUIPacker__mergeToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, toys)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, toyId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HO_RANDOM_RESOURCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hoRandomResource

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HO_TOYS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hoToys

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HO_TREE_COLORS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hoTreeColors

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LootBoxCurrenciesBonusUIPacker__eventName", 
    "_getContentId", 
    "_packSingleBonus", 
    "init"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LootBoxSimpleBonusUIPacker__eventName", 
    "_getToolTip", 
    "_packSingleBonus", 
    "init"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RandomHOToysPacker__eventName", 
    "_getToolTip", 
    "_packSingleBonus", 
    "init"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData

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

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.defaultdict"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.getHolidayOpsLootBoxesBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.getLootBoxesBonusPackerMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.getPreparedBonusModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.defaultdict - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.defaultdict.copy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentHOConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._HOToyBonusUIPacker__mergeToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker - **INHERITS** -> gui.lootbox_system.base.bonuses_packers.LootBoxCurrenciesBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOCurrency - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo - **INHERITS** -> holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo.getToyObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker - **INHERITS** -> gui.lootbox_system.base.bonuses_packers.LootBoxSimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.pack (Runtime class dictionary)