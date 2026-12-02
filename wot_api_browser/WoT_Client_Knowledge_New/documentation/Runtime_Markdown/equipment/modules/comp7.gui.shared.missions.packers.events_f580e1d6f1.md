# comp7.gui.shared.missions.packers.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.shared.missions.packers.events
- **Objects:** 125
- **Updated:** 2026-12-02 10:58:27

## Objects

### comp7.gui.shared.missions.packers.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/shared/missions/packers/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BonusConditionPacker", 
    "CardState", 
    "Comp7TokenQuestPacker", 
    "Comp7WeeklyQuestPacker", 
    "Comp7WeeklyQuestWidgetPacker", 
    "ConditionGroupModel", 
    "IComp7Controller", 
    "PT", 
    "PostBattleConditionPacker", 
    "PreformattedConditionModel", 
    "QuestCardModel", 
    "WeeklyQuestModel", 
    "absolute_import", 
    "dependency", 
    "findFirstConditionModel", 
    "getLastSeenQuestData", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.BonusConditionPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "packWithPostBattleCondCheck"
  ], 
  "bases": [
    "gui.shared.missions.packers.conditions.UIConditionPacker"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.BonusConditionPacker._convertConditionIntoPreFormattedCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.BonusConditionPacker"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.BonusConditionPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.BonusConditionPacker"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.BonusConditionPacker.packWithPostBattleCondCheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, model, isPostBattleConditionPresent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.BonusConditionPacker"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.CardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "LOCKED_BY_INACTIVE_SEASON", 
    "LOCKED_BY_NO_X_VEHICLES", 
    "LOCKED_BY_PREVIOUS_QUEST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.CardState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.CardState"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7WeeklyQuestPacker__comp7Controller", 
    "_Comp7WeeklyQuestPacker__getQuestState", 
    "_Comp7WeeklyQuestPacker__hasSuitableVehicles", 
    "_Comp7WeeklyQuestPacker__isComp7Available", 
    "_Comp7WeeklyQuestPacker__isUnavailablePeriod", 
    "getData", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers

### comp7.gui.shared.missions.packers.events.ConditionGroupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "setItems"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.ConditionGroupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.ConditionGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.ConditionGroupModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.ConditionGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.ConditionGroupModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.ConditionGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PT._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PT"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PostBattleConditionPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "getPlayBattleCondition", 
    "packDefaultCondition"
  ], 
  "bases": [
    "gui.shared.missions.packers.conditions.UIConditionPacker"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PostBattleConditionPacker._convertConditionIntoPreFormattedCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PostBattleConditionPacker"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PostBattleConditionPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PostBattleConditionPacker"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PostBattleConditionPacker.getPlayBattleCondition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PostBattleConditionPacker"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PostBattleConditionPacker.packDefaultCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PostBattleConditionPacker"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCurrent", 
    "getDescrData", 
    "getEarned", 
    "getIconKey", 
    "getProgressType", 
    "getSortKey", 
    "getTitleData", 
    "getTotal", 
    "setCurrent", 
    "setDescrData", 
    "setEarned", 
    "setIconKey", 
    "setProgressType", 
    "setSortKey", 
    "setTitleData", 
    "setTotal"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getDescrData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getTitleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setDescrData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setTitleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.QuestCardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getDescription", 
    "getIconKey", 
    "getRewards", 
    "getRewardsType", 
    "getState", 
    "getTotalProgress", 
    "setCurrentProgress", 
    "setDescription", 
    "setIconKey", 
    "setRewards", 
    "setState", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.getIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.getTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.setIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.QuestCardModel.setTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.WeeklyQuestModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getQuestNumber", 
    "setQuestNumber"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.widget.widget_quest_model.WidgetQuestModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.WeeklyQuestModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.WeeklyQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.WeeklyQuestModel.getQuestNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.WeeklyQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.WeeklyQuestModel.setQuestNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.shared.missions.packers.events.WeeklyQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.shared.missions.packers.events.findFirstConditionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (root)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.shared.missions.packers.events.getLastSeenQuestData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

## Relationships

- comp7.gui.shared.missions.packers.events.ConditionGroupModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.ConditionGroupModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.ConditionGroupModel.setItems (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.ConditionGroupModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.ConditionGroupModel.getItems (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.ConditionGroupModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.ConditionGroupModel._initialize (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker.getData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PT - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.PT - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PT._member_type_ (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.shared.missions.packers.events.CardState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.CardState - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.CardState._member_type_ (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker - **INHERITS** -> comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker.pack (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker.pack (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker.getData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.WeeklyQuestModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.widget_quest_model.WidgetQuestModel (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.WeeklyQuestModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.WeeklyQuestModel.getQuestNumber (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.WeeklyQuestModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.WeeklyQuestModel._initialize (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.WeeklyQuestModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.WeeklyQuestModel.setQuestNumber (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.shared.missions.packers.events.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.PostBattleConditionPacker - **INHERITS** -> gui.shared.missions.packers.conditions.UIConditionPacker (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.PostBattleConditionPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PostBattleConditionPacker.getPlayBattleCondition (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PostBattleConditionPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PostBattleConditionPacker.packDefaultCondition (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PostBattleConditionPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PostBattleConditionPacker._pack (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PostBattleConditionPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PostBattleConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.setDescription (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.getState (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.getDescription (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.setIconKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.getIconKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.setTotalProgress (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.setState (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.setCurrentProgress (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.getRewards (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel._initialize (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.setRewards (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.getCurrentProgress (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.getTotalProgress (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.QuestCardModel.getRewardsType (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.BonusConditionPacker - **INHERITS** -> gui.shared.missions.packers.conditions.UIConditionPacker (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.BonusConditionPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.BonusConditionPacker.packWithPostBattleCondCheck (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.BonusConditionPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.BonusConditionPacker._pack (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.BonusConditionPacker - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.BonusConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setSortKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getIconKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setEarned (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getCurrent (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getProgressType (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getEarned (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getTotal (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setIconKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getDescrData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setProgressType (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setCurrent (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setDescrData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getTitleData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel._initialize (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setTitleData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setTotal (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel - **DECLARES_METHOD** -> comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getSortKey (Runtime class dictionary)