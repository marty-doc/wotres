# gui.game_control.reactive_comm.packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.reactive_comm.packer
- **Objects:** 10
- **Updated:** 2026-12-02 11:05:27

## Objects

### gui.game_control.reactive_comm.packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/reactive_comm/packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ServiceMessage", 
    "SubscriptionServerStatus", 
    "absolute_import", 
    "cbor", 
    "packCommand", 
    "typing", 
    "unpackMessage"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.packer.ServiceMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "channel", 
    "cid", 
    "data", 
    "isMessageReceived", 
    "isStatusReceived", 
    "isValid", 
    "seqid", 
    "status"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.packer.ServiceMessage.isMessageReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.packer.ServiceMessage"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.packer.ServiceMessage.isStatusReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.packer.ServiceMessage"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.packer.ServiceMessage.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.packer.ServiceMessage"
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.packer.SubscriptionServerStatus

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

### gui.game_control.reactive_comm.packer.SubscriptionServerStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.packer.SubscriptionServerStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.packer.SubscriptionServerStatus.fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.reactive_comm.packer.SubscriptionServerStatus"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.reactive_comm.packer.packCommand

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channel, command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.reactive_comm.packer.unpackMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (payload)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.reactive_comm.packer.ServiceMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.packer.ServiceMessage - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.packer.ServiceMessage.isMessageReceived (Runtime property descriptor)
- gui.game_control.reactive_comm.packer.ServiceMessage - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.packer.ServiceMessage.isValid (Runtime property descriptor)
- gui.game_control.reactive_comm.packer.ServiceMessage - **DECLARES_PROPERTY** -> gui.game_control.reactive_comm.packer.ServiceMessage.isStatusReceived (Runtime property descriptor)
- gui.game_control.reactive_comm.packer - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.reactive_comm.packer.SubscriptionServerStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.packer.SubscriptionServerStatus - **DECLARES_METHOD** -> gui.game_control.reactive_comm.packer.SubscriptionServerStatus._member_type_ (Runtime class dictionary)
- gui.game_control.reactive_comm.packer.SubscriptionServerStatus - **DECLARES_METHOD** -> gui.game_control.reactive_comm.packer.SubscriptionServerStatus.fromString (Runtime class dictionary)
- gui.game_control.reactive_comm.packer - **IMPORTS** -> cbor (Runtime module namespace reference)