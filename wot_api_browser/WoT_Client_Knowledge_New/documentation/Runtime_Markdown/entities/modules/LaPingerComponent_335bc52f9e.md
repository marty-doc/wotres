# LaPingerComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LaPingerComponent
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:59

## Objects

### LaPingerComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

la_pinger/scripts/client/LaPingerComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "LaPingerComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LaPingerComponent.LaPingerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "pingMeAndThenJustTouchMe"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LaPingerComponent.LaPingerComponent.pingMeAndThenJustTouchMe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ip, port, dbID, iterations, timeout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LaPingerComponent.LaPingerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- LaPingerComponent.LaPingerComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- LaPingerComponent.LaPingerComponent - **DECLARES_METHOD** -> LaPingerComponent.LaPingerComponent.pingMeAndThenJustTouchMe (Runtime class dictionary)
- LaPingerComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)