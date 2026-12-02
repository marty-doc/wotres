# gui.shared.utils.requesters.token

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.token
- **Objects:** 8
- **Updated:** 2026-12-02 11:17:32

## Objects

### gui.shared.utils.requesters.token

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/token.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Token", 
    "absolute_import", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.token.Token

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Token(expireTime, count)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "expireTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.token.Token._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.token.Token"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.token.Token._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Token object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.token.Token"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.token.Token._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Token object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.token.Token"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.token.Token.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.token.Token"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.token.Token.expireTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.token.Token"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.token.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.token.Token - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.token.Token - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.token.Token.count (Runtime property descriptor)
- gui.shared.utils.requesters.token.Token - **DECLARES_METHOD** -> gui.shared.utils.requesters.token.Token._make (Runtime class dictionary)
- gui.shared.utils.requesters.token.Token - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.token.Token.expireTime (Runtime property descriptor)
- gui.shared.utils.requesters.token.Token - **DECLARES_METHOD** -> gui.shared.utils.requesters.token.Token._replace (Runtime class dictionary)
- gui.shared.utils.requesters.token.Token - **DECLARES_METHOD** -> gui.shared.utils.requesters.token.Token._asdict (Runtime class dictionary)