# last_stand.gui.server_events.bonuses

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/last_stand.gui.server_events.bonuses
- **Objects:** 15
- **Updated:** 2026-12-02 11:21:34

## Objects

### last_stand.gui.server_events.bonuses

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/server_events/bonuses.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BoosterTokenBonus", 
    "BoostersSettings", 
    "ProgressPointTokenBonus", 
    "ProgressPointsSettings", 
    "TokensBonus", 
    "absolute_import", 
    "boosterTokenChecker", 
    "progressPointTokenChecker"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.BoosterTokenBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.BoosterTokenBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.server_events.bonuses.BoosterTokenBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.BoostersSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BONUS_NAME", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### last_stand.gui.server_events.bonuses.ProgressPointTokenBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.ProgressPointTokenBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.server_events.bonuses.ProgressPointTokenBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.ProgressPointsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### last_stand.gui.server_events.bonuses.TokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.TokensBonus._TOKEN_RECORD

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TOKEN_RECORD(id, expires, count, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.server_events.bonuses.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.TokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.server_events.bonuses.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.TokensBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.server_events.bonuses.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.TokensBonus.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.server_events.bonuses.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.TokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.server_events.bonuses.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.boosterTokenChecker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.server_events.bonuses.progressPointTokenChecker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- last_stand.gui.server_events.bonuses.ProgressPointsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.server_events.bonuses.BoostersSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.server_events.bonuses.BoosterTokenBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- last_stand.gui.server_events.bonuses.BoosterTokenBonus - **DECLARES_METHOD** -> last_stand.gui.server_events.bonuses.BoosterTokenBonus.isShowInGUI (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.TokensBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- last_stand.gui.server_events.bonuses.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.server_events.bonuses.TokensBonus.getTokens (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.server_events.bonuses.TokensBonus.getCount (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.server_events.bonuses.TokensBonus.formatValue (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.server_events.bonuses.TokensBonus.isShowInGUI (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.server_events.bonuses.TokensBonus._TOKEN_RECORD (Runtime class dictionary)
- last_stand.gui.server_events.bonuses.ProgressPointTokenBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- last_stand.gui.server_events.bonuses.ProgressPointTokenBonus - **DECLARES_METHOD** -> last_stand.gui.server_events.bonuses.ProgressPointTokenBonus.isShowInGUI (Runtime class dictionary)