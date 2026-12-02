# gui.game_control.platoon_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.platoon_controller
- **Objects:** 350
- **Updated:** 2026-12-02 11:05:26

## Objects

### gui.game_control.platoon_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/platoon_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 94, 
  "attribute_names": [
    "AccountSettings", 
    "AutoSearchUnitCtx", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CGF", 
    "CallbackDelayer", 
    "Configs", 
    "EPlatoonButtonState", 
    "EPlatoonLayout", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GAME", 
    "GUI_ITEM_TYPE", 
    "GUI_START_BEHAVIOR", 
    "GuiSettingsBehavior", 
    "HARDWARE_SCORE_PARAMS", 
    "HangarCameraSystem", 
    "IEventsCache", 
    "IGlobalListener", 
    "IGuiLoader", 
    "IHangarGuiController", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPlatoonController", 
    "ISettingsCore", 
    "LeavePrbAction", 
    "MessengerEntry", 
    "OnceOnlyHints", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_TYPE", 
    "PlatoonController", 
    "PlatoonTank", 
    "PlatoonTankInfo", 
    "PopoverParams", 
    "Position", 
    "PrbAction", 
    "PrbEntityInfo", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_PREBATTLE_ACTION_NAME", 
    "QUEUE_TYPE_TO_PREBATTLE_TYPE", 
    "R", 
    "REQUEST_TYPE", 
    "SETTINGS_SECTIONS", 
    "SoundGroups", 
    "SquadInfo", 
    "SquadManStates", 
    "TYPE_CHECKING", 
    "UNIT_FILTER", 
    "UNIT_ROLE", 
    "UnitAssemblerSearchFlags", 
    "UnitEntity", 
    "UnitPermissions", 
    "VOIP", 
    "_FilterExpander", 
    "_MAX_SLOT_COUNT_FOR_PLAYER_RESORTING", 
    "_MIN_PERF_PRESET_NAME", 
    "_logger", 
    "_unitMembersDisplayOrder", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "buildCurrentLayouts", 
    "channel_num_gen", 
    "collectReadyVehicleChekers", 
    "collectUnitMembersOrderKey", 
    "convertTierFilterToList", 
    "dependency", 
    "ePlatoonLayouts", 
    "events", 
    "extendTiersFilter", 
    "findFirst", 
    "functions", 
    "g_currentVehicle", 
    "g_eventBus", 
    "logging", 
    "makeVehicleVO", 
    "messages", 
    "namedtuple", 
    "prb_getters", 
    "range", 
    "settings", 
    "toRomanRangeString", 
    "viewitems", 
    "viewvalues", 
    "vo_converters"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.platoon_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.platoon_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.platoon_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.platoon_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.platoon_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.platoon_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.platoon_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.game_control.platoon_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.platoon_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.platoon_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.platoon_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.platoon_controller.AutoSearchUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AutoSearchUnitCtx__action", 
    "_AutoSearchUnitCtx__vehTypes", 
    "getAction", 
    "getActionName", 
    "getRequestType", 
    "getVehTypes", 
    "isRequestToStart"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.AutoSearchUnitCtx.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AutoSearchUnitCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.AutoSearchUnitCtx.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AutoSearchUnitCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.AutoSearchUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AutoSearchUnitCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.AutoSearchUnitCtx.getVehTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AutoSearchUnitCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.AutoSearchUnitCtx.isRequestToStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.AutoSearchUnitCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.EPlatoonButtonState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CREATE_STATE", 
    "IN_PLATOON_STATE", 
    "SEARCHING_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.EPlatoonButtonState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.EPlatoonButtonState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.platoon_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.platoon_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.platoon_controller.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.platoon_controller.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.platoon_controller.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.game_control.platoon_controller.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarGuiController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.game_control.platoon_controller.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.platoon_controller.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarGuiController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

### gui.game_control.platoon_controller.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.game_control.platoon_controller.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.platoon_controller.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.game_control.platoon_controller.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.platoon_controller.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.platoon_controller.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.platoon_controller.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.platoon_controller.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.game_control.platoon_controller.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.platoon_controller.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.platoon_controller.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.platoon_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 126, 
  "attribute_names": [
    "DROPDOWN_HALF_WIDTH", 
    "DROPDOWN_Y_OFFSET", 
    "QUEUE_INFO_UPDATE_DELAY", 
    "SQUAD_SIZE_SELECT_PREBATTLE_TYPES", 
    "_PlatoonController__addPlayerJoinNotification", 
    "_PlatoonController__addPlayerNotification", 
    "_PlatoonController__cacheAvailableVehicles", 
    "_PlatoonController__calculateDropdownMove", 
    "_PlatoonController__checkForSettingsModification", 
    "_PlatoonController__checkOtherPlatoonMembersReady", 
    "_PlatoonController__clearPlatoonTankInfo", 
    "_PlatoonController__closeSendInviteView", 
    "_PlatoonController__destroy", 
    "_PlatoonController__doSelect", 
    "_PlatoonController__eventsCache", 
    "_PlatoonController__fireOnAutoSearchCooldownChanged", 
    "_PlatoonController__getFilters", 
    "_PlatoonController__getNotReadyPlayersCount", 
    "_PlatoonController__getPlayerCount", 
    "_PlatoonController__getPlayers", 
    "_PlatoonController__getSearchFlagByDBID", 
    "_PlatoonController__getView", 
    "_PlatoonController__handleSetPrebattleCoolDown", 
    "_PlatoonController__hangarGuiCtrl", 
    "_PlatoonController__hangarSpace", 
    "_PlatoonController__hasEnoughSlots", 
    "_PlatoonController__isViewProperPrbType", 
    "_PlatoonController__itemsCache", 
    "_PlatoonController__jumpToBattleMode", 
    "_PlatoonController__lobbyContext", 
    "_PlatoonController__onAppResolutionChanged", 
    "_PlatoonController__onChannelControllerInited", 
    "_PlatoonController__onHangarSpaceCreate", 
    "_PlatoonController__onServerSettingsChanged", 
    "_PlatoonController__onSettingsApplied", 
    "_PlatoonController__onSettingsChanged", 
    "_PlatoonController__onUnitPlayersListChanged", 
    "_PlatoonController__onVehicleStateChanged", 
    "_PlatoonController__platoonTankDestroyed", 
    "_PlatoonController__platoonTankLoaded", 
    "_PlatoonController__removeAccFromPositions", 
    "_PlatoonController__settingsCore", 
    "_PlatoonController__shouldChangeToRandomAndShowWindow", 
    "_PlatoonController__showWindow", 
    "_PlatoonController__startAutoSearchCallback", 
    "_PlatoonController__startListening", 
    "_PlatoonController__stopListening", 
    "_PlatoonController__unitMgrOnUnitJoined", 
    "_PlatoonController__unitMgrOnUnitLeft", 
    "_PlatoonController__updateDisplaySlotsIndices", 
    "_PlatoonController__updateDisplaySlotsIndicesFor2Players", 
    "_PlatoonController__updateDisplaySlotsIndicesForPlayers", 
    "_PlatoonController__updateExpanderSearchFlags", 
    "_PlatoonController__updatePlatoonTankInfo", 
    "_PlatoonController__updateUserSearchFlagsOnAvailableTiers", 
    "_PlatoonController__validateSystemReq", 
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlatoonStateForSquadVO", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "hsSpaceDestroy", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAccountBecomeNonPlayer", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitVehiclesChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IPlatoonController", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__addPlayerJoinNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__addPlayerNotification

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__cacheAvailableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__calculateDropdownMove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__checkForSettingsModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__checkOtherPlatoonMembersReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__clearPlatoonTankInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__closeSendInviteView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hideOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__doSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__fireOnAutoSearchCooldownChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInCooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getNotReadyPlayersCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getPlayerCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getPlayers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getSearchFlagByDBID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ePlatoonLayout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__hasEnoughSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__isViewProperPrbType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__jumpToBattleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onAppResolutionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onHangarSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onSettingsApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__onVehicleStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateReason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__platoonTankDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__platoonTankLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__removeAccFromPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__shouldChangeToRandomAndShowWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ePlatoonLayout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__startAutoSearchCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStarted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__unitMgrOnUnitJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgrID, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__unitMgrOnUnitLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgrID, isFinishedAssembling)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndicesFor2Players

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, players)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndicesForPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerIds, maxSlotCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateExpanderSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updatePlatoonTankInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateUserSearchFlagsOnAvailableTiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController._PlatoonController__validateSystemReq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Security and Validation

