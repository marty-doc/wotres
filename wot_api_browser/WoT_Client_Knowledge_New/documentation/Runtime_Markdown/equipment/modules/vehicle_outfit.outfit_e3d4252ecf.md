# vehicle_outfit.outfit

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicle_outfit.outfit
- **Objects:** 140
- **Updated:** 2026-12-02 11:23:19

## Objects

### vehicle_outfit.outfit

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/vehicle_outfit/outfit.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ANCHOR_TYPE_TO_SLOT_TYPE_MAP", 
    "ApplyArea", 
    "Area", 
    "Counter", 
    "CustomizationDisplayType", 
    "CustomizationOutfit", 
    "CustomizationType", 
    "EditableStyleDiff", 
    "GUI_ITEM_TYPE", 
    "HasStrCD", 
    "IS_EDITOR", 
    "MAX_PROJECTION_DECALS", 
    "MultiSlot", 
    "Outfit", 
    "OutfitContainer", 
    "ProjectionDecalsMultiSlot", 
    "REGIONS_BY_SLOT_TYPE", 
    "SLOT_TYPES", 
    "SLOT_TYPE_TO_ANCHOR_TYPE_MAP", 
    "SoftException", 
    "TankPartIndexes", 
    "VehicleDescr", 
    "absolute_import", 
    "getItemByCompactDescr", 
    "isEmpty", 
    "makeIntCompactDescrByID", 
    "namedtuple", 
    "parseOutfitDescr", 
    "scaffold", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.ApplyArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ApplyArea"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Area

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Counter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "copy", 
    "elements", 
    "fromkeys", 
    "most_common", 
    "subtract", 
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Statistics and Analytics, Vehicles

### vehicle_outfit.outfit.Counter.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Counter"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### vehicle_outfit.outfit.Counter.elements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Counter"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### vehicle_outfit.outfit.Counter.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Counter"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### vehicle_outfit.outfit.Counter.most_common

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Counter"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### vehicle_outfit.outfit.Counter.subtract

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Counter"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### vehicle_outfit.outfit.Counter.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Counter"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### vehicle_outfit.outfit.CustomizationDisplayType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FANTASTICAL", 
    "HISTORICAL", 
    "NON_HISTORICAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.CustomizationOutfit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "applyAreaBitmaskToDict", 
    "applyDiff", 
    "attachments", 
    "camouflages", 
    "countComponents", 
    "customType", 
    "decals", 
    "dismountComponents", 
    "dismountUnsuitableComponents", 
    "empty", 
    "fields", 
    "getDiff", 
    "getGunInsignias", 
    "getInvisibilityCamouflageId", 
    "insignias", 
    "makeCompDescr", 
    "modifications", 
    "paints", 
    "personal_numbers", 
    "projection_decals", 
    "removeComponent", 
    "removeComponents", 
    "sequences", 
    "serial_number", 
    "shrinkAreaBitmask", 
    "slotIdToDict", 
    "stat_trackers", 
    "styleId", 
    "styleProgressionLevel", 
    "wipe"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.CustomizationOutfit.applyAreaBitmaskToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.CustomizationOutfit.applyDiff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.CustomizationOutfit.countComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### vehicle_outfit.outfit.CustomizationOutfit.dismountComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### vehicle_outfit.outfit.CustomizationOutfit.dismountUnsuitableComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, oldVehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### vehicle_outfit.outfit.CustomizationOutfit.empty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.CustomizationOutfit.getDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.CustomizationOutfit.getGunInsignias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.CustomizationOutfit.getInvisibilityCamouflageId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### vehicle_outfit.outfit.CustomizationOutfit.makeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.CustomizationOutfit.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, typeId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### vehicle_outfit.outfit.CustomizationOutfit.removeComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### vehicle_outfit.outfit.CustomizationOutfit.shrinkAreaBitmask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.CustomizationOutfit.slotIdToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.CustomizationOutfit.wipe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.CustomizationOutfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.EditableStyleDiff

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

EditableStyleDiff(applied, removed)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "applied", 
    "removed"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.EditableStyleDiff._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.EditableStyleDiff"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.EditableStyleDiff._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new EditableStyleDiff object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.EditableStyleDiff"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.EditableStyleDiff._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new EditableStyleDiff object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.EditableStyleDiff"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.EditableStyleDiff.applied

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.EditableStyleDiff"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.EditableStyleDiff.removed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.EditableStyleDiff"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.HasStrCD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "strCD", 
    "strCompactDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.HasStrCD.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.HasStrCD"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MAX_PROJECTION_DECALS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.MultiSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_MultiSlot__isItemFitSlot", 
    "_cloneEmpty", 
    "_items", 
    "_locks", 
    "_regions", 
    "_slotTypes", 
    "_validateType", 
    "adjust", 
    "capacity", 
    "clear", 
    "diff", 
    "discard", 
    "getComponent", 
    "getItemCD", 
    "getRegions", 
    "getSlotData", 
    "getTypes", 
    "isEmpty", 
    "isEqual", 
    "isLocked", 
    "items", 
    "lock", 
    "remove", 
    "set", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot._MultiSlot__isItemFitSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemDescriptor, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot._cloneEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot._validateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Security and Validation, Vehicles

