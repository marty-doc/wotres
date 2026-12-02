# persistent_data_cache.manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache.manager
- **Objects:** 7
- **Updated:** 2026-12-02 11:22:26

## Objects

### persistent_data_cache.manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/persistent_data_cache/manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "ClientForceCreatingPDCManager", 
    "ExitCode", 
    "ForceCreatingPDCManager", 
    "absolute_import", 
    "wg_async"
  ]
}

### persistent_data_cache.manager.ClientForceCreatingPDCManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_start"
  ], 
  "bases": [
    "persistent_data_cache_common.manager.ForceCreatingPDCManager"
  ]
}

**Additional Topics:** Client-Server Communication

### persistent_data_cache.manager.ClientForceCreatingPDCManager._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.manager.ClientForceCreatingPDCManager"
}

**Additional Topics:** Client-Server Communication

### persistent_data_cache.manager.ExitCode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "FAILED", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### persistent_data_cache.manager.ExitCode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.manager.ExitCode"
}

**Additional Topics:** Localization and Text

### persistent_data_cache.manager.ForceCreatingPDCManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_loadData"
  ], 
  "bases": [
    "persistent_data_cache_common.manager.DefaultPDCManager"
  ]
}

### persistent_data_cache.manager.ForceCreatingPDCManager._loadData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.manager.ForceCreatingPDCManager"
}

## Relationships

- persistent_data_cache.manager.ForceCreatingPDCManager - **INHERITS** -> persistent_data_cache_common.manager.DefaultPDCManager (Runtime class __bases__)
- persistent_data_cache.manager.ForceCreatingPDCManager - **DECLARES_METHOD** -> persistent_data_cache.manager.ForceCreatingPDCManager._loadData (Runtime class dictionary)
- persistent_data_cache.manager.ClientForceCreatingPDCManager - **INHERITS** -> persistent_data_cache_common.manager.ForceCreatingPDCManager (Runtime class __bases__)
- persistent_data_cache.manager.ClientForceCreatingPDCManager - **DECLARES_METHOD** -> persistent_data_cache.manager.ClientForceCreatingPDCManager._start (Runtime class dictionary)
- persistent_data_cache.manager - **IMPORTS** -> wg_async (Runtime module namespace reference)
- persistent_data_cache.manager.ExitCode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- persistent_data_cache.manager.ExitCode - **DECLARES_METHOD** -> persistent_data_cache.manager.ExitCode._member_type_ (Runtime class dictionary)
- persistent_data_cache.manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)