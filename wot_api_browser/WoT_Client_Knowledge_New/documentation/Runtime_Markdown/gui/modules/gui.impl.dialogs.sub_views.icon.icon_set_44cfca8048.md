# gui.impl.dialogs.sub_views.icon.icon_set

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.sub_views.icon.icon_set
- **Objects:** 22
- **Updated:** 2026-12-02 11:06:16

## Objects

### gui.impl.dialogs.sub_views.icon.icon_set

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/sub_views/icon/icon_set.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IItemsCache", 
    "IconPositionLogicEnum", 
    "IconSet", 
    "IconSetData", 
    "MultipleIconsSet", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache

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

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconPositionLogicEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOTTOMALIGNMENT", 
    "CENTREDANDTHROUGHCONTENT", 
    "MOVECONTENTBELOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconPositionLogicEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconPositionLogicEnum"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconSet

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

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData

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

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new IconSetData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new IconSetData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.iconRes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.imageSubstitutions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet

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

### gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconResIDList, backgroundResIDList, overlayResIDList, iconPositionLogic, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet"
}

### gui.impl.dialogs.sub_views.icon.icon_set._logger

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

## Relationships

- gui.impl.dialogs.sub_views.icon.icon_set - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.icon.icon_set - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.dialogs.sub_views.icon.icon_set - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.items (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.update (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.fini (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.init (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._make (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.imageSubstitutions (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.label (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.iconRes (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._replace (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._asdict (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSet - **INHERITS** -> gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.icon_set.IconPositionLogicEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.icon_set.IconPositionLogicEnum - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.icon.icon_set.IconPositionLogicEnum._member_type_ (Runtime class dictionary)