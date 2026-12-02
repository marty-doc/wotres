# gui.shared.skill_parameters.formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.shared.skill_parameters.formatters
- **Objects:** 14
- **Updated:** 2026-12-02 11:17:08

## Objects

### gui.shared.skill_parameters.formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/skill_parameters/formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "EMPTY_STRING", 
    "ParamMeasureType", 
    "ParamSignType", 
    "R", 
    "VEHICLE_ATTR_TO_KPI_NAME_MAP", 
    "_formatParamValue", 
    "absolute_import", 
    "backport", 
    "decimal_round", 
    "getDescriptionValue", 
    "getKpiDescription", 
    "getKpiValue", 
    "getMeasureText", 
    "getNiceNumberFormat", 
    "getParamSign", 
    "getVehicleParameterText", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.formatters.EMPTY_STRING

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.formatters.ParamMeasureType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "METERS", 
    "MPH", 
    "PERCENTS", 
    "PERCENT_GAP", 
    "SECONDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.formatters.ParamSignType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MINUS", 
    "PLUS", 
    "SIGN_LESS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.formatters.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.skill_parameters.formatters._formatParamValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramDescrArg, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.formatters.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.formatters.getDescriptionValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramDescrArg, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.formatters.getKpiDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramDescrArg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.formatters.getKpiValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramDescrArg, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.formatters.getMeasureText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, perkparamDescrArg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.skill_parameters.formatters.getNiceNumberFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.formatters.getParamSign

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.formatters.getVehicleParameterText

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

## Relationships

- gui.shared.skill_parameters.formatters.ParamMeasureType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.skill_parameters.formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.skill_parameters.formatters.ParamSignType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.skill_parameters.formatters - **IMPORTS** -> typing (Runtime module namespace reference)