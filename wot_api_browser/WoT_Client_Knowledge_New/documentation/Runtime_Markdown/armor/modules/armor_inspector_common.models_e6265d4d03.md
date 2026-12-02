# armor_inspector_common.models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/armor_inspector_common.models
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:26

## Objects

### armor_inspector_common.models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/armor_inspector_common/models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ArmorInspectorConfigModel", 
    "absolute_import", 
    "models", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model

### armor_inspector_common.models.ArmorInspectorConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_reprArgs", 
    "disabledVehicle", 
    "enabled", 
    "isDisabledForVehicle", 
    "linkButtonURL"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model, Resources and Configuration

### armor_inspector_common.models.ArmorInspectorConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "armor_inspector_common.models.ArmorInspectorConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model, Resources and Configuration

### armor_inspector_common.models.ArmorInspectorConfigModel.isDisabledForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "armor_inspector_common.models.ArmorInspectorConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model, Resources and Configuration

## Relationships

- armor_inspector_common.models - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- armor_inspector_common.models - **IMPORTS** -> typing (Runtime module namespace reference)
- armor_inspector_common.models.ArmorInspectorConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- armor_inspector_common.models.ArmorInspectorConfigModel - **DECLARES_METHOD** -> armor_inspector_common.models.ArmorInspectorConfigModel.isDisabledForVehicle (Runtime class dictionary)
- armor_inspector_common.models.ArmorInspectorConfigModel - **DECLARES_METHOD** -> armor_inspector_common.models.ArmorInspectorConfigModel._reprArgs (Runtime class dictionary)