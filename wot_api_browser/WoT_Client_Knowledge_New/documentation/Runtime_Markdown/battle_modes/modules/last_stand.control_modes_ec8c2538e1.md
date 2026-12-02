# last_stand.control_modes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/last_stand.control_modes
- **Objects:** 5
- **Updated:** 2026-12-02 11:20:24

## Objects

### last_stand.control_modes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/control_modes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CommandMapping", 
    "LSArcadeControlMode", 
    "LSSniperControlMode", 
    "absolute_import", 
    "control_modes"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.control_modes.LSArcadeControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.ArcadeControlMode"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### last_stand.control_modes.LSArcadeControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.control_modes.LSArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Controls and Input

### last_stand.control_modes.LSSniperControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.SniperControlMode"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### last_stand.control_modes.LSSniperControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.control_modes.LSSniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- last_stand.control_modes.LSSniperControlMode - **INHERITS** -> AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- last_stand.control_modes.LSSniperControlMode - **DECLARES_METHOD** -> last_stand.control_modes.LSSniperControlMode.handleKeyEvent (Runtime class dictionary)
- last_stand.control_modes.LSArcadeControlMode - **INHERITS** -> AvatarInputHandler.control_modes.ArcadeControlMode (Runtime class __bases__)
- last_stand.control_modes.LSArcadeControlMode - **DECLARES_METHOD** -> last_stand.control_modes.LSArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- last_stand.control_modes - **IMPORTS** -> AvatarInputHandler.control_modes (Runtime module namespace reference)
- last_stand.control_modes - **IMPORTS** -> CommandMapping (Runtime module namespace reference)