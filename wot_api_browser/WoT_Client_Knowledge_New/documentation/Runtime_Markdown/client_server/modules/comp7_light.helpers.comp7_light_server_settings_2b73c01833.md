# comp7_light.helpers.comp7_light_server_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/comp7_light.helpers.comp7_light_server_settings
- **Objects:** 57
- **Updated:** 2026-12-02 10:58:47

## Objects

### comp7_light.helpers.comp7_light_server_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleReplay", 
    "Comp7LightServerSettings", 
    "Configs", 
    "Event", 
    "EventManager", 
    "ILobbyContext", 
    "_Comp7LightConfig", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "makeTupleByDict", 
    "namedtuple", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7LightServerSettings__lobbyContext", 
    "_Comp7LightServerSettings__onServerSettingsChanged", 
    "_Comp7LightServerSettings__setInitialValues", 
    "_Comp7LightServerSettings__update", 
    "comp7LightConfig", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__setInitialValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings.comp7LightConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7_LIGHT_CONFIG", 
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

### comp7_light.helpers.comp7_light_server_settings.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Configs"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.Event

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

### comp7_light.helpers.comp7_light_server_settings.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.EventManager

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

### comp7_light.helpers.comp7_light_server_settings.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext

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

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Resources and Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Resources and Configuration

### comp7_light.helpers.comp7_light_server_settings.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings._logger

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

### comp7_light.helpers.comp7_light_server_settings.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7_light.helpers.comp7_light_server_settings.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- comp7_light.helpers.comp7_light_server_settings - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings.fini (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings - **DECLARES_PROPERTY** -> comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings.comp7LightConfig (Runtime property descriptor)
- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__update (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.Comp7LightServerSettings._Comp7LightServerSettings__setInitialValues (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.helpers.comp7_light_server_settings - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- comp7_light.helpers.comp7_light_server_settings - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7_light.helpers.comp7_light_server_settings.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings.EventManager - **DECLARES_PROPERTY** -> comp7_light.helpers.comp7_light_server_settings.EventManager.hasAnyListener (Runtime property descriptor)
- comp7_light.helpers.comp7_light_server_settings.EventManager - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.EventManager.clear (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.EventManager - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.EventManager.register (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getCredentials (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getRegionCode (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getServerSettings (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_PROPERTY** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isAccountComplete (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getPeripheryName (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setCredentials (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.update (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setServerSettings (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.setAccountComplete (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getBattlesCount (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.clear (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.getGuiCtx (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_PROPERTY** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.collectUiStats (Runtime property descriptor)
- comp7_light.helpers.comp7_light_server_settings.ILobbyContext - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig - **INHERITS** -> comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.asDict (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.defaults (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings._Comp7LightConfig.replace (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings.Configs - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.Configs._member_type_ (Runtime class dictionary)
- comp7_light.helpers.comp7_light_server_settings.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- comp7_light.helpers.comp7_light_server_settings.Event - **DECLARES_METHOD** -> comp7_light.helpers.comp7_light_server_settings.Event.clear (Runtime class dictionary)