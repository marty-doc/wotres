# AvatarInputHandler.commands.mechanic_controls.simple_activation_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.commands.mechanic_controls.simple_activation_control
- **Objects:** 8
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/commands/mechanic_controls/simple_activation_control.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CommandMapping", 
    "InputHandlerCommand", 
    "SimpleActivationControl", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createSimpleActivationControl", 
    "getPlayerVehicleMechanicComponent", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_VEHICLE_MECHANIC_KEYS", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.VehicleMechanicKeys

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.createSimpleActivationControl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanic, *_, **__)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.getPlayerVehicleMechanicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

## Relationships

- AvatarInputHandler.commands.mechanic_controls.simple_activation_control.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control - **IMPORTS** -> typing (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control - **IMPORTS** -> CommandMapping (Runtime module namespace reference)