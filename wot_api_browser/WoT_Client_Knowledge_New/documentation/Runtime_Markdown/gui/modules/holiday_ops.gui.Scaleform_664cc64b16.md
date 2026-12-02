# holiday_ops.gui.Scaleform

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.Scaleform
- **Objects:** 8
- **Updated:** 2026-12-02 11:18:27

## Objects

### holiday_ops.gui.Scaleform

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/Scaleform/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "HO_TOOLTIPS", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "daapi", 
    "genConsts", 
    "registerHolidayOpsScaleform", 
    "registerLifecycleHandledSubViews", 
    "registerLobbyTooltipsBuilders", 
    "registerScaleformLobbyPackages"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.Scaleform.HO_TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "COLLAPSE_CUSTOMIZATION_ITEM_AWARD", 
    "HO_COIN_TOKEN", 
    "HO_COMMON_SET", 
    "HO_RANDOM_RESOURCE", 
    "HO_RESOURCE", 
    "HO_RESOURCE_FOR_SHOP", 
    "HO_RESOURCE_LIST", 
    "HO_REWARD_KIT_RESTRICTION", 
    "HO_SACK_RANDOM_REWARD", 
    "HO_TANKMAN_NOT_RECRUITED", 
    "SHORT_COLLAPSE_CUSTOMIZATION_ITEM_AWARD", 
    "TANKMAN_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.Scaleform.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HOLIDAY_OPS", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### holiday_ops.gui.Scaleform.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.Scaleform.VIEW_ALIAS"
}

### holiday_ops.gui.Scaleform.registerHolidayOpsScaleform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.Scaleform.registerLifecycleHandledSubViews

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subViews)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.gui.Scaleform.registerLobbyTooltipsBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (builders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.Scaleform.registerScaleformLobbyPackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packages)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

## Relationships

- holiday_ops.gui.Scaleform - **IMPORTS** -> holiday_ops.gui.Scaleform.daapi (Runtime module namespace reference)
- holiday_ops.gui.Scaleform.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- holiday_ops.gui.Scaleform.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.gui.Scaleform.VIEW_ALIAS - **DECLARES_METHOD** -> holiday_ops.gui.Scaleform.VIEW_ALIAS._const_type (Runtime class dictionary)
- holiday_ops.gui.Scaleform - **IMPORTS** -> holiday_ops.gui.Scaleform.genConsts (Runtime module namespace reference)
- holiday_ops.gui.Scaleform.HO_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)