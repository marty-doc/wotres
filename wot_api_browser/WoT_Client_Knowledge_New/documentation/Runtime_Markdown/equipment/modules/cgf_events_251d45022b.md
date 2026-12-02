# cgf_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cgf_events
- **Objects:** 1
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_events/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "gun_events", 
    "mechanics_events", 
    "shot_event"
  ]
}

**Additional Topics:** Events and Handlers

## Relationships

- cgf_events - **IMPORTS** -> cgf_events.shot_event (Runtime module namespace reference)
- cgf_events - **IMPORTS** -> cgf_events.gun_events (Runtime module namespace reference)
- cgf_events - **IMPORTS** -> cgf_events.mechanics_events (Runtime module namespace reference)