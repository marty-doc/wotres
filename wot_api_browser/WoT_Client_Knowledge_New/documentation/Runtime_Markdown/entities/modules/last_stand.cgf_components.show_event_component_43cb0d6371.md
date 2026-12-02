# last_stand.cgf_components.show_event_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.cgf_components.show_event_component
- **Objects:** 60
- **Updated:** 2026-12-02 11:20:24

## Objects

### last_stand.cgf_components.show_event_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/cgf_components/show_event_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CGF", 
    "DynamicModelComponent", 
    "IGlobalListener", 
    "IHangarLoadingController", 
    "ILSController", 
    "ILSSoundController", 
    "LSShowEventComponent", 
    "LSShowEventRewardComponent", 
    "LSShowEventSystem", 
    "SelectionComponent", 
    "absolute_import", 
    "dependency", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.DynamicModelComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "attachToCompound", 
    "detachFromCompound", 
    "getModelName", 
    "getRootSuperModel", 
    "setMaterialDiffuseMap", 
    "setMaterialParameterFloat", 
    "setMaterialParameterVector2", 
    "setMaterialParameterVector3", 
    "setMaterialParameterVector4", 
    "setOverlayEnabled"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.DynamicModelComponent.attachToCompound

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

attachToCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables, Events and Handlers

### last_stand.cgf_components.show_event_component.DynamicModelComponent.detachFromCompound

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

detachFromCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables, Events and Handlers

### last_stand.cgf_components.show_event_component.DynamicModelComponent.getModelName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getModelName(self: GenericComponents.DynamicModelComponent) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.DynamicModelComponent.getRootSuperModel

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getRootSuperModel(self: GenericComponents.DynamicModelComponent) ->

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialDiffuseMap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMaterialDiffuseMap(self: GenericComponents.DynamicModelComponent, arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMaterialParameterFloat(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: float) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMaterialParameterVector2(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMaterialParameterVector3(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMaterialParameterVector4(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector4) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.DynamicModelComponent.setOverlayEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setOverlayEnabled(self: GenericComponents.DynamicModelComponent, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.DynamicModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.IGlobalListener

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### last_stand.cgf_components.show_event_component.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.IGlobalListener"
}

**Additional Topics:** Events and Handlers, BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.cgf_components.show_event_component.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.IGlobalListener"
}

**Additional Topics:** Events and Handlers, BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.cgf_components.show_event_component.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.IGlobalListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### last_stand.cgf_components.show_event_component.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.IGlobalListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### last_stand.cgf_components.show_event_component.IHangarLoadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isHangarLoadedAfterLogin", 
    "onHangarLoadedAfterLogin"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### last_stand.cgf_components.show_event_component.IHangarLoadingController.isHangarLoadedAfterLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.IHangarLoadingController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### last_stand.cgf_components.show_event_component.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### last_stand.cgf_components.show_event_component.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### last_stand.cgf_components.show_event_component.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### last_stand.cgf_components.show_event_component.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### last_stand.cgf_components.show_event_component.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### last_stand.cgf_components.show_event_component.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### last_stand.cgf_components.show_event_component.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### last_stand.cgf_components.show_event_component.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### last_stand.cgf_components.show_event_component.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "playSoundEvent"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.ILSSoundController.playSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, audioEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.ILSSoundController"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.LSShowEventComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "lsCtrl", 
    "lsSoundCtrl", 
    "showEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.LSShowEventComponent.showEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.LSShowEventRewardComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### last_stand.cgf_components.show_event_component.LSShowEventSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "Reactions", 
    "SelectionAccess", 
    "SelectionActivated", 
    "SelectionDeactivated", 
    "ShowEventActivated", 
    "ShowEventIterate", 
    "ShowEventModelsActivated", 
    "ShowEventRewardActivated", 
    "_onSettingsUpdate", 
    "_updateGameObjectComponent", 
    "_updateVisibility", 
    "hangarLoadingController", 
    "lsCtrl", 
    "onAddedRewardComponent", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onPrbEntitySwitched", 
    "onSelectionAdded", 
    "onSelectionRemoved", 
    "onShowEventAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.cgf_components.show_event_component.LSShowEventSystem._onSettingsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.cgf_components.show_event_component.LSShowEventSystem._updateGameObjectComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventGameObject, queue, selectionAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.cgf_components.show_event_component.LSShowEventSystem._updateVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onAddedRewardComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onSelectionAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showEventComponent, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onSelectionRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showEventComponent, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.cgf_components.show_event_component.LSShowEventSystem.onShowEventAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, q, selectionAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.cgf_components.show_event_component.LSShowEventSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.cgf_components.show_event_component.LSShowEventSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.cgf_components.show_event_component.SelectionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "highlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.cgf_components.show_event_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- last_stand.cgf_components.show_event_component.DynamicModelComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.DynamicModelComponent - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector2 (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector3 (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterVector4 (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.DynamicModelComponent.attachToCompound (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.DynamicModelComponent.setOverlayEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialParameterFloat (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.DynamicModelComponent.getRootSuperModel (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.DynamicModelComponent.getModelName (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.DynamicModelComponent.detachFromCompound (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.DynamicModelComponent - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.DynamicModelComponent.setMaterialDiffuseMap (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.IHangarLoadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IHangarLoadingController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.IHangarLoadingController.isHangarLoadedAfterLogin (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSSoundController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.ILSSoundController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSSoundController.playSoundEvent (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventRewardComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.cgf_components.show_event_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.cgf_components.show_event_component.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_PROPERTY** -> last_stand.cgf_components.show_event_component.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.selectBattle (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.openHangar (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.getConfig (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isAvailable (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.ILSController - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.IGlobalListener - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.IGlobalListener - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.IGlobalListener - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.IGlobalListener - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventSystem.update (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventSystem.onSelectionAdded (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventSystem._updateVisibility (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventSystem.onMappingUnloaded (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventSystem.onMappingLoaded (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventSystem._onSettingsUpdate (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventSystem.onShowEventAdded (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventSystem.onSelectionRemoved (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventSystem.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventSystem._updateGameObjectComponent (Runtime class dictionary)
- last_stand.cgf_components.show_event_component.LSShowEventSystem - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventSystem.onAddedRewardComponent (Runtime class dictionary)
- last_stand.cgf_components.show_event_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- last_stand.cgf_components.show_event_component.SelectionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.LSShowEventComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.cgf_components.show_event_component.LSShowEventComponent - **DECLARES_METHOD** -> last_stand.cgf_components.show_event_component.LSShowEventComponent.showEvent (Runtime class dictionary)