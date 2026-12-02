# gui.impl.lobby.hangar.easy_tank_equip_state

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.easy_tank_equip_state
- **Objects:** 48
- **Updated:** 2026-12-02 11:12:07

## Objects

### gui.impl.lobby.hangar.easy_tank_equip_state

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/easy_tank_equip_state.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EASY_TANK_EQUIP_SOUND_SPACE", 
    "EasyTankEquipStatePrototype", 
    "EventsHandler", 
    "LobbyState", 
    "LobbyStateDescription", 
    "R", 
    "ViewSoundExtension", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "g_currentVehicle", 
    "generateEasyTankEquipStates", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.EASY_TANK_EQUIP_SOUND_SPACE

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
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype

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

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._EasyTankEquipStatePrototype__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState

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

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyStateDescription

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

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyStateDescription"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.R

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

### gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension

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

**Additional Topics:** User Interface, Sound and Audio, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.destroySoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Damage and Destruction, Hangar and Garage

### gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.startSoundSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension"
}

**Additional Topics:** User Interface, Sound and Audio, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state._logger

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

**Additional Topics:** User Interface, Hangar and Garage, Logging and Diagnostics, Vehicles

### gui.impl.lobby.hangar.easy_tank_equip_state.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.easy_tank_equip_state.generateEasyTankEquipStates

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.soundManager (Runtime property descriptor)
- gui.impl.lobby.hangar.easy_tank_equip_state - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.easy_tank_equip_state - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.easy_tank_equip_state - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._EasyTankEquipStatePrototype__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.hangar.easy_tank_equip_state.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)