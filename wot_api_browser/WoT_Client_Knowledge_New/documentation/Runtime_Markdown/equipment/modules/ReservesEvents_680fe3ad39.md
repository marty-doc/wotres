# ReservesEvents

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ReservesEvents
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:03

## Objects

### ReservesEvents

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ReservesEvents.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Event", 
    "ReservesEvents", 
    "absolute_import", 
    "randomReservesEvents"
  ]
}

**Additional Topics:** Events and Handlers

### ReservesEvents.ReservesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### ReservesEvents.randomReservesEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

**Additional Topics:** Events and Handlers

## Relationships

- ReservesEvents - **EXPOSES_RUNTIME_INSTANCE** -> ReservesEvents.ReservesEvents (Instance found in module global namespace)
- ReservesEvents.ReservesEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ReservesEvents - **IMPORTS** -> Event (Runtime module namespace reference)