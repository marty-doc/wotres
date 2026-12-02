# AvatarInputHandler.commands.prebattle_setups_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/AvatarInputHandler.commands.prebattle_setups_control
- **Objects:** 5
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.commands.prebattle_setups_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/commands/prebattle_setups_control.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CommandMapping", 
    "InputHandlerCommand", 
    "PrebattleSetupsControl", 
    "_SETUP_CMDS", 
    "absolute_import", 
    "event_dispatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

## Relationships

- AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand - **DECLARES_METHOD** -> AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.prebattle_setups_control - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl - **DECLARES_METHOD** -> AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.prebattle_setups_control - **IMPORTS** -> CommandMapping (Runtime module namespace reference)