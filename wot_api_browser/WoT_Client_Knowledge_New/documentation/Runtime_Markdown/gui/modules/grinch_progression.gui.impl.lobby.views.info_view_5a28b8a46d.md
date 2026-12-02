# grinch_progression.gui.impl.lobby.views.info_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch_progression.gui.impl.lobby.views.info_view
- **Objects:** 72
- **Updated:** 2026-12-02 11:00:37

## Objects

### grinch_progression.gui.impl.lobby.views.info_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/info_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CURRENT_REALM", 
    "GameBoardInfoWindow", 
    "IGrinchController", 
    "InfoView", 
    "InfoViewModel", 
    "R", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getLanguageCode", 
    "showAboutGameBoard", 
    "showDefaultHangar", 
    "showGameBoardView", 
    "showInfoVideo", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.GameBoardInfoWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_InfoView__onClose", 
    "_InfoView__onConfigChanged", 
    "_InfoView__onPlayVideo", 
    "_InfoView__onShowAboutEvent", 
    "_InfoView__onViewLoaded", 
    "_InfoView__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_grinchCtrl", 
    "_onLoaded", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__onConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__onPlayVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__onShowAboutEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getEventEndDate", 
    "getEventStartDate", 
    "getRegionType", 
    "onClose", 
    "onShowAboutEvent", 
    "onVideoClick", 
    "onViewLoaded", 
    "region", 
    "setEventEndDate", 
    "setEventStartDate"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.getEventEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.getEventStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.getRegionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.region

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.setEventEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.setEventStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent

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

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.info_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch_progression.gui.impl.lobby.views.info_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### grinch_progression.gui.impl.lobby.views.info_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.info_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.info_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.info_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.info_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.info_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.info_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.info_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.info_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.info_view.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.info_view.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.showAboutGameBoard

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.showDefaultHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.showGameBoardView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### grinch_progression.gui.impl.lobby.views.info_view.showInfoVideo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- grinch_progression.gui.impl.lobby.views.info_view.InfoView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.info_view.InfoView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__onClose (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__onShowAboutEvent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__onPlayVideo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoView - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.info_view.InfoView.viewModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.info_view.InfoView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__onConfigChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoView._getEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__onViewLoaded (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoView._InfoView__update (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoView._onLoaded (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.GameBoardInfoWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.setEventStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.getEventStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.region (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.setEventEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.getRegionType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel.getEventEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.InfoViewModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.setEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._finalize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._initChildren (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._prepareChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.dependencies (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._setChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._registerChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._constructChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.prepare (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._prepareChildren (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._removeChildren (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._getChildComponents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._unregisterChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._getRoot (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.dependents (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._getChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent.isEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.ViewComponent - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.selectMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.getEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.isAvailable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.isFrozen (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.getStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.isEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.info_view.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.WindowImpl._onClosed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.WindowImpl._onMinimize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.WindowImpl.center (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.WindowImpl - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.info_view.WindowImpl.area (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.info_view.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.WindowImpl.move (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.WindowImpl.cascade (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view.WindowImpl - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.info_view.WindowImpl.windowModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.info_view.WindowImpl - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.info_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.info_view - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.info_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)