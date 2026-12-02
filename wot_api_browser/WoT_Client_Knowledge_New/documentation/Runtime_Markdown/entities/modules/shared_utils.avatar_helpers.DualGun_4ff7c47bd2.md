# shared_utils.avatar_helpers.DualGun

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/shared_utils.avatar_helpers.DualGun
- **Objects:** 9
- **Updated:** 2026-12-02 11:22:44

## Objects

### shared_utils.avatar_helpers.DualGun

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/shared_utils/avatar_helpers/DualGun.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DUAL_GUN", 
    "DualGunHelper", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### shared_utils.avatar_helpers.DualGun.DUAL_GUN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE_GUN", 
    "COOLDOWNS", 
    "GUN_STATE", 
    "RELOAD_ORDER"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### shared_utils.avatar_helpers.DualGun.DUAL_GUN.ACTIVE_GUN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.DualGun.DUAL_GUN"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.avatar_helpers.DualGun.DUAL_GUN.COOLDOWNS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.DualGun.DUAL_GUN"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.avatar_helpers.DualGun.DUAL_GUN.GUN_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.DualGun.DUAL_GUN"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.avatar_helpers.DualGun.DUAL_GUN.RELOAD_ORDER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.DualGun.DUAL_GUN"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.avatar_helpers.DualGun.DualGunHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "reset", 
    "updateGunReloadTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### shared_utils.avatar_helpers.DualGun.DualGunHelper.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.DualGun.DualGunHelper"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.avatar_helpers.DualGun.DualGunHelper.updateGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.avatar_helpers.DualGun.DualGunHelper"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

## Relationships

- shared_utils.avatar_helpers.DualGun.DUAL_GUN - **DECLARES_METHOD** -> shared_utils.avatar_helpers.DualGun.DUAL_GUN.GUN_STATE (Runtime class dictionary)
- shared_utils.avatar_helpers.DualGun.DUAL_GUN - **DECLARES_METHOD** -> shared_utils.avatar_helpers.DualGun.DUAL_GUN.ACTIVE_GUN (Runtime class dictionary)
- shared_utils.avatar_helpers.DualGun.DUAL_GUN - **DECLARES_METHOD** -> shared_utils.avatar_helpers.DualGun.DUAL_GUN.COOLDOWNS (Runtime class dictionary)
- shared_utils.avatar_helpers.DualGun.DUAL_GUN - **DECLARES_METHOD** -> shared_utils.avatar_helpers.DualGun.DUAL_GUN.RELOAD_ORDER (Runtime class dictionary)
- shared_utils.avatar_helpers.DualGun.DualGunHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.avatar_helpers.DualGun.DualGunHelper - **DECLARES_METHOD** -> shared_utils.avatar_helpers.DualGun.DualGunHelper.reset (Runtime class dictionary)
- shared_utils.avatar_helpers.DualGun.DualGunHelper - **DECLARES_METHOD** -> shared_utils.avatar_helpers.DualGun.DualGunHelper.updateGunReloadTime (Runtime class dictionary)