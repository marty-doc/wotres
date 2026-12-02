# gui.prb_control.entities.base.unit.cooldown

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.unit.cooldown
- **Objects:** 6
- **Updated:** 2026-12-02 11:15:15

## Objects

### gui.prb_control.entities.base.unit.cooldown

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/unit/cooldown.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PrbCooldownManager", 
    "UnitCooldownManager"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getDefaultCoolDown"
  ], 
  "bases": [
    "gui.prb_control.entities.base.cooldown.PrbCooldownManager"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager"
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.cooldown.PrbCooldownManager.lookupName (Runtime class dictionary)
- gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager - **INHERITS** -> gui.prb_control.entities.base.cooldown.PrbCooldownManager (Runtime class __bases__)
- gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.cooldown.UnitCooldownManager.getDefaultCoolDown (Runtime class dictionary)