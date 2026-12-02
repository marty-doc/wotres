# gui.shared.items_parameters.xml_reader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters.xml_reader
- **Objects:** 5
- **Updated:** 2026-12-02 11:17:05

## Objects

### gui.shared.items_parameters.xml_reader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/xml_reader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SIMPLIFIED_COEFFICIENTS_PATH", 
    "_getBonusTypesGenerator", 
    "absolute_import", 
    "iteritems", 
    "read", 
    "resource_helper"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.xml_reader._SIMPLIFIED_COEFFICIENTS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/params_coefficients.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.items_parameters.xml_reader._getBonusTypesGenerator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusTypes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.xml_reader.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.xml_reader.read

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.items_parameters.xml_reader - **IMPORTS** -> resource_helper (Runtime module namespace reference)