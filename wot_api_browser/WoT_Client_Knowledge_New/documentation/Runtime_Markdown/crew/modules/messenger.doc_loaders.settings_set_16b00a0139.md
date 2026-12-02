# messenger.doc_loaders.settings_set

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/messenger.doc_loaders.settings_set
- **Objects:** 22
- **Updated:** 2026-12-02 11:21:44

## Objects

### messenger.doc_loaders.settings_set

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/doc_loaders/settings_set.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLE_CHANNEL", 
    "_BATTLE_ITEM_READERS", 
    "_BATTLE_SET_READERS", 
    "_LOBBY_ITEM_READERS", 
    "_LOBBY_SET_READERS", 
    "_ReceiverInBattle", 
    "_SETTINGS_LOADERS", 
    "_readBattleMessageLifeCycle", 
    "_readLobbyColors", 
    "_readReceiverValue", 
    "_readReceivers", 
    "_readServiceChannel", 
    "_readSet", 
    "_readSettings", 
    "_xml_helpers", 
    "absolute_import", 
    "load", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.doc_loaders.settings_set.BATTLE_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set.BATTLE_CHANNEL._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_ITEM(initFlag, name, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.settings_set.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set.BATTLE_CHANNEL.isInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.settings_set.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set._ReceiverInBattle

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ReceiverInBattle(name, label, modifiers, bwModifiers, order)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bwModifiers", 
    "label", 
    "modifiers", 
    "name", 
    "order"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set._ReceiverInBattle._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set._ReceiverInBattle._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ReceiverInBattle object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set._ReceiverInBattle._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ReceiverInBattle object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set._ReceiverInBattle.bwModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set._ReceiverInBattle.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set._ReceiverInBattle.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set._ReceiverInBattle.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set._ReceiverInBattle.order

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.settings_set._ReceiverInBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set._readBattleMessageLifeCycle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, settings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.doc_loaders.settings_set._readLobbyColors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, settings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.doc_loaders.settings_set._readReceiverValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.doc_loaders.settings_set._readReceivers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, settings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.doc_loaders.settings_set._readServiceChannel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, settings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.doc_loaders.settings_set._readSet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, _, readers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.doc_loaders.settings_set._readSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, settings, setReaders, itemReaders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.doc_loaders.settings_set.load

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, messengerSettings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.doc_loaders.settings_set.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

## Relationships

- messenger.doc_loaders.settings_set.BATTLE_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders.settings_set.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.doc_loaders.settings_set.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.doc_loaders.settings_set.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.doc_loaders.settings_set.BATTLE_CHANNEL._ITEM (Runtime class dictionary)
- messenger.doc_loaders.settings_set._ReceiverInBattle - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.doc_loaders.settings_set._ReceiverInBattle - **DECLARES_METHOD** -> messenger.doc_loaders.settings_set._ReceiverInBattle._make (Runtime class dictionary)
- messenger.doc_loaders.settings_set._ReceiverInBattle - **DECLARES_METHOD** -> messenger.doc_loaders.settings_set._ReceiverInBattle._replace (Runtime class dictionary)
- messenger.doc_loaders.settings_set._ReceiverInBattle - **DECLARES_METHOD** -> messenger.doc_loaders.settings_set._ReceiverInBattle._asdict (Runtime class dictionary)
- messenger.doc_loaders.settings_set._ReceiverInBattle - **DECLARES_PROPERTY** -> messenger.doc_loaders.settings_set._ReceiverInBattle.bwModifiers (Runtime property descriptor)
- messenger.doc_loaders.settings_set._ReceiverInBattle - **DECLARES_PROPERTY** -> messenger.doc_loaders.settings_set._ReceiverInBattle.modifiers (Runtime property descriptor)
- messenger.doc_loaders.settings_set._ReceiverInBattle - **DECLARES_PROPERTY** -> messenger.doc_loaders.settings_set._ReceiverInBattle.name (Runtime property descriptor)
- messenger.doc_loaders.settings_set._ReceiverInBattle - **DECLARES_PROPERTY** -> messenger.doc_loaders.settings_set._ReceiverInBattle.label (Runtime property descriptor)
- messenger.doc_loaders.settings_set._ReceiverInBattle - **DECLARES_PROPERTY** -> messenger.doc_loaders.settings_set._ReceiverInBattle.order (Runtime property descriptor)
- messenger.doc_loaders.settings_set - **IMPORTS** -> messenger.doc_loaders._xml_helpers (Runtime module namespace reference)