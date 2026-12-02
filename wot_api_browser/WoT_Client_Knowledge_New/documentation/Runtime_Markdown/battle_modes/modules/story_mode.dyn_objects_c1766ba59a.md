# story_mode.dyn_objects

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.dyn_objects
- **Objects:** 19
- **Updated:** 2026-12-02 11:22:52

## Objects

### story_mode.dyn_objects

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/dyn_objects.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT", 
    "DISTRACTION_ABILITY", 
    "DynObjectsBase", 
    "EQUIPMENT_VISUALS", 
    "RECON_ABILITY", 
    "SCC_AIRSTRIKE_ABILITY", 
    "SCC_AIRSTRIKE_ABILITY_HARD", 
    "StoryModeDynObjects", 
    "absolute_import", 
    "createTerrainCircleSettings", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.dyn_objects.DEFAULT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode.dyn_objects.DISTRACTION_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

smn_distraction_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode.dyn_objects.DynObjectsBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "destroy", 
    "getAimingCircleRestrictionEffect", 
    "getHealPointEffect", 
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.dyn_objects.DynObjectsBase.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase"
}

**Additional Topics:** Equipment and Consumables

### story_mode.dyn_objects.DynObjectsBase.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### story_mode.dyn_objects.DynObjectsBase.getAimingCircleRestrictionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase"
}

**Additional Topics:** Aiming and Accuracy, Visual Effects, Equipment and Consumables

### story_mode.dyn_objects.DynObjectsBase.getHealPointEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### story_mode.dyn_objects.DynObjectsBase.getInspiringEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### story_mode.dyn_objects.DynObjectsBase.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.dyn_objects.DynObjectsBase"
}

**Additional Topics:** Equipment and Consumables

### story_mode.dyn_objects.RECON_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

smn_recon_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode.dyn_objects.SCC_AIRSTRIKE_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_scc_airstrike

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode.dyn_objects.SCC_AIRSTRIKE_ABILITY_HARD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_scc_airstrike_hard

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode.dyn_objects.StoryModeDynObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "destroy", 
    "getAimingCircleRestrictionEffect", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.dyn_objects.StoryModeDynObjects.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.dyn_objects.StoryModeDynObjects"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### story_mode.dyn_objects.StoryModeDynObjects.getAimingCircleRestrictionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.dyn_objects.StoryModeDynObjects"
}

**Additional Topics:** Aiming and Accuracy, Visual Effects, Equipment and Consumables

### story_mode.dyn_objects.StoryModeDynObjects.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.dyn_objects.StoryModeDynObjects"
}

**Additional Topics:** Equipment and Consumables

### story_mode.dyn_objects.createTerrainCircleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Resources and Configuration, XML and Game Configuration

### story_mode.dyn_objects.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- story_mode.dyn_objects.DynObjectsBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.dyn_objects.DynObjectsBase - **DECLARES_METHOD** -> story_mode.dyn_objects.DynObjectsBase.getInspiringEffect (Runtime class dictionary)
- story_mode.dyn_objects.DynObjectsBase - **DECLARES_METHOD** -> story_mode.dyn_objects.DynObjectsBase.clear (Runtime class dictionary)
- story_mode.dyn_objects.DynObjectsBase - **DECLARES_METHOD** -> story_mode.dyn_objects.DynObjectsBase.getHealPointEffect (Runtime class dictionary)
- story_mode.dyn_objects.DynObjectsBase - **DECLARES_METHOD** -> story_mode.dyn_objects.DynObjectsBase.init (Runtime class dictionary)
- story_mode.dyn_objects.DynObjectsBase - **DECLARES_METHOD** -> story_mode.dyn_objects.DynObjectsBase.getAimingCircleRestrictionEffect (Runtime class dictionary)
- story_mode.dyn_objects.DynObjectsBase - **DECLARES_METHOD** -> story_mode.dyn_objects.DynObjectsBase.destroy (Runtime class dictionary)
- story_mode.dyn_objects.StoryModeDynObjects - **INHERITS** -> dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- story_mode.dyn_objects.StoryModeDynObjects - **DECLARES_METHOD** -> story_mode.dyn_objects.StoryModeDynObjects.getAimingCircleRestrictionEffect (Runtime class dictionary)
- story_mode.dyn_objects.StoryModeDynObjects - **DECLARES_METHOD** -> story_mode.dyn_objects.StoryModeDynObjects.destroy (Runtime class dictionary)
- story_mode.dyn_objects.StoryModeDynObjects - **DECLARES_METHOD** -> story_mode.dyn_objects.StoryModeDynObjects.init (Runtime class dictionary)
- story_mode.dyn_objects - **IMPORTS** -> typing (Runtime module namespace reference)