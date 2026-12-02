# ExtraShotClipComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/ExtraShotClipComponent
- **Objects:** 56
- **Updated:** 2026-12-02 10:56:50

## Objects

### ExtraShotClipComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ExtraShotClipComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AmmoShootPossibility", 
    "DefaultComponentAmmoState", 
    "ExtraShotAmmoState", 
    "ExtraShotClipComponent", 
    "ExtraShotClipStates", 
    "IGunMechanicComponent", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "eventHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.AmmoShootPossibility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ALLOWED", 
    "DENIED", 
    "NOT_DEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.AmmoShootPossibility._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.AmmoShootPossibility"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### ExtraShotClipComponent.DefaultComponentAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### ExtraShotClipComponent.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### ExtraShotClipComponent.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ExtraShotClipComponent.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.ExtraShotAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "extraReloadState", 
    "getShootPossibility", 
    "isReloadAfterShot"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.ExtraShotAmmoState.extraReloadState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtraShotClipComponent.ExtraShotAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.ExtraShotAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.ExtraShotAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.ExtraShotAmmoState.isReloadAfterShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, baseTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.ExtraShotAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.ExtraShotClipComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "onCollectAmmoStates", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.ExtraShotClipComponent.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.ExtraShotClipComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.ExtraShotClipComponent.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtraShotClipComponent.ExtraShotClipComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.ExtraShotClipStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "EXTRA_FULL_RELOAD", 
    "FULL_RELOAD_WITH_EXTRA_TIME", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.IGunMechanicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ExtraShotClipComponent.VehicleDynamicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### ExtraShotClipComponent.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ExtraShotClipComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleMechanicKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtraShotClipComponent.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ExtraShotClipComponent.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

## Relationships

- ExtraShotClipComponent.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ExtraShotClipComponent.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ExtraShotClipComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ExtraShotClipComponent.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- ExtraShotClipComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ExtraShotClipComponent.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_PROPERTY** -> ExtraShotClipComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ExtraShotClipComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ExtraShotClipComponent.ExtraShotAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- ExtraShotClipComponent.ExtraShotAmmoState - **DECLARES_METHOD** -> ExtraShotClipComponent.ExtraShotAmmoState.getShootPossibility (Runtime class dictionary)
- ExtraShotClipComponent.ExtraShotAmmoState - **DECLARES_PROPERTY** -> ExtraShotClipComponent.ExtraShotAmmoState.extraReloadState (Runtime property descriptor)
- ExtraShotClipComponent.ExtraShotAmmoState - **DECLARES_METHOD** -> ExtraShotClipComponent.ExtraShotAmmoState.isReloadAfterShot (Runtime class dictionary)
- ExtraShotClipComponent.AmmoShootPossibility - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- ExtraShotClipComponent.AmmoShootPossibility - **DECLARES_METHOD** -> ExtraShotClipComponent.AmmoShootPossibility._member_type_ (Runtime class dictionary)
- ExtraShotClipComponent.ExtraShotClipComponent - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ExtraShotClipComponent.ExtraShotClipComponent - **INHERITS** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- ExtraShotClipComponent.ExtraShotClipComponent - **DECLARES_METHOD** -> ExtraShotClipComponent.ExtraShotClipComponent.onCollectAmmoStates (Runtime class dictionary)
- ExtraShotClipComponent.ExtraShotClipComponent - **DECLARES_PROPERTY** -> ExtraShotClipComponent.ExtraShotClipComponent.vehicleMechanicKey (Runtime property descriptor)
- ExtraShotClipComponent.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ExtraShotClipComponent.ReprInjector - **DECLARES_METHOD** -> ExtraShotClipComponent.ReprInjector.simple (Runtime class dictionary)
- ExtraShotClipComponent.ReprInjector - **DECLARES_METHOD** -> ExtraShotClipComponent.ReprInjector.withParent (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- ExtraShotClipComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ExtraShotClipComponent.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ExtraShotClipComponent.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ExtraShotClipComponent.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ExtraShotClipComponent.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ExtraShotClipComponent.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ExtraShotClipComponent.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ExtraShotClipComponent.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- ExtraShotClipComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ExtraShotClipComponent.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- ExtraShotClipComponent.IGunMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- ExtraShotClipComponent.IGunMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- ExtraShotClipComponent.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- ExtraShotClipComponent.VehicleMechanicKey - **DECLARES_PROPERTY** -> ExtraShotClipComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ExtraShotClipComponent.ExtraShotClipStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)