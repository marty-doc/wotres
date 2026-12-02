# armor_inspector_common.schemas

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/armor_inspector_common.schemas
- **Objects:** 7
- **Updated:** 2026-12-02 10:57:26

## Objects

### armor_inspector_common.schemas

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/armor_inspector_common/schemas.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ArmorInspectorConfigModel", 
    "GameParamsSchema", 
    "absolute_import", 
    "armorInspectorConfigSchema", 
    "fields"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### armor_inspector_common.schemas.ArmorInspectorConfigModel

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

### armor_inspector_common.schemas.ArmorInspectorConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "armor_inspector_common.schemas.ArmorInspectorConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model, Resources and Configuration

### armor_inspector_common.schemas.ArmorInspectorConfigModel.isDisabledForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "armor_inspector_common.schemas.ArmorInspectorConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model, Resources and Configuration

### armor_inspector_common.schemas.GameParamsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### armor_inspector_common.schemas.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "armor_inspector_common.schemas.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model

### armor_inspector_common.schemas.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "armor_inspector_common.schemas.GameParamsSchema"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

## Relationships

- armor_inspector_common.schemas.ArmorInspectorConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- armor_inspector_common.schemas.ArmorInspectorConfigModel - **DECLARES_METHOD** -> armor_inspector_common.schemas.ArmorInspectorConfigModel.isDisabledForVehicle (Runtime class dictionary)
- armor_inspector_common.schemas.ArmorInspectorConfigModel - **DECLARES_METHOD** -> armor_inspector_common.schemas.ArmorInspectorConfigModel._reprArgs (Runtime class dictionary)
- armor_inspector_common.schemas - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- armor_inspector_common.schemas.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- armor_inspector_common.schemas.GameParamsSchema - **DECLARES_METHOD** -> armor_inspector_common.schemas.GameParamsSchema.getModel (Runtime class dictionary)
- armor_inspector_common.schemas.GameParamsSchema - **DECLARES_PROPERTY** -> armor_inspector_common.schemas.GameParamsSchema.gpKey (Runtime property descriptor)