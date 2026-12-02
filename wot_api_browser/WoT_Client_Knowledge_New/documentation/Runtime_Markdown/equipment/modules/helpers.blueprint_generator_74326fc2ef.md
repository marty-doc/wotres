# helpers.blueprint_generator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.blueprint_generator
- **Objects:** 42
- **Updated:** 2026-12-02 11:18:13

## Objects

### helpers.blueprint_generator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/blueprint_generator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "BlueprintGenerator", 
    "ITEM_TYPES", 
    "Math", 
    "ModelsSetParams", 
    "ResMgr", 
    "_BLUEPRINT_BG_TEXTURE", 
    "_BLUEPRINT_DEFAULT_LAYOUT", 
    "_BLUEPRINT_LAYOUTS_PATH", 
    "_BLUEPRINT_TEXTURE_PATH", 
    "_BpLayout", 
    "_BpProjections", 
    "_logger", 
    "absolute_import", 
    "g_blueprintGenerator", 
    "logging", 
    "ma", 
    "makeCallbackWeak", 
    "namedtuple", 
    "parseIntCompactDescr", 
    "typing", 
    "vehicles"
  ]
}

### helpers.blueprint_generator.BlueprintGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BlueprintGenerator__getTexturePath", 
    "_BlueprintGenerator__getVehicleDescr", 
    "_BlueprintGenerator__loadVehicleCompound", 
    "_BlueprintGenerator__onResourcesLoaded", 
    "_BlueprintGenerator__readConfig", 
    "cancel", 
    "fini", 
    "generate", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__getTexturePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator"
}

**Additional Topics:** File System and Packages, Localization and Text, Graphics and Rendering

### helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__getVehicleDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator"
}

**Additional Topics:** Vehicles

### helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__loadVehicleCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator"
}

**Additional Topics:** Vehicles

### helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__onResourcesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator"
}

**Additional Topics:** Resources and Configuration

### helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator"
}

**Additional Topics:** Resources and Configuration

### helpers.blueprint_generator.BlueprintGenerator.cancel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator"
}

### helpers.blueprint_generator.BlueprintGenerator.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator"
}

### helpers.blueprint_generator.BlueprintGenerator.generate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator"
}

### helpers.blueprint_generator.BlueprintGenerator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator"
}

### helpers.blueprint_generator.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### helpers.blueprint_generator.ModelsSetParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ModelsSetParams(skin, state, attachments)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachments", 
    "skin", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### helpers.blueprint_generator.ModelsSetParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios

### helpers.blueprint_generator.ModelsSetParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ModelsSetParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios

### helpers.blueprint_generator.ModelsSetParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ModelsSetParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios

### helpers.blueprint_generator.ModelsSetParams.attachments

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios

### helpers.blueprint_generator.ModelsSetParams.skin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios

### helpers.blueprint_generator.ModelsSetParams.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios

### helpers.blueprint_generator._BLUEPRINT_BG_TEXTURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/maps/blueprint_bg.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Localization and Text, Graphics and Rendering

### helpers.blueprint_generator._BLUEPRINT_DEFAULT_LAYOUT

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "projections", 
      "type": "helpers.blueprint_generator.BpProjections"
    }, 
    {
      "name": "lodIdx", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "helpers.blueprint_generator.BpLayout"
}

### helpers.blueprint_generator._BLUEPRINT_LAYOUTS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/blueprint_layouts.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### helpers.blueprint_generator._BLUEPRINT_TEXTURE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

img://customTexture:blueprint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Localization and Text, Graphics and Rendering

### helpers.blueprint_generator._BpLayout

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BpLayout(projections, lodIdx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lodIdx", 
    "projections"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.blueprint_generator._BpLayout._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator._BpLayout"
}

### helpers.blueprint_generator._BpLayout._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BpLayout object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator._BpLayout"
}

### helpers.blueprint_generator._BpLayout._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BpLayout object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator._BpLayout"
}

### helpers.blueprint_generator._BpLayout.lodIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpLayout"
}

### helpers.blueprint_generator._BpLayout.projections

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpLayout"
}

### helpers.blueprint_generator._BpProjections

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BpProjections(front, left, top, isometric)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "front", 
    "isometric", 
    "left", 
    "top"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Statistics and Analytics

### helpers.blueprint_generator._BpProjections._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator._BpProjections"
}

### helpers.blueprint_generator._BpProjections._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BpProjections object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator._BpProjections"
}

### helpers.blueprint_generator._BpProjections._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BpProjections object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.blueprint_generator._BpProjections"
}

### helpers.blueprint_generator._BpProjections.front

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpProjections"
}

### helpers.blueprint_generator._BpProjections.isometric

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpProjections"
}

**Additional Topics:** Statistics and Analytics

### helpers.blueprint_generator._BpProjections.left

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpProjections"
}

### helpers.blueprint_generator._BpProjections.top

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpProjections"
}

### helpers.blueprint_generator._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### helpers.blueprint_generator.g_blueprintGenerator

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_BlueprintGenerator__pendingCompound", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_BlueprintGenerator__cachedCompound", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BlueprintGenerator__layouts", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BlueprintGenerator__inProgress", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "helpers.blueprint_generator.BlueprintGenerator"
}

