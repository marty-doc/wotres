# gui.platform.wgnp.base.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.platform.wgnp.base.controller
- **Objects:** 48
- **Updated:** 2026-12-02 11:15:01

## Objects

### gui.platform.wgnp.base.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/wgnp/base/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AsyncReturn", 
    "ILobbyContext", 
    "IWGNPRequestController", 
    "PlatformRequestController", 
    "REQUEST_TIMEOUT", 
    "WGNPRequestController", 
    "dependency", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.base.controller.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.wgnp.base.controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.wgnp.base.controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.wgnp.base.controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.wgnp.base.controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.wgnp.base.controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.platform.wgnp.base.controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.wgnp.base.controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.wgnp.base.controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.base.controller.IWGNPRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "settings"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.base.controller.IWGNPRequestController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.base.controller.IWGNPRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.base.controller.PlatformRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_request", 
    "_start", 
    "_stop", 
    "connectionMgr", 
    "fini", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.base.controller.PlatformRequestController._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.PlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.base.controller.PlatformRequestController._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.PlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.base.controller.PlatformRequestController._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.PlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.base.controller.PlatformRequestController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.PlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.base.controller.PlatformRequestController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.PlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.base.controller.REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.base.controller.WGNPRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_request", 
    "lobbyContext", 
    "settings"
  ], 
  "bases": [
    "gui.platform.base.controller.PlatformRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.base.controller.WGNPRequestController._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.base.controller.WGNPRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.base.controller.WGNPRequestController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.base.controller.WGNPRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.platform.wgnp.base.controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.platform.wgnp.base.controller.WGNPRequestController - **INHERITS** -> gui.platform.base.controller.PlatformRequestController (Runtime class __bases__)
- gui.platform.wgnp.base.controller.WGNPRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.base.controller.WGNPRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.WGNPRequestController._request (Runtime class dictionary)
- gui.platform.wgnp.base.controller.WGNPRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.base.controller.WGNPRequestController.settings (Runtime property descriptor)
- gui.platform.wgnp.base.controller - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.platform.wgnp.base.controller.IWGNPRequestController - **INHERITS** -> skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.wgnp.base.controller.IWGNPRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.base.controller.IWGNPRequestController.settings (Runtime property descriptor)
- gui.platform.wgnp.base.controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.platform.wgnp.base.controller.PlatformRequestController - **INHERITS** -> skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.wgnp.base.controller.PlatformRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.PlatformRequestController._request (Runtime class dictionary)
- gui.platform.wgnp.base.controller.PlatformRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.PlatformRequestController._stop (Runtime class dictionary)
- gui.platform.wgnp.base.controller.PlatformRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.PlatformRequestController.fini (Runtime class dictionary)
- gui.platform.wgnp.base.controller.PlatformRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.PlatformRequestController.init (Runtime class dictionary)
- gui.platform.wgnp.base.controller.PlatformRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.PlatformRequestController._start (Runtime class dictionary)
- gui.platform.wgnp.base.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.wgnp.base.controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.platform.wgnp.base.controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.update (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.clear (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.platform.wgnp.base.controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.platform.wgnp.base.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.wgnp.base.controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)