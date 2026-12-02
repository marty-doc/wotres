# items.customization_slot_tags_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/items.customization_slot_tags_validator
- **Objects:** 4
- **Updated:** 2026-12-02 11:20:12

## Objects

### items.customization_slot_tags_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/customization_slot_tags_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_logger", 
    "absolute_import", 
    "c11n_constants", 
    "customizationSlotTagsValidator", 
    "getDirectionAndFormFactorTags", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customization_slot_tags_validator._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### items.customization_slot_tags_validator.customizationSlotTagsValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### items.customization_slot_tags_validator.getDirectionAndFormFactorTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- items.customization_slot_tags_validator - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- items.customization_slot_tags_validator - **IMPORTS** -> logging (Runtime module namespace reference)
- items.customization_slot_tags_validator - **IMPORTS** -> items.components.c11n_constants (Runtime module namespace reference)