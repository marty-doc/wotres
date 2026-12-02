# gui.game_control.reactive_comm.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.reactive_comm.constants
- **Objects:** 16
- **Updated:** 2026-12-02 11:05:27

## Objects

### gui.game_control.reactive_comm.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/reactive_comm/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CHANNEL_UNSUBSCRIPTION_DELAY", 
    "Enum", 
    "MAX_CHANNEL_HISTORY", 
    "SubscriptionClientStatus", 
    "SubscriptionCloseReason", 
    "SubscriptionCommand", 
    "SubscriptionServerStatus", 
    "absolute_import", 
    "unique"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.constants.CHANNEL_UNSUBSCRIPTION_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_control.reactive_comm.constants.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.constants.Enum"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.constants.Enum"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.constants.MAX_CHANNEL_HISTORY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.constants.SubscriptionClientStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AlreadySubscribed", 
    "Disabled", 
    "InvalidObject", 
    "NameNotAllowed", 
    "NotExists", 
    "Subscribed", 
    "Subscribing", 
    "Unsubscribed", 
    "Unsubscribing", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.constants.SubscriptionClientStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.constants.SubscriptionClientStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.constants.SubscriptionCloseReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Cancel", 
    "Deleted", 
    "Request", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.constants.SubscriptionCloseReason._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.constants.SubscriptionCloseReason"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.constants.SubscriptionCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GetLast", 
    "Subscribe", 
    "Unsubscribe", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.constants.SubscriptionCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.constants.SubscriptionCommand"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.constants.SubscriptionServerStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CachedMessage", 
    "ChannelDeleted", 
    "ChannelsLimit", 
    "NameNotAllowed", 
    "NoCachedMessage", 
    "NotExists", 
    "NotSubscribed", 
    "Subscribed", 
    "UnknownCommand", 
    "Unsubscribed", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "fromString"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.constants.SubscriptionServerStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.constants.SubscriptionServerStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.constants.SubscriptionServerStatus.fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.constants.SubscriptionServerStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.constants.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.reactive_comm.constants.SubscriptionCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.constants.SubscriptionCommand - **DECLARES_METHOD** -> gui.game_control.reactive_comm.constants.SubscriptionCommand._member_type_ (Runtime class dictionary)
- gui.game_control.reactive_comm.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.constants.Enum - **DECLARES_METHOD** -> gui.game_control.reactive_comm.constants.Enum._member_type_ (Runtime class dictionary)
- gui.game_control.reactive_comm.constants.Enum - **DECLARES_METHOD** -> gui.game_control.reactive_comm.constants.Enum._convert (Runtime class dictionary)
- gui.game_control.reactive_comm.constants.SubscriptionClientStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.constants.SubscriptionClientStatus - **DECLARES_METHOD** -> gui.game_control.reactive_comm.constants.SubscriptionClientStatus._member_type_ (Runtime class dictionary)
- gui.game_control.reactive_comm.constants.SubscriptionCloseReason - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.constants.SubscriptionCloseReason - **DECLARES_METHOD** -> gui.game_control.reactive_comm.constants.SubscriptionCloseReason._member_type_ (Runtime class dictionary)
- gui.game_control.reactive_comm.constants.SubscriptionServerStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.constants.SubscriptionServerStatus - **DECLARES_METHOD** -> gui.game_control.reactive_comm.constants.SubscriptionServerStatus._member_type_ (Runtime class dictionary)
- gui.game_control.reactive_comm.constants.SubscriptionServerStatus - **DECLARES_METHOD** -> gui.game_control.reactive_comm.constants.SubscriptionServerStatus.fromString (Runtime class dictionary)