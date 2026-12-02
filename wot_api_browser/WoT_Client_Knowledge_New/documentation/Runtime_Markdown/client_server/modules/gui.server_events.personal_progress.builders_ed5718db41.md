# gui.server_events.personal_progress.builders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.personal_progress.builders
- **Objects:** 29
- **Updated:** 2026-12-02 11:16:19

## Objects

### gui.server_events.personal_progress.builders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/personal_progress/builders.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BiathlonProgressBuilder", 
    "BinaryProgressBuilder", 
    "CONTAINER", 
    "ClientProgressBuilder", 
    "DESCRIPTIONS", 
    "DISPLAY_TYPE", 
    "ValueProgressBuilder", 
    "VehicleTypesProgressBuilder", 
    "progress", 
    "quest_progress", 
    "strategy", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.BiathlonProgressBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createHeaderProgress", 
    "_getCommonProgress", 
    "_getValuesStrategy"
  ], 
  "bases": [
    "gui.server_events.personal_progress.builders.ClientProgressBuilder", 
    "quest_progress.BattlesSeriesProgressBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.BiathlonProgressBuilder._createHeaderProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, commonProgress, clientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.BiathlonProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.BiathlonProgressBuilder._getCommonProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progressID, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.BiathlonProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.BiathlonProgressBuilder._getValuesStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, clientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.BiathlonProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.BinaryProgressBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getCommonProgress", 
    "_getValuesStrategy"
  ], 
  "bases": [
    "gui.server_events.personal_progress.builders.ClientProgressBuilder", 
    "quest_progress.BinaryProgressBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.BinaryProgressBuilder._getCommonProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progressID, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.BinaryProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.BinaryProgressBuilder._getValuesStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, clientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.BinaryProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BODY", 
    "HEADER"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.ClientProgressBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_createBodyProgress", 
    "_createHeaderProgress", 
    "_getCommonProgress", 
    "_getHeaderLabelsStrategy", 
    "_getValuesStrategy", 
    "build"
  ], 
  "bases": [
    "quest_progress.IProgressBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.ClientProgressBuilder._createBodyProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, commonProgress, clientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.ClientProgressBuilder._createHeaderProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, commonProgress, clientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.ClientProgressBuilder._getCommonProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progressID, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.ClientProgressBuilder._getHeaderLabelsStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, clientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.ClientProgressBuilder._getValuesStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, clientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.ClientProgressBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progressID, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.DESCRIPTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AVERAGE", 
    "HEADER", 
    "REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.DESCRIPTIONS.AVERAGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.DESCRIPTIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.DESCRIPTIONS.HEADER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.DESCRIPTIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.DESCRIPTIONS.REGULAR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.DESCRIPTIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.DISPLAY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BIATHLON", 
    "COUNTER", 
    "LIMITED", 
    "NONE", 
    "SERIES", 
    "SIMPLE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.ValueProgressBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createBodyProgress", 
    "_getCommonProgress", 
    "_getValuesStrategy"
  ], 
  "bases": [
    "gui.server_events.personal_progress.builders.ClientProgressBuilder", 
    "quest_progress.ValueProgressBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.ValueProgressBuilder._createBodyProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, commonProgress, clientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.ValueProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.ValueProgressBuilder._getCommonProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progressID, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.ValueProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.ValueProgressBuilder._getValuesStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, clientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.ValueProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createBodyProgress", 
    "_getCommonProgress", 
    "_getValuesStrategy"
  ], 
  "bases": [
    "gui.server_events.personal_progress.builders.ClientProgressBuilder", 
    "quest_progress.CounterProgressBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._createBodyProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, commonProgress, clientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._getCommonProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progressID, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._getValuesStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, clientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

## Relationships

- gui.server_events.personal_progress.builders.ValueProgressBuilder - **INHERITS** -> gui.server_events.personal_progress.builders.ClientProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.ValueProgressBuilder - **INHERITS** -> quest_progress.ValueProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.ValueProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.ValueProgressBuilder._getCommonProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ValueProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.ValueProgressBuilder._createBodyProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ValueProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.ValueProgressBuilder._getValuesStrategy (Runtime class dictionary)
- gui.server_events.personal_progress.builders.BinaryProgressBuilder - **INHERITS** -> gui.server_events.personal_progress.builders.ClientProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.BinaryProgressBuilder - **INHERITS** -> quest_progress.BinaryProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.BinaryProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.BinaryProgressBuilder._getCommonProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.BinaryProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.BinaryProgressBuilder._getValuesStrategy (Runtime class dictionary)
- gui.server_events.personal_progress.builders - **IMPORTS** -> quest_progress (Runtime module namespace reference)
- gui.server_events.personal_progress.builders.ClientProgressBuilder - **INHERITS** -> quest_progress.IProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.ClientProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.ClientProgressBuilder._createBodyProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ClientProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.ClientProgressBuilder._createHeaderProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ClientProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.ClientProgressBuilder.build (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ClientProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.ClientProgressBuilder._getCommonProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ClientProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.ClientProgressBuilder._getHeaderLabelsStrategy (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ClientProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.ClientProgressBuilder._getValuesStrategy (Runtime class dictionary)
- gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder - **INHERITS** -> gui.server_events.personal_progress.builders.ClientProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder - **INHERITS** -> quest_progress.CounterProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._getCommonProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._createBodyProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._getValuesStrategy (Runtime class dictionary)
- gui.server_events.personal_progress.builders - **IMPORTS** -> gui.server_events.personal_progress.strategy (Runtime module namespace reference)
- gui.server_events.personal_progress.builders.DESCRIPTIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.builders.DESCRIPTIONS - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.DESCRIPTIONS.HEADER (Runtime class dictionary)
- gui.server_events.personal_progress.builders.DESCRIPTIONS - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.DESCRIPTIONS.REGULAR (Runtime class dictionary)
- gui.server_events.personal_progress.builders.DESCRIPTIONS - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.DESCRIPTIONS.AVERAGE (Runtime class dictionary)
- gui.server_events.personal_progress.builders - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.personal_progress.builders - **IMPORTS** -> gui.server_events.personal_progress.progress (Runtime module namespace reference)
- gui.server_events.personal_progress.builders.BiathlonProgressBuilder - **INHERITS** -> gui.server_events.personal_progress.builders.ClientProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.BiathlonProgressBuilder - **INHERITS** -> quest_progress.BattlesSeriesProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.BiathlonProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.BiathlonProgressBuilder._getCommonProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.BiathlonProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.BiathlonProgressBuilder._createHeaderProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.BiathlonProgressBuilder - **DECLARES_METHOD** -> gui.server_events.personal_progress.builders.BiathlonProgressBuilder._getValuesStrategy (Runtime class dictionary)