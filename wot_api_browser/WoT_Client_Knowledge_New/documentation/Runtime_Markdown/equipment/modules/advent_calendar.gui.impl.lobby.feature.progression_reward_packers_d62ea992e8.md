# advent_calendar.gui.impl.lobby.feature.progression_reward_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.gui.impl.lobby.feature.progression_reward_packers
- **Objects:** 114
- **Updated:** 2026-12-02 10:57:20

## Objects

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BaseBonusUIPacker", 
    "BaseProgressionRewardPacker", 
    "BonusUIPacker", 
    "CustomizationPacker", 
    "CustomizationTooltipContext", 
    "DateTimeFormatsEnum", 
    "IAdventCalendarController", 
    "LOOTBOX_TOKEN_PREFIX", 
    "List", 
    "LootboxTokensPacker", 
    "ProgressionBonusUIPacker", 
    "ProgressionRewardItemViewModel", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "TOOLTIPS_CONSTANTS", 
    "TYPE_CHECKING", 
    "TmanTemplatePacker", 
    "TooltipData", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "getHolidayOpsStartTime", 
    "getProgressionBonusMapping", 
    "getProgressionBonusPacker", 
    "getProgressionRewardType", 
    "getRegionalDateTime", 
    "json", 
    "logging"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker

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

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker"
}

**Additional Topics:** Progression and Economy, Client-Server Communication, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker"
}

**Additional Topics:** Progression and Economy, Client-Server Communication, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker"
}

**Additional Topics:** Progression and Economy, Client-Server Communication, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createModel", 
    "getCustomToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker._createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker.getCustomToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker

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

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_pack", 
    "getCustomToolTip"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker"
  ]
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationPacker"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationPacker.getCustomToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationPacker"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.DateTimeFormatsEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DAYMONTHABBREVIATED", 
    "DAYMONTHABBREVIATEDTIME", 
    "DAYMONTHFULL", 
    "DAYMONTHFULLTIME", 
    "DAYMONTHNUMERIC", 
    "FULLDATE", 
    "FULLDATETIME", 
    "FULLTIME", 
    "SHORTDATE", 
    "SHORTDATETIME", 
    "SHORTTIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.DateTimeFormatsEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.DateTimeFormatsEnum"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController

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

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Events and Handlers, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Events and Handlers, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Events and Handlers, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.List"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker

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

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker.getCustomToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker.packTooltipPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker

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

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker.getCustomToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getActualOpenedDoorsAmount", 
    "getRequiredOpenedDoorsAmount", 
    "getRewardType", 
    "getState", 
    "getTooltipContentId", 
    "getTooltipId", 
    "setActualOpenedDoorsAmount", 
    "setRequiredOpenedDoorsAmount", 
    "setRewardType", 
    "setState", 
    "setTooltipContentId", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getActualOpenedDoorsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getRequiredOpenedDoorsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setActualOpenedDoorsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setRequiredOpenedDoorsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.R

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

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.RECRUIT_TMAN_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tman_template

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getContentId", 
    "_pack", 
    "getCustomToolTip"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker.getCustomToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData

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

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers._logger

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

**Additional Topics:** Progression and Economy, User Interface, Logging and Diagnostics

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.getHolidayOpsStartTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.getProgressionBonusMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.getProgressionBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.getProgressionRewardType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

### advent_calendar.gui.impl.lobby.feature.progression_reward_packers.getRegionalDateTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

## Relationships

- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.List - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.List._gorg (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.DateTimeFormatsEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.DateTimeFormatsEnum - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.DateTimeFormatsEnum._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationPacker - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setRewardType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getRewardType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setTooltipContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getRequiredOpenedDoorsAmount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getTooltipContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setActualOpenedDoorsAmount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.getActualOpenedDoorsAmount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.ProgressionRewardItemViewModel.setRequiredOpenedDoorsAmount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers - **IMPORTS** -> logging (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialArgs (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isSpecial (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialAlias (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TooltipData.tooltip (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.TmanTemplatePacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.level (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.context (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers - **IMPORTS** -> json (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker._createModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker.packTooltipPayload (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BonusUIPacker.pack (Runtime class dictionary)