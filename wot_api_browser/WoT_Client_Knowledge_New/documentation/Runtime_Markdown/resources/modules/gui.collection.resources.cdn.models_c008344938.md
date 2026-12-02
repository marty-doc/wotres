# gui.collection.resources.cdn.models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/gui.collection.resources.cdn.models
- **Objects:** 23
- **Updated:** 2026-12-02 11:04:54

## Objects

### gui.collection.resources.cdn.models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/collection/resources/cdn/models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CdnCacheParamsModel", 
    "ConfigModel", 
    "Enum", 
    "Group", 
    "ImageModel", 
    "Model", 
    "Sub", 
    "generateKey", 
    "makeImageID", 
    "normalizeGfImagePath", 
    "typing", 
    "unique"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.CdnCacheParamsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "configUrl", 
    "isReady", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.CdnCacheParamsModel.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.models.CdnCacheParamsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.CdnCacheParamsModel.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.models.CdnCacheParamsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.ConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "images"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.collection.resources.cdn.models.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.models.Enum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.models.Enum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.Group

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BG", 
    "ITEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.Group._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.models.Group"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.ImageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ImageModel__id", 
    "_ImageModel__imageCacheKey", 
    "getGFPath", 
    "group", 
    "id", 
    "isDownloaded", 
    "name", 
    "sub", 
    "url"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.ImageModel.getGFPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.models.ImageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, User Interface

### gui.collection.resources.cdn.models.ImageModel.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.models.ImageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.ImageModel.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.models.ImageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.Model

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.Model._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.models.Model"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.Model.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.models.Model"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.Sub

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BP_10", 
    "BP_11", 
    "BP_12", 
    "ICON", 
    "LARGE", 
    "LARGEST", 
    "MEDIUM", 
    "RECEIVED", 
    "SMALL", 
    "SMALLEST", 
    "UNRECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.Sub._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.models.Sub"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.generateKey

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.makeImageID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (group, sub, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.models.normalizeGfImagePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imgPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, User Interface

### gui.collection.resources.cdn.models.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.collection.resources.cdn.models.Group - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.collection.resources.cdn.models.Group - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.collection.resources.cdn.models.Group - **DECLARES_METHOD** -> gui.collection.resources.cdn.models.Group._member_type_ (Runtime class dictionary)
- gui.collection.resources.cdn.models.Sub - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.collection.resources.cdn.models.Sub - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.collection.resources.cdn.models.Sub - **DECLARES_METHOD** -> gui.collection.resources.cdn.models.Sub._member_type_ (Runtime class dictionary)
- gui.collection.resources.cdn.models.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.models.Enum - **DECLARES_METHOD** -> gui.collection.resources.cdn.models.Enum._member_type_ (Runtime class dictionary)
- gui.collection.resources.cdn.models.Enum - **DECLARES_METHOD** -> gui.collection.resources.cdn.models.Enum._convert (Runtime class dictionary)
- gui.collection.resources.cdn.models.ConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.collection.resources.cdn.models - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.collection.resources.cdn.models.Model - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.models.Model - **DECLARES_METHOD** -> gui.collection.resources.cdn.models.Model._reprArgs (Runtime class dictionary)
- gui.collection.resources.cdn.models.Model - **DECLARES_METHOD** -> gui.collection.resources.cdn.models.Model.toDict (Runtime class dictionary)
- gui.collection.resources.cdn.models.ImageModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.collection.resources.cdn.models.ImageModel - **DECLARES_METHOD** -> gui.collection.resources.cdn.models.ImageModel.isDownloaded (Runtime class dictionary)
- gui.collection.resources.cdn.models.ImageModel - **DECLARES_METHOD** -> gui.collection.resources.cdn.models.ImageModel.getGFPath (Runtime class dictionary)
- gui.collection.resources.cdn.models.ImageModel - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.models.ImageModel.id (Runtime property descriptor)
- gui.collection.resources.cdn.models.CdnCacheParamsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.models.CdnCacheParamsModel - **DECLARES_METHOD** -> gui.collection.resources.cdn.models.CdnCacheParamsModel.reset (Runtime class dictionary)
- gui.collection.resources.cdn.models.CdnCacheParamsModel - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.models.CdnCacheParamsModel.isReady (Runtime property descriptor)