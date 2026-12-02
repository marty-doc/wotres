# gui.collection.resources.cdn.config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/gui.collection.resources.cdn.config
- **Objects:** 11
- **Updated:** 2026-12-02 11:04:54

## Objects

### gui.collection.resources.cdn.config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/collection/resources/cdn/config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ConfigModel", 
    "Group", 
    "ImageModel", 
    "Sub", 
    "configSchema", 
    "createConfigModel", 
    "fields", 
    "imageSchema", 
    "schemas", 
    "typing", 
    "validate"
  ]
}

### gui.collection.resources.cdn.config.ConfigModel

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

### gui.collection.resources.cdn.config.Group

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

### gui.collection.resources.cdn.config.Group._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.config.Group"
}

### gui.collection.resources.cdn.config.ImageModel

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

### gui.collection.resources.cdn.config.ImageModel.getGFPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.config.ImageModel"
}

### gui.collection.resources.cdn.config.ImageModel.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.config.ImageModel"
}

### gui.collection.resources.cdn.config.ImageModel.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.config.ImageModel"
}

### gui.collection.resources.cdn.config.Sub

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

### gui.collection.resources.cdn.config.Sub._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.config.Sub"
}

### gui.collection.resources.cdn.config.createConfigModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.collection.resources.cdn.config.Group - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.collection.resources.cdn.config.Group - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.collection.resources.cdn.config.Group - **DECLARES_METHOD** -> gui.collection.resources.cdn.config.Group._member_type_ (Runtime class dictionary)
- gui.collection.resources.cdn.config.Sub - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.collection.resources.cdn.config.Sub - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.collection.resources.cdn.config.Sub - **DECLARES_METHOD** -> gui.collection.resources.cdn.config.Sub._member_type_ (Runtime class dictionary)
- gui.collection.resources.cdn.config - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- gui.collection.resources.cdn.config.ConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.collection.resources.cdn.config - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.collection.resources.cdn.config - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- gui.collection.resources.cdn.config.ImageModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.collection.resources.cdn.config.ImageModel - **DECLARES_METHOD** -> gui.collection.resources.cdn.config.ImageModel.isDownloaded (Runtime class dictionary)
- gui.collection.resources.cdn.config.ImageModel - **DECLARES_METHOD** -> gui.collection.resources.cdn.config.ImageModel.getGFPath (Runtime class dictionary)
- gui.collection.resources.cdn.config.ImageModel - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.config.ImageModel.id (Runtime property descriptor)
- gui.collection.resources.cdn.config - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)