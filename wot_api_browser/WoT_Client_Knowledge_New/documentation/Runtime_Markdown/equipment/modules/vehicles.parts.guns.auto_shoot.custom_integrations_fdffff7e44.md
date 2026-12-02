# vehicles.parts.guns.auto_shoot.custom_integrations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.parts.guns.auto_shoot.custom_integrations
- **Objects:** 29
- **Updated:** 2026-12-02 11:23:30

## Objects

### vehicles.parts.guns.auto_shoot.custom_integrations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/parts/guns/auto_shoot/custom_integrations.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AutoShootCustomIntegrations", 
    "GunShootingCustomIntegrations", 
    "IAutoShootingListenerLogic", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "_logger", 
    "absolute_import", 
    "eventHandler", 
    "ifPlayerVehicle", 
    "logging", 
    "notifyArenaVehicleShot", 
    "shakePlayerDynamicCamera"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_AutoShootCustomIntegrations__processAvatarContinuousActivation", 
    "_AutoShootCustomIntegrations__processAvatarContinuousDeactivation", 
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onContinuousBurstUpdate"
  ], 
  "bases": [
    "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousDeactivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstDeactivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_processAvatarSingleDiscreteShot", 
    "isAppearanceReady", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "onAppearanceReady", 
    "onDiscreteShot", 
    "onEventsContainerDestroy", 
    "onMultiShot"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "onBurstActivation", 
    "onBurstDeactivation", 
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onContinuousBurstUpdate", 
    "onShotRateUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onBurstActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onBurstDeactivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstDeactivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onShotRateUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.TRIGGER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations._logger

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.ifPlayerVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.notifyArenaVehicleShot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.custom_integrations.shakePlayerDynamicCamera

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Vehicles

## Relationships

- vehicles.parts.guns.auto_shoot.custom_integrations - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot.custom_integrations.TRIGGER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations - **INHERITS** -> vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations - **INHERITS** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.parts.guns.auto_shoot.custom_integrations - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isObservedVehicle (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onShotRateUpdate (Runtime class dictionary)