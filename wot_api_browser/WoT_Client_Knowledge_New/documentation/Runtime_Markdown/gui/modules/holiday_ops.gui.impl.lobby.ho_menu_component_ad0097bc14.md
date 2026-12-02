# holiday_ops.gui.impl.lobby.ho_menu_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.ho_menu_component
- **Objects:** 350
- **Updated:** 2026-12-02 11:19:21

## Objects

### holiday_ops.gui.impl.lobby.ho_menu_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "AccountSettings", 
    "BaseStateObserver", 
    "CelebrityQuestTokenParts", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "HOMainMenu", 
    "HOMainTabsController", 
    "HOWidgetTopMenu", 
    "HoMainMenuModel", 
    "HolidayOps", 
    "HolidayOpsAtmospherePresenter", 
    "HolidayOpsNavigation", 
    "HolidayOpsSoundConfigKeys", 
    "HolidayOpsSoundEvents", 
    "HolidayOpsSoundStates", 
    "HolidayOpsSoundVars", 
    "HolidayOpsSoundsManager", 
    "HolidayOpsState", 
    "ICelebritySceneController", 
    "IFriendServiceController", 
    "IGuiLoader", 
    "IHolidayOpsController", 
    "IHolidayOpsTriggerHintsController", 
    "IItemsCache", 
    "LevelUpAnimation", 
    "MenuTriggerHints", 
    "NyMenuGiftTooltip", 
    "R", 
    "TriggerHintsStates", 
    "TypeView", 
    "ViewComponent", 
    "WidgetFriendStatusHelper", 
    "WidgetLevelProgressHelper", 
    "_MainViewStateObserver", 
    "_SOUNDS_MAP", 
    "_TRIGGER_HINT_TYPES", 
    "absolute_import", 
    "dependency", 
    "fillStringsArray", 
    "getHOGeneralConfig", 
    "getLobbyStateMachine", 
    "getMainMenuName", 
    "showHOHangarNameSelectionWindow", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "COMMANDER", 
    "DAY", 
    "DECAL", 
    "DIGIT_SEPARATOR", 
    "FULL_REWARD", 
    "FULL_SEAL", 
    "FULL_SEAL_TOKEN", 
    "INSCRIPTION", 
    "MARATHON_MASTERY_PREFIX", 
    "MARATHON_PREFIX", 
    "PREFIX", 
    "QUEST", 
    "QUEST_IDS", 
    "QUEST_TYPES", 
    "REROLL", 
    "REROLL_TOKEN", 
    "REWARD", 
    "REWARDS", 
    "SEAL", 
    "SEAL_TOKEN", 
    "SEPARATOR", 
    "STYLE", 
    "TYPE", 
    "_CelebrityQuestTokenParts__splitQuestID", 
    "getFullQuestIDSortKey", 
    "getFullQuestInfo", 
    "getFullQuestOrderInfo", 
    "getTypeFromFullQuestID", 
    "isBattleQuestID", 
    "isCelebrityFullQuestID", 
    "isDayQuestID", 
    "isRerollQuestsID", 
    "isRewardQuestID", 
    "makeQuestID", 
    "makeQuestIDFromDigits", 
    "makeQuestIDFromFullQuestID", 
    "makeQuestRerollToken", 
    "makeQuestRerollTokenByFullQuestID", 
    "makeRewardsQuestIDFromFullQuestID", 
    "makeRewardsQuestIDFromQuestID", 
    "makeUpcomingRewardsQuestID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isBattleQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isDayQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isRerollQuestsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isRewardQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeNum, questNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_HOMainMenu__celebrityController", 
    "_HOMainMenu__friendsService", 
    "_HOMainMenu__getEntranceSoundEvent", 
    "_HOMainMenu__getExitSoundEvent", 
    "_HOMainMenu__getSoundStateValue", 
    "_HOMainMenu__getTabIdx", 
    "_HOMainMenu__guiLoader", 
    "_HOMainMenu__hoController", 
    "_HOMainMenu__itemsCache", 
    "_HOMainMenu__needHangarSwitch", 
    "_HOMainMenu__onAccountDataUpdated", 
    "_HOMainMenu__onDataUpdated", 
    "_HOMainMenu__onEditName", 
    "_HOMainMenu__onGoToFriendsView", 
    "_HOMainMenu__onHOCoinsUpdate", 
    "_HOMainMenu__onLevelChanged", 
    "_HOMainMenu__onMenuItemSelected", 
    "_HOMainMenu__onSwitchView", 
    "_HOMainMenu__onSyncCompleted", 
    "_HOMainMenu__onTokensChanged", 
    "_HOMainMenu__onTriggerHintsStateChanged", 
    "_HOMainMenu__recreateMenu", 
    "_HOMainMenu__serverSettingsChanged", 
    "_HOMainMenu__setAnimationEnd", 
    "_HOMainMenu__startLevelUp", 
    "_HOMainMenu__triggerHintsController", 
    "_HOMainMenu__tryToDestroyTooltip", 
    "_HOMainMenu__updateChangedView", 
    "_HOMainMenu__updateMenu", 
    "_HOMainMenu__updateRerollToken", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getEntranceSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getExitSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getSoundStateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__needHangarSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onAccountDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onEditName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onGoToFriendsView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onHOCoinsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onLevelChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onMenuItemSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onSwitchView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onTokensChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onTriggerHintsStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__recreateMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__serverSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__setAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__startLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__tryToDestroyTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateChangedView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_HOMainTabsController__friendsService", 
    "_HOMainTabsController__giftMachineCtrl", 
    "_HOMainTabsController__hoController", 
    "_HOMainTabsController__itemsCache", 
    "_HOMainTabsController__triggerHintsController", 
    "_getModelCls", 
    "_getTabs", 
    "_updateChallenge", 
    "_updateFriendChallenge", 
    "_updateFriendGlade", 
    "_updateFriends", 
    "_updateGiftMachine", 
    "_updateGlade", 
    "_updateMarketplace", 
    "_updateRewards", 
    "getIsFriendHangar", 
    "selectTab", 
    "tabOrderKey", 
    "updateIsFriendHangar"
  ], 
  "bases": [
    "holiday_ops.gui.impl.tabs_controller.HOTabsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._getModelCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._getTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateChallenge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriendChallenge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriendGlade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriends

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateGiftMachine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateGlade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateMarketplace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.getIsFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.selectTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.updateIsFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFriendHangar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.HOWidgetTopMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getNextLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getReachedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.closeMainViewInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getCurrentObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getNavigationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.onVSEObjectChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.setCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.setObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ADD_COLOR_FIR", 
    "ADD_TOY_BIG_GARLANDS", 
    "ADD_TOY_KITCHEN_ATTRACTION", 
    "ADD_TOY_KITCHEN_BBQ", 
    "ADD_TOY_KITCHEN_TABLE", 
    "ADD_TOY_SNOWTANK", 
    "ADD_TOY_SNOWTANK_LIGHT", 
    "ADD_TOY_TREE", 
    "ADD_TOY_TREE_DOWN", 
    "ALBUM_SELECT_2018", 
    "ALBUM_SELECT_2018_EXIT", 
    "ALBUM_SELECT_2019", 
    "ALBUM_SELECT_2019_EXIT", 
    "ALBUM_SELECT_2020", 
    "ALBUM_SELECT_2020_EXIT", 
    "ALBUM_SELECT_2021", 
    "ALBUM_SELECT_2021_EXIT", 
    "ALBUM_SELECT_2022", 
    "ALBUM_SELECT_2022_EXIT", 
    "ALBUM_SELECT_2023", 
    "ALBUM_SELECT_2023_EXIT", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_A_EXIT", 
    "CELEBRITY_CAT", 
    "CELEBRITY_CAT_EXIT", 
    "CELEBRITY_EXIT", 
    "CELEBRITY_HQ", 
    "CELEBRITY_HQ_EXIT", 
    "CELEBRITY_SCREEN_REWARD", 
    "CELEBRITY_SCREEN_REWARD_EXIT", 
    "CHALLENGE", 
    "CHALLENGE_EXIT", 
    "CHANGE_CITY_NAME", 
    "CITY_NAME_SELECTING_ENTER", 
    "ENTER_CUSTOM", 
    "FAIR", 
    "FAIR_EXIT", 
    "FRIENDS", 
    "FRIENDS_EXIT", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "GIFT_MACHINE_DEFAULT_TRANSITION", 
    "GIFT_MACHINE_SWITCH", 
    "GLADE", 
    "GLADE_EXIT", 
    "MARKETPLACE", 
    "MARKETPLACE_EXIT", 
    "REMOVE_COLOR_FIR", 
    "REMOVE_SACK_OWNER_EFFECT", 
    "REMOVE_TOY_EFFECT_CIRCLE", 
    "REMOVE_TOY_EFFECT_EXPL", 
    "REMOVE_TOY_EFFECT_SMALL", 
    "RESOURCES", 
    "RESOURCES_EXIT", 
    "REWARDS_LEVELS", 
    "REWARDS_LEVELS_EXIT", 
    "SACK_OWNER", 
    "SACK_OWNER_EXIT", 
    "SIDE_BAR_CLICK", 
    "SNOWTANK", 
    "SNOWTANK_EXIT", 
    "TAB_BAR_CLICK", 
    "TOYS", 
    "TOYS_EXIT", 
    "TRANSITION_CELEBRITY", 
    "TRANSITION_FAIR", 
    "TRANSITION_INSTALLATION", 
    "TRANSITION_RESOURCES", 
    "TRANSITION_TREE", 
    "TREE", 
    "TREE_EXIT", 
    "TUTORIAL_START", 
    "UNDER_SPACE", 
    "UNDER_SPACE_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_HQ", 
    "CHALLENGE", 
    "FAIR", 
    "FRIENDS", 
    "FRIEND_HANGAR", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "HANGAR", 
    "HANGAR_VENDOR", 
    "HANGAR_VENDOR_ANIM", 
    "HANGAR_VENDOR_ANIM_OFF", 
    "HANGAR_VENDOR_ANIM_ON", 
    "HANGAR_VENDOR_MAIN", 
    "HANGAR_VENDOR_SHOP", 
    "MARKETPLACE", 
    "RESOURCES", 
    "REWARDS_LEVELS", 
    "SACK_OWNER", 
    "SNOWTANK", 
    "STATE_CELEBRITY", 
    "STATE_OVERLAY_HANGAR_GENERAL", 
    "STATE_OVERLAY_HANGAR_GENERAL_OFF", 
    "STATE_OVERLAY_HANGAR_GENERAL_ON", 
    "TOYS", 
    "TREE", 
    "UNDER_SPACE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundVars

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "RTPC_LEVEL_ATMOSPHERE", 
    "STATE_NEWYEAR_PLACE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_HolidayOpsSoundsManager__getCustomStateGroup", 
    "_HolidayOpsSoundsManager__getValueByKey", 
    "_HolidayOpsSoundsManager__playEvent", 
    "_hoController", 
    "clear", 
    "onEnterView", 
    "onExitView", 
    "playEvent", 
    "setEnterViewState", 
    "setFriendHangarState", 
    "setGiftMachineAnimState", 
    "setGiftMachineState", 
    "setHangarFilteredState", 
    "setHangarPlaceFriends", 
    "setOverlayState", 
    "setRTPC", 
    "setState", 
    "setSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.onEnterView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.onExitView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setEnterViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setFriendHangarState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setGiftMachineAnimState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setGiftMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isShop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setHangarFilteredState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setHangarPlaceFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setOverlayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, group, switch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HolidayOpsState__DEFAULT_CAMERAS", 
    "_HolidayOpsState__friendsService", 
    "_HolidayOpsState__handleSelectedEntityUpdated", 
    "_HolidayOpsState__hangarSpace", 
    "_HolidayOpsState__hoController", 
    "_HolidayOpsState__restoreObjectCamera", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getView", 
    "_onEntered", 
    "_onExited", 
    "_switchCameraToTank", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._HolidayOpsState__restoreObjectCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._switchCameraToTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.completedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.completedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.fullyCompletedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.fullyCompletedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.hasNewCompletedQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.isChallengeCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.isInChallengeView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.marathonQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.onEnterChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.onExitChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.quests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.questsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader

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

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Localization and Text

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Animation, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Animation, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForGuestARequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForTournamentRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Clans and Team Play, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.getActiveMenuTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.setActiveSidebarTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, menuName, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.triggerHintsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.LevelUpAnimation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CHANGED_VIEW", 
    "END", 
    "START"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.R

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

**Additional Topics:** XML and Game Configuration, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.TriggerHintsStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "DECORATION_ZONES", 
    "GUESTA", 
    "MARKETPLACE", 
    "NONE", 
    "RESOURCES", 
    "TOURNAMENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.TriggerHintsStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.TriggerHintsStates"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### holiday_ops.gui.impl.lobby.ho_menu_component.TypeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CHANGE", 
    "WELCOME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.TypeView._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.TypeView"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_WidgetFriendStatusHelper__connectionMgr", 
    "_WidgetFriendStatusHelper__friendsService", 
    "_WidgetFriendStatusHelper__getEvents", 
    "_WidgetFriendStatusHelper__onFriendHangarUpdate", 
    "_WidgetFriendStatusHelper__subscribe", 
    "_WidgetFriendStatusHelper__unsubscribe", 
    "_WidgetFriendStatusHelper__updateFriendOnlineStatus", 
    "_WidgetFriendStatusHelper__updateWidgetModel", 
    "clear", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__onFriendHangarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateFriendOnlineStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateWidgetModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_WidgetLevelProgressHelper__friendsService", 
    "_WidgetLevelProgressHelper__getEvents", 
    "_WidgetLevelProgressHelper__hoController", 
    "_WidgetLevelProgressHelper__initWidgetModel", 
    "_WidgetLevelProgressHelper__onAnimationEnd", 
    "_WidgetLevelProgressHelper__onDataUpdated", 
    "_WidgetLevelProgressHelper__onFriendHangarUpdate", 
    "_WidgetLevelProgressHelper__reset", 
    "_WidgetLevelProgressHelper__subscribe", 
    "_WidgetLevelProgressHelper__unsubscribe", 
    "_WidgetLevelProgressHelper__updateHangarName", 
    "_WidgetLevelProgressHelper__updateWidgetLevel", 
    "clear", 
    "createToolTipContent", 
    "initialize", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__initWidgetModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keys, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onFriendHangarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateHangarName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateWidgetLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver"
}

### holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver"
}

### holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.fillStringsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strings, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.getHOGeneralConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.ho_menu_component.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.getMainMenuName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.ho_menu_component.showHOHangarNameSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getListeners (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onTokensChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__startLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getCallbacks (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateChangedView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onAccountDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__setAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onSyncCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__needHangarSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getSoundStateValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getTabIdx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onMenuItemSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onEditName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__recreateMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getExitSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onHOCoinsUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onTriggerHintsStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getEntranceSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._onLoaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onLevelChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__serverSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__tryToDestroyTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onGoToFriendsView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onSwitchView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.TriggerHintsStates - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.TriggerHintsStates - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.TriggerHintsStates._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.TypeView - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.TypeView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.TypeView._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **INHERITS** -> holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateGlade (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.getIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriendChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateGiftMachine (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.updateIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._getModelCls (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriendGlade (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateMarketplace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.selectTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._getTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.entitiesFactory (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.scale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.resourceManager (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.uiLogger (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.formatters (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.layoutManager (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.windowsManager (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.systemLocale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.tutorial (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.LevelUpAnimation - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateFriendOnlineStatus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateWidgetModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__onFriendHangarUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__subscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._HolidayOpsState__restoreObjectCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._switchCameraToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOWidgetTopMenu - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component - **IMPORTS** -> Event (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_menu_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.onVSEObjectChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundVars - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__initWidgetModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateHangarName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onFriendHangarUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__subscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateWidgetLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__reset (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilterDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setManualData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNotificationDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setUIFlag (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilterDefaults (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.completeVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setCounters (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFavorites (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearCache (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getCounters (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._readSection (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNewbieHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setNewbieHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._readUserSection (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.isCleanPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getBattleHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getUIFlag (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.rebindKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.convert (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setFavorites (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSettingsDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setBattleHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setFilter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getManualData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.onSettingsChanging (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getItemsMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getItemsMenuType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setCurrentView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setHasEditNameButton (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getIsAnimationLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.widgetLevelProgress (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getWidgetLevelProgressType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getCurrentView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getHasEditNameButton (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getHasChangedViewAnimation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setItemsMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.widgetFriendStatus (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getStartIndexMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.triggerHintTabs (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setStartIndexMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setHasChangedViewAnimation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setIsAnimationLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getWidgetFriendStatusType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getTriggerHintTabsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundConfigKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.MenuTriggerHints - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.MenuTriggerHints - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.ho_menu_component.MenuTriggerHints._member_type_ (Runtime class dictionary)