# gui.impl.lobby.hangar.presenters.space_interaction_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.space_interaction_presenter
- **Objects:** 39
- **Updated:** 2026-12-02 11:12:14

## Objects

### gui.impl.lobby.hangar.presenters.space_interaction_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "SpaceInteractionModel", 
    "SpaceInteractionPresenter", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "events", 
    "g_eventBus", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "onMouseOver3dScene", 
    "onMoveSpace"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fade3DEntityAndHideTT", 
    "_finalize", 
    "_getEvents", 
    "_highlight3DEntityAndShowTT", 
    "_onCursorOver3DScene", 
    "_onLoading", 
    "_onMoveSpace", 
    "onFade3DEntity", 
    "onHighlight3DEntity", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._fade3DEntityAndHideTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._highlight3DEntityAndShowTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._onCursorOver3DScene

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter.onFade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter.onHighlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.space_interaction_presenter._logger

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

## Relationships

- gui.impl.lobby.hangar.presenters.space_interaction_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter.onHighlight3DEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter.onFade3DEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionPresenter._onCursorOver3DScene (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.space_interaction_presenter.SpaceInteractionModel._initialize (Runtime class dictionary)