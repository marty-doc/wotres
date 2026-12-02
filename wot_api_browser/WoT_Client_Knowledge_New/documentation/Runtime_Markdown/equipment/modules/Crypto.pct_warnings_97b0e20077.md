# Crypto.pct_warnings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Crypto.pct_warnings
- **Objects:** 9
- **Updated:** 2026-12-02 10:56:48

## Objects

### Crypto.pct_warnings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/Crypto/pct_warnings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ClockRewindWarning", 
    "CryptoDeprecationWarning", 
    "CryptoRuntimeWarning", 
    "CryptoWarning", 
    "DisableShortcut_DeprecationWarning", 
    "GetRandomNumber_DeprecationWarning", 
    "PowmInsecureWarning", 
    "RandomPool_DeprecationWarning", 
    "_warnings"
  ]
}

**Additional Topics:** Logging and Diagnostics

### Crypto.pct_warnings.ClockRewindWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoRuntimeWarning"
  ]
}

**Additional Topics:** Logging and Diagnostics

### Crypto.pct_warnings.CryptoDeprecationWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.DeprecationWarning", 
    "Crypto.pct_warnings.CryptoWarning"
  ]
}

**Additional Topics:** Logging and Diagnostics

### Crypto.pct_warnings.CryptoRuntimeWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.RuntimeWarning", 
    "Crypto.pct_warnings.CryptoWarning"
  ]
}

**Additional Topics:** Logging and Diagnostics

### Crypto.pct_warnings.CryptoWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

**Additional Topics:** Logging and Diagnostics

### Crypto.pct_warnings.DisableShortcut_DeprecationWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoDeprecationWarning"
  ]
}

**Additional Topics:** Controls and Input, Logging and Diagnostics

### Crypto.pct_warnings.GetRandomNumber_DeprecationWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoDeprecationWarning"
  ]
}

**Additional Topics:** Logging and Diagnostics

### Crypto.pct_warnings.PowmInsecureWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoRuntimeWarning"
  ]
}

**Additional Topics:** Logging and Diagnostics

### Crypto.pct_warnings.RandomPool_DeprecationWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoDeprecationWarning"
  ]
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- Crypto.pct_warnings.CryptoDeprecationWarning - **INHERITS** -> exceptions.DeprecationWarning (Runtime class __bases__)
- Crypto.pct_warnings.CryptoDeprecationWarning - **INHERITS** -> Crypto.pct_warnings.CryptoWarning (Runtime class __bases__)
- Crypto.pct_warnings - **IMPORTS** -> warnings (Runtime module namespace reference)
- Crypto.pct_warnings.DisableShortcut_DeprecationWarning - **INHERITS** -> Crypto.pct_warnings.CryptoDeprecationWarning (Runtime class __bases__)
- Crypto.pct_warnings.PowmInsecureWarning - **INHERITS** -> Crypto.pct_warnings.CryptoRuntimeWarning (Runtime class __bases__)
- Crypto.pct_warnings.RandomPool_DeprecationWarning - **INHERITS** -> Crypto.pct_warnings.CryptoDeprecationWarning (Runtime class __bases__)
- Crypto.pct_warnings.CryptoRuntimeWarning - **INHERITS** -> exceptions.RuntimeWarning (Runtime class __bases__)
- Crypto.pct_warnings.CryptoRuntimeWarning - **INHERITS** -> Crypto.pct_warnings.CryptoWarning (Runtime class __bases__)
- Crypto.pct_warnings.ClockRewindWarning - **INHERITS** -> Crypto.pct_warnings.CryptoRuntimeWarning (Runtime class __bases__)
- Crypto.pct_warnings.CryptoWarning - **INHERITS** -> exceptions.Warning (Runtime class __bases__)
- Crypto.pct_warnings.GetRandomNumber_DeprecationWarning - **INHERITS** -> Crypto.pct_warnings.CryptoDeprecationWarning (Runtime class __bases__)