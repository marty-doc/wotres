# avatar_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/avatar_helpers
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:28

## Objects

### avatar_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/avatar_helpers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AvatarSyncData", 
    "BigWorld", 
    "VehicleTelemetry", 
    "absolute_import", 
    "getAvatarDatabaseID", 
    "getAvatarSessionID"
  ]
}

**Additional Topics:** Equipment and Consumables

### avatar_helpers.getAvatarDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### avatar_helpers.getAvatarSessionID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- avatar_helpers - **IMPORTS** -> shared_utils.avatar_helpers.VehicleTelemetry (Runtime module namespace reference)
- avatar_helpers - **IMPORTS** -> avatar_helpers.AvatarSyncData (Runtime module namespace reference)
- avatar_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)