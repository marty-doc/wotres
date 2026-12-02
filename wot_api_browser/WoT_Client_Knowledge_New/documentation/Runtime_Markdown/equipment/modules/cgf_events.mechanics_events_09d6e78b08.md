# cgf_events.mechanics_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cgf_events.mechanics_events
- **Objects:** 2
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_events.mechanics_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_events/mechanics_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CGF", 
    "Vehicular", 
    "absolute_import", 
    "postSightPointerSectorEvent"
  ]
}

**Additional Topics:** Events and Handlers

### cgf_events.mechanics_events.postSightPointerSectorEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, entityID, slotName, targetWidth, targetDistance, targetOpacity, duration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

## Relationships

- cgf_events.mechanics_events - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- cgf_events.mechanics_events - **IMPORTS** -> CGF (Runtime module namespace reference)