# gui.armor_flashlight.config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/gui.armor_flashlight.config
- **Objects:** 43
- **Updated:** 2026-12-02 11:03:51

## Objects

### gui.armor_flashlight.config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/armor_flashlight/config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "ArmorPiercingColorsSchemaModel", 
    "BattleReplay", 
    "ColorModel", 
    "ColorSchemaModel", 
    "ConfigModel", 
    "DefaultResolutionByPostProcessingModel", 
    "DistanceConfigModel", 
    "LOG_ERROR", 
    "PatternModel", 
    "ResMgr", 
    "ResolutionModel", 
    "ValidationError", 
    "_CONFIG_PATH", 
    "_DEFAULT_RESOLUTION_INDEX", 
    "_armorPiercingColorsSchema", 
    "_colorSchemaSchema", 
    "_config", 
    "_configSchema", 
    "_defaultResolutionByPostProcessingSchema", 
    "_distanceConfigSchema", 
    "_patternSchema", 
    "_resolutionSchema", 
    "_validateColorSchemasNames", 
    "_validateMaxResolutionNames", 
    "_validatePatternsNames", 
    "_validateResolutionNames", 
    "_validateUniqueNames", 
    "colorSchema", 
    "fields", 
    "getConfig", 
    "isFeatureEnabled", 
    "models", 
    "schemas", 
    "section2dict", 
    "serverConfigSchema", 
    "typing", 
    "validate"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_reprArgs", 
    "greatPierced", 
    "littlePierced", 
    "notPierced", 
    "toFloats"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Penetration and Ricochets

### gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Penetration and Ricochets

### gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel.toFloats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Penetration and Ricochets

### gui.armor_flashlight.config.ColorModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ColorModel__blue", 
    "_ColorModel__green", 
    "_ColorModel__red", 
    "_reprArgs", 
    "alpha", 
    "blue", 
    "code", 
    "green", 
    "red", 
    "toFloats"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ColorModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ColorModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ColorModel.blue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.config.ColorModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ColorModel.green

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.config.ColorModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ColorModel.red

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.config.ColorModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ColorModel.toFloats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ColorModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ColorSchemaModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_reprArgs", 
    "colorBlindness", 
    "name", 
    "normal"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ColorSchemaModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ColorSchemaModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_getDefaultResolutionByPostProcessing", 
    "_getResolutionIndexByName", 
    "_reprArgs", 
    "aimingCircleAdjustment", 
    "alphaByDist", 
    "appearanceDurationByDist", 
    "borderSmoothness", 
    "colorSchemas", 
    "defaultResolutionByPostProcessing", 
    "fadeoffFactorWhenNotAimed", 
    "getDistanceConfigTupleList", 
    "getPatternByIndex", 
    "getResolutionDownscaleByIndex", 
    "getResolutionIndexByPostProcessing", 
    "getSchemaColorFloatsByIndex", 
    "maxSizePercentOfWindow", 
    "noiseIntensityMultiplier", 
    "patterns", 
    "radiusByDist", 
    "resolutions", 
    "smoothnessInAimingCircleAdjustment", 
    "textureTilingFactor"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ConfigModel._getDefaultResolutionByPostProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProcessingLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ConfigModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.armor_flashlight.config.ConfigModel._getResolutionIndexByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ConfigModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ConfigModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ConfigModel.getDistanceConfigTupleList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ConfigModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ConfigModel.getPatternByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ConfigModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ConfigModel.getResolutionDownscaleByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ConfigModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ConfigModel.getResolutionIndexByPostProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProcessingLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ConfigModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.armor_flashlight.config.ConfigModel.getSchemaColorFloatsByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ConfigModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "maxResolutionName", 
    "postProcessingLevel"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.armor_flashlight.config.DistanceConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_reprArgs", 
    "distance", 
    "getTuple", 
    "sortedByDist", 
    "value"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.DistanceConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.DistanceConfigModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.DistanceConfigModel.getTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.DistanceConfigModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.DistanceConfigModel.sortedByDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.DistanceConfigModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.PatternModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "name", 
    "texturePath"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.PatternModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.PatternModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ResolutionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "downscale", 
    "name"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ResolutionModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.config.ResolutionModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.ValidationError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.armor_flashlight.config._CONFIG_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/armor_flashlight_config.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.armor_flashlight.config._DEFAULT_RESOLUTION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config._config

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config._validateColorSchemasNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.armor_flashlight.config._validateMaxResolutionNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.armor_flashlight.config._validatePatternsNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.armor_flashlight.config._validateResolutionNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.armor_flashlight.config._validateUniqueNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items, itemType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.armor_flashlight.config.getConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

### gui.armor_flashlight.config.isFeatureEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration

## Relationships

- gui.armor_flashlight.config.DistanceConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.DistanceConfigModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.DistanceConfigModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.DistanceConfigModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.DistanceConfigModel.getTuple (Runtime class dictionary)
- gui.armor_flashlight.config.DistanceConfigModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.DistanceConfigModel.sortedByDist (Runtime class dictionary)
- gui.armor_flashlight.config.ValidationError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.armor_flashlight.config - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- gui.armor_flashlight.config - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.DefaultResolutionByPostProcessingModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.ColorSchemaModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.ColorSchemaModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ColorSchemaModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ArmorPiercingColorsSchemaModel.toFloats (Runtime class dictionary)
- gui.armor_flashlight.config - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- gui.armor_flashlight.config - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)
- gui.armor_flashlight.config.ColorModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.ColorModel - **DECLARES_PROPERTY** -> gui.armor_flashlight.config.ColorModel.blue (Runtime property descriptor)
- gui.armor_flashlight.config.ColorModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ColorModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.ColorModel - **DECLARES_PROPERTY** -> gui.armor_flashlight.config.ColorModel.green (Runtime property descriptor)
- gui.armor_flashlight.config.ColorModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ColorModel.toFloats (Runtime class dictionary)
- gui.armor_flashlight.config.ColorModel - **DECLARES_PROPERTY** -> gui.armor_flashlight.config.ColorModel.red (Runtime property descriptor)
- gui.armor_flashlight.config.PatternModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.PatternModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.PatternModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- gui.armor_flashlight.config.ResolutionModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.ResolutionModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ResolutionModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.armor_flashlight.config.ConfigModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ConfigModel.getSchemaColorFloatsByIndex (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ConfigModel._getResolutionIndexByName (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ConfigModel._reprArgs (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ConfigModel.getDistanceConfigTupleList (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ConfigModel._getDefaultResolutionByPostProcessing (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ConfigModel.getResolutionDownscaleByIndex (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ConfigModel.getPatternByIndex (Runtime class dictionary)
- gui.armor_flashlight.config.ConfigModel - **DECLARES_METHOD** -> gui.armor_flashlight.config.ConfigModel.getResolutionIndexByPostProcessing (Runtime class dictionary)
- gui.armor_flashlight.config - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.armor_flashlight.config - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.armor_flashlight.config - **IMPORTS** -> section2dict (Runtime module namespace reference)