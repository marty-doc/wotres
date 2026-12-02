# resource_well.gui.feature.resources_sort

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.gui.feature.resources_sort
- **Objects:** 16
- **Updated:** 2026-12-02 11:22:35

## Objects

### resource_well.gui.feature.resources_sort

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/feature/resources_sort.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CURRENCIES_CONSTANTS", 
    "Currency", 
    "GUI_NATIONS", 
    "NONE_NATION_NAME", 
    "ResourceType", 
    "_CURRENCY_ORDER", 
    "_NATIONS_ORDER", 
    "_NO_NATION_INDEX", 
    "_RESOURCE_SORTERS", 
    "_RESOURCE_TYPE_ORDER", 
    "absolute_import", 
    "getSorterByResourceType", 
    "sortAnyResource", 
    "sortBlueprintsResource", 
    "sortByResourceType", 
    "sortCurrencyResource", 
    "typing"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resources_sort.CURRENCIES_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resources_sort.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Progression and Economy

### resource_well.gui.feature.resources_sort.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resources_sort.Currency"
}

**Additional Topics:** Resources and Configuration, User Interface, Localization and Text, Progression and Economy

### resource_well.gui.feature.resources_sort.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resources_sort.Currency"
}

**Additional Topics:** Resources and Configuration, User Interface, Progression and Economy

### resource_well.gui.feature.resources_sort.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resources_sort.Currency"
}

**Additional Topics:** Resources and Configuration, User Interface, Progression and Economy

### resource_well.gui.feature.resources_sort.NONE_NATION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

none

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resources_sort.ResourceType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BLUEPRINTS", 
    "CURRENCY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getMember"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resources_sort.ResourceType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resources_sort.ResourceType"
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resources_sort.ResourceType.getMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resources_sort.ResourceType"
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resources_sort._NO_NATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resources_sort.getSorterByResourceType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resourceType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resources_sort.sortAnyResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resource)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resources_sort.sortBlueprintsResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resource)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resources_sort.sortByResourceType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resourceType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resources_sort.sortCurrencyResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resource)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface, Progression and Economy

## Relationships

- resource_well.gui.feature.resources_sort.ResourceType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.gui.feature.resources_sort.ResourceType - **DECLARES_METHOD** -> resource_well.gui.feature.resources_sort.ResourceType._member_type_ (Runtime class dictionary)
- resource_well.gui.feature.resources_sort.ResourceType - **DECLARES_METHOD** -> resource_well.gui.feature.resources_sort.ResourceType.getMember (Runtime class dictionary)
- resource_well.gui.feature.resources_sort.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.feature.resources_sort.Currency - **DECLARES_METHOD** -> resource_well.gui.feature.resources_sort.Currency.currencyExternalName (Runtime class dictionary)
- resource_well.gui.feature.resources_sort.Currency - **DECLARES_METHOD** -> resource_well.gui.feature.resources_sort.Currency.currencyInternalName (Runtime class dictionary)
- resource_well.gui.feature.resources_sort.Currency - **DECLARES_METHOD** -> resource_well.gui.feature.resources_sort.Currency.convertExternal (Runtime class dictionary)
- resource_well.gui.feature.resources_sort - **IMPORTS** -> typing (Runtime module namespace reference)
- resource_well.gui.feature.resources_sort.CURRENCIES_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)