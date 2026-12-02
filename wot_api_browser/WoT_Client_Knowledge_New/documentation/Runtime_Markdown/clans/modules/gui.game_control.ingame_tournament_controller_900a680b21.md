# gui.game_control.ingame_tournament_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.game_control.ingame_tournament_controller
- **Objects:** 271
- **Updated:** 2026-12-02 11:05:21

## Objects

### gui.game_control.ingame_tournament_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/ingame_tournament_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "AccountSettings", 
    "CURRENT_REALM", 
    "CallbackDelayer", 
    "Configs", 
    "Event", 
    "EventManager", 
    "IEventsService", 
    "IGlobalListener", 
    "IIngameTournamentController", 
    "ILobbyContext", 
    "INGAME_TOURNAMENT_OLS_INTRO_SEEN", 
    "INGAME_TOURNAMENT_SECTION", 
    "INGAME_TOURNAMENT_WCI_INTRO_SEEN", 
    "IOffersDataProvider", 
    "IWebController", 
    "IngameTournamentBracketType", 
    "IngameTournamentController", 
    "IngameTournamentGetDataCtx", 
    "IngameTournamentLogoSize", 
    "IngameTournamentMatchState", 
    "IngameTournamentState", 
    "IngameTournamentType", 
    "IngameTournamentUrlType", 
    "URLMacros", 
    "_GroupData", 
    "_IngameTournamentData", 
    "_LeaderboardData", 
    "_MatchData", 
    "_PrizePoolData", 
    "_RewardData", 
    "_StageData", 
    "_TeamData", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "events", 
    "findFirst", 
    "first", 
    "g_eventBus", 
    "g_playerEvents", 
    "getServerUTCTime", 
    "getShopURL", 
    "iteritems", 
    "logging", 
    "showIngameShop", 
    "showOfferGiftsWindow", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.AccountSettings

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.game_control.ingame_tournament_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.game_control.ingame_tournament_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### gui.game_control.ingame_tournament_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.ingame_tournament_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.ingame_tournament_controller.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.ingame_tournament_controller.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.ingame_tournament_controller.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.ingame_tournament_controller.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.game_control.ingame_tournament_controller.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.ingame_tournament_controller.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.ingame_tournament_controller.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.Configs"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IEventsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.game_control.ingame_tournament_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.game_control.ingame_tournament_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IIngameTournamentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentShowmatch", 
    "getIsIntroSeen", 
    "getNextShowmatch", 
    "getOfferGiftsToken", 
    "getTokenStoreOpeningTime", 
    "getTournamentShowmatchPeriod", 
    "getTournamentState", 
    "isTournamentAvailable", 
    "onTournamentEntryPointUpdated", 
    "onTournamentWGCGDataUpdated", 
    "openOfferGifts", 
    "openShop", 
    "requestTournamentWGCGData", 
    "setIsIntroSeen"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getCurrentShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getNextShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getOfferGiftsToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTokenStoreOpeningTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTournamentShowmatchPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTournamentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.isTournamentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.openOfferGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType, overrideOnBackCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.openShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.requestTournamentWGCGData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.setIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.ingame_tournament_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.ingame_tournament_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ingame_tournament_controller.INGAME_TOURNAMENT_OLS_INTRO_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

OLSIntroSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.INGAME_TOURNAMENT_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ingameTournament

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.INGAME_TOURNAMENT_WCI_INTRO_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

WCIIntroSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.ingame_tournament_controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentBracketType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DE", 
    "RR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentBracketType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentBracketType"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_IngameTournamentController__eventsService", 
    "_IngameTournamentController__getConfig", 
    "_IngameTournamentController__getConfigByTournamentType", 
    "_IngameTournamentController__getNextUpdateTimestamp", 
    "_IngameTournamentController__lobbyContext", 
    "_IngameTournamentController__offersProvider", 
    "_IngameTournamentController__onConfigUpdated", 
    "_IngameTournamentController__onPrbDispatcherCreated", 
    "_IngameTournamentController__onServerSettingsChanged", 
    "_IngameTournamentController__updateTournamentEntryPoint", 
    "_IngameTournamentController__webCtrl", 
    "fini", 
    "getCurrentShowmatch", 
    "getIsIntroSeen", 
    "getNextShowmatch", 
    "getOfferGiftsToken", 
    "getTokenStoreOpeningTime", 
    "getTournamentShowmatchPeriod", 
    "getTournamentState", 
    "isTournamentAvailable", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "openOfferGifts", 
    "openShop", 
    "requestTournamentWGCGData", 
    "setIsIntroSeen"
  ], 
  "bases": [
    "skeletons.gui.game_control.IIngameTournamentController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getConfigByTournamentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getNextUpdateTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onConfigUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onPrbDispatcherCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__updateTournamentEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getCurrentShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getNextShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getOfferGiftsToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getTokenStoreOpeningTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getTournamentShowmatchPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getTournamentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController.isTournamentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController.openOfferGifts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IngameTournamentController.openShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.IngameTournamentController.requestTournamentWGCGData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentController.setIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentLogoSize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EXTRA_LARGE", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentLogoSize._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentLogoSize"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentMatchState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMPLETED", 
    "IN_LIVE", 
    "UPCOMING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentMatchState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentMatchState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BETWEEN_SHOWMATCHES", 
    "FINISHED", 
    "INTRO", 
    "IN_PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "OLS", 
    "WCI", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentType"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentUrlType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DOUYIN", 
    "HUYA", 
    "TWITCH", 
    "YOUTUBE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.IngameTournamentUrlType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentUrlType"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.URLMacros"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.URLMacros"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.URLMacros"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.URLMacros"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller.URLMacros"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._GroupData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromParamsDict"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._GroupData"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._GroupData.fromParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params, bracketType, stageIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._GroupData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._IngameTournamentData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_IngameTournamentData__getStreamUrlData", 
    "fromRequestResponse", 
    "getAllMatches", 
    "getLastPrizePoolUpdate", 
    "getLeaderboardDataByTeam", 
    "getLiveMatch", 
    "getRewardForPosition", 
    "getTotalRewardAmount", 
    "getUpcomingMatches", 
    "isDynamicPrizePool"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._IngameTournamentData"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._IngameTournamentData._IngameTournamentData__getStreamUrlData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._IngameTournamentData.fromRequestResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, wgcgResponse)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getAllMatches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getLastPrizePoolUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getLeaderboardDataByTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getLiveMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getRewardForPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getTotalRewardAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getUpcomingMatches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._IngameTournamentData.isDynamicPrizePool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._LeaderboardData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromParamsData"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._LeaderboardData"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._LeaderboardData.fromParamsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, paramsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._LeaderboardData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._MatchData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "bestOf", 
    "fromParamsDict", 
    "state"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._MatchData"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._MatchData.bestOf

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller._MatchData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._MatchData.fromParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params, bracketType, stageIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._MatchData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._MatchData.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller._MatchData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._PrizePoolData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromParamsData"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._PrizePoolData"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._PrizePoolData.fromParamsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, paramsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._PrizePoolData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._RewardData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromParamsDict"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._RewardData"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.ingame_tournament_controller._RewardData.fromParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._RewardData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.ingame_tournament_controller._StageData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromParamsDict"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._StageData"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._StageData.fromParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params, stageIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._StageData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._TeamData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TeamData__getLogoSizeByStr", 
    "fromParamsDict"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._TeamData"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._TeamData._TeamData__getLogoSizeByStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (logoSizeStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._TeamData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._TeamData.fromParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ingame_tournament_controller._TeamData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.ingame_tournament_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.ingame_tournament_controller.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ingame_tournament_controller.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.getShopURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.ingame_tournament_controller.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.ingame_tournament_controller.showIngameShop

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.game_control.ingame_tournament_controller.showOfferGiftsWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.game_control.ingame_tournament_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- gui.game_control.ingame_tournament_controller.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.URLMacros - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.URLMacros.parse (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.URLMacros - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.URLMacros.clear (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.URLMacros - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.URLMacros - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.URLMacros.hasMarcos (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.URLMacros - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.URLMacros._replace (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData - **INHERITS** -> gui.game_control.ingame_tournament_controller._IngameTournamentData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._IngameTournamentData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._IngameTournamentData.getRewardForPosition (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._IngameTournamentData.isDynamicPrizePool (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._IngameTournamentData.fromRequestResponse (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._IngameTournamentData.getAllMatches (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._IngameTournamentData.getUpcomingMatches (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._IngameTournamentData.getLiveMatch (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._IngameTournamentData.getTotalRewardAmount (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._IngameTournamentData.getLastPrizePoolUpdate (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._IngameTournamentData.getLeaderboardDataByTeam (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._IngameTournamentData._IngameTournamentData__getStreamUrlData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.getRequestType (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isClanSyncRequired (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isCaching (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentType - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentType._member_type_ (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentUrlType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentUrlType - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentUrlType._member_type_ (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.EventManager - **DECLARES_PROPERTY** -> gui.game_control.ingame_tournament_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentLogoSize - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentLogoSize - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentLogoSize._member_type_ (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **INHERITS** -> skeletons.gui.game_control.IIngameTournamentController (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__updateTournamentEntryPoint (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getNextUpdateTimestamp (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.fini (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.getTournamentState (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getConfig (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getConfigByTournamentType (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.openOfferGifts (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.openShop (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.getNextShowmatch (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onPrbDispatcherCreated (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onConfigUpdated (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentBracketType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentBracketType - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentBracketType._member_type_ (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.ingame_tournament_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.Configs - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._RewardData - **INHERITS** -> gui.game_control.ingame_tournament_controller._RewardData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._RewardData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._RewardData.fromParamsDict (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._MatchData - **INHERITS** -> gui.game_control.ingame_tournament_controller._MatchData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._MatchData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._MatchData.fromParamsDict (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._MatchData - **DECLARES_PROPERTY** -> gui.game_control.ingame_tournament_controller._MatchData.state (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller._MatchData - **DECLARES_PROPERTY** -> gui.game_control.ingame_tournament_controller._MatchData.bestOf (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.addListener (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.stop (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.fini (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.login (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_PROPERTY** -> gui.game_control.ingame_tournament_controller.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.start (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.init (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.changeState (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._StageData - **INHERITS** -> gui.game_control.ingame_tournament_controller._StageData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._StageData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._StageData.fromParamsDict (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.CallbackDelayer.destroy (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._PrizePoolData - **INHERITS** -> gui.game_control.ingame_tournament_controller._PrizePoolData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._PrizePoolData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._PrizePoolData.fromParamsData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.ingame_tournament_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.ingame_tournament_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentState - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentState._member_type_ (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IEventsService - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IEventsService.updateEntries (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IEventsService.finalize (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IEventsService.getEntries (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IEventsService.stopListening (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IEventsService.getEntryData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IEventsService.startListening (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService - **DECLARES_PROPERTY** -> gui.game_control.ingame_tournament_controller.IEventsService.isAvailable (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.ingame_tournament_controller._TeamData - **INHERITS** -> gui.game_control.ingame_tournament_controller._TeamData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._TeamData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._TeamData.fromParamsDict (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._TeamData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._TeamData._TeamData__getLogoSizeByStr (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.stop (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.update (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.fini (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.init (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.start (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._LeaderboardData - **INHERITS** -> gui.game_control.ingame_tournament_controller._LeaderboardData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._LeaderboardData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._LeaderboardData.fromParamsData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentMatchState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentMatchState - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IngameTournamentMatchState._member_type_ (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.openShop (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.ingame_tournament_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.ingame_tournament_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.Event - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller.Event.clear (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._GroupData - **INHERITS** -> gui.game_control.ingame_tournament_controller._GroupData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._GroupData - **DECLARES_METHOD** -> gui.game_control.ingame_tournament_controller._GroupData.fromParamsDict (Runtime class dictionary)