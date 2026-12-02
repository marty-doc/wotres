# cgf_components.power_mode_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/cgf_components.power_mode_components
- **Objects:** 70
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.power_mode_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/power_mode_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "IS_CLIENT", 
    "PowerModeActiveProgressLayers", 
    "PowerModeController", 
    "PowerModeMechanicSystem", 
    "PowerModeRTPCComponent", 
    "Sequence", 
    "TankSoundObjectsIndexes", 
    "VehicleAudition", 
    "absolute_import", 
    "bisect", 
    "registerComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.ComponentProperty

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.power_mode_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.power_mode_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.PowerModeActiveProgressLayers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "layerNamePattern", 
    "points", 
    "transitionTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.PowerModeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_MODE_STATE", 
    "_PowerModeController__updateMechanicState", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getMechanicState", 
    "onDestroy", 
    "set_stateStatus", 
    "set_timeInfo", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.PowerModeController._PowerModeController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.PowerModeController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeController"
}

**Additional Topics:** Entities and Components, Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.PowerModeController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeController"
}

**Additional Topics:** Entities and Components, Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.PowerModeController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.PowerModeController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeController"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.PowerModeController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.PowerModeController.set_timeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.PowerModeController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.PowerModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.power_mode_components.PowerModeController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.PowerModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.power_mode_components.PowerModeMechanicSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "PowerModeControllerAccess", 
    "PowerModeProgressActivated", 
    "PowerModeProgressDectivated", 
    "PowerModeProgressIterate", 
    "PowerModeRTPCActivated", 
    "PowerModeRTPCDeactivated", 
    "PowerModeRTPCIterate", 
    "Reactions", 
    "VehicleAuditionAccess", 
    "_PowerModeMechanicSystem__getPowerModeActiveProgress", 
    "_PowerModeMechanicSystem__requestActiveProgressLayer", 
    "_PowerModeMechanicSystem__setEnginePowerMode", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__getPowerModeActiveProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, powerModeControllerGO, powerModeAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__requestActiveProgressLayer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeMechanicSystem"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__setEnginePowerMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, powerModeRTPCComponent, powerModeAccess, auditionAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.power_mode_components.PowerModeMechanicSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.power_mode_components.PowerModeMechanicSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.PowerModeMechanicSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.power_mode_components.PowerModeRTPCComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "RTPCName", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "DEFAULT_LAYER_IDX", 
    "Paused", 
    "Running", 
    "State", 
    "Stopped", 
    "TRANSITION_LAYER_IDX", 
    "TRANSITION_LAYER_NAME", 
    "activeLayerIdx", 
    "activeLayerName", 
    "addPauseReaction", 
    "addStartReaction", 
    "addStopReaction", 
    "duration", 
    "getDurationByLayerName", 
    "layerNames", 
    "pause", 
    "removePauseReaction", 
    "removeStartReaction", 
    "removeStopReaction", 
    "requestLayerChange", 
    "requestLayerChangeByName", 
    "requestTime", 
    "speed", 
    "start", 
    "state", 
    "stop", 
    "syncSubSequences", 
    "time", 
    "transition"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.State

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  Stopped

  Paused

  Running

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.activeLayerIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.activeLayerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.addPauseReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.addStartReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.addStopReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.getDurationByLayerName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.power_mode_components.Sequence.layerNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.pause

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pause(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.removePauseReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.removeStartReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.removeStopReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.requestLayerChange

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.requestLayerChangeByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.requestTime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestTime(self: GenericComponents.Sequence, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.speed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.power_mode_components.Sequence.start

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

start(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.syncSubSequences

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

syncSubSequences(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.Sequence.transition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.TankSoundObjectsIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.VehicleAudition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "attachToModel", 
    "getSoundObject", 
    "initAdditionalEngineEvent", 
    "onCameraChanged", 
    "onChassisDestroy", 
    "onEngineDamageRisk", 
    "onEngineGearUp", 
    "onEngineStart", 
    "onSiegeStateChanged", 
    "setEffectMaterialsInfo", 
    "setIsInWaterInfo", 
    "setIsUnderwaterInfo", 
    "setSiegeSoundEvents", 
    "setSpeedInfo", 
    "setTracksInfo", 
    "setUpdatePeriod", 
    "setWeaponEnergy"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.power_mode_components.VehicleAudition.attachToModel

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

attachToModel(self: Vehicular.VehicleAudition, arg0: Compound.CompoundModel) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.power_mode_components.VehicleAudition.getSoundObject

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getSoundObject(self: Vehicular.VehicleAudition, arg0: int) -> BW::PySoundObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.VehicleAudition.initAdditionalEngineEvent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

initAdditionalEngineEvent(self: Vehicular.VehicleAudition, arg0: unicode, arg1: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.power_mode_components.VehicleAudition.onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onCameraChanged(self: Vehicular.VehicleAudition, arg0: unicode, arg1: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.VehicleAudition.onChassisDestroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onChassisDestroy(self: Vehicular.VehicleAudition, arg0: Vector3, arg1: bool, arg2: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.VehicleAudition.onEngineDamageRisk

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onEngineDamageRisk(self: Vehicular.VehicleAudition, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.VehicleAudition.onEngineGearUp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onEngineGearUp(self: Vehicular.VehicleAudition) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.power_mode_components.VehicleAudition.onEngineStart

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onEngineStart(self: Vehicular.VehicleAudition) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.power_mode_components.VehicleAudition.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onSiegeStateChanged(self: Vehicular.VehicleAudition, arg0: VehicleSiegeMode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.power_mode_components.VehicleAudition.setEffectMaterialsInfo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setEffectMaterialsInfo(self: Vehicular.VehicleAudition, arg0: ) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.power_mode_components.VehicleAudition.setIsInWaterInfo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIsInWaterInfo(self: Vehicular.VehicleAudition, arg0: ) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.power_mode_components.VehicleAudition.setIsUnderwaterInfo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIsUnderwaterInfo(self: Vehicular.VehicleAudition, arg0: ) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.power_mode_components.VehicleAudition.setSiegeSoundEvents

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setSiegeSoundEvents(self: Vehicular.VehicleAudition, arg0: bool, arg1: unicode, arg2: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### cgf_components.power_mode_components.VehicleAudition.setSpeedInfo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setSpeedInfo(self: Vehicular.VehicleAudition, arg0: , arg1: ) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.power_mode_components.VehicleAudition.setTracksInfo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTracksInfo(self: Vehicular.VehicleAudition, arg0: , arg1: , arg2: , arg3: ) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.power_mode_components.VehicleAudition.setUpdatePeriod

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setUpdatePeriod(self: Vehicular.VehicleAudition, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.power_mode_components.VehicleAudition.setWeaponEnergy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setWeaponEnergy(self: Vehicular.VehicleAudition, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.power_mode_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- cgf_components.power_mode_components.PowerModeController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.power_mode_components.PowerModeController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.power_mode_components.PowerModeController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.power_mode_components.PowerModeController - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.PowerModeController.statesEvents (Runtime property descriptor)
- cgf_components.power_mode_components.PowerModeController - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeController._onAppearanceReady (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeController.onDestroy (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeController.getMechanicState (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeController._PowerModeController__updateMechanicState (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.PowerModeController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.power_mode_components.PowerModeController - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeController.set_timeInfo (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeController.set_stateStatus (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeRTPCComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.power_mode_components.TankSoundObjectsIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.power_mode_components.VehicleAudition - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.onChassisDestroy (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.getSoundObject (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.setIsInWaterInfo (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.initAdditionalEngineEvent (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.setUpdatePeriod (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.setWeaponEnergy (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.setSiegeSoundEvents (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.onEngineStart (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.setTracksInfo (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.onCameraChanged (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.attachToModel (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.onEngineGearUp (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.setIsUnderwaterInfo (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.setEffectMaterialsInfo (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.onSiegeStateChanged (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.onEngineDamageRisk (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition - **DECLARES_METHOD** -> cgf_components.power_mode_components.VehicleAudition.setSpeedInfo (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.power_mode_components.Sequence - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.Sequence.activeLayerName (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.syncSubSequences (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.addStopReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.stop (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.Sequence.layerNames (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.State (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.pause (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.requestLayerChangeByName (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.Sequence.duration (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.Sequence.speed (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.requestTime (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.addPauseReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.removePauseReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.Sequence.transition (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.Sequence.state (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.start (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.addStartReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.removeStartReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.Sequence.time (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.requestLayerChange (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.removeStopReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.Sequence.activeLayerIdx (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence - **DECLARES_METHOD** -> cgf_components.power_mode_components.Sequence.getDurationByLayerName (Runtime class dictionary)
- cgf_components.power_mode_components - **IMPORTS** -> bisect (Runtime module namespace reference)
- cgf_components.power_mode_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.power_mode_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.power_mode_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.power_mode_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components.power_mode_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.power_mode_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.power_mode_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.power_mode_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.power_mode_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.power_mode_components.PowerModeMechanicSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.power_mode_components.PowerModeMechanicSystem - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeMechanicSystem - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeMechanicSystem - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__getPowerModeActiveProgress (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeMechanicSystem - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__requestActiveProgressLayer (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeMechanicSystem - **DECLARES_METHOD** -> cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__setEnginePowerMode (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeActiveProgressLayers - **INHERITS** -> __builtin__.object (Runtime class __bases__)