### vehicle_outfit.outfit.MultiSlot.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.capacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.getComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicle_outfit.outfit.MultiSlot.getItemCD

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.getRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.getSlotData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.getTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.isLocked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.lock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.set

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.MultiSlot.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.MultiSlot"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit._Outfit__getTypeRegions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit._construct

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit._validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Security and Validation, Vehicles

### vehicle_outfit.outfit.Outfit.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicle_outfit.outfit.Outfit.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.containers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.customizationDisplayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.Outfit.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Turrets and Guns, Vehicles

### vehicle_outfit.outfit.Outfit.has

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.hull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Security and Validation, Vehicles

### vehicle_outfit.outfit.Outfit.invalidateItemsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Statistics and Analytics, Security and Validation, Vehicles

### vehicle_outfit.outfit.Outfit.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.itemsCounter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### vehicle_outfit.outfit.Outfit.itemsFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.misc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicle_outfit.outfit.Outfit.originalCustomizationDisplayType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### vehicle_outfit.outfit.Outfit.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.patch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.progressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Progression and Economy, Vehicles

### vehicle_outfit.outfit.Outfit.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** User Interface, Vehicles

### vehicle_outfit.outfit.Outfit.removeStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.Outfit.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.setContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.setProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Progression and Economy, Vehicles

### vehicle_outfit.outfit.Outfit.setSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.slots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.slotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.Outfit.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.Outfit.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Turrets and Guns, Vehicles

### vehicle_outfit.outfit.Outfit.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_outfit.outfit.Outfit"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.OutfitContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_areaID", 
    "_slots", 
    "adjust", 
    "clear", 
    "diff", 
    "discard", 
    "getAreaID", 
    "invalidate", 
    "pack", 
    "removePreview", 
    "setSlotFor", 
    "slotFor", 
    "slots", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.OutfitContainer.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.OutfitContainer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.OutfitContainer.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.OutfitContainer.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.OutfitContainer.getAreaID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.OutfitContainer.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** Security and Validation, Vehicles

### vehicle_outfit.outfit.OutfitContainer.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.OutfitContainer.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** User Interface, Vehicles

