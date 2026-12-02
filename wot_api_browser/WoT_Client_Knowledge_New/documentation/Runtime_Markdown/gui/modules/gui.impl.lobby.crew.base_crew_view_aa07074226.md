# gui.impl.lobby.crew.base_crew_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.base_crew_view
- **Objects:** 83
- **Updated:** 2026-12-02 11:11:15

## Objects

### gui.impl.lobby.crew.base_crew_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/base_crew_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BaseCrewSoundView", 
    "BaseCrewSubView", 
    "BaseCrewView", 
    "BaseCrewViewModel", 
    "BaseCrewWidgetView", 
    "CREW_SOUND_OVERLAY_SPACE", 
    "CREW_SOUND_SPACE", 
    "IGlobalListener", 
    "IS_FROM_ESCAPE_PARAM", 
    "LOCK_REASON", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "Optional", 
    "R", 
    "TYPE_CHECKING", 
    "ViewImpl", 
    "WindowLayer", 
    "event_dispatcher", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "isHangarState", 
    "showChangeCrewMember", 
    "showPersonalCase"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_onLoading", 
    "_setBackButtonLabel", 
    "_updateViewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewView._setBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewView._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBackButtonLabel", 
    "getIsButtonBarVisible", 
    "onAbout", 
    "onBack", 
    "onClose", 
    "onHangar", 
    "setBackButtonLabel", 
    "setIsButtonBarVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.getBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.getIsButtonBarVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.setBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.setIsButtonBarVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_currentSlotAndTankman", 
    "_destroySubViews", 
    "_finalize", 
    "_findWidgetSlotNextIdx", 
    "_getAutoSelectWidget", 
    "_getCrewBySlotIDX", 
    "_getCrewTankmanIndex", 
    "_getCrewWidgetBaseData", 
    "_getEvents", 
    "_isCrewWidgetButtonBarVisible", 
    "_onAbout", 
    "_onBack", 
    "_onClose", 
    "_onEmptySlotAutoSelect", 
    "_onEmptySlotClick", 
    "_onHangar", 
    "_onLoading", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "_onVehicleLockChanged", 
    "_onWidgetChangeCrewClick", 
    "_onWidgetSlotClick", 
    "_setCrewWidget", 
    "_setWidgets", 
    "_subscribe", 
    "_unsubscribe", 
    "bringToFront", 
    "crewWidget", 
    "onBringToFront", 
    "onPrbEntitySwitched", 
    "viewModel", 
    "widgetAutoSelectSlot"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._currentSlotAndTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._destroySubViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._findWidgetSlotNextIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIDX)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getAutoSelectWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIDX)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewBySlotIDX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIDX)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewTankmanIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIDX, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewWidgetBaseData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._isCrewWidgetButtonBarVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onAbout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onEmptySlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIDX)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onEmptySlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onTankmanSlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onTankmanSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onVehicleLockChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, lockReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onWidgetChangeCrewClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID, slotIdx, currentViewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onWidgetSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._setCrewWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._setWidgets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.bringToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.crewWidget

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.onBringToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.widgetAutoSelectSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
}

### gui.impl.lobby.crew.base_crew_view.CREW_SOUND_OVERLAY_SPACE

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

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.CREW_SOUND_SPACE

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
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.IGlobalListener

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.base_crew_view.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.IGlobalListener"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.base_crew_view.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.IGlobalListener"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.base_crew_view.IS_FROM_ESCAPE_PARAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isFromEscape

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.LOCK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ANY_MASK", 
    "BREAKER", 
    "IN_QUEUE", 
    "NONE", 
    "ON_ARENA", 
    "PREBATTLE", 
    "UNIT"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_crew_view.NO_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.base_crew_view.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.base_crew_view.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.ViewImpl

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

### gui.impl.lobby.crew.base_crew_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.base_crew_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.WindowLayer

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

### gui.impl.lobby.crew.base_crew_view.g_playerEvents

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.base_crew_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.isHangarState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.crew.base_crew_view.showChangeCrewMember

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.base_crew_view.showPersonalCase

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

## Relationships

- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.crewWidget (Runtime property descriptor)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onVehicleLockChanged (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onClose (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._isCrewWidgetButtonBarVisible (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onBack (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.widgetAutoSelectSlot (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onWidgetChangeCrewClick (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onWidgetSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewTankmanIndex (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onHangar (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.onBringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewBySlotIDX (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getAutoSelectWidget (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._getCrewWidgetBaseData (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._findWidgetSlotNextIdx (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onEmptySlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView.bringToFront (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._destroySubViews (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._setCrewWidget (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._onAbout (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView._currentSlotAndTankman (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.crew.base_crew_view.BaseCrewSubView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewSoundView (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.setIsButtonBarVisible (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.getIsButtonBarVisible (Runtime class dictionary)
- gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.base_crew_view.BaseCrewViewModel.getBackButtonLabel (Runtime class dictionary)