# items.artefacts_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.artefacts_helpers
- **Objects:** 47
- **Updated:** 2026-12-02 11:20:04

## Objects

### items.artefacts_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/artefacts_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ComponentFilter", 
    "Dict", 
    "ITEM_TYPES", 
    "ITEM_TYPE_NAMES", 
    "List", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "Optional", 
    "Set", 
    "SubFilter", 
    "TYPE_CHECKING", 
    "Tuple", 
    "VehicleFilter", 
    "_ArtefactFilter", 
    "_readAggregateKPI", 
    "_readKpiValue", 
    "_readTags", 
    "_vehicleFilterItemTypes", 
    "_xml", 
    "absolute_import", 
    "nations", 
    "readKpi", 
    "viewitems"
  ]
}

### items.artefacts_helpers.ComponentFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_readComponentFilterInfo", 
    "filterTags", 
    "isItemCompatible", 
    "maxLevel", 
    "minLevel", 
    "readComponentFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.artefacts_helpers.ComponentFilter._readComponentFilterInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx, section, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.ComponentFilter"
}

**Additional Topics:** Entities and Components, User Interface

### items.artefacts_helpers.ComponentFilter.filterTags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts_helpers.ComponentFilter"
}

**Additional Topics:** Entities and Components, User Interface

### items.artefacts_helpers.ComponentFilter.isItemCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.ComponentFilter"
}

**Additional Topics:** Entities and Components, User Interface

### items.artefacts_helpers.ComponentFilter.maxLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts_helpers.ComponentFilter"
}

**Additional Topics:** Entities and Components, User Interface

### items.artefacts_helpers.ComponentFilter.minLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts_helpers.ComponentFilter"
}

**Additional Topics:** Entities and Components, User Interface

### items.artefacts_helpers.ComponentFilter.readComponentFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx, section, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.ComponentFilter"
}

**Additional Topics:** Entities and Components, User Interface

### items.artefacts_helpers.Dict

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

### items.artefacts_helpers.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.Dict"
}

### items.artefacts_helpers.ITEM_TYPES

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

### items.artefacts_helpers.List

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

### items.artefacts_helpers.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.List"
}

### items.artefacts_helpers.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.artefacts_helpers.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.artefacts_helpers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.artefacts_helpers.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### items.artefacts_helpers.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.Set"
}

### items.artefacts_helpers.SubFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_readSubFilterInfo", 
    "isComponentsCompatible", 
    "isVehTypeCompatible", 
    "nationIDs", 
    "readSubFilter", 
    "vehTypeFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts_helpers.SubFilter._readSubFilterInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, filterSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.SubFilter"
}

### items.artefacts_helpers.SubFilter.isComponentsCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.SubFilter"
}

**Additional Topics:** Entities and Components, User Interface

### items.artefacts_helpers.SubFilter.isVehTypeCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.SubFilter"
}

### items.artefacts_helpers.SubFilter.nationIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts_helpers.SubFilter"
}

### items.artefacts_helpers.SubFilter.readSubFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, filterSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.SubFilter"
}

### items.artefacts_helpers.SubFilter.vehTypeFilter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts_helpers.SubFilter"
}

### items.artefacts_helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.artefacts_helpers.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.artefacts_helpers.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.Tuple"
}

### items.artefacts_helpers.VehicleFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_checkCompatibility", 
    "_getSubFilters", 
    "_getSubFiltersForVehType", 
    "_readVehicleFilterInfo", 
    "checkCompatibility", 
    "checkCompatibilityWithComponents", 
    "checkCompatibilityWithVehType", 
    "compatibleNations", 
    "getLevelRange", 
    "readVehicleFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.artefacts_helpers.VehicleFilter._checkCompatibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.VehicleFilter"
}

**Additional Topics:** Vehicles

### items.artefacts_helpers.VehicleFilter._getSubFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filters, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.VehicleFilter"
}

**Additional Topics:** Vehicles

### items.artefacts_helpers.VehicleFilter._getSubFiltersForVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.VehicleFilter"
}

**Additional Topics:** Vehicles

### items.artefacts_helpers.VehicleFilter._readVehicleFilterInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.VehicleFilter"
}

**Additional Topics:** Vehicles

### items.artefacts_helpers.VehicleFilter.checkCompatibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.VehicleFilter"
}

**Additional Topics:** Vehicles

### items.artefacts_helpers.VehicleFilter.checkCompatibilityWithComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.VehicleFilter"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### items.artefacts_helpers.VehicleFilter.checkCompatibilityWithVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.VehicleFilter"
}

**Additional Topics:** Vehicles

### items.artefacts_helpers.VehicleFilter.compatibleNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.VehicleFilter"
}

**Additional Topics:** Vehicles

### items.artefacts_helpers.VehicleFilter.getLevelRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.VehicleFilter"
}

**Additional Topics:** Vehicles

### items.artefacts_helpers.VehicleFilter.readVehicleFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers.VehicleFilter"
}

**Additional Topics:** Vehicles

### items.artefacts_helpers._ArtefactFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "inActive", 
    "inInstalled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts_helpers._ArtefactFilter.inActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers._ArtefactFilter"
}