### vehicle_outfit.outfit.OutfitContainer.setSlotFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.OutfitContainer.slotFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.OutfitContainer.slots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.OutfitContainer.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.OutfitContainer"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_cloneEmpty", 
    "_limit", 
    "_order", 
    "add", 
    "adjust", 
    "clear", 
    "diff", 
    "discard", 
    "order", 
    "remove", 
    "reorder", 
    "set", 
    "sortByTags"
  ], 
  "bases": [
    "vehicle_outfit.containers.MultiSlot"
  ]
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot._cloneEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.add

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.order

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.reorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.set

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.ProjectionDecalsMultiSlot.sortByTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotsDescriptionsMap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.ProjectionDecalsMultiSlot"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicle_outfit.outfit.SoftException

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicle_outfit.outfit.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_outfit.outfit.TankPartIndexes"
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.VehicleDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr=, typeID=, typeName=, xmlPath=, extData=, forceUpdateAttrs=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.getItemByCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.isEmpty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.parseOutfitDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfitDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.scaffold

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicle_outfit.outfit.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### vehicle_outfit.outfit.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- vehicle_outfit.outfit.MultiSlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.set (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.lock (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot._cloneEmpty (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.getSlotData (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.getRegions (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot._validateType (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.diff (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.getItemCD (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.getTypes (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.capacity (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.items (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.clear (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.isEmpty (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.remove (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.isLocked (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.adjust (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.values (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.getComponent (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.isEqual (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot.discard (Runtime class dictionary)
- vehicle_outfit.outfit.MultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.MultiSlot._MultiSlot__isItemFitSlot (Runtime class dictionary)
- vehicle_outfit.outfit.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- vehicle_outfit.outfit.Counter - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- vehicle_outfit.outfit.Counter - **DECLARES_METHOD** -> vehicle_outfit.outfit.Counter.elements (Runtime class dictionary)
- vehicle_outfit.outfit.Counter - **DECLARES_METHOD** -> vehicle_outfit.outfit.Counter.update (Runtime class dictionary)
- vehicle_outfit.outfit.Counter - **DECLARES_METHOD** -> vehicle_outfit.outfit.Counter.most_common (Runtime class dictionary)
- vehicle_outfit.outfit.Counter - **DECLARES_METHOD** -> vehicle_outfit.outfit.Counter.copy (Runtime class dictionary)
- vehicle_outfit.outfit.Counter - **DECLARES_METHOD** -> vehicle_outfit.outfit.Counter.subtract (Runtime class dictionary)
- vehicle_outfit.outfit.Counter - **DECLARES_METHOD** -> vehicle_outfit.outfit.Counter.fromkeys (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.removeComponents (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.countComponents (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.removeComponent (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.wipe (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.applyDiff (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.CustomizationOutfit.empty (Runtime property descriptor)
- vehicle_outfit.outfit.CustomizationOutfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.CustomizationOutfit.getDiff (Runtime class dictionary)
- vehicle_outfit.outfit - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_outfit.outfit.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.ApplyArea - **DECLARES_METHOD** -> vehicle_outfit.outfit.ApplyArea.getAppliedCount (Runtime class dictionary)
- vehicle_outfit.outfit.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.TankPartIndexes - **DECLARES_METHOD** -> vehicle_outfit.outfit.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_outfit.outfit.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- vehicle_outfit.outfit.Outfit - **INHERITS** -> gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.setContainer (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.invalidate (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.setSerialNumber (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.invalidateItemsCounter (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.misc (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.diff (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.slots (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.id (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.style (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit._validateVehicle (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit._construct (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.turret (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.getContainer (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.isEmpty (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.removePreview (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.vehicleCD (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.has (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.containers (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.customizationDisplayType (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.itemsCounter (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.hull (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.chassis (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.modelsSet (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.copy (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.progressionLevel (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.items (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.clear (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.serialNumber (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.gun (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.patch (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.adjust (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.removeStyle (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.setProgressionLevel (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.slotsData (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.isEqual (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.discard (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.itemsFull (Runtime class dictionary)
- vehicle_outfit.outfit.Outfit - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- vehicle_outfit.outfit.Outfit - **DECLARES_METHOD** -> vehicle_outfit.outfit.Outfit.pack (Runtime class dictionary)
- vehicle_outfit.outfit.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.CustomizationDisplayType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **INHERITS** -> vehicle_outfit.containers.MultiSlot (Runtime class __bases__)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.ProjectionDecalsMultiSlot.set (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.ProjectionDecalsMultiSlot.sortByTags (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.ProjectionDecalsMultiSlot.clear (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.ProjectionDecalsMultiSlot.add (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.ProjectionDecalsMultiSlot._cloneEmpty (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.ProjectionDecalsMultiSlot.adjust (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.ProjectionDecalsMultiSlot.remove (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.ProjectionDecalsMultiSlot.discard (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.ProjectionDecalsMultiSlot.diff (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.ProjectionDecalsMultiSlot.reorder (Runtime class dictionary)
- vehicle_outfit.outfit.ProjectionDecalsMultiSlot - **DECLARES_METHOD** -> vehicle_outfit.outfit.ProjectionDecalsMultiSlot.order (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.getAreaID (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.slotFor (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.invalidate (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.removePreview (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.diff (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.slots (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.unpack (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.clear (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.setSlotFor (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.adjust (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.discard (Runtime class dictionary)
- vehicle_outfit.outfit.OutfitContainer - **DECLARES_METHOD** -> vehicle_outfit.outfit.OutfitContainer.pack (Runtime class dictionary)
- vehicle_outfit.outfit.HasStrCD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_outfit.outfit.HasStrCD - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.HasStrCD.strCD (Runtime property descriptor)
- vehicle_outfit.outfit.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- vehicle_outfit.outfit.EditableStyleDiff - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_outfit.outfit.EditableStyleDiff - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.EditableStyleDiff.applied (Runtime property descriptor)
- vehicle_outfit.outfit.EditableStyleDiff - **DECLARES_PROPERTY** -> vehicle_outfit.outfit.EditableStyleDiff.removed (Runtime property descriptor)
- vehicle_outfit.outfit.EditableStyleDiff - **DECLARES_METHOD** -> vehicle_outfit.outfit.EditableStyleDiff._make (Runtime class dictionary)
- vehicle_outfit.outfit.EditableStyleDiff - **DECLARES_METHOD** -> vehicle_outfit.outfit.EditableStyleDiff._replace (Runtime class dictionary)
- vehicle_outfit.outfit.EditableStyleDiff - **DECLARES_METHOD** -> vehicle_outfit.outfit.EditableStyleDiff._asdict (Runtime class dictionary)