# vehicle_filters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicle_filters
- **Objects:** 49
- **Updated:** 2026-12-02 11:23:18

## Objects

### vehicle_filters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/vehicle_filters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BaseBooleanModel", 
    "BaseIncludeExcludeModel", 
    "BaseModel", 
    "BaseValueInIncludeExcludeModel", 
    "BaseValuesInIncludeExcludeModel", 
    "BooleanSchema", 
    "BurstModel", 
    "FILTERS_PATH", 
    "FilterModel", 
    "FilterValuesModel", 
    "GunTagsModel", 
    "IncludeExcludeSchema", 
    "LOG_ERROR", 
    "LevelModel", 
    "List", 
    "Optional", 
    "ResMgr", 
    "TagsModel", 
    "Type", 
    "Union", 
    "VehClassesModel", 
    "VehNamesModel", 
    "VehicleFiltersModel", 
    "_g_filters", 
    "absolute_import", 
    "checkIncludeExcludeValue", 
    "exceptions", 
    "fields", 
    "filterSchema", 
    "filterValuesSchema", 
    "getVehicleFilters", 
    "init", 
    "models", 
    "schemas", 
    "section2dict", 
    "typing", 
    "validate", 
    "vehicleFiltersSchema"
  ]
}

**Additional Topics:** Vehicles

### vehicle_filters.BaseBooleanModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isValue", 
    "value"
  ], 
  "bases": [
    "vehicle_filters.BaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.BaseBooleanModel._isValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.BaseBooleanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.BaseIncludeExcludeModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "exclude", 
    "include"
  ], 
  "bases": [
    "vehicle_filters.BaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.BaseModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.BaseModel.isVehicleMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.BaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.BaseValueInIncludeExcludeModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isValueIn"
  ], 
  "bases": [
    "vehicle_filters.BaseIncludeExcludeModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.BaseValueInIncludeExcludeModel._isValueIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.BaseValueInIncludeExcludeModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.BaseValuesInIncludeExcludeModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isValuesIn"
  ], 
  "bases": [
    "vehicle_filters.BaseIncludeExcludeModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.BaseValuesInIncludeExcludeModel._isValuesIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.BaseValuesInIncludeExcludeModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.BooleanSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Vehicles

### vehicle_filters.BurstModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseBooleanModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.BurstModel.isVehicleMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.BurstModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.FILTERS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/vehicle_filters.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Vehicles

### vehicle_filters.FilterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isVehicleMatch", 
    "name", 
    "values"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.FilterModel.isVehicleMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.FilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.FilterValuesModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "burst", 
    "gunTags", 
    "isVehicleMatch", 
    "level", 
    "tags", 
    "vehClasses", 
    "vehNames"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.FilterValuesModel.isVehicleMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.FilterValuesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.GunTagsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseValuesInIncludeExcludeModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.GunTagsModel.isVehicleMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.GunTagsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.IncludeExcludeSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Vehicles

### vehicle_filters.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_filters.LevelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseValueInIncludeExcludeModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.LevelModel.isVehicleMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.LevelModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.List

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

**Additional Topics:** Vehicles

### vehicle_filters.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.List"
}

**Additional Topics:** Vehicles

### vehicle_filters.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_filters.ResMgr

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

**Additional Topics:** Resources and Configuration, Vehicles

### vehicle_filters.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.ResMgr"
}

**Additional Topics:** Resources and Configuration, Vehicles

### vehicle_filters.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.ResMgr"
}

**Additional Topics:** File System and Packages, Resources and Configuration, Vehicles

### vehicle_filters.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.ResMgr"
}

**Additional Topics:** Resources and Configuration, Vehicles

### vehicle_filters.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.ResMgr"
}

**Additional Topics:** Resources and Configuration, File System and Packages, Vehicles, XML and Game Configuration

### vehicle_filters.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.ResMgr"
}

**Additional Topics:** Resources and Configuration, Vehicles

### vehicle_filters.TagsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseValuesInIncludeExcludeModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.TagsModel.isVehicleMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.TagsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

**Additional Topics:** Vehicles

### vehicle_filters.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.Type"
}

**Additional Topics:** Vehicles

