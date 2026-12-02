# dyn_components_groups

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/dyn_components_groups
- **Objects:** 29
- **Updated:** 2026-12-02 10:58:55

## Objects

### dyn_components_groups

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dyn_components_groups.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DynComponentsGroupsReader", 
    "DynComponentsGroupsRepo", 
    "IS_CELLAPP", 
    "IS_DEVELOPMENT", 
    "ObjParam", 
    "ResMgr", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_UnregisteredComponentConfig", 
    "absolute_import", 
    "cached_property", 
    "getargspec", 
    "groupComponent", 
    "importClass", 
    "partial"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.DynComponentsGroupsReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_createInitParams", 
    "_getParam", 
    "_readGroup", 
    "_readGroups", 
    "getGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.DynComponentsGroupsReader._createInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compCls, cfg, kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.DynComponentsGroupsReader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.DynComponentsGroupsReader._getParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (paramName, cfg, kwargs, defaults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.DynComponentsGroupsReader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.DynComponentsGroupsReader._readGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.DynComponentsGroupsReader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.DynComponentsGroupsReader._readGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.DynComponentsGroupsReader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.DynComponentsGroupsReader.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.DynComponentsGroupsReader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.DynComponentsGroupsRepo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CONFIG", 
    "_DOMAIN", 
    "_RELOAD", 
    "_reader", 
    "getGroup", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.DynComponentsGroupsRepo.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.DynComponentsGroupsRepo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.DynComponentsGroupsRepo.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.DynComponentsGroupsRepo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### dyn_components_groups.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.ObjParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Obj", 
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.ObjParam.Obj

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.ObjParam"
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.ObjParam._read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.ObjParam"
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### dyn_components_groups.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.ResMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### dyn_components_groups.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.ResMgr"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### dyn_components_groups.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.ResMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### dyn_components_groups.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.ResMgr"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, User Interface

### dyn_components_groups.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dyn_components_groups.ResMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### dyn_components_groups.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### dyn_components_groups.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups._UnregisteredComponentConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### dyn_components_groups.cached_property

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.getargspec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.groupComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**specs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.importClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (classPath, defaultMod)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### dyn_components_groups.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- dyn_components_groups.DynComponentsGroupsRepo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_components_groups.DynComponentsGroupsRepo - **DECLARES_METHOD** -> dyn_components_groups.DynComponentsGroupsRepo.init (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsRepo - **DECLARES_METHOD** -> dyn_components_groups.DynComponentsGroupsRepo.getGroup (Runtime class dictionary)
- dyn_components_groups.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_components_groups.cached_property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_components_groups.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_components_groups.ResMgr - **DECLARES_METHOD** -> dyn_components_groups.ResMgr.isInCache (Runtime class dictionary)
- dyn_components_groups.ResMgr - **DECLARES_METHOD** -> dyn_components_groups.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- dyn_components_groups.ResMgr - **DECLARES_METHOD** -> dyn_components_groups.ResMgr.openSection (Runtime class dictionary)
- dyn_components_groups.ResMgr - **DECLARES_METHOD** -> dyn_components_groups.ResMgr.purge (Runtime class dictionary)
- dyn_components_groups.ResMgr - **DECLARES_METHOD** -> dyn_components_groups.ResMgr.addToCache (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dyn_components_groups.DynComponentsGroupsReader - **DECLARES_METHOD** -> dyn_components_groups.DynComponentsGroupsReader._createInitParams (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsReader - **DECLARES_METHOD** -> dyn_components_groups.DynComponentsGroupsReader._readGroup (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsReader - **DECLARES_METHOD** -> dyn_components_groups.DynComponentsGroupsReader._readGroups (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsReader - **DECLARES_METHOD** -> dyn_components_groups.DynComponentsGroupsReader._getParam (Runtime class dictionary)
- dyn_components_groups.DynComponentsGroupsReader - **DECLARES_METHOD** -> dyn_components_groups.DynComponentsGroupsReader.getGroup (Runtime class dictionary)
- dyn_components_groups.ObjParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- dyn_components_groups.ObjParam - **DECLARES_METHOD** -> dyn_components_groups.ObjParam.Obj (Runtime class dictionary)
- dyn_components_groups.ObjParam - **DECLARES_METHOD** -> dyn_components_groups.ObjParam._read (Runtime class dictionary)
- dyn_components_groups.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- dyn_components_groups._UnregisteredComponentConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)