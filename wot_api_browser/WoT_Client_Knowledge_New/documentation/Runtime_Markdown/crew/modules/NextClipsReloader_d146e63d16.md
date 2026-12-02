# NextClipsReloader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/NextClipsReloader
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:00

## Objects

### NextClipsReloader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/NextClipsReloader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "GunReloadBoost", 
    "NextClipsReloader", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### NextClipsReloader.GunReloadBoost

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_sessionProvider", 
    "onReloadBoost"
  ], 
  "bases": [
    "view_state_component.ViewStateComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### NextClipsReloader.GunReloadBoost.onReloadBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NextClipsReloader.GunReloadBoost"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### NextClipsReloader.NextClipsReloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "GunReloadBoost.GunReloadBoost"
  ]
}

**Additional Topics:** Equipment and Consumables

## Relationships

- NextClipsReloader.GunReloadBoost - **INHERITS** -> view_state_component.ViewStateComponent (Runtime class __bases__)
- NextClipsReloader.GunReloadBoost - **DECLARES_METHOD** -> NextClipsReloader.GunReloadBoost.onReloadBoost (Runtime class dictionary)
- NextClipsReloader.NextClipsReloader - **INHERITS** -> GunReloadBoost.GunReloadBoost (Runtime class __bases__)