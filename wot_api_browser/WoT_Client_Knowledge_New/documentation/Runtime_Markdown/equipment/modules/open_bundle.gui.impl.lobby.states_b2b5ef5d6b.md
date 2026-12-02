# open_bundle.gui.impl.lobby.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.gui.impl.lobby.states
- **Objects:** 76
- **Updated:** 2026-12-02 11:22:21

## Objects

### open_bundle.gui.impl.lobby.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/impl/lobby/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "GuiImplViewLobbyState", 
    "LobbyStateDescription", 
    "MainView", 
    "OpenBundleState", 
    "OverviewState", 
    "R", 
    "ScopeTemplates", 
    "StateFlags", 
    "StylePreviewState", 
    "SubScopeSubLayerState", 
    "VehicleHubState", 
    "ViewKey", 
    "absolute_import", 
    "backport", 
    "getTextResource", 
    "isIntroShown", 
    "registerStates", 
    "registerTransitions", 
    "showIntro", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.LobbyStateDescription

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

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.LobbyStateDescription"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MainView__achievements", 
    "_MainView__calculateProbability", 
    "_MainView__customization", 
    "_MainView__fillBonuses", 
    "_MainView__fillCellBonusInfo", 
    "_MainView__fillCellCoordinates", 
    "_MainView__fillCells", 
    "_MainView__fillFixedReward", 
    "_MainView__fillMainInfo", 
    "_MainView__fillPrice", 
    "_MainView__getCellState", 
    "_MainView__getCurrentStep", 
    "_MainView__getNextStepNumber", 
    "_MainView__isEnoughMoney", 
    "_MainView__itemsCache", 
    "_MainView__lockSpoilerMessages", 
    "_MainView__makeNotificationLockKey", 
    "_MainView__onItemShown", 
    "_MainView__onSettingsChanged", 
    "_MainView__openBundle", 
    "_MainView__processNextStep", 
    "_MainView__selectVehicle", 
    "_MainView__setInterruption", 
    "_MainView__showPreview", 
    "_MainView__soundEventChecker", 
    "_MainView__unlockMessages", 
    "_MainView__unlockSpoilers", 
    "_MainView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__calculateProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cellName, defaultProbability)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cellModel, cellBonusInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cellModel, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillCellCoordinates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cellModel, cell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillFixedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillMainInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__getCellState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__getCurrentStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__getNextStepNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__lockSpoilerMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__makeNotificationLockKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__onItemShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.gui.impl.lobby.states.MainView._MainView__processNextStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.MainView._MainView__setInterruption

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__showPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__unlockMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__unlockSpoilers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._MainView__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Client-Server Communication, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.MainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Store and Purchases

### open_bundle.gui.impl.lobby.states.OpenBundleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.OpenBundleState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.OpenBundleState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.OpenBundleState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.OpenBundleState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.OpenBundleState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.OpenBundleState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.OpenBundleState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.OpenBundleState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.OverviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.OverviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.OverviewState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.states.StateFlags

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

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.StylePreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Store and Purchases

### open_bundle.gui.impl.lobby.states.StylePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.StylePreviewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Store and Purchases

### open_bundle.gui.impl.lobby.states.SubScopeSubLayerState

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

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.VehicleHubState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_VehicleHubState__hangarSpace", 
    "_VehicleHubState__itemsCache", 
    "_VehicleHubState__onSpaceChanged", 
    "_VehicleHubState__setupTankTransformation", 
    "_VehicleHubState__soundExtension", 
    "_getEvents", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "cameraMover", 
    "getSubhangarStateGroupConfig", 
    "goTo", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.VehicleHubState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.VehicleHubState._VehicleHubState__onSpaceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.VehicleHubState._VehicleHubState__setupTankTransformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.VehicleHubState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.VehicleHubState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.VehicleHubState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.VehicleHubState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.VehicleHubState.cameraMover

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** Camera and View, User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.VehicleHubState.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.states.VehicleHubState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vhCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.VehicleHubState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.VehicleHubState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.VehicleHubState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### open_bundle.gui.impl.lobby.states.ViewKey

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

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.getTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.states.isIntroShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.states.showIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- open_bundle.gui.impl.lobby.states.OverviewState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.OverviewState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.OverviewState._PARENT_CLS (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.states.OpenBundleState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.OpenBundleState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.OpenBundleState._PARENT_CLS (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.OpenBundleState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.OpenBundleState.getNavigationDescription (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.OpenBundleState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.OpenBundleState.serializeParams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.OpenBundleState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.OpenBundleState._onEntered (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.StylePreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.StylePreviewState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.StylePreviewState._PARENT_CLS (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__fillBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__isEnoughMoney (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._getCallbacks (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__setInterruption (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView.getTooltipData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__unlockMessages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__processNextStep (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__unlockSpoilers (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__fillFixedReward (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__calculateProbability (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__getCurrentStep (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView.createToolTip (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView.createToolTipContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__fillCellCoordinates (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__fillCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__lockSpoilerMessages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__onItemShown (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.states.MainView.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__showPreview (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__makeNotificationLockKey (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__fillMainInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__fillPrice (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__selectVehicle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__fillCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__updateModel (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__getCellState (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__onSettingsChanged (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.MainView._MainView__getNextStepNumber (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.LobbyStateDescription - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.LobbyStateDescription.Info (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states - **IMPORTS** -> typing (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState._VehicleHubState__setupTankTransformation (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState.serializeParams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState._VehicleHubState__onSpaceChanged (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState.registerTransitions (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.states.VehicleHubState.cameraMover (Runtime property descriptor)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState.registerStates (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState._onExited (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState.goTo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState._getViewLoadCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState.getSubhangarStateGroupConfig (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState._PARENT_CLS (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.states.VehicleHubState._onEntered (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)