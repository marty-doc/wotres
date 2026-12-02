# holiday_ops.cgf_components.lobby_customization_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/holiday_ops.cgf_components.lobby_customization_components
- **Objects:** 130
- **Updated:** 2026-12-02 11:18:27

## Objects

### holiday_ops.cgf_components.lobby_customization_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "AnimatorComponent", 
    "AppearanceDelayComponent", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "ComponentProperty", 
    "GraphicsPreference", 
    "GraphicsPreferenceComponent", 
    "HangEffectsOwner", 
    "IHolidayOpsController", 
    "INVALID_TOY_ID", 
    "IS_EDITOR", 
    "LobbyCustomizableObjectsSystem", 
    "Math", 
    "NewYearTagComponent", 
    "NySlotComponent", 
    "NyToyInfoComponent", 
    "NyToyInfoHandlerComponent", 
    "_CacheItem", 
    "_logger", 
    "absolute_import", 
    "collectibles", 
    "dependency", 
    "holiday_ops", 
    "logging", 
    "registerComponent", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "addEventReaction", 
    "getDuration", 
    "getDurationByName", 
    "getStateNodeName", 
    "isPlaying", 
    "isPlayingByName", 
    "removeEventReaction", 
    "reset", 
    "setBoolParam", 
    "setFloatParam", 
    "setIntParam", 
    "setTrigger", 
    "start", 
    "startLayer", 
    "startLayerByIndex", 
    "startLayerByName", 
    "startTime", 
    "stop", 
    "stopLayer", 
    "stopLayerByIndex", 
    "stopLayerByName"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.addEventReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addEventReaction(self: GenericComponents.AnimatorComponent, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getDuration

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDuration(self: GenericComponents.AnimatorComponent, index: int = 0) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getDurationByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDurationByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getStateNodeName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getStateNodeName(self: GenericComponents.AnimatorComponent, arg0: int) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.isPlaying

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isPlaying(self: GenericComponents.AnimatorComponent) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.isPlayingByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isPlayingByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.removeEventReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeEventReaction(self: GenericComponents.AnimatorComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: GenericComponents.AnimatorComponent, time: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setBoolParam

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setBoolParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool, layer: int = 18446744073709551615L) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setFloatParam

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setFloatParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: float, layer: int = 18446744073709551615L) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setIntParam

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIntParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: int, layer: int = 18446744073709551615L) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setTrigger

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTrigger(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool = True, layer: int = 18446744073709551615L) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.start

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

start(self: GenericComponents.AnimatorComponent, startTime: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayer

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

startLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayerByIndex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

startLayerByIndex(self: GenericComponents.AnimatorComponent, index: int, time: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayerByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

startLayerByName(self: GenericComponents.AnimatorComponent, name: unicode, time: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: GenericComponents.AnimatorComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayer

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stopLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayerByIndex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stopLayerByIndex(self: GenericComponents.AnimatorComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayerByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stopLayerByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.AppearanceDelayComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "delay", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.GraphicsPreference

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "DEFERRED", 
    "FORWARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.GraphicsPreferenceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "graphicsPreset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.HangEffectsOwner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Animation, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Animation, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Animation, Equipment and Consumables

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.INVALID_TOY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "DelayActivated", 
    "DelayDeactivated", 
    "GunEffectsActivated", 
    "PreferencesActivated", 
    "Reactions", 
    "SlotActivated", 
    "SlotComponentAccess", 
    "SlotDeactivated", 
    "ToyInfoActivated", 
    "ToyInfoHandlerAccess", 
    "_LobbyCustomizableObjectsSystem__clearToys", 
    "_LobbyCustomizableObjectsSystem__isUnderNoEffectNode", 
    "_LobbyCustomizableObjectsSystem__loadToys", 
    "_LobbyCustomizableObjectsSystem__removeToys", 
    "_hoController", 
    "onAppearanceDelayAdded", 
    "onAppearanceDelayRemoved", 
    "onCustomizableSlotAdded", 
    "onCustomizableSlotRemoved", 
    "onGraphicsPreferenceAdded", 
    "onHangEffectsOwnerAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onToyInfoAdded", 
    "update", 
    "updateSlot", 
    "updateSlotHighlight", 
    "updateSlots"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__clearToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__isUnderNoEffectNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__loadToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, nodeId, toyDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__removeToys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onAppearanceDelayAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onAppearanceDelayRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onCustomizableSlotAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotComponent, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onCustomizableSlotRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotComponent, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onGraphicsPreferenceAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, graphicsPreference)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onHangEffectsOwnerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onToyInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, toyInfo, go, toyInfoHandlerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlotHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotsInfoList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.NewYearTagComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "tag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.NySlotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "defaultToy", 
    "editorTitle", 
    "hoverEffect", 
    "id", 
    "toyType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.NyToyInfoComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.NyToyInfoHandlerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "showHighlight", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.cgf_components.lobby_customization_components._CacheItem

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CacheItem(gameObject, nodes)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "gameObject", 
    "nodes"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components._CacheItem._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components._CacheItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components._CacheItem._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CacheItem object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components._CacheItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components._CacheItem._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CacheItem object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components._CacheItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components._CacheItem.gameObject

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components._CacheItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components._CacheItem.nodes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.cgf_components.lobby_customization_components._CacheItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.cgf_components.lobby_customization_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- holiday_ops.cgf_components.lobby_customization_components.HangEffectsOwner - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components - **IMPORTS** -> holiday_ops_common.items.collectibles (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components.NySlotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.delayCallback (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.destroy (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.CallbackDelayer.stopCallback (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.GraphicsPreference - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components - **IMPORTS** -> holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.cgf_components.lobby_customization_components.AppearanceDelayComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components - **IMPORTS** -> Math (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.reset (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setIntParam (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startTime (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getStateNodeName (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setBoolParam (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayer (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.isPlayingByName (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stop (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayerByIndex (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.start (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.addEventReaction (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.startLayerByName (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setFloatParam (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.setTrigger (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayer (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getDuration (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayerByIndex (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.removeEventReaction (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.isPlaying (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.stopLayerByName (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.AnimatorComponent.getDurationByName (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__loadToys (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.update (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__removeToys (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__clearToys (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onHangEffectsOwnerAdded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onMappingLoaded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlots (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onAppearanceDelayAdded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onCustomizableSlotAdded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onMappingUnloaded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlotHighlight (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.updateSlot (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onCustomizableSlotRemoved (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__isUnderNoEffectNode (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onAppearanceDelayRemoved (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onGraphicsPreferenceAdded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.LobbyCustomizableObjectsSystem.onToyInfoAdded (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.NewYearTagComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.index (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.name (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.applyIndex (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.ownerName (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.ComponentProperty - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.ComponentProperty.metadata (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components.NyToyInfoHandlerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components._CacheItem._make (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components._CacheItem.gameObject (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components._CacheItem._replace (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem - **DECLARES_METHOD** -> holiday_ops.cgf_components.lobby_customization_components._CacheItem._asdict (Runtime class dictionary)
- holiday_ops.cgf_components.lobby_customization_components._CacheItem - **DECLARES_PROPERTY** -> holiday_ops.cgf_components.lobby_customization_components._CacheItem.nodes (Runtime property descriptor)
- holiday_ops.cgf_components.lobby_customization_components - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components.GraphicsPreferenceComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components.NyToyInfoComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.cgf_components.lobby_customization_components - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.cgf_components.lobby_customization_components - **IMPORTS** -> BigWorld (Runtime module namespace reference)