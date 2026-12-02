# cgf_events.gun_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cgf_events.gun_events
- **Objects:** 6
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_events.gun_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_events/gun_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CGF", 
    "Vehicular", 
    "absolute_import", 
    "postVehicularContinuousBurstEvent", 
    "postVehicularFireRateChangedEvent", 
    "postVehicularMultiShotEvent", 
    "postVehicularSingleShotEvent", 
    "postVehicularVariablesChangedEvent", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers

### cgf_events.gun_events.postVehicularContinuousBurstEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, entityID, slotName, active)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### cgf_events.gun_events.postVehicularFireRateChangedEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, entityID, slotName, shotsPerSec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### cgf_events.gun_events.postVehicularMultiShotEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, entityID, slotName, gunIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### cgf_events.gun_events.postVehicularSingleShotEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, entityID, slotName, gunID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### cgf_events.gun_events.postVehicularVariablesChangedEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, entityID, slotName, varValueMap)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

## Relationships

- cgf_events.gun_events - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_events.gun_events - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- cgf_events.gun_events - **IMPORTS** -> typing (Runtime module namespace reference)