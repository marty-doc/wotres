# account_helpers.winback

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.winback
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:17

## Objects

### account_helpers.winback

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/winback.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AccountCommands", 
    "Winback", 
    "absolute_import", 
    "typing"
  ]
}

### account_helpers.winback.Winback

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "turnOffBattles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.winback.Winback.turnOffBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.winback.Winback"
}

**Additional Topics:** Battle Logic

## Relationships

- account_helpers.winback - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.winback.Winback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.winback.Winback - **DECLARES_METHOD** -> account_helpers.winback.Winback.turnOffBattles (Runtime class dictionary)
- account_helpers.winback - **IMPORTS** -> typing (Runtime module namespace reference)