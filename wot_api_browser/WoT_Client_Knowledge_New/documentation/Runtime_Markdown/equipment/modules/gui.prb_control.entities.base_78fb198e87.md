# gui.prb_control.entities.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base
- **Objects:** 39
- **Updated:** 2026-12-02 11:15:04

## Objects

### gui.prb_control.entities.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ILobbyContext", 
    "actions_validator", 
    "adisp_process", 
    "checkVehicleAmmoFull", 
    "cooldown", 
    "ctx", 
    "dependency", 
    "entity", 
    "external_battle_unit", 
    "functions", 
    "legacy", 
    "limits", 
    "listener", 
    "lobbyHeaderNavigationPossibleCheck", 
    "permissions", 
    "pre_queue", 
    "requester", 
    "scheduler", 
    "squad", 
    "unit", 
    "vehicleAmmoCheck"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prb_control.entities.base.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prb_control.entities.base.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.prb_control.entities.base.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.entities.base.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.prb_control.entities.base.checkVehicleAmmoFull

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.lobbyHeaderNavigationPossibleCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.vehicleAmmoCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.external_battle_unit (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.entity (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.listener (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.cooldown (Runtime module namespace reference)
- gui.prb_control.entities.base.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.entities.base.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.base.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.scheduler (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.requester (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.unit (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.permissions (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.shared.utils.functions (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.legacy (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.limits (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.ctx (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.pre_queue (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.actions_validator (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.base - **IMPORTS** -> gui.prb_control.entities.base.squad (Runtime module namespace reference)