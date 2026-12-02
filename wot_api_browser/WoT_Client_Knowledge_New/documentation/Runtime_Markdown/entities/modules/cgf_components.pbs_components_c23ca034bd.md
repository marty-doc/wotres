# cgf_components.pbs_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.pbs_components
- **Objects:** 7
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.pbs_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/pbs_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "GenericComponents", 
    "PostBattleBoardComponent", 
    "PostBattleSystem", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.pbs_components.PostBattleBoardComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "serialName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.pbs_components.PostBattleSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PostBattleActivated", 
    "PostBattleIterate", 
    "Reactions", 
    "applyArenaImage", 
    "onAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.pbs_components.PostBattleSystem.applyArenaImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapImageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pbs_components.PostBattleSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.pbs_components.PostBattleSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dynamicComp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pbs_components.PostBattleSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.pbs_components.PostBattleSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.pbs_components.PostBattleSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.pbs_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components.pbs_components - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- cgf_components.pbs_components.PostBattleSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.pbs_components.PostBattleSystem - **DECLARES_METHOD** -> cgf_components.pbs_components.PostBattleSystem.update (Runtime class dictionary)
- cgf_components.pbs_components.PostBattleSystem - **DECLARES_METHOD** -> cgf_components.pbs_components.PostBattleSystem.onAdded (Runtime class dictionary)
- cgf_components.pbs_components.PostBattleSystem - **DECLARES_METHOD** -> cgf_components.pbs_components.PostBattleSystem.applyArenaImage (Runtime class dictionary)
- cgf_components.pbs_components.PostBattleBoardComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.pbs_components - **IMPORTS** -> CGF (Runtime module namespace reference)