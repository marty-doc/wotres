# advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper
- **Objects:** 61
- **Updated:** 2026-12-02 10:57:23

## Objects

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/loot_box_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "CurrentToyInfo", 
    "GUARANTEED_REWARD_GROUP_NAME", 
    "IAdventCalendarController", 
    "LootBoxHelper", 
    "LootBoxInfo", 
    "ToyTypes", 
    "_HO_TOY_BONUS", 
    "_STYLE_3D_BONUS", 
    "_VEHICLES_TIER_THRESHOLD", 
    "_getBonusType", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "extractCustomizationBonus", 
    "extractVehicleBonus", 
    "getLootBoxInfo", 
    "int2roman", 
    "isHighTierBonusVehicle", 
    "logging", 
    "namedtuple", 
    "parseHORewards", 
    "processProbabilityBonuses", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo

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

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo.getSortPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo.getToyObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.GUARANTEED_REWARD_GROUP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

guaranteed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper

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

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseAllOfSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseOneOfSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseSlotSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._plainSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slots, convertToNyRandom)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper.getLootBoxBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

LootBoxInfo(id, name, category, bonuses)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonuses", 
    "category", 
    "id", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new LootBoxInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new LootBoxInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.category

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.ToyTypes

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

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper._HO_TOY_BONUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

randomHOToy

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper._STYLE_3D_BONUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

style_3d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper._VEHICLES_TIER_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper._getBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.extractCustomizationBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.extractVehicleBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.getLootBoxInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.isHighTierBonusVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.parseHORewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.processProbabilityBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (probabilityGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.ToyTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo - **INHERITS** -> holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo.getToyObject (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._make (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._replace (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._asdict (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.id (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.name (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.category (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.bonuses (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseAllOfSection (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._plainSlots (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper.getLootBoxBonuses (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseSlotSection (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseOneOfSection (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseRawData (Runtime class dictionary)