### vehicle_filters.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_filters.VehClassesModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseValueInIncludeExcludeModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.VehClassesModel.isVehicleMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.VehClassesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.VehNamesModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isVehicleMatch"
  ], 
  "bases": [
    "vehicle_filters.BaseValueInIncludeExcludeModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.VehNamesModel.isVehicleMatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.VehNamesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.VehicleFiltersModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_filterByNames", 
    "filters", 
    "getFilter", 
    "getFilterNames", 
    "isVehicleMatchByFilter"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.VehicleFiltersModel.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.VehicleFiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.VehicleFiltersModel.getFilterNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.VehicleFiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.VehicleFiltersModel.isVehicleMatchByFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName, vehDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_filters.VehicleFiltersModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_filters.checkIncludeExcludeValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_filters.getVehicleFilters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_filters.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- vehicle_filters.VehNamesModel - **INHERITS** -> vehicle_filters.BaseValueInIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.VehNamesModel - **DECLARES_METHOD** -> vehicle_filters.VehNamesModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- vehicle_filters.IncludeExcludeSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- vehicle_filters - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_filters.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- vehicle_filters.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- vehicle_filters.List - **DECLARES_METHOD** -> vehicle_filters.List._gorg (Runtime class dictionary)
- vehicle_filters.TagsModel - **INHERITS** -> vehicle_filters.BaseValuesInIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.TagsModel - **DECLARES_METHOD** -> vehicle_filters.TagsModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.BaseBooleanModel - **INHERITS** -> vehicle_filters.BaseModel (Runtime class __bases__)
- vehicle_filters.BaseBooleanModel - **DECLARES_METHOD** -> vehicle_filters.BaseBooleanModel._isValue (Runtime class dictionary)
- vehicle_filters.FilterModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- vehicle_filters.FilterModel - **DECLARES_METHOD** -> vehicle_filters.FilterModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.BaseValueInIncludeExcludeModel - **INHERITS** -> vehicle_filters.BaseIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.BaseValueInIncludeExcludeModel - **DECLARES_METHOD** -> vehicle_filters.BaseValueInIncludeExcludeModel._isValueIn (Runtime class dictionary)
- vehicle_filters - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- vehicle_filters.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- vehicle_filters.Type - **DECLARES_METHOD** -> vehicle_filters.Type._gorg (Runtime class dictionary)
- vehicle_filters - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)
- vehicle_filters.BooleanSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- vehicle_filters.VehClassesModel - **INHERITS** -> vehicle_filters.BaseValueInIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.VehClassesModel - **DECLARES_METHOD** -> vehicle_filters.VehClassesModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.GunTagsModel - **INHERITS** -> vehicle_filters.BaseValuesInIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.GunTagsModel - **DECLARES_METHOD** -> vehicle_filters.GunTagsModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- vehicle_filters.BurstModel - **INHERITS** -> vehicle_filters.BaseBooleanModel (Runtime class __bases__)
- vehicle_filters.BurstModel - **DECLARES_METHOD** -> vehicle_filters.BurstModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.LevelModel - **INHERITS** -> vehicle_filters.BaseValueInIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.LevelModel - **DECLARES_METHOD** -> vehicle_filters.LevelModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_filters.ResMgr - **DECLARES_METHOD** -> vehicle_filters.ResMgr.isInCache (Runtime class dictionary)
- vehicle_filters.ResMgr - **DECLARES_METHOD** -> vehicle_filters.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- vehicle_filters.ResMgr - **DECLARES_METHOD** -> vehicle_filters.ResMgr.openSection (Runtime class dictionary)
- vehicle_filters.ResMgr - **DECLARES_METHOD** -> vehicle_filters.ResMgr.purge (Runtime class dictionary)
- vehicle_filters.ResMgr - **DECLARES_METHOD** -> vehicle_filters.ResMgr.addToCache (Runtime class dictionary)
- vehicle_filters.BaseIncludeExcludeModel - **INHERITS** -> vehicle_filters.BaseModel (Runtime class __bases__)
- vehicle_filters.VehicleFiltersModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- vehicle_filters.VehicleFiltersModel - **DECLARES_METHOD** -> vehicle_filters.VehicleFiltersModel.getFilterNames (Runtime class dictionary)
- vehicle_filters.VehicleFiltersModel - **DECLARES_METHOD** -> vehicle_filters.VehicleFiltersModel.getFilter (Runtime class dictionary)
- vehicle_filters.VehicleFiltersModel - **DECLARES_METHOD** -> vehicle_filters.VehicleFiltersModel.isVehicleMatchByFilter (Runtime class dictionary)
- vehicle_filters.FilterValuesModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- vehicle_filters.FilterValuesModel - **DECLARES_METHOD** -> vehicle_filters.FilterValuesModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters.BaseModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- vehicle_filters.BaseModel - **DECLARES_METHOD** -> vehicle_filters.BaseModel.isVehicleMatch (Runtime class dictionary)
- vehicle_filters - **IMPORTS** -> dict2model.exceptions (Runtime module namespace reference)
- vehicle_filters - **IMPORTS** -> section2dict (Runtime module namespace reference)
- vehicle_filters.BaseValuesInIncludeExcludeModel - **INHERITS** -> vehicle_filters.BaseIncludeExcludeModel (Runtime class __bases__)
- vehicle_filters.BaseValuesInIncludeExcludeModel - **DECLARES_METHOD** -> vehicle_filters.BaseValuesInIncludeExcludeModel._isValuesIn (Runtime class dictionary)