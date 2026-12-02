# gui.impl.lobby.hangar.base.proto_states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.base.proto_states
- **Objects:** 186
- **Updated:** 2026-12-02 11:12:05

## Objects

### gui.impl.lobby.hangar.base.proto_states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/base/proto_states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ALL_VEHICLES_SOUND_SPACE", 
    "AsyncReturn", 
    "BrokenPromiseError", 
    "ConditionalTransition", 
    "EVENT_BUS_SCOPE", 
    "EasyTankEquipStatePrototype", 
    "EventsHandler", 
    "ILoadoutController", 
    "ILobbyContext", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "LobbyStateMachine", 
    "R", 
    "SFViewLobbyState", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "TopScopeTopLayerState", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewSoundExtension", 
    "WeakMethodProxy", 
    "_AllVehiclesStatePrototype", 
    "_ConsumablesLoadoutStatePrototype", 
    "_DefaultHangarStatePrototype", 
    "_EquipmentLoadoutStatePrototype", 
    "_HangarStatePrototype", 
    "_InstructionsLoadoutStatePrototype", 
    "_LoadoutConfirmStatePrototype", 
    "_LoadoutSectionStatePrototype", 
    "_LoadoutStatePrototype", 
    "_ShellsLoadoutStatePrototype", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "await_callback", 
    "backport", 
    "dependency", 
    "events", 
    "generateBasicHangarStateClasses", 
    "generateBasicLoadoutStateClasses", 
    "generateEasyTankEquipStates", 
    "logging", 
    "playEnterTankSetupView", 
    "playExitTankSetupView", 
    "typing", 
    "updateInteractor", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ALL_VEHICLES_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states.AsyncReturn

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

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ConditionalTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "execute"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.NavigationTransition"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ConditionalTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ConditionalTransition"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EasyTankEquipStatePrototype__onVehicleChanged", 
    "_EasyTankEquipStatePrototype__soundExtension", 
    "_getEvents", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._EasyTankEquipStatePrototype__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.base.proto_states.ILoadoutController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ILoadoutController.clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILoadoutController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ILoadoutController.interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILoadoutController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ILoadoutController.setInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILoadoutController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext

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

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.LobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateDescription"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateFlags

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_LobbyStateMachine__findPreviousVisibleState", 
    "_LobbyStateMachine__findRelevantTransition", 
    "_LobbyStateMachine__getBackNavigationTargetAndParams", 
    "_LobbyStateMachine__sortNavigationQueue", 
    "_LobbyStateMachine__updateVisibleRoute", 
    "_Node__counter", 
    "_getListeners", 
    "_process", 
    "addHistoryRemovableStateSelector", 
    "addNavigationTransitionFromParent", 
    "addState", 
    "addStateConfigurator", 
    "addTransitionConfigurator", 
    "backNavigationDescription", 
    "configure", 
    "findOwningSubtree", 
    "getEmptyStateInSubtreeOf", 
    "getNonEmptyEnteredStates", 
    "getRelatedView", 
    "getStateByCls", 
    "getStateByID", 
    "getStateByViewKey", 
    "getStateFromView", 
    "getUntrackedStateFor", 
    "post", 
    "removeSubtreePrefix", 
    "start", 
    "stop", 
    "visibleRouteInfo", 
    "visibleState"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__findRelevantTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addHistoryRemovableStateSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addNavigationTransitionFromParent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addStateConfigurator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addTransitionConfigurator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.backNavigationDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.findOwningSubtree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getEmptyStateInSubtreeOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getNonEmptyEnteredStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getRelatedView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByViewKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateFromView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getUntrackedStateFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.removeSubtreePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.visibleRouteInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.visibleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.TransitionType._member_type_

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
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.TransitionType"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.base.proto_states.VIEW_ALIAS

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ViewSoundExtension__commonSoundManagers", 
    "destroySoundManager", 
    "initSoundManager", 
    "soundManager", 
    "startSoundSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Sound and Audio, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.destroySoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Damage and Destruction, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.startSoundSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension"
}

**Additional Topics:** User Interface, Sound and Audio, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_AllVehiclesStatePrototype__soundExtension", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "VIEW_KEY"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LoadoutConfirmStatePrototype__forwardEvent", 
    "_LoadoutConfirmStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "waitForResult"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype.waitForResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_LoadoutSectionStatePrototype__RESTRICTED_EVENTS", 
    "_LoadoutSectionStatePrototype__confirmatorWrapper", 
    "_LoadoutSectionStatePrototype__handleRestrictedEvent", 
    "_LoadoutSectionStatePrototype__loadoutController", 
    "_LoadoutSectionStatePrototype__lobbyContext", 
    "_getConfirmationState", 
    "_getRestrictions", 
    "_interactorConfirm", 
    "_onEntered", 
    "_onExited", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._LoadoutSectionStatePrototype__confirmatorWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._LoadoutSectionStatePrototype__handleRestrictedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._getConfirmationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._interactorConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LoadoutStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states._logger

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

**Additional Topics:** User Interface, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.hangar.base.proto_states.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.generateBasicHangarStateClasses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.generateBasicLoadoutStateClasses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.generateEasyTankEquipStates

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states.playEnterTankSetupView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states.playExitTankSetupView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.proto_states.updateInteractor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.proto_states.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.base.proto_states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.soundManager (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.proto_states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.proto_states.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.proto_states.ILoadoutController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.ILoadoutController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.proto_states.ILoadoutController.interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.ILoadoutController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILoadoutController.setInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILoadoutController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILoadoutController.clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addNavigationTransitionFromParent (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.configure (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getNonEmptyEnteredStates (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.findOwningSubtree (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateFromView (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.stop (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.removeSubtreePrefix (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.visibleState (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._process (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByViewKey (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getRelatedView (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.post (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.visibleRouteInfo (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addHistoryRemovableStateSelector (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByCls (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.backNavigationDescription (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addState (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.start (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getEmptyStateInSubtreeOf (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__findRelevantTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getUntrackedStateFor (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addStateConfigurator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addTransitionConfigurator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._EasyTankEquipStatePrototype__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.base.proto_states - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.TransitionType - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.TransitionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.proto_states.ConditionalTransition - **INHERITS** -> gui.lobby_state_machine.transitions.NavigationTransition (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.ConditionalTransition - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ConditionalTransition.execute (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._getConfirmationState (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._LoadoutSectionStatePrototype__handleRestrictedEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._interactorConfirm (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._LoadoutSectionStatePrototype__confirmatorWrapper (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype.waitForResult (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)