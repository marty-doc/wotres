# account_helpers.spa_flags

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.spa_flags
- **Objects:** 13
- **Updated:** 2026-12-02 10:57:17

## Objects

### account_helpers.spa_flags

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/spa_flags.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "InvalidStringValueException", 
    "SPAFlags", 
    "SPA_ATTRS", 
    "absolute_import", 
    "strtobool", 
    "synchronizeDicts"
  ]
}

### account_helpers.spa_flags.InvalidStringValueException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.spa_flags.SPAFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCountry", 
    "getFlag", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.spa_flags.SPAFlags.getCountry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

### account_helpers.spa_flags.SPAFlags.getFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

### account_helpers.spa_flags.SPAFlags.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

### account_helpers.spa_flags.SPAFlags.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

### account_helpers.spa_flags.SPAFlags.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

### account_helpers.spa_flags.SPAFlags.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.spa_flags.SPAFlags"
}

**Additional Topics:** Client-Server Communication

### account_helpers.spa_flags.SPA_ATTRS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ANONYM_RESTRICTED", 
    "GOLFISH_BONUS_APPLIED", 
    "LOGGING_ENABLED", 
    "RSS", 
    "STEAM_ALLOW", 
    "USER_COUNTRY", 
    "toClientAttrs"
  ], 
  "bases": []
}

### account_helpers.spa_flags.SPA_ATTRS.toClientAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.spa_flags.SPA_ATTRS"
}

**Additional Topics:** Client-Server Communication

### account_helpers.spa_flags.strtobool

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.spa_flags.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

## Relationships

- account_helpers.spa_flags.SPAFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.spa_flags.SPAFlags - **DECLARES_METHOD** -> account_helpers.spa_flags.SPAFlags.getFlag (Runtime class dictionary)
- account_helpers.spa_flags.SPAFlags - **DECLARES_METHOD** -> account_helpers.spa_flags.SPAFlags.setAccount (Runtime class dictionary)
- account_helpers.spa_flags.SPAFlags - **DECLARES_METHOD** -> account_helpers.spa_flags.SPAFlags.getCountry (Runtime class dictionary)
- account_helpers.spa_flags.SPAFlags - **DECLARES_METHOD** -> account_helpers.spa_flags.SPAFlags.synchronize (Runtime class dictionary)
- account_helpers.spa_flags.SPAFlags - **DECLARES_METHOD** -> account_helpers.spa_flags.SPAFlags.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.spa_flags.SPAFlags - **DECLARES_METHOD** -> account_helpers.spa_flags.SPAFlags.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.spa_flags.InvalidStringValueException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- account_helpers.spa_flags.SPA_ATTRS - **DECLARES_METHOD** -> account_helpers.spa_flags.SPA_ATTRS.toClientAttrs (Runtime class dictionary)