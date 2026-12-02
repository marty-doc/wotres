# gui.game_control.crew_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.game_control.crew_controller
- **Objects:** 67
- **Updated:** 2026-12-02 11:05:16

## Objects

### gui.game_control.crew_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/crew_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CrewController", 
    "Event", 
    "ICrewController", 
    "IGlobalListener", 
    "IGuiLoader", 
    "ILobbyContext", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.CrewController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CrewController__dispose", 
    "_CrewController__lobbyContext", 
    "_CrewController__onServerSettingsChange", 
    "_CrewController__subscribe", 
    "_CrewController__uiLoader", 
    "_CrewController__unSubscribe", 
    "getWidgetData", 
    "isActiveJunkTankmen", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "setWidgetData"
  ], 
  "bases": [
    "skeletons.gui.game_control.ICrewController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.CrewController._CrewController__dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.CrewController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.CrewController._CrewController__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.CrewController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.CrewController._CrewController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.CrewController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.crew_controller.CrewController._CrewController__unSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.CrewController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.crew_controller.CrewController.getWidgetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.CrewController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.game_control.crew_controller.CrewController.isActiveJunkTankmen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.CrewController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.crew_controller.CrewController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.CrewController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.CrewController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.CrewController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.CrewController.setWidgetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.CrewController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.game_control.crew_controller.ICrewController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getWidgetData", 
    "onJunkStatusChanged", 
    "setWidgetData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.ICrewController.getWidgetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ICrewController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.game_control.crew_controller.ICrewController.setWidgetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ICrewController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.game_control.crew_controller.IGlobalListener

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

### gui.game_control.crew_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.game_control.crew_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.game_control.crew_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.crew_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.crew_controller.IGuiLoader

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.IGuiLoader"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.IGuiLoader"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.IGuiLoader"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.IGuiLoader"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.IGuiLoader"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.IGuiLoader"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.crew_controller.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.IGuiLoader"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.IGuiLoader"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.IGuiLoader"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.IGuiLoader"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.crew_controller.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.IGuiLoader"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.crew_controller.ILobbyContext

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

### gui.game_control.crew_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.crew_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.crew_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.crew_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.crew_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.crew_controller.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.crew_controller.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.game_control.crew_controller.ICrewController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.crew_controller.ICrewController - **DECLARES_METHOD** -> gui.game_control.crew_controller.ICrewController.setWidgetData (Runtime class dictionary)
- gui.game_control.crew_controller.ICrewController - **DECLARES_METHOD** -> gui.game_control.crew_controller.ICrewController.getWidgetData (Runtime class dictionary)
- gui.game_control.crew_controller.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.crew_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.game_control.crew_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.IGuiLoader.scale (Runtime property descriptor)
- gui.game_control.crew_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.game_control.crew_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.game_control.crew_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.IGuiLoader.formatters (Runtime property descriptor)
- gui.game_control.crew_controller.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.crew_controller.IGuiLoader.fini (Runtime class dictionary)
- gui.game_control.crew_controller.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.crew_controller.IGuiLoader.init (Runtime class dictionary)
- gui.game_control.crew_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.game_control.crew_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.game_control.crew_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.game_control.crew_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.IGuiLoader.tutorial (Runtime property descriptor)
- gui.game_control.crew_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.crew_controller.CrewController - **INHERITS** -> skeletons.gui.game_control.ICrewController (Runtime class __bases__)
- gui.game_control.crew_controller.CrewController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.crew_controller.CrewController - **DECLARES_METHOD** -> gui.game_control.crew_controller.CrewController.getWidgetData (Runtime class dictionary)
- gui.game_control.crew_controller.CrewController - **DECLARES_METHOD** -> gui.game_control.crew_controller.CrewController._CrewController__subscribe (Runtime class dictionary)
- gui.game_control.crew_controller.CrewController - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.CrewController.isActiveJunkTankmen (Runtime property descriptor)
- gui.game_control.crew_controller.CrewController - **DECLARES_METHOD** -> gui.game_control.crew_controller.CrewController._CrewController__onServerSettingsChange (Runtime class dictionary)
- gui.game_control.crew_controller.CrewController - **DECLARES_METHOD** -> gui.game_control.crew_controller.CrewController._CrewController__unSubscribe (Runtime class dictionary)
- gui.game_control.crew_controller.CrewController - **DECLARES_METHOD** -> gui.game_control.crew_controller.CrewController.setWidgetData (Runtime class dictionary)
- gui.game_control.crew_controller.CrewController - **DECLARES_METHOD** -> gui.game_control.crew_controller.CrewController.onDisconnected (Runtime class dictionary)
- gui.game_control.crew_controller.CrewController - **DECLARES_METHOD** -> gui.game_control.crew_controller.CrewController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.crew_controller.CrewController - **DECLARES_METHOD** -> gui.game_control.crew_controller.CrewController._CrewController__dispose (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.crew_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.crew_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.crew_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.crew_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.crew_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.crew_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.crew_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.crew_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.crew_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.crew_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.crew_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.crew_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.crew_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.crew_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.crew_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.crew_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.crew_controller - **IMPORTS** -> Event (Runtime module namespace reference)