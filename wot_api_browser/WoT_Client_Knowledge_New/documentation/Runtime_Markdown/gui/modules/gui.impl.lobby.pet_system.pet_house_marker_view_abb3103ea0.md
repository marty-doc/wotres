# gui.impl.lobby.pet_system.pet_house_marker_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.pet_system.pet_house_marker_view
- **Objects:** 221
- **Updated:** 2026-12-02 11:13:00

## Objects

### gui.impl.lobby.pet_system.pet_house_marker_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BaseStateObserver", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "HangarMarkerStatesObserver", 
    "IGuiLoader", 
    "ILobbyContext", 
    "IPetSystemController", 
    "ISettingsCore", 
    "LobbyStateFlags", 
    "MapsTrainingEntity", 
    "PREBATTLE_ALIASES", 
    "PetHangarMarkerView", 
    "PetHouseMarkerModel", 
    "PetHouseMarkerView", 
    "PetItem", 
    "PetUISettings", 
    "R", 
    "SFWindow", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowLayer", 
    "WindowStatus", 
    "dependency", 
    "events_constants", 
    "g_prbLoader", 
    "getLobbyStateMachine", 
    "pet_constants"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "currentState", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.currentState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD, Localization and Text

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Interface and HUD, Logging and Diagnostics

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Localization and Text

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Battle Interface and HUD, Localization and Text

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Battle Interface and HUD, Localization and Text

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Localization and Text

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Battle Interface and HUD, Localization and Text

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Localization and Text

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.LobbyStateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "getPermissions", 
    "init", 
    "leave", 
    "mapsTrainingController"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.pet_system.pet_house_marker_view.PREBATTLE_ALIASES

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PetHangarMarkerView__ACTIVE_WINDOW_STATUSES", 
    "_PetHangarMarkerView__ALIASES_WITHOUT_MARKERS", 
    "_PetHangarMarkerView__LAYERS_WITHOUT_MARKERS", 
    "_PetHangarMarkerView__guiLoader", 
    "_PetHangarMarkerView__onWindowStatusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowMarkers", 
    "_finalize", 
    "_onLoading", 
    "_setMarkerVisible", 
    "_settingsCore", 
    "_updateMarkerVisibility"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._PetHangarMarkerView__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView"
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._canShowMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._setMarkerVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._updateMarkerVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getHasUpdate", 
    "getIsVisible", 
    "getPetNameID", 
    "setHasUpdate", 
    "setIsVisible", 
    "setPetNameID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getHasUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getPetNameID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setHasUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setPetNameID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_PetHouseMarkerView__lobbyContext", 
    "_PetHouseMarkerView__onServerSettingsChanged", 
    "_PetHouseMarkerView__petController", 
    "_PetHouseMarkerView__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "_setMarkerVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._PetHouseMarkerView__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._PetHouseMarkerView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._setMarkerVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getActivePetID", 
    "getCurrentNameId", 
    "getDefaultNameId", 
    "getIsDefaultNameLocked", 
    "getPetBreed", 
    "getPetName", 
    "getPetType", 
    "getPetsConfig", 
    "lobbyContext", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getActivePetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getCurrentNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getDefaultNameId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getIsDefaultNameLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetBreed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getSetting", 
    "_setSetting", 
    "addSeenPromoPetID", 
    "getLastSeenSynergyLevel", 
    "getSeenInStoragePetIDs", 
    "getSeenPetNameIDs", 
    "getSeenPromoPetIDs", 
    "setLastSeenSynergyLevel", 
    "setSeenInStoragePetIDs", 
    "setSeenPetNameIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings._getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings._setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.addSeenPromoPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getLastSeenSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenInStoragePetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenPetNameIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenPromoPetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setLastSeenSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setSeenInStoragePetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setSeenPetNameIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_SFWindow__fireEvent", 
    "_SFWindow__guiLoader", 
    "_SFWindow__loadParams", 
    "_SFWindow__onViewDispose", 
    "_SFWindow__scope", 
    "_SFWindow__view", 
    "_finalize", 
    "args", 
    "content", 
    "getName", 
    "isParamsEqual", 
    "kwargs", 
    "load", 
    "loadParams", 
    "onContentLoaded", 
    "setContent", 
    "setViewLoaded", 
    "showingStatus", 
    "wait", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow._SFWindow__onViewDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.isParamsEqual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.loadParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.setViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.VIEW_ALIAS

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

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.pet_house_marker_view.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.pet_house_marker_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

## Relationships

- gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings._setSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings._getSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenPromoPetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.addSeenPromoPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view - **IMPORTS** -> pet_system_common.pet_constants (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView - **INHERITS** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._getListeners (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._setMarkerVisible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._PetHouseMarkerView__update (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._PetHouseMarkerView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._PetHangarMarkerView__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._updateMarkerVisibility (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._setMarkerVisible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._canShowMarkers (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setIsVisible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setHasUpdate (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getHasUpdate (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getIsVisible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._doDequeue (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._exitFromQueueUI (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._goToQueueUI (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.getPermissions (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.doSelectAction (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.leave (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.init (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._doQueue (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.currentState (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetBreed (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getDefaultNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getIsDefaultNameLocked (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getActivePetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getCurrentNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.load (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow._SFWindow__onViewDispose (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.setContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.wait (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.setViewLoaded (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.loadParams (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.showingStatus (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.getName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.content (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.isParamsEqual (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.windowStatus (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.Event - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.pet_house_marker_view.Event.clear (Runtime class dictionary)