# nation_change.NationChangeSettings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/nation_change.NationChangeSettings
- **Objects:** 17
- **Updated:** 2026-12-02 11:22:05

## Objects

### nation_change.NationChangeSettings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/nation_change/NationChangeSettings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Dict", 
    "Iterable", 
    "List", 
    "NationChangeSettings", 
    "NationGroup", 
    "ResMgr", 
    "_xml", 
    "absolute_import", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings.Dict"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings.Iterable"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings.List"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.NationChangeSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_NationChangeSettings__readSettings", 
    "findVehicleGroup", 
    "getGroupById", 
    "iterGroups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.NationChangeSettings._NationChangeSettings__readSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings.NationChangeSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.NationChangeSettings.findVehicleGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings.NationChangeSettings"
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### nation_change.NationChangeSettings.NationChangeSettings.getGroupById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings.NationChangeSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.NationChangeSettings.iterGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings.NationChangeSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.NationGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ID", 
    "tankList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings.ResMgr"
}

**Additional Topics:** XML and Game Configuration

### nation_change.NationChangeSettings.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings.ResMgr"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### nation_change.NationChangeSettings.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

## Relationships

- nation_change.NationChangeSettings.NationChangeSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- nation_change.NationChangeSettings.NationChangeSettings - **DECLARES_METHOD** -> nation_change.NationChangeSettings.NationChangeSettings.findVehicleGroup (Runtime class dictionary)
- nation_change.NationChangeSettings.NationChangeSettings - **DECLARES_METHOD** -> nation_change.NationChangeSettings.NationChangeSettings.getGroupById (Runtime class dictionary)
- nation_change.NationChangeSettings.NationChangeSettings - **DECLARES_METHOD** -> nation_change.NationChangeSettings.NationChangeSettings._NationChangeSettings__readSettings (Runtime class dictionary)
- nation_change.NationChangeSettings.NationChangeSettings - **DECLARES_METHOD** -> nation_change.NationChangeSettings.NationChangeSettings.iterGroups (Runtime class dictionary)
- nation_change.NationChangeSettings.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- nation_change.NationChangeSettings.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- nation_change.NationChangeSettings.List - **DECLARES_METHOD** -> nation_change.NationChangeSettings.List._gorg (Runtime class dictionary)
- nation_change.NationChangeSettings - **IMPORTS** -> items._xml (Runtime module namespace reference)
- nation_change.NationChangeSettings.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- nation_change.NationChangeSettings.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- nation_change.NationChangeSettings.Dict - **DECLARES_METHOD** -> nation_change.NationChangeSettings.Dict._gorg (Runtime class dictionary)
- nation_change.NationChangeSettings.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- nation_change.NationChangeSettings.ResMgr - **DECLARES_METHOD** -> nation_change.NationChangeSettings.ResMgr.purge (Runtime class dictionary)
- nation_change.NationChangeSettings.ResMgr - **DECLARES_METHOD** -> nation_change.NationChangeSettings.ResMgr.openSection (Runtime class dictionary)
- nation_change.NationChangeSettings.NationGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- nation_change.NationChangeSettings.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- nation_change.NationChangeSettings.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- nation_change.NationChangeSettings.Iterable - **DECLARES_METHOD** -> nation_change.NationChangeSettings.Iterable._gorg (Runtime class dictionary)