### gui.game_control.platoon_controller.PlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.game_control.platoon_controller.PlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getPlatoonStateForSquadVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.platoon_controller.PlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.platoon_controller.PlatoonController.hsSpaceDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.platoon_controller.PlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.platoon_controller.PlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerBecomeCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerOnlineStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.platoon_controller.PlatoonController.onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.platoon_controller.PlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.platoon_controller.PlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonTank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PlatoonTank__getVehicleDescriptorByIntCD", 
    "_PlatoonTank__onPlatoonTankRemove", 
    "_createAppearance", 
    "_hangarSpace", 
    "_onVehicleDestroy", 
    "_onVehicleLoaded", 
    "_platoonCtrl", 
    "_setVisible", 
    "_settingsCore", 
    "_updatePlatoonTank", 
    "getStFrags", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "recreateVehicle", 
    "setEnable"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonTank._PlatoonTank__getVehicleDescriptorByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Vehicles

### gui.game_control.platoon_controller.PlatoonTank._PlatoonTank__onPlatoonTankRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonTank._createAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonTank._onVehicleDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonTank._onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonTank._setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonTank._updatePlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updatedTankInfoDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonTank.getStFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonTank.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonTank.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.PlatoonTank.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Vehicles

### gui.game_control.platoon_controller.PlatoonTank.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PlatoonTank.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.Position

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Position(x, y)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "x", 
    "y"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.Position._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.Position"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.Position._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Position object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.Position"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.Position._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Position object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.Position"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.Position.x

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.Position"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.Position.y

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.Position"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PrbEntityInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PrbEntityInfo(queueType, prebattleType)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "prebattleType", 
    "queueType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PrbEntityInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PrbEntityInfo"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PrbEntityInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PrbEntityInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PrbEntityInfo"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PrbEntityInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PrbEntityInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.PrbEntityInfo"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PrbEntityInfo.prebattleType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PrbEntityInfo"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.PrbEntityInfo.queueType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.PrbEntityInfo"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.platoon_controller.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.platoon_controller.SquadInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SquadInfo(platoonState, squadManStates, commanderIndex)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "commanderIndex", 
    "platoonState", 
    "squadManStates"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.SquadInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.SquadInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.SquadInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SquadInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.SquadInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.SquadInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SquadInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.platoon_controller.SquadInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.SquadInfo.commanderIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.SquadInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.SquadInfo.platoonState

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.SquadInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.SquadInfo.squadManStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.platoon_controller.SquadInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.UNIT_ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller._MAX_SLOT_COUNT_FOR_PLAYER_RESORTING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller._MIN_PERF_PRESET_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

