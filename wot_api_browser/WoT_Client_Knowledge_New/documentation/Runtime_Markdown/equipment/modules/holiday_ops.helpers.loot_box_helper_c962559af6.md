# holiday_ops.helpers.loot_box_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.helpers.loot_box_helper
- **Objects:** 89
- **Updated:** 2026-12-02 11:19:46

## Objects

### holiday_ops.helpers.loot_box_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/loot_box_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "CrewBooksBonus", 
    "CurrentHOConstants", 
    "CurrentToyInfo", 
    "GUARANTEED_REWARD_GROUP_NAME", 
    "HOCurrency", 
    "HO_COIN_TOKEN", 
    "HO_RANDOM_RESOURCE", 
    "HO_TOYS", 
    "HO_TREE_COLORS", 
    "ItemsBonus", 
    "LootBoxHelper", 
    "SimpleBonus", 
    "Slot", 
    "ToyTypes", 
    "_convertToHORandom", 
    "_extractRandomToy", 
    "_stripSlotName", 
    "absolute_import", 
    "copy", 
    "defaultdict", 
    "getNonQuestBonuses", 
    "namedtuple", 
    "object", 
    "parseHORewards", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CrewBooksBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getItems", 
    "getLightViewModelData", 
    "getWrappedLootBoxesBonusList", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Crew and Skills

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

**Additional Topics:** Crew and Skills

### holiday_ops.helpers.loot_box_helper.CurrentHOConstants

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

### holiday_ops.helpers.loot_box_helper.CurrentToyInfo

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

### holiday_ops.helpers.loot_box_helper.CurrentToyInfo.getSortPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CurrentToyInfo"
}

### holiday_ops.helpers.loot_box_helper.CurrentToyInfo.getToyObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CurrentToyInfo"
}

### holiday_ops.helpers.loot_box_helper.GUARANTEED_REWARD_GROUP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

guaranteed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### holiday_ops.helpers.loot_box_helper.HOCurrency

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

**Additional Topics:** Progression and Economy

### holiday_ops.helpers.loot_box_helper.HO_COIN_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hoCoinToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.loot_box_helper.HO_RANDOM_RESOURCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hoRandomResource

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.loot_box_helper.HO_TOYS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hoToys

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.loot_box_helper.HO_TREE_COLORS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hoTreeColors

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.helpers.loot_box_helper.ItemsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.makeItemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.LootBoxHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LootBoxHelper__parseAllOfSection", 
    "_LootBoxHelper__parseOneOfSection", 
    "_LootBoxHelper__parseRawData", 
    "_LootBoxHelper__parseSlotSection", 
    "_plainSlots", 
    "getLootBoxBonuses"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseAllOfSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseOneOfSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

### holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseSlotSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.loot_box_helper.LootBoxHelper._plainSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slots, convertToNyRandom)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

### holiday_ops.helpers.loot_box_helper.LootBoxHelper.getLootBoxBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_SimpleBonus__getCommonAwardsVOs", 
    "_format", 
    "_getWrappedBonusList", 
    "carouselFormat", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getCompensationReason", 
    "getContext", 
    "getDescription", 
    "getIcon", 
    "getIconBySize", 
    "getIconLabel", 
    "getIconResource", 
    "getLightViewModelData", 
    "getList", 
    "getName", 
    "getTooltip", 
    "getTooltipData", 
    "getTooltipIcon", 
    "getValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "hasIconFormat", 
    "isCompensation", 
    "isEqual", 
    "isShowInGUI", 
    "itemsCache", 
    "setValue", 
    "updateContext", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.carouselFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.loot_box_helper.SimpleBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getCompensationReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.isCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.updateContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.loot_box_helper.SimpleBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.Slot

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Slot(name, probability, bonuses)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonuses", 
    "name", 
    "probability"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### holiday_ops.helpers.loot_box_helper.Slot._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.Slot._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Slot object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.Slot._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Slot object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.Slot.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.Slot.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.Slot.probability

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.ToyTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AIR_BALLOON", 
    "ALL", 
    "ATTRACTION", 
    "BALL", 
    "BRIDGE", 
    "CASTLE", 
    "COLOR_FIR", 
    "DECORATION", 
    "EXPOSITION", 
    "FERRIS_WHEEL", 
    "FLOOR", 
    "GARLAND", 
    "GARLAND_FAIR", 
    "GARLAND_FIR", 
    "GARLAND_INSTALLATION", 
    "GROUND_LIGHT", 
    "KIOSK", 
    "KITCHEN", 
    "MEGA", 
    "MEGA_FIR", 
    "MEGA_ILLUMINATION", 
    "MEGA_INSTALLATION", 
    "MEGA_TABLEFUL", 
    "PAVILION", 
    "PYRO", 
    "SACK_OWNER", 
    "SACK_OWNER_BOWL", 
    "SACK_OWNER_HAT", 
    "SACK_OWNER_HOUSE", 
    "SACK_OWNER_TOY", 
    "SCULPTURE", 
    "SCULPTURE_LIGHT", 
    "SNOW_ITEM", 
    "TABLE", 
    "TENT", 
    "TOP", 
    "TREES", 
    "USUAL_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.loot_box_helper._convertToHORandom

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper._extractRandomToy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper._stripSlotName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper.defaultdict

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

**Additional Topics:** Client-Server Communication

### holiday_ops.helpers.loot_box_helper.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.defaultdict"
}

### holiday_ops.helpers.loot_box_helper.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### holiday_ops.helpers.loot_box_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper.object

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.loot_box_helper.object.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.loot_box_helper.object"
}

### holiday_ops.helpers.loot_box_helper.parseHORewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### holiday_ops.helpers.loot_box_helper.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.helpers.loot_box_helper.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.helpers.loot_box_helper.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.defaultdict - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.defaultdict.copy (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.formattedList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.updateContext (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltipData (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getDescription (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.hasIconFormat (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconLabel (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus._format (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getName (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.isShowInGUI (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.setValue (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.format (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getCompensationReason (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getContext (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconResource (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltip (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.isCompensation (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.formatValue (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getValue (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getIcon (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.carouselFormat (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.isEqual (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconBySize (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.object - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.object - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.object.next (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CurrentHOConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.HOCurrency - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.CurrentToyInfo - **INHERITS** -> holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.CurrentToyInfo - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.CurrentToyInfo.getToyObject (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CurrentToyInfo - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.ItemsBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.ItemsBonus.format (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.ItemsBonus.getList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.ItemsBonus.hasIconFormat (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.ItemsBonus.getItems (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseAllOfSection (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.LootBoxHelper._plainSlots (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.LootBoxHelper.getLootBoxBonuses (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseSlotSection (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseOneOfSection (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseRawData (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.CrewBooksBonus.formattedList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getItems (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.CrewBooksBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.CrewBooksBonus.format (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.CrewBooksBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getLightViewModelData (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.Slot - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.Slot - **DECLARES_PROPERTY** -> holiday_ops.helpers.loot_box_helper.Slot.name (Runtime property descriptor)
- holiday_ops.helpers.loot_box_helper.Slot - **DECLARES_PROPERTY** -> holiday_ops.helpers.loot_box_helper.Slot.probability (Runtime property descriptor)
- holiday_ops.helpers.loot_box_helper.Slot - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.Slot._make (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.Slot - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.Slot._replace (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.Slot - **DECLARES_PROPERTY** -> holiday_ops.helpers.loot_box_helper.Slot.bonuses (Runtime property descriptor)
- holiday_ops.helpers.loot_box_helper.Slot - **DECLARES_METHOD** -> holiday_ops.helpers.loot_box_helper.Slot._asdict (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ToyTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)