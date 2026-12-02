# gui.server_events.personal_progress.visitors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.personal_progress.visitors
- **Objects:** 32
- **Updated:** 2026-12-02 11:16:21

## Objects

### gui.server_events.personal_progress.visitors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/personal_progress/visitors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BinaryProgressVisitor", 
    "CounterProgressVisitor", 
    "LimiterProgressVisitor", 
    "LobbyValueProgressVisitor", 
    "PROGRESS_TEMPLATE", 
    "TimerProgressVisitor", 
    "ValueLikeBinaryProgressVisitor", 
    "ValueProgressVisitor", 
    "WrapperInfo", 
    "WrappersVisitor", 
    "metrics_wrappers", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.BinaryProgressVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.BinaryProgressVisitor.getWrappers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.BinaryProgressVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.BinaryProgressVisitor.isSuitableForProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.BinaryProgressVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.CounterProgressVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.CounterProgressVisitor.getWrappers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.CounterProgressVisitor"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.CounterProgressVisitor.isSuitableForProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.CounterProgressVisitor"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.LimiterProgressVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.LimiterProgressVisitor.getWrappers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.LimiterProgressVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.LimiterProgressVisitor.isSuitableForProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.LimiterProgressVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.ValueProgressVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor.isSuitableForProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.PROGRESS_TEMPLATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIATHLON", 
    "BINARY", 
    "COUNTER", 
    "VALUE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.TimerProgressVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.server_events.personal_progress.visitors.TimerProgressVisitor.getWrappers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.TimerProgressVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.server_events.personal_progress.visitors.TimerProgressVisitor.isSuitableForProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.TimerProgressVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor.getWrappers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor.isSuitableForProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.ValueProgressVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "gui.server_events.personal_progress.visitors.WrappersVisitor"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.ValueProgressVisitor.getWrappers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.ValueProgressVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.ValueProgressVisitor.isSuitableForProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.ValueProgressVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.WrapperInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WrapperInfo(wrapper, isTopMetric)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isTopMetric", 
    "wrapper"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.WrapperInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.WrapperInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.WrapperInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WrapperInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.WrapperInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.WrapperInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WrapperInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.WrapperInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.WrapperInfo.isTopMetric

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_progress.visitors.WrapperInfo"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.WrapperInfo.wrapper

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_progress.visitors.WrapperInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.WrappersVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getWrappers", 
    "isSuitableForProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.WrappersVisitor.getWrappers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.WrappersVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.WrappersVisitor.isSuitableForProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_progress.visitors.WrappersVisitor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.visitors.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor - **INHERITS** -> gui.server_events.personal_progress.visitors.ValueProgressVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.LobbyValueProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.LimiterProgressVisitor - **INHERITS** -> gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.LimiterProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.LimiterProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.LimiterProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.LimiterProgressVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.TimerProgressVisitor - **INHERITS** -> gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.TimerProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.TimerProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.TimerProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.TimerProgressVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.personal_progress.visitors.ValueProgressVisitor - **INHERITS** -> gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.ValueProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.ValueProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.ValueProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.ValueProgressVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.WrapperInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.WrapperInfo - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.WrapperInfo._make (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.WrapperInfo - **DECLARES_PROPERTY** -> gui.server_events.personal_progress.visitors.WrapperInfo.wrapper (Runtime property descriptor)
- gui.server_events.personal_progress.visitors.WrapperInfo - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.WrapperInfo._replace (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.WrapperInfo - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.WrapperInfo._asdict (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.WrapperInfo - **DECLARES_PROPERTY** -> gui.server_events.personal_progress.visitors.WrapperInfo.isTopMetric (Runtime property descriptor)
- gui.server_events.personal_progress.visitors.CounterProgressVisitor - **INHERITS** -> gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.CounterProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.CounterProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.CounterProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.CounterProgressVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.BinaryProgressVisitor - **INHERITS** -> gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.BinaryProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.BinaryProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.BinaryProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.BinaryProgressVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.WrappersVisitor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.WrappersVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.WrappersVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.WrappersVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.WrappersVisitor.getWrappers (Runtime class dictionary)
- gui.server_events.personal_progress.visitors - **IMPORTS** -> gui.server_events.personal_progress.metrics_wrappers (Runtime module namespace reference)
- gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor - **INHERITS** -> gui.server_events.personal_progress.visitors.WrappersVisitor (Runtime class __bases__)
- gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor.isSuitableForProgress (Runtime class dictionary)
- gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor - **DECLARES_METHOD** -> gui.server_events.personal_progress.visitors.ValueLikeBinaryProgressVisitor.getWrappers (Runtime class dictionary)