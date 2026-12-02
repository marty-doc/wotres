# comp7.helpers.comp7_server_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/comp7.helpers.comp7_server_settings
- **Objects:** 72
- **Updated:** 2026-12-02 10:58:27

## Objects

### comp7.helpers.comp7_server_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/helpers/comp7_server_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BattleReplay", 
    "Comp7Config", 
    "Comp7Division", 
    "Comp7RanksConfig", 
    "Comp7RewardsConfig", 
    "Comp7ServerSettings", 
    "Configs", 
    "Event", 
    "EventManager", 
    "ILobbyContext", 
    "_Comp7QualificationConfig", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "logging", 
    "makeTupleByDict", 
    "settingsBlock", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7Config

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_preprocessData", 
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7Config._preprocessData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7Config"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7Config.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7Config"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7Division

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_Comp7Division__compare", 
    "activityPointsPerBattle", 
    "dvsnID", 
    "hasRankInactivity", 
    "index", 
    "range", 
    "rank", 
    "ratingPointsPenalty", 
    "seasonPoints", 
    "serialIdx", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7Division._Comp7Division__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7Division"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7RanksConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7RanksConfig__dictDivisionsToComp7Divisions", 
    "_preprocessData", 
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7RanksConfig._Comp7RanksConfig__dictDivisionsToComp7Divisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, divisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7RanksConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7RanksConfig._preprocessData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7RanksConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7RanksConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7RanksConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7RewardsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "defaults", 
    "getCosts"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7RewardsConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7RewardsConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7RewardsConfig.getCosts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7RewardsConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7ServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_Comp7ServerSettings__lobbyContext", 
    "_Comp7ServerSettings__onServerSettingsChanged", 
    "_Comp7ServerSettings__setInitValues", 
    "_Comp7ServerSettings__update", 
    "_Comp7ServerSettings__updateComp7", 
    "_Comp7ServerSettings__updateComp7PrestigeRanks", 
    "_Comp7ServerSettings__updateComp7Rewards", 
    "comp7Config", 
    "comp7RanksConfig", 
    "comp7RewardsConfig", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__setInitValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7PrestigeRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7Rewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7Config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7RanksConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7RewardsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Comp7ServerSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMP7_CONFIG", 
    "COMP7_RANKS_CONFIG", 
    "COMP7_REWARDS_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Configs"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.EventManager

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Resources and Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7.helpers.comp7_server_settings.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings._Comp7QualificationConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

**Additional Topics:** Resources and Configuration, Crew and Skills, Equipment and Consumables, XML and Game Configuration

### comp7.helpers.comp7_server_settings._Comp7QualificationConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.comp7_server_settings._Comp7QualificationConfig"
}

**Additional Topics:** Resources and Configuration, Crew and Skills, Equipment and Consumables, XML and Game Configuration

### comp7.helpers.comp7_server_settings._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.settingsBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (className, fields)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.helpers.comp7_server_settings.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- comp7.helpers.comp7_server_settings.Comp7Config - **INHERITS** -> helpers.server_settings.SettingsBlock (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Comp7Config - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7Config._preprocessData (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7Config - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7Config.defaults (Runtime class dictionary)
- comp7.helpers.comp7_server_settings - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- comp7.helpers.comp7_server_settings - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.helpers.comp7_server_settings - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.helpers.comp7_server_settings.Comp7Division - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Comp7Division - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7Division._Comp7Division__compare (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.getCredentials (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.getRegionCode (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.getServerSettings (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_PROPERTY** -> comp7.helpers.comp7_server_settings.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.isAccountComplete (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.getPeripheryName (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.setCredentials (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.update (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.setServerSettings (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.setAccountComplete (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.getBattlesCount (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.clear (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.getGuiCtx (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_PROPERTY** -> comp7.helpers.comp7_server_settings.ILobbyContext.collectUiStats (Runtime property descriptor)
- comp7.helpers.comp7_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings - **DECLARES_PROPERTY** -> comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7Config (Runtime property descriptor)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7 (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__setInitValues (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__update (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7ServerSettings.fini (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7Rewards (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7PrestigeRanks (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings - **DECLARES_PROPERTY** -> comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7RanksConfig (Runtime property descriptor)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__onServerSettingsChanged (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings - **DECLARES_PROPERTY** -> comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7RewardsConfig (Runtime property descriptor)
- comp7.helpers.comp7_server_settings - **IMPORTS** -> copy (Runtime module namespace reference)
- comp7.helpers.comp7_server_settings - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.helpers.comp7_server_settings.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.EventManager - **DECLARES_PROPERTY** -> comp7.helpers.comp7_server_settings.EventManager.hasAnyListener (Runtime property descriptor)
- comp7.helpers.comp7_server_settings.EventManager - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.EventManager.clear (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.EventManager - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.EventManager.register (Runtime class dictionary)
- comp7.helpers.comp7_server_settings - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.helpers.comp7_server_settings.Comp7RanksConfig - **INHERITS** -> helpers.server_settings.SettingsBlock (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Comp7RanksConfig - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7RanksConfig._Comp7RanksConfig__dictDivisionsToComp7Divisions (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7RanksConfig - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7RanksConfig.defaults (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7RanksConfig - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7RanksConfig._preprocessData (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Configs - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Configs._member_type_ (Runtime class dictionary)
- comp7.helpers.comp7_server_settings._Comp7QualificationConfig - **INHERITS** -> helpers.server_settings.SettingsBlock (Runtime class __bases__)
- comp7.helpers.comp7_server_settings._Comp7QualificationConfig - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings._Comp7QualificationConfig.defaults (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7RewardsConfig - **INHERITS** -> helpers.server_settings.SettingsBlock (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Comp7RewardsConfig - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7RewardsConfig.defaults (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7RewardsConfig - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Comp7RewardsConfig.getCosts (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Event - **DECLARES_METHOD** -> comp7.helpers.comp7_server_settings.Event.clear (Runtime class dictionary)