MIN

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.platoon_controller._unitMembersDisplayOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.buildCurrentLayouts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType=default)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.collectUnitMembersOrderKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.convertTierFilterToList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tierFilter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.platoon_controller.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.platoon_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.game_control.platoon_controller.PlatoonController - **INHERITS** -> skeletons.gui.game_control.IPlatoonController (Runtime class __bases__)
- gui.game_control.platoon_controller.PlatoonController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.platoon_controller.PlatoonController - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getPlatoonStateForSquadVO (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onLobbyInited (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__getFilters (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__fireOnAutoSearchCooldownChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitPlayerAdded (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__getView (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.createPlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.isInSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__getSearchFlagByDBID (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__startListening (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitFlagsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndicesForPlayers (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitVehiclesChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__updatePlatoonTankInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__doSelect (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__unitMgrOnUnitJoined (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__removeAccFromPositions (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getPermissions (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__onUnitPlayersListChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__showWindow (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.cancelSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__calculateDropdownMove (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__getPlayerCount (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getChannelController (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateUserSearchFlagsOnAvailableTiers (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__platoonTankDestroyed (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.setPopoverParams (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__hasEnoughSlots (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__startAutoSearchCallback (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.canStartSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__getNotReadyPlayersCount (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitPlayerRemoved (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__onSettingsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.isInCoolDown (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__onChannelControllerInited (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndicesFor2Players (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__onHangarSpaceCreate (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getPrbEntity (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__destroy (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__unitMgrOnUnitLeft (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitMembersListChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitRosterChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateExpanderSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__getPlayers (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__isViewProperPrbType (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getSquadManStates (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__onSettingsApplied (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__onAppResolutionChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__clearPlatoonTankInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__platoonTankLoaded (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__checkForSettingsModification (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__closeSendInviteView (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__updateDisplaySlotsIndices (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__cacheAvailableVehicles (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__validateSystemReq (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.destroyUI (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.leavePlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__addPlayerNotification (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.startSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.hsSpaceDestroy (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__addPlayerJoinNotification (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.isInQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getPopoverParams (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__shouldChangeToRandomAndShowWindow (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__stopListening (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.isInPlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__jumpToBattleMode (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__onVehicleStateChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getFunctionalState (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController._PlatoonController__checkOtherPlatoonMembersReady (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonController.getQueueType (Runtime class dictionary)
- gui.game_control.platoon_controller - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.game_control.platoon_controller.PlatoonTank - **INHERITS** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank.onMouseClick (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank.recreateVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank._onVehicleDestroy (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank._setVisible (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank._PlatoonTank__onPlatoonTankRemove (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank.onEnterWorld (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank.setEnable (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank._PlatoonTank__getVehicleDescriptorByIntCD (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank._updatePlatoonTank (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank._createAppearance (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank._onVehicleLoaded (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank.onLeaveWorld (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTank - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTank.getStFrags (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.platoon_controller.SquadInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.platoon_controller.SquadInfo - **DECLARES_METHOD** -> gui.game_control.platoon_controller.SquadInfo._make (Runtime class dictionary)
- gui.game_control.platoon_controller.SquadInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.SquadInfo.squadManStates (Runtime property descriptor)
- gui.game_control.platoon_controller.SquadInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.SquadInfo.platoonState (Runtime property descriptor)
- gui.game_control.platoon_controller.SquadInfo - **DECLARES_METHOD** -> gui.game_control.platoon_controller.SquadInfo._replace (Runtime class dictionary)
- gui.game_control.platoon_controller.SquadInfo - **DECLARES_METHOD** -> gui.game_control.platoon_controller.SquadInfo._asdict (Runtime class dictionary)
- gui.game_control.platoon_controller.SquadInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.SquadInfo.commanderIndex (Runtime property descriptor)
- gui.game_control.platoon_controller - **IMPORTS** -> gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.game_control.platoon_controller.EPlatoonButtonState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.platoon_controller.EPlatoonButtonState - **DECLARES_METHOD** -> gui.game_control.platoon_controller.EPlatoonButtonState._member_type_ (Runtime class dictionary)
- gui.game_control.platoon_controller.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IGuiLoader.scale (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IGuiLoader.formatters (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IGuiLoader.fini (Runtime class dictionary)
- gui.game_control.platoon_controller.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IGuiLoader.init (Runtime class dictionary)
- gui.game_control.platoon_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.game_control.platoon_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IGuiLoader.tutorial (Runtime property descriptor)
- gui.game_control.platoon_controller.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.Position - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.platoon_controller.Position - **DECLARES_METHOD** -> gui.game_control.platoon_controller.Position._make (Runtime class dictionary)
- gui.game_control.platoon_controller.Position - **DECLARES_METHOD** -> gui.game_control.platoon_controller.Position._replace (Runtime class dictionary)
- gui.game_control.platoon_controller.Position - **DECLARES_METHOD** -> gui.game_control.platoon_controller.Position._asdict (Runtime class dictionary)
- gui.game_control.platoon_controller.Position - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.Position.y (Runtime property descriptor)
- gui.game_control.platoon_controller.Position - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.Position.x (Runtime property descriptor)
- gui.game_control.platoon_controller.AutoSearchUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.game_control.platoon_controller.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AutoSearchUnitCtx.getAction (Runtime class dictionary)
- gui.game_control.platoon_controller.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AutoSearchUnitCtx.isRequestToStart (Runtime class dictionary)
- gui.game_control.platoon_controller.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AutoSearchUnitCtx.getActionName (Runtime class dictionary)
- gui.game_control.platoon_controller.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AutoSearchUnitCtx.getRequestType (Runtime class dictionary)
- gui.game_control.platoon_controller.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AutoSearchUnitCtx.getVehTypes (Runtime class dictionary)
- gui.game_control.platoon_controller - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)
- gui.game_control.platoon_controller - **IMPORTS** -> VOIP (Runtime module namespace reference)
- gui.game_control.platoon_controller - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.game_control.platoon_controller.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.platoon_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarGuiController.sfController (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.game_control.platoon_controller - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.rally.vo_converters (Runtime module namespace reference)
- gui.game_control.platoon_controller - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- gui.game_control.platoon_controller - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.game_control.platoon_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.platoon_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.platoon_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.platoon_controller.PrbEntityInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.platoon_controller.PrbEntityInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PrbEntityInfo.queueType (Runtime property descriptor)
- gui.game_control.platoon_controller.PrbEntityInfo - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PrbEntityInfo._make (Runtime class dictionary)
- gui.game_control.platoon_controller.PrbEntityInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PrbEntityInfo.prebattleType (Runtime property descriptor)
- gui.game_control.platoon_controller.PrbEntityInfo - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PrbEntityInfo._replace (Runtime class dictionary)
- gui.game_control.platoon_controller.PrbEntityInfo - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PrbEntityInfo._asdict (Runtime class dictionary)
- gui.game_control.platoon_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.platoon_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.game_control.platoon_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.platoon_controller.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarSpace.space (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.init (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.destroy (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarSpace.isPremium (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarSpace.spaceID (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarSpace.spacePath (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarSpace.inited (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.game_control.platoon_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.platoon_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.platoon_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.platoon_controller.Configs - **DECLARES_METHOD** -> gui.game_control.platoon_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.startSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.game_control.platoon_controller.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.game_control.platoon_controller._FilterExpander - **DECLARES_METHOD** -> gui.game_control.platoon_controller._FilterExpander.isExpanded (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander - **DECLARES_METHOD** -> gui.game_control.platoon_controller._FilterExpander._FilterExpander__getExtendDelaysByTiers (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander - **DECLARES_METHOD** -> gui.game_control.platoon_controller._FilterExpander.stop (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander - **DECLARES_METHOD** -> gui.game_control.platoon_controller._FilterExpander._FilterExpander__getNextDelayByTier (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander - **DECLARES_METHOD** -> gui.game_control.platoon_controller._FilterExpander.updateSearchFlags (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander - **DECLARES_METHOD** -> gui.game_control.platoon_controller._FilterExpander._FilterExpander__refreshCurrentlySearchedTiers (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander - **DECLARES_METHOD** -> gui.game_control.platoon_controller._FilterExpander.getExpandedFilter (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander - **DECLARES_METHOD** -> gui.game_control.platoon_controller._FilterExpander._FilterExpander__extendCurrentTierFilter (Runtime class dictionary)
- gui.game_control.platoon_controller._FilterExpander - **DECLARES_METHOD** -> gui.game_control.platoon_controller._FilterExpander.start (Runtime class dictionary)
- gui.game_control.platoon_controller.LeavePrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.HARDWARE_SCORE_PARAMS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.SETTINGS_SECTIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.platoon_controller - **IMPORTS** -> gui.shared.utils.functions (Runtime module namespace reference)
- gui.game_control.platoon_controller.SquadManStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.platoon_controller.SquadManStates - **DECLARES_METHOD** -> gui.game_control.platoon_controller.SquadManStates._member_type_ (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.game_control.platoon_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.platoon_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.platoon_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.platoon_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.platoon_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.platoon_controller.CallbackDelayer.destroy (Runtime class dictionary)
- gui.game_control.platoon_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.platoon_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.game_control.platoon_controller.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.platoon_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.platoon_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.platoon_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.platoon_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.platoon_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.platoon_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.platoon_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.platoon_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.platoon_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.platoon_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.platoon_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.platoon_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.platoon_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.platoon_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.platoon_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.platoon_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.platoon_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.platoon_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.platoon_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.update (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.tick (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.game_control.platoon_controller.HangarCameraSystem - **DECLARES_METHOD** -> gui.game_control.platoon_controller.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canSetReady (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canCreateSquad (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canKick (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canChangeComment (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canChangeVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canLead (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canSendInvite (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.isCommander (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitPermissions - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.game_control.platoon_controller - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.game_control.platoon_controller.UnitEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.setRostersSlots (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.restore (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.setVehicleList (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getReadyStates (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._reassign (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.resetPlayerReadiness (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.fini (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._doStopBattleRequest (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._removeClientUnitListeners (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getSlotState (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._createActionsHandler (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.initEvents (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.isDynamic (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.init (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.doBattleQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.changeOpened (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerAdded (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.kick (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.hasLockedState (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitReadyMaskChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getCooldownTime (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.invite (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getExtra (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._createActionsValidator (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getPlayers (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.rejoin (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._assign (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getPermissions (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._clearVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.setReserve (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getStats (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.giveLeadership (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getComment (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.resetPlayerState (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.changeComment (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._createRequestProcessor (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.leave (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._getRequestHandlers (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._createVehicelsWatcher (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.doAction (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.showGUI (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getCensoredComment (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.changeDivision (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getFlags (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._buildPermissions (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._isInCoolDown (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.lock (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayersListChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getID (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._getRequestProcessor (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getVehiclesInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._switchActionsValidator (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getMembers (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._createRosterSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.setVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getRoster (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.closeSlot (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.exitFromQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._doStartBattleRequest (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getCandidates (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getRosterType (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._createCooldownManager (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getPlayerInfo (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._setReady (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.addListener (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.isPlayerJoined (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._addClientUnitListeners (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._unassign (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.doAutoSearch (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.validateLevels (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._switchRosterSettings (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.getUnit (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.setPlayerReady (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.isInQueue (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitSizeChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._getTimeLeftInIdle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.assign (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._setVehicle (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity._resetPlayerReadiness (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitSettingChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.UnitEntity - **DECLARES_METHOD** -> gui.game_control.platoon_controller.UnitEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.game_control.platoon_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.GuiSettingsBehavior - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.platoon_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.platoon_controller.UnitAssemblerSearchFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.PlatoonTankInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.platoon_controller.PlatoonTankInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PlatoonTankInfo.marksOnGun (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTankInfo._make (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTankInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PlatoonTankInfo.vehOutfitCD (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTankInfo._replace (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTankInfo - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PlatoonTankInfo._asdict (Runtime class dictionary)
- gui.game_control.platoon_controller.PlatoonTankInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PlatoonTankInfo.stFrags (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PlatoonTankInfo.playerName (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PlatoonTankInfo.canDisplayModel (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PlatoonTankInfo.clanDBID (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PlatoonTankInfo.seasonType (Runtime property descriptor)
- gui.game_control.platoon_controller.PlatoonTankInfo - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PlatoonTankInfo.vehCompDescr (Runtime property descriptor)
- gui.game_control.platoon_controller - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.game_control.platoon_controller.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.platoon_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.game_control.platoon_controller.range - **DECLARES_METHOD** -> gui.game_control.platoon_controller.range.count (Runtime class dictionary)
- gui.game_control.platoon_controller.range - **DECLARES_METHOD** -> gui.game_control.platoon_controller.range.index (Runtime class dictionary)
- gui.game_control.platoon_controller.range - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.range.stop (Runtime property descriptor)
- gui.game_control.platoon_controller.range - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.range.start (Runtime property descriptor)
- gui.game_control.platoon_controller.range - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.range.step (Runtime property descriptor)
- gui.game_control.platoon_controller.range - **DECLARES_METHOD** -> gui.game_control.platoon_controller.range._newrange__getitem_slice (Runtime class dictionary)
- gui.game_control.platoon_controller.PopoverParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.platoon_controller.PopoverParams - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PopoverParams._make (Runtime class dictionary)
- gui.game_control.platoon_controller.PopoverParams - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PopoverParams.direction (Runtime property descriptor)
- gui.game_control.platoon_controller.PopoverParams - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PopoverParams._replace (Runtime class dictionary)
- gui.game_control.platoon_controller.PopoverParams - **DECLARES_METHOD** -> gui.game_control.platoon_controller.PopoverParams._asdict (Runtime class dictionary)
- gui.game_control.platoon_controller.PopoverParams - **DECLARES_PROPERTY** -> gui.game_control.platoon_controller.PopoverParams.bbox (Runtime property descriptor)
- gui.game_control.platoon_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.platoon_controller.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.platoon_controller.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.platoon_controller.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.platoon_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.platoon_controller.EPlatoonLayout - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.platoon_controller.EPlatoonLayout - **DECLARES_METHOD** -> gui.game_control.platoon_controller.EPlatoonLayout._member_type_ (Runtime class dictionary)