### helpers.blueprint_generator.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### helpers.blueprint_generator.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.blueprint_generator.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- helpers.blueprint_generator - **EXPOSES_RUNTIME_INSTANCE** -> helpers.blueprint_generator.BlueprintGenerator (Instance found in module global namespace)
- helpers.blueprint_generator.ModelsSetParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.blueprint_generator.ModelsSetParams - **DECLARES_METHOD** -> helpers.blueprint_generator.ModelsSetParams._make (Runtime class dictionary)
- helpers.blueprint_generator.ModelsSetParams - **DECLARES_METHOD** -> helpers.blueprint_generator.ModelsSetParams._replace (Runtime class dictionary)
- helpers.blueprint_generator.ModelsSetParams - **DECLARES_PROPERTY** -> helpers.blueprint_generator.ModelsSetParams.state (Runtime property descriptor)
- helpers.blueprint_generator.ModelsSetParams - **DECLARES_METHOD** -> helpers.blueprint_generator.ModelsSetParams._asdict (Runtime class dictionary)
- helpers.blueprint_generator.ModelsSetParams - **DECLARES_PROPERTY** -> helpers.blueprint_generator.ModelsSetParams.skin (Runtime property descriptor)
- helpers.blueprint_generator.ModelsSetParams - **DECLARES_PROPERTY** -> helpers.blueprint_generator.ModelsSetParams.attachments (Runtime property descriptor)
- helpers.blueprint_generator._BpLayout - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.blueprint_generator._BpLayout - **DECLARES_METHOD** -> helpers.blueprint_generator._BpLayout._make (Runtime class dictionary)
- helpers.blueprint_generator._BpLayout - **DECLARES_METHOD** -> helpers.blueprint_generator._BpLayout._replace (Runtime class dictionary)
- helpers.blueprint_generator._BpLayout - **DECLARES_METHOD** -> helpers.blueprint_generator._BpLayout._asdict (Runtime class dictionary)
- helpers.blueprint_generator._BpLayout - **DECLARES_PROPERTY** -> helpers.blueprint_generator._BpLayout.lodIdx (Runtime property descriptor)
- helpers.blueprint_generator._BpLayout - **DECLARES_PROPERTY** -> helpers.blueprint_generator._BpLayout.projections (Runtime property descriptor)
- helpers.blueprint_generator - **IMPORTS** -> vehicle_systems.model_assembler (Runtime module namespace reference)
- helpers.blueprint_generator - **IMPORTS** -> Math (Runtime module namespace reference)
- helpers.blueprint_generator.BlueprintGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.blueprint_generator.BlueprintGenerator - **DECLARES_METHOD** -> helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__loadVehicleCompound (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator - **DECLARES_METHOD** -> helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__onResourcesLoaded (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator - **DECLARES_METHOD** -> helpers.blueprint_generator.BlueprintGenerator.fini (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator - **DECLARES_METHOD** -> helpers.blueprint_generator.BlueprintGenerator.cancel (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator - **DECLARES_METHOD** -> helpers.blueprint_generator.BlueprintGenerator.init (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator - **DECLARES_METHOD** -> helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__getVehicleDescr (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator - **DECLARES_METHOD** -> helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__readConfig (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator - **DECLARES_METHOD** -> helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__getTexturePath (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator - **DECLARES_METHOD** -> helpers.blueprint_generator.BlueprintGenerator.generate (Runtime class dictionary)
- helpers.blueprint_generator - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.blueprint_generator - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- helpers.blueprint_generator - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- helpers.blueprint_generator - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- helpers.blueprint_generator - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- helpers.blueprint_generator - **IMPORTS** -> typing (Runtime module namespace reference)
- helpers.blueprint_generator - **EXPOSES_RUNTIME_INSTANCE** -> helpers.blueprint_generator.BpLayout (Instance found in module global namespace)
- helpers.blueprint_generator - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- helpers.blueprint_generator._BpProjections - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.blueprint_generator._BpProjections - **DECLARES_METHOD** -> helpers.blueprint_generator._BpProjections._make (Runtime class dictionary)
- helpers.blueprint_generator._BpProjections - **DECLARES_METHOD** -> helpers.blueprint_generator._BpProjections._replace (Runtime class dictionary)
- helpers.blueprint_generator._BpProjections - **DECLARES_METHOD** -> helpers.blueprint_generator._BpProjections._asdict (Runtime class dictionary)
- helpers.blueprint_generator._BpProjections - **DECLARES_PROPERTY** -> helpers.blueprint_generator._BpProjections.front (Runtime property descriptor)
- helpers.blueprint_generator._BpProjections - **DECLARES_PROPERTY** -> helpers.blueprint_generator._BpProjections.isometric (Runtime property descriptor)
- helpers.blueprint_generator._BpProjections - **DECLARES_PROPERTY** -> helpers.blueprint_generator._BpProjections.top (Runtime property descriptor)
- helpers.blueprint_generator._BpProjections - **DECLARES_PROPERTY** -> helpers.blueprint_generator._BpProjections.left (Runtime property descriptor)