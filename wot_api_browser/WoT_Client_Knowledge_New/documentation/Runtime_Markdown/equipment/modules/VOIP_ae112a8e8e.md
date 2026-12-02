# VOIP

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VOIP
- **Objects:** 2
- **Updated:** 2026-12-02 10:57:08

## Objects

### VOIP

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VOIP/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "VOIPCommon", 
    "VOIPFsm", 
    "VOIPHandler", 
    "VOIPManager", 
    "absolute_import", 
    "getVOIPManager", 
    "voip_constants"
  ]
}

### VOIP.getVOIPManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- VOIP - **IMPORTS** -> VOIP.VOIPHandler (Runtime module namespace reference)
- VOIP - **IMPORTS** -> VOIP.VOIPFsm (Runtime module namespace reference)
- VOIP - **IMPORTS** -> VOIP.VOIPCommon (Runtime module namespace reference)
- VOIP - **IMPORTS** -> VOIP.VOIPManager (Runtime module namespace reference)
- VOIP - **IMPORTS** -> VOIP.voip_constants (Runtime module namespace reference)
- VOIP - **IMPORTS** -> BigWorld (Runtime module namespace reference)