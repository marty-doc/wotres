# gui.shared.utils.transport

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils.transport
- **Objects:** 4
- **Updated:** 2026-12-02 11:17:34

## Objects

### gui.shared.utils.transport

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/transport.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "LOG_ERROR", 
    "absolute_import", 
    "pickle", 
    "z_dumps", 
    "z_loads", 
    "zlib"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.utils.transport.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.utils.transport.z_dumps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.utils.transport.z_loads

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Networking and Protocols

## Relationships

- gui.shared.utils.transport - **IMPORTS** -> zlib (Runtime module namespace reference)
- gui.shared.utils.transport - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)