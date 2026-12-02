# gui.impl.dialogs.sub_views.icon.item_icon

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.sub_views.icon.item_icon
- **Objects:** 39
- **Updated:** 2026-12-02 11:06:16

## Objects

### gui.impl.dialogs.sub_views.icon.item_icon

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/sub_views/icon/item_icon.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITEM_FORMATTERS", 
    "IconSetData", 
    "ImageSubstitution", 
    "ItemIcons", 
    "MultipleIconsSet", 
    "R", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getIconResourceName", 
    "getNationLessName", 
    "int2roman", 
    "logging", 
    "optionalDeviceToIconSetDataFormatter", 
    "replaceHyphenToUnderscore", 
    "vehicleToIconSetDataFormatter"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.GUI_ITEM_TYPE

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

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

IconSetData(iconRes, label, imageSubstitutions)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "iconRes", 
    "imageSubstitutions", 
    "label"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new IconSetData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new IconSetData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.iconRes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.imageSubstitutions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ImageSubstitution(resourceID, placeholder, marginTop, marginRight, marginBottom, marginLeft)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marginBottom", 
    "marginLeft", 
    "marginRight", 
    "marginTop", 
    "placeholder", 
    "resourceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ImageSubstitution object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ImageSubstitution object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginBottom

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginRight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginTop

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.placeholder

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.resourceID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ItemIcons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconResIDList, backgroundResIDList, overlayResIDList, iconPositionLogic, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet"
}

### gui.impl.dialogs.sub_views.icon.item_icon.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.impl.dialogs.sub_views.icon.item_icon.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.impl.dialogs.sub_views.icon.item_icon._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.dialogs.sub_views.icon.item_icon.getIconResourceName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.dialogs.sub_views.icon.item_icon.getNationLessName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.dialogs.sub_views.icon.item_icon.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.dialogs.sub_views.icon.item_icon.optionalDeviceToIconSetDataFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optDevice, backgrounds, overlays)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.sub_views.icon.item_icon.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.dialogs.sub_views.icon.item_icon.vehicleToIconSetDataFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, backgrounds, overlays)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.dialogs.sub_views.icon.item_icon - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._make (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._replace (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._asdict (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginRight (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.placeholder (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.resourceID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginBottom (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginLeft (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginTop (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ItemIcons - **INHERITS** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.dialogs.sub_views.icon.item_icon - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.items (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.update (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.fini (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.init (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._make (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.imageSubstitutions (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.label (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.iconRes (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._replace (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._asdict (Runtime class dictionary)