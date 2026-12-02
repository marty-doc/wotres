# LSNitroAccelerationControl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/LSNitroAccelerationControl
- **Objects:** 4
- **Updated:** 2026-12-02 10:56:57

## Objects

### LSNitroAccelerationControl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSNitroAccelerationControl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "CommandMapping", 
    "Event", 
    "LSNitroAccelerationControl", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### LSNitroAccelerationControl.LSNitroAccelerationControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "handleKey", 
    "onDestroy"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### LSNitroAccelerationControl.LSNitroAccelerationControl.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSNitroAccelerationControl.LSNitroAccelerationControl"
}

**Additional Topics:** Vehicle Physics and Movement

### LSNitroAccelerationControl.LSNitroAccelerationControl.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSNitroAccelerationControl.LSNitroAccelerationControl"
}

**Additional Topics:** Damage and Destruction, Vehicle Physics and Movement

## Relationships

- LSNitroAccelerationControl - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- LSNitroAccelerationControl - **IMPORTS** -> Event (Runtime module namespace reference)
- LSNitroAccelerationControl.LSNitroAccelerationControl - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSNitroAccelerationControl.LSNitroAccelerationControl - **DECLARES_METHOD** -> LSNitroAccelerationControl.LSNitroAccelerationControl.handleKey (Runtime class dictionary)
- LSNitroAccelerationControl.LSNitroAccelerationControl - **DECLARES_METHOD** -> LSNitroAccelerationControl.LSNitroAccelerationControl.onDestroy (Runtime class dictionary)
- LSNitroAccelerationControl - **IMPORTS** -> BigWorld (Runtime module namespace reference)