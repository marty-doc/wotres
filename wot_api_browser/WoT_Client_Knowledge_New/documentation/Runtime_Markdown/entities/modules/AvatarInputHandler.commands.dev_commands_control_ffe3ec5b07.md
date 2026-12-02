# AvatarInputHandler.commands.dev_commands_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.commands.dev_commands_control
- **Objects:** 8
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.commands.dev_commands_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/commands/dev_commands_control.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DevCommandsControl", 
    "HAS_DEV_RESOURCES", 
    "IS_DEVELOPMENT", 
    "InputHandlerCommand", 
    "Keys", 
    "absolute_import", 
    "createDevCommandsControl"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.dev_commands_control.DevCommandsControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.dev_commands_control.DevCommandsControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.dev_commands_control.DevCommandsControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.commands.dev_commands_control.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.dev_commands_control.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand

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

### AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.commands.dev_commands_control.createDevCommandsControl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.commands.dev_commands_control - **IMPORTS** -> Keys (Runtime module namespace reference)
- AvatarInputHandler.commands.dev_commands_control.DevCommandsControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.dev_commands_control.DevCommandsControl - **DECLARES_METHOD** -> AvatarInputHandler.commands.dev_commands_control.DevCommandsControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand - **DECLARES_METHOD** -> AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.dev_commands_control - **IMPORTS** -> BigWorld (Runtime module namespace reference)