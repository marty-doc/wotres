# web.web_client_api.ui.util

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.util
- **Objects:** 281
- **Updated:** 2026-12-02 11:23:48

## Objects

### web.web_client_api.ui.util

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/util.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 73, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "AccountSettings", 
    "CrewBookCacheType", 
    "Field", 
    "HEADER_BUTTONS_COUNTERS_CHANGED_EVENT", 
    "HasCtxEvent", 
    "IAppLoader", 
    "IExternalLinksController", 
    "IGoodiesCache", 
    "IItemsCache", 
    "IWebController", 
    "ItemPackEntry", 
    "ItemPackType", 
    "MessengerStorageDescriptor", 
    "NEW_LOBBY_TAB_COUNTER", 
    "PlatformFetchProductListCtx", 
    "SPAAccountAttributeCtx", 
    "SPA_ID_TYPES", 
    "TC", 
    "UsersInfoHelper", 
    "UsersStorage", 
    "UtilWebApiMixin", 
    "VIEW_ALIAS", 
    "W2CSchema", 
    "WebCommandException", 
    "_AccountAttribute", 
    "_COUNTER_IDS_MAP", 
    "_ChatAvailabilitySchema", 
    "_GetCountersSchema", 
    "_PlatformProductListSchema", 
    "_RunTriggerChainSchema", 
    "_SelectBattleTypeSchema", 
    "_SetCounterSchema", 
    "_ShowAdditionalRewardsTooltipSchema", 
    "_ShowAwardsTooltipSchema", 
    "_ShowCollectionItemTooltipSchema", 
    "_ShowCustomTooltipSchema", 
    "_ShowItemTooltipSchema", 
    "_ShowSimpleTooltipSchema", 
    "_ShowToolTipSchema", 
    "_UrlInfoSchema", 
    "_VehicleCustomizationPreviewSchema", 
    "_counterIdValidator", 
    "_counterIdsValidator", 
    "_itemTypeValidator", 
    "absolute_import", 
    "basestring", 
    "battle_selector_items", 
    "canInstallStyle", 
    "dependency", 
    "dumpDossier", 
    "g_eventBus", 
    "getCDFromId", 
    "getNonQuestBonuses", 
    "isRareAchievement", 
    "lookupItem", 
    "makeIntCompactDescrByID", 
    "makeTooltip", 
    "parseIntCompactDescr", 
    "runSalesChain", 
    "showAwardsTooltip", 
    "showInvitationInWindowsBar", 
    "showItemTooltip", 
    "time_utils", 
    "typing", 
    "viewitems", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ACHIEVEMENT_BLOCK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.util.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### web.web_client_api.ui.util.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### web.web_client_api.ui.util.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### web.web_client_api.ui.util.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### web.web_client_api.ui.util.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### web.web_client_api.ui.util.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### web.web_client_api.ui.util.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.util.CrewBookCacheType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CREW_BOOK", 
    "ITEM_GROUP", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.HEADER_BUTTONS_COUNTERS_CHANGED_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lobbyHeaderButtonsCountersChanged

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.util.HasCtxEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.util.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.util.IExternalLinksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IExternalLinksController.externalAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IExternalLinksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IExternalLinksController.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, params, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IExternalLinksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IExternalLinksController.open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IExternalLinksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.util.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.IWebController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.util.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ui.util.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Security and Validation

### web.web_client_api.ui.util.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.util.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ui.util.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ui.util.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ItemPackEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ItemPackEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry.compensation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry.extra

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry.iconSource

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry.title

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackEntry.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.util.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.ItemPackType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### web.web_client_api.ui.util.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### web.web_client_api.ui.util.NEW_LOBBY_TAB_COUNTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newLobbyTabCounter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### web.web_client_api.ui.util.PlatformFetchProductListCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getParams", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### web.web_client_api.ui.util.PlatformFetchProductListCtx.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.PlatformFetchProductListCtx"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### web.web_client_api.ui.util.PlatformFetchProductListCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.PlatformFetchProductListCtx"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration, Store and Purchases

### web.web_client_api.ui.util.PlatformFetchProductListCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.PlatformFetchProductListCtx"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Security and Validation, Store and Purchases

### web.web_client_api.ui.util.PlatformFetchProductListCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.PlatformFetchProductListCtx"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### web.web_client_api.ui.util.PlatformFetchProductListCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.PlatformFetchProductListCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Platform and System Integration, Store and Purchases

