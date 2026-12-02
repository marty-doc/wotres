# AvatarInputHandler.commands.input_handler_command

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.commands.input_handler_command
- **Objects:** 7
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.commands.input_handler_command

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/commands/input_handler_command.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Component", 
    "InputHandlerCommand", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.input_handler_command.Component

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.commands.input_handler_command.Component.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.input_handler_command.Component"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.commands.input_handler_command.Component.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.input_handler_command.Component"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.commands.input_handler_command.Component.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.input_handler_command.Component"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.commands.input_handler_command.InputHandlerCommand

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

### AvatarInputHandler.commands.input_handler_command.InputHandlerCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

## Relationships

- AvatarInputHandler.commands.input_handler_command.InputHandlerCommand - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.input_handler_command.InputHandlerCommand - **DECLARES_METHOD** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.input_handler_command - **IMPORTS** -> typing (Runtime module namespace reference)
- AvatarInputHandler.commands.input_handler_command.Component - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.input_handler_command.Component - **DECLARES_METHOD** -> AvatarInputHandler.commands.input_handler_command.Component.activate (Runtime class dictionary)
- AvatarInputHandler.commands.input_handler_command.Component - **DECLARES_METHOD** -> AvatarInputHandler.commands.input_handler_command.Component.deactivate (Runtime class dictionary)
- AvatarInputHandler.commands.input_handler_command.Component - **DECLARES_METHOD** -> AvatarInputHandler.commands.input_handler_command.Component.destroy (Runtime class dictionary)