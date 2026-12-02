# visual_script_client.vehicle_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.vehicle_common
- **Objects:** 39
- **Updated:** 2026-12-02 11:23:38

## Objects

### visual_script_client.vehicle_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/vehicle_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "TriggerListener", 
    "TriggersManager", 
    "TunableEventBlock", 
    "TunablePlayerVehicleEventBlock", 
    "absolute_import", 
    "dependencyImporter", 
    "edgeCases", 
    "getPartName", 
    "getPartNames", 
    "getPartState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_common.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_common.DEFAULT_GUN_INSTALLATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_common.TriggerListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "destroy", 
    "onAutoAim", 
    "onPlayerContinuousBurstStart", 
    "onPlayerContinuousBurstStop", 
    "onPlayerDetectEnemy", 
    "onPlayerDetected", 
    "onPlayerDiscreteShoot", 
    "onPlayerEnterTrigger", 
    "onPlayerMove", 
    "onPlayerShotHit", 
    "onPlayerShotMissed", 
    "onPlayerUsedAoEEquipment", 
    "onPlayerVehicleDeviceEvent", 
    "onPlayerVehicleFireEvent", 
    "onPlayerVehicleTankmanEvent", 
    "onShowTracer", 
    "onSixthSenceActivated", 
    "onStunInfoUpdated", 
    "onTriggerActivated", 
    "onTriggerDeactivated", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "TriggersManager.ITriggerListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onAutoAim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerContinuousBurstStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerContinuousBurstStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerDetectEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, new, lost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDetected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerDiscreteShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerEnterTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trigger, enter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerMove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moveCommands)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerShotHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target, flags, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerShotMissed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerUsedAoEEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleDeviceEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, isCritical, isHit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleFireEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleTankmanEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanName, isHit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Events and Handlers, Vehicles, Equipment and Consumables

### visual_script_client.vehicle_common.TriggerListener.onShowTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attacker, isRicochet, startPoint, velocity, gravity, maxShotDist, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onSixthSenceActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onStunInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.onTriggerDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TriggerListener.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_common.TriggerListener.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TriggerListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_common.TunableEventBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_isReady", 
    "_push", 
    "eventProcessor", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TunableEventBlock._isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TunableEventBlock._push

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TunableEventBlock.eventProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### visual_script_client.vehicle_common.TunableEventBlock.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Security and Validation, Vehicles

### visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_common.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_common.getPartName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (originalPartName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_common.getPartNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (originalPartName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_common.getPartState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (originalPartName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock - **INHERITS** -> visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_common - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- visual_script_client.vehicle_common.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_common.TriggerListener - **INHERITS** -> TriggersManager.ITriggerListener (Runtime class __bases__)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerDiscreteShoot (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onAutoAim (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerShotMissed (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onTriggerActivated (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleTankmanEvent (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onTriggerDeactivated (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerDetected (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.subscribe (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.unsubscribe (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onShowTracer (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onStunInfoUpdated (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerContinuousBurstStop (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onSixthSenceActivated (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerUsedAoEEquipment (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleFireEvent (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerVehicleDeviceEvent (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerContinuousBurstStart (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerEnterTrigger (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerDetectEnemy (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.destroy (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerMove (Runtime class dictionary)
- visual_script_client.vehicle_common.TriggerListener - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TriggerListener.onPlayerShotHit (Runtime class dictionary)
- visual_script_client.vehicle_common.TunableEventBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_common.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TunableEventBlock._push (Runtime class dictionary)
- visual_script_client.vehicle_common.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TunableEventBlock.validate (Runtime class dictionary)
- visual_script_client.vehicle_common.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script_client.vehicle_common.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_common.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script_client.vehicle_common - **IMPORTS** -> BigWorld (Runtime module namespace reference)