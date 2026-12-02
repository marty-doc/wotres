# holiday_ops.web.ui.holiday_ops_ui

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.web.ui.holiday_ops_ui
- **Objects:** 19
- **Updated:** 2026-12-02 11:19:54

## Objects

### holiday_ops.web.ui.holiday_ops_ui

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/web/ui/holiday_ops_ui.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Field", 
    "HO_TOOLTIPS", 
    "HolidayOpsUtilWebApi", 
    "HolidayOpsUtilWebMixin", 
    "UtilWebApi", 
    "W2CSchema", 
    "_ShowResourceTooltipSchema", 
    "absolute_import", 
    "w2c", 
    "w2capi"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.Field"
}

### holiday_ops.web.ui.holiday_ops_ui.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.Field"
}

### holiday_ops.web.ui.holiday_ops_ui.HO_TOOLTIPS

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

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi"
}

**Additional Topics:** Events and Handlers

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "showRandomResourceTooltip", 
    "showResourceListTooltip", 
    "showResourceTooltip", 
    "showRestrictionTooltip"
  ], 
  "bases": [
    "web.web_client_api.ui.UtilWebApi"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showRandomResourceTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showResourceListTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showResourceTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showRestrictionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin"
}

### holiday_ops.web.ui.holiday_ops_ui.UtilWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_utilFini", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.util.UtilWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin", 
    "web.web_client_api.ui.waiting.WaitingWebApiMixin"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui.UtilWebApi._utilFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.UtilWebApi"
}

### holiday_ops.web.ui.holiday_ops_ui.UtilWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.web.ui.holiday_ops_ui.UtilWebApi"
}

**Additional Topics:** Events and Handlers

### holiday_ops.web.ui.holiday_ops_ui.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### holiday_ops.web.ui.holiday_ops_ui._ShowResourceTooltipSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "args", 
    "x", 
    "y"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops.web.ui.holiday_ops_ui.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.web.ui.holiday_ops_ui.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- holiday_ops.web.ui.holiday_ops_ui._ShowResourceTooltipSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.UtilWebApi - **INHERITS** -> web.web_client_api.ui.util.UtilWebApiMixin (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.UtilWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.UtilWebApi - **INHERITS** -> web.web_client_api.ui.waiting.WaitingWebApiMixin (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.UtilWebApi - **DECLARES_METHOD** -> holiday_ops.web.ui.holiday_ops_ui.UtilWebApi.getHandlers (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.UtilWebApi - **DECLARES_METHOD** -> holiday_ops.web.ui.holiday_ops_ui.UtilWebApi._utilFini (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.Field - **DECLARES_METHOD** -> holiday_ops.web.ui.holiday_ops_ui.Field.hasType (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.Field - **DECLARES_METHOD** -> holiday_ops.web.ui.holiday_ops_ui.Field.hasValidator (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin - **INHERITS** -> web.web_client_api.ui.UtilWebApi (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin - **DECLARES_METHOD** -> holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showResourceListTooltip (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin - **DECLARES_METHOD** -> holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showRestrictionTooltip (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin - **DECLARES_METHOD** -> holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showRandomResourceTooltip (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin - **DECLARES_METHOD** -> holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin.showResourceTooltip (Runtime class dictionary)
- holiday_ops.web.ui.holiday_ops_ui.HO_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi - **INHERITS** -> holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebMixin (Runtime class __bases__)
- holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi - **DECLARES_METHOD** -> holiday_ops.web.ui.holiday_ops_ui.HolidayOpsUtilWebApi.getHandlers (Runtime class dictionary)