### items.artefacts_helpers._ArtefactFilter.inInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.artefacts_helpers._ArtefactFilter"
}

### items.artefacts_helpers._readAggregateKPI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, kpiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.artefacts_helpers._readKpiValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, kpiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.artefacts_helpers._readTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.artefacts_helpers.readKpi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.artefacts_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- items.artefacts_helpers.VehicleFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts_helpers.VehicleFilter - **DECLARES_METHOD** -> items.artefacts_helpers.VehicleFilter._getSubFiltersForVehType (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter - **DECLARES_METHOD** -> items.artefacts_helpers.VehicleFilter._readVehicleFilterInfo (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter - **DECLARES_METHOD** -> items.artefacts_helpers.VehicleFilter.getLevelRange (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter - **DECLARES_METHOD** -> items.artefacts_helpers.VehicleFilter.compatibleNations (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter - **DECLARES_METHOD** -> items.artefacts_helpers.VehicleFilter._getSubFilters (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter - **DECLARES_METHOD** -> items.artefacts_helpers.VehicleFilter._checkCompatibility (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter - **DECLARES_METHOD** -> items.artefacts_helpers.VehicleFilter.checkCompatibilityWithVehType (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter - **DECLARES_METHOD** -> items.artefacts_helpers.VehicleFilter.checkCompatibility (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter - **DECLARES_METHOD** -> items.artefacts_helpers.VehicleFilter.readVehicleFilter (Runtime class dictionary)
- items.artefacts_helpers.VehicleFilter - **DECLARES_METHOD** -> items.artefacts_helpers.VehicleFilter.checkCompatibilityWithComponents (Runtime class dictionary)
- items.artefacts_helpers.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- items.artefacts_helpers.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- items.artefacts_helpers.List - **DECLARES_METHOD** -> items.artefacts_helpers.List._gorg (Runtime class dictionary)
- items.artefacts_helpers.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.artefacts_helpers.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.artefacts_helpers.Dict - **DECLARES_METHOD** -> items.artefacts_helpers.Dict._gorg (Runtime class dictionary)
- items.artefacts_helpers - **IMPORTS** -> nations (Runtime module namespace reference)
- items.artefacts_helpers.ComponentFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts_helpers.ComponentFilter - **DECLARES_METHOD** -> items.artefacts_helpers.ComponentFilter.isItemCompatible (Runtime class dictionary)
- items.artefacts_helpers.ComponentFilter - **DECLARES_METHOD** -> items.artefacts_helpers.ComponentFilter.readComponentFilter (Runtime class dictionary)
- items.artefacts_helpers.ComponentFilter - **DECLARES_PROPERTY** -> items.artefacts_helpers.ComponentFilter.minLevel (Runtime property descriptor)
- items.artefacts_helpers.ComponentFilter - **DECLARES_PROPERTY** -> items.artefacts_helpers.ComponentFilter.filterTags (Runtime property descriptor)
- items.artefacts_helpers.ComponentFilter - **DECLARES_METHOD** -> items.artefacts_helpers.ComponentFilter._readComponentFilterInfo (Runtime class dictionary)
- items.artefacts_helpers.ComponentFilter - **DECLARES_PROPERTY** -> items.artefacts_helpers.ComponentFilter.maxLevel (Runtime property descriptor)
- items.artefacts_helpers.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- items.artefacts_helpers.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- items.artefacts_helpers.Set - **DECLARES_METHOD** -> items.artefacts_helpers.Set._gorg (Runtime class dictionary)
- items.artefacts_helpers.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.artefacts_helpers.Tuple - **DECLARES_METHOD** -> items.artefacts_helpers.Tuple._gorg (Runtime class dictionary)
- items.artefacts_helpers._ArtefactFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts_helpers._ArtefactFilter - **DECLARES_METHOD** -> items.artefacts_helpers._ArtefactFilter.inActive (Runtime class dictionary)
- items.artefacts_helpers._ArtefactFilter - **DECLARES_METHOD** -> items.artefacts_helpers._ArtefactFilter.inInstalled (Runtime class dictionary)
- items.artefacts_helpers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.artefacts_helpers - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- items.artefacts_helpers.SubFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.artefacts_helpers.SubFilter - **DECLARES_METHOD** -> items.artefacts_helpers.SubFilter.isVehTypeCompatible (Runtime class dictionary)
- items.artefacts_helpers.SubFilter - **DECLARES_METHOD** -> items.artefacts_helpers.SubFilter.isComponentsCompatible (Runtime class dictionary)
- items.artefacts_helpers.SubFilter - **DECLARES_METHOD** -> items.artefacts_helpers.SubFilter._readSubFilterInfo (Runtime class dictionary)
- items.artefacts_helpers.SubFilter - **DECLARES_PROPERTY** -> items.artefacts_helpers.SubFilter.nationIDs (Runtime property descriptor)
- items.artefacts_helpers.SubFilter - **DECLARES_METHOD** -> items.artefacts_helpers.SubFilter.readSubFilter (Runtime class dictionary)
- items.artefacts_helpers.SubFilter - **DECLARES_PROPERTY** -> items.artefacts_helpers.SubFilter.vehTypeFilter (Runtime property descriptor)