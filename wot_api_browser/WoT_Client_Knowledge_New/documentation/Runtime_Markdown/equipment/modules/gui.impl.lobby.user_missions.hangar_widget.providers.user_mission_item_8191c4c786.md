# gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item
- **Objects:** 47
- **Updated:** 2026-12-02 11:13:47

## Objects

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DailyMissionItemPacker", 
    "DailyQuestMissionItem", 
    "EventInfoModel", 
    "MissionItem", 
    "PremiumDailyQuestMissionItem", 
    "TYPE_CHECKING", 
    "WeeklyMissionItemPacker", 
    "WeeklyQuestMissionItem", 
    "absolute_import", 
    "getDailyMissionsBonusPacker", 
    "getWeeklyMissionsBonusPacker", 
    "weeklyBonusSortKey"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFirstConditionModelFromQuestModel", 
    "packSpecificMissionItem"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker._getFirstConditionModelFromQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dailyQuestModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker.packSpecificMissionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_TYPE", 
    "countdown", 
    "difficulty", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "setItemType"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.countdown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getAnimationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Animation, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getMissionPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage, Progression and Economy

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.setItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_isCompleted", 
    "_rawData", 
    "countdown", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "isCompleted", 
    "itemId", 
    "itemType", 
    "rawData", 
    "secondaryKey", 
    "weight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.countdown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getAnimationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
}

**Additional Topics:** User Interface, Animation, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getMissionPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.isCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.rawData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TYPE", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getAnimationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Animation, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getMissionPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage, Progression and Economy

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFirstConditionModelFromQuestModel", 
    "packSpecificMissionItem"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker._getFirstConditionModelFromQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dailyQuestModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker.packSpecificMissionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_TYPE", 
    "_commonConditionId", 
    "_questId", 
    "_specialConditionIds", 
    "commonConditionId", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "specialConditionIds"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.commonConditionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getAnimationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Animation, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getMissionPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage, Progression and Economy

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.specialConditionIds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.getDailyMissionsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.getWeeklyMissionsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.weeklyBonusSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.isCompleted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.countdown (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.rawData (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getStatus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker.packSpecificMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker.packSpecificMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.commonConditionId (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.specialConditionIds (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.setItemType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.countdown (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getBonusPacker (Runtime class dictionary)