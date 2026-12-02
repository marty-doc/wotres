# AvatarInputHandler.commands.mechanic_controls.sight_pointer_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.commands.mechanic_controls.sight_pointer_control
- **Objects:** 7
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/commands/mechanic_controls/sight_pointer_control.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CommandMapping", 
    "InputHandlerCommand", 
    "SightPointerActivationControl", 
    "absolute_import", 
    "createSightPointerActivationControl", 
    "getPlayerVehicleMechanicComponent", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand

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

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.createSightPointerActivationControl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanic, *_, **__)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.getPlayerVehicleMechanicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

## Relationships

- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control - **IMPORTS** -> typing (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control - **IMPORTS** -> CommandMapping (Runtime module namespace reference)