### web.web_client_api.ui.util.SPAAccountAttributeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getRequestType", 
    "getRequestedAttr", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### web.web_client_api.ui.util.SPAAccountAttributeCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.SPAAccountAttributeCtx"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### web.web_client_api.ui.util.SPAAccountAttributeCtx.getRequestedAttr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.SPAAccountAttributeCtx"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### web.web_client_api.ui.util.SPAAccountAttributeCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.SPAAccountAttributeCtx"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, XML and Game Configuration

### web.web_client_api.ui.util.SPAAccountAttributeCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.SPAAccountAttributeCtx"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### web.web_client_api.ui.util.SPAAccountAttributeCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.SPAAccountAttributeCtx"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, XML and Game Configuration

### web.web_client_api.ui.util.TC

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.util.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UsersStorage"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_UtilWebApiMixin__getErrorResponse", 
    "_getTooltipMgr", 
    "_hideWulfToolTip", 
    "_lnkCtrl", 
    "_webCtrl", 
    "blinkTaskbar", 
    "canStyleBeInstalled", 
    "checkIfChatAvailable", 
    "getCountersInfo", 
    "getCurrentLocalServerTimestamp", 
    "getUrlInfo", 
    "goodiesCache", 
    "handleFetchProductList", 
    "handleGetAccountAttributeByPrefix", 
    "hideToolTip", 
    "hideWulfToolTip", 
    "itemsCache", 
    "runTriggerChain", 
    "selectBattleType", 
    "setCounterState", 
    "showAdditionalRewardsTooltip", 
    "showAwardsTooltip", 
    "showCollectionItemTooltip", 
    "showCustomTooltip", 
    "showItemTooltip", 
    "showSimpleTooltip", 
    "showTooltip", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin._UtilWebApiMixin__getErrorResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin._getTooltipMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin._hideWulfToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.blinkTaskbar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.canStyleBeInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.checkIfChatAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.util.UtilWebApiMixin.getCountersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.getCurrentLocalServerTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.getUrlInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.handleFetchProductList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.util.UtilWebApiMixin.handleGetAccountAttributeByPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### web.web_client_api.ui.util.UtilWebApiMixin.hideToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.hideWulfToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.runTriggerChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.selectBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.setCounterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.showAdditionalRewardsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.util.UtilWebApiMixin.showAwardsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.showCollectionItemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.showCustomTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.showItemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.showSimpleTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.UtilWebApiMixin.showTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.util.UtilWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.util.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.WebCommandException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.ui.util._AccountAttribute

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "attr_prefix"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### web.web_client_api.ui.util._ChatAvailabilitySchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "receiver_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.util._GetCountersSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "id_list"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### web.web_client_api.ui.util._PlatformProductListSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "additional_data", 
    "category", 
    "country", 
    "language", 
    "product_codes", 
    "response_fields", 
    "response_fields_profile", 
    "storefront", 
    "wgid"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### web.web_client_api.ui.util._RunTriggerChainSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "trigger_chain_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util._SelectBattleTypeSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "battle_type"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### web.web_client_api.ui.util._SetCounterSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "id", 
    "value"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### web.web_client_api.ui.util._ShowAdditionalRewardsTooltipSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "rewards", 
    "x", 
    "y"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.util._ShowAwardsTooltipSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "data", 
    "type"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util._ShowCollectionItemTooltipSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "cd", 
    "x", 
    "y"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util._ShowCustomTooltipSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "body", 
    "header"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util._ShowItemTooltipSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "count", 
    "extra", 
    "id", 
    "type"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util._ShowSimpleTooltipSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "body"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util._ShowToolTipSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "blockId", 
    "itemId", 
    "tooltipType"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util._UrlInfoSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "url"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util._VehicleCustomizationPreviewSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "style_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.util._counterIdValidator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### web.web_client_api.ui.util._counterIdsValidator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### web.web_client_api.ui.util._itemTypeValidator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.ui.util.canInstallStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### web.web_client_api.ui.util.dumpDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.getCDFromId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemType, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### web.web_client_api.ui.util.isRareAchievement

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievement)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.util.lookupItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawItem, itemsCache, goodiesCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.runSalesChain

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.showAwardsTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (toolTipMgr, itemType, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.showInvitationInWindowsBar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### web.web_client_api.ui.util.showItemTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (toolTipMgr, rawItem, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.util.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.util.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.ui.util._ShowItemTooltipSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util.UtilWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.checkIfChatAvailable (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.handleGetAccountAttributeByPrefix (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.getCountersInfo (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin._getTooltipMgr (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.hideToolTip (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin._hideWulfToolTip (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.showAdditionalRewardsTooltip (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.showCustomTooltip (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.canStyleBeInstalled (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.showSimpleTooltip (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.showItemTooltip (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.getCurrentLocalServerTimestamp (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.selectBattleType (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.handleFetchProductList (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.showTooltip (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.setCounterState (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin._UtilWebApiMixin__getErrorResponse (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.runTriggerChain (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.showAwardsTooltip (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.blinkTaskbar (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.getUrlInfo (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.showCollectionItemTooltip (Runtime class dictionary)
- web.web_client_api.ui.util.UtilWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.util.UtilWebApiMixin.hideWulfToolTip (Runtime class dictionary)
- web.web_client_api.ui.util.WebCommandException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.ui.util._UrlInfoSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- web.web_client_api.ui.util.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.util.Field - **DECLARES_METHOD** -> web.web_client_api.ui.util.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.util.Field - **DECLARES_METHOD** -> web.web_client_api.ui.util.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.util - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- web.web_client_api.ui.util.HasCtxEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- web.web_client_api.ui.util.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.util._SelectBattleTypeSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util._ShowAdditionalRewardsTooltipSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.fini (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.getDemountKits (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.clear (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.getDiscount (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.getDiscounts (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.getDemountKit (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.init (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.getGoodie (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- web.web_client_api.ui.util.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- web.web_client_api.ui.util.ItemPackEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.ItemPackEntry.description (Runtime property descriptor)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.ItemPackEntry.extra (Runtime property descriptor)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_METHOD** -> web.web_client_api.ui.util.ItemPackEntry._make (Runtime class dictionary)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_METHOD** -> web.web_client_api.ui.util.ItemPackEntry._replace (Runtime class dictionary)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_METHOD** -> web.web_client_api.ui.util.ItemPackEntry._asdict (Runtime class dictionary)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.ItemPackEntry.id (Runtime property descriptor)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.ItemPackEntry.count (Runtime property descriptor)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.ItemPackEntry.title (Runtime property descriptor)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.ItemPackEntry.iconSource (Runtime property descriptor)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.ItemPackEntry.compensation (Runtime property descriptor)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.ItemPackEntry.type (Runtime property descriptor)
- web.web_client_api.ui.util.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.ItemPackEntry.groupID (Runtime property descriptor)
- web.web_client_api.ui.util._AccountAttribute - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util._ShowToolTipSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util.PlatformFetchProductListCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- web.web_client_api.ui.util.PlatformFetchProductListCtx - **DECLARES_METHOD** -> web.web_client_api.ui.util.PlatformFetchProductListCtx.getRequestType (Runtime class dictionary)
- web.web_client_api.ui.util.PlatformFetchProductListCtx - **DECLARES_METHOD** -> web.web_client_api.ui.util.PlatformFetchProductListCtx.isAuthorizationRequired (Runtime class dictionary)
- web.web_client_api.ui.util.PlatformFetchProductListCtx - **DECLARES_METHOD** -> web.web_client_api.ui.util.PlatformFetchProductListCtx.isClanSyncRequired (Runtime class dictionary)
- web.web_client_api.ui.util.PlatformFetchProductListCtx - **DECLARES_METHOD** -> web.web_client_api.ui.util.PlatformFetchProductListCtx.isCaching (Runtime class dictionary)
- web.web_client_api.ui.util.PlatformFetchProductListCtx - **DECLARES_METHOD** -> web.web_client_api.ui.util.PlatformFetchProductListCtx.getParams (Runtime class dictionary)
- web.web_client_api.ui.util._PlatformProductListSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util.ItemPackType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.util.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.fini (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.getUserName (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.clear (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.getUserTags (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.getUserRating (Runtime class dictionary)
- web.web_client_api.ui.util.UsersInfoHelper - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersInfoHelper.getContact (Runtime class dictionary)
- web.web_client_api.ui.util._ShowAwardsTooltipSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util - **IMPORTS** -> typing (Runtime module namespace reference)
- web.web_client_api.ui.util.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getNotifications (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getFilterDefault (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setManualData (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getNotificationDefault (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setUIFlag (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getFilterDefaults (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings._getValue (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.completeVersionedRules (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setCounters (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getFavorites (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.clearCache (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getCounters (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setNotifications (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings._readSection (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getNewbieHints (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setNewbieHints (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings._readUserSection (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.isCleanPC (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getBattleHints (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getUIFlag (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getFilter (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setSettings (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.rebindKey (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.convert (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getSettings (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setFavorites (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getSettingsDefault (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setBattleHints (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setFilter (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getManualData (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings._setValue (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.onSettingsChanging (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.clearVersionedRules (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.ui.util.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.util.AccountSettings.setSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.util._ShowCustomTooltipSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util._GetCountersSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util._RunTriggerChainSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.util.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.invalidate (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.addListener (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.getAccountProfile (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.requestUsers (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.getClanCommonData (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.stop (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.getClanDbID (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.isLoggedOn (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.fini (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.sendRequest (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.login (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.removeListener (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.getLimits (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.isAvailable (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.getClanDossier (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.resyncLogin (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.getWebRequester (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.IWebController.isStarted (Runtime property descriptor)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.start (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.init (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.changeState (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.getStateID (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.onStateUpdated (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.getAccessTokenData (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.isEnabled (Runtime class dictionary)
- web.web_client_api.ui.util.IWebController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- web.web_client_api.ui.util._ShowSimpleTooltipSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.ui.util.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.ui.util.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.ui.util.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.util.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.ui.util.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.ui.util.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.ui.util.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.ui.util.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.util.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.ui.util.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- web.web_client_api.ui.util._SetCounterSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util._VehicleCustomizationPreviewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- web.web_client_api.ui.util.MessengerStorageDescriptor - **DECLARES_METHOD** -> web.web_client_api.ui.util.MessengerStorageDescriptor.get (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.getGroups (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.getEmptyGroups (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.reduce (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.all (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.getGroupsDict (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.getUser (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.removeUser (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.isGroupEmpty (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.getCount (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage._getServerRevKey (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.removeTags (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.markAsBreaker (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.getOpenedGroups (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.setOpenedGroups (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.setUser (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.setClanMembersList (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.clearBreakers (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.isClanMember (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.getUserGuiType (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage._getCachedData (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage._setCachedData (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.addUser (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.clear (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.getList (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.switch (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.isGroupExists (Runtime class dictionary)
- web.web_client_api.ui.util.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.util.UsersStorage.addEmptyGroup (Runtime class dictionary)
- web.web_client_api.ui.util.SPAAccountAttributeCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- web.web_client_api.ui.util.SPAAccountAttributeCtx - **DECLARES_METHOD** -> web.web_client_api.ui.util.SPAAccountAttributeCtx.getRequestType (Runtime class dictionary)
- web.web_client_api.ui.util.SPAAccountAttributeCtx - **DECLARES_METHOD** -> web.web_client_api.ui.util.SPAAccountAttributeCtx.isAuthorizationRequired (Runtime class dictionary)
- web.web_client_api.ui.util.SPAAccountAttributeCtx - **DECLARES_METHOD** -> web.web_client_api.ui.util.SPAAccountAttributeCtx.isClanSyncRequired (Runtime class dictionary)
- web.web_client_api.ui.util.SPAAccountAttributeCtx - **DECLARES_METHOD** -> web.web_client_api.ui.util.SPAAccountAttributeCtx.isCaching (Runtime class dictionary)
- web.web_client_api.ui.util.SPAAccountAttributeCtx - **DECLARES_METHOD** -> web.web_client_api.ui.util.SPAAccountAttributeCtx.getRequestedAttr (Runtime class dictionary)
- web.web_client_api.ui.util.TC - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.util - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ui.util.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.changeSpace (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.getWaitingWorker (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.createBattle (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.switchAccountEntity (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.attachCursor (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.getAppStateID (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.fini (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.createLobby (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.detachCursor (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.showLobby (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.getSpaceID (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.syncCursor (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.destroyLobby (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.getDefBattleApp (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.init (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.getApp (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.handleKey (Runtime class dictionary)
- web.web_client_api.ui.util.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.util.IAppLoader.destroyBattle (Runtime class dictionary)
- web.web_client_api.ui.util._ChatAvailabilitySchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util._ShowCollectionItemTooltipSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.util.IExternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.util.IExternalLinksController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IExternalLinksController.getURL (Runtime class dictionary)
- web.web_client_api.ui.util.IExternalLinksController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IExternalLinksController.externalAllowed (Runtime class dictionary)
- web.web_client_api.ui.util.IExternalLinksController - **DECLARES_METHOD** -> web.web_client_api.ui.util.IExternalLinksController.open (Runtime class dictionary)