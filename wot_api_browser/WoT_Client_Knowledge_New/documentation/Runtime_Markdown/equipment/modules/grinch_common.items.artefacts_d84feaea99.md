# grinch_common.items.artefacts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.items.artefacts
- **Objects:** 8
- **Updated:** 2026-12-02 11:00:34

## Objects

### grinch_common.items.artefacts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/items/artefacts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AbilityTooltipConfigReader", 
    "GrinchAimingVisualScriptEquipment", 
    "GrinchVisualScriptEquipment", 
    "_xml", 
    "absolute_import", 
    "artefacts", 
    "component_constants"
  ]
}

### grinch_common.items.artefacts.AbilityTooltipConfigReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TOOLTIP_CONFIG_SLOTS", 
    "initTooltipsInformation", 
    "readTooltipsConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### grinch_common.items.artefacts.AbilityTooltipConfigReader.initTooltipsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.items.artefacts.AbilityTooltipConfigReader"
}

**Additional Topics:** Resources and Configuration

### grinch_common.items.artefacts.AbilityTooltipConfigReader.readTooltipsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.items.artefacts.AbilityTooltipConfigReader"
}

**Additional Topics:** Resources and Configuration

### grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment", 
    "items.artefacts.AreaMarkerConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "grinch_common.items.artefacts.AbilityTooltipConfigReader"
  ]
}

**Additional Topics:** Aiming and Accuracy

### grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment"
}

**Additional Topics:** Aiming and Accuracy, Resources and Configuration

### grinch_common.items.artefacts.GrinchVisualScriptEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_readConfig", 
    "debuffDuration", 
    "duration", 
    "radius"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment", 
    "grinch_common.items.artefacts.AbilityTooltipConfigReader"
  ]
}

### grinch_common.items.artefacts.GrinchVisualScriptEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.items.artefacts.GrinchVisualScriptEquipment"
}

**Additional Topics:** Resources and Configuration

## Relationships

- grinch_common.items.artefacts - **IMPORTS** -> items.artefacts (Runtime module namespace reference)
- grinch_common.items.artefacts.GrinchVisualScriptEquipment - **INHERITS** -> items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchVisualScriptEquipment - **INHERITS** -> grinch_common.items.artefacts.AbilityTooltipConfigReader (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchVisualScriptEquipment - **DECLARES_METHOD** -> grinch_common.items.artefacts.GrinchVisualScriptEquipment._readConfig (Runtime class dictionary)
- grinch_common.items.artefacts.AbilityTooltipConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.items.artefacts.AbilityTooltipConfigReader - **DECLARES_METHOD** -> grinch_common.items.artefacts.AbilityTooltipConfigReader.readTooltipsConfig (Runtime class dictionary)
- grinch_common.items.artefacts.AbilityTooltipConfigReader - **DECLARES_METHOD** -> grinch_common.items.artefacts.AbilityTooltipConfigReader.initTooltipsInformation (Runtime class dictionary)
- grinch_common.items.artefacts - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- grinch_common.items.artefacts - **IMPORTS** -> items._xml (Runtime module namespace reference)
- grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment - **INHERITS** -> items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment - **INHERITS** -> items.artefacts.AreaMarkerConfigReader (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment - **INHERITS** -> items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment - **INHERITS** -> grinch_common.items.artefacts.AbilityTooltipConfigReader (Runtime class __bases__)
- grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment - **DECLARES_METHOD** -> grinch_common.items.artefacts.GrinchAimingVisualScriptEquipment._readConfig (Runtime class dictionary)