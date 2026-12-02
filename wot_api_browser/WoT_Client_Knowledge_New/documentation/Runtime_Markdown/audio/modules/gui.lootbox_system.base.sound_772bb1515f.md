# gui.lootbox_system.base.sound

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.lootbox_system.base.sound
- **Objects:** 21
- **Updated:** 2026-12-02 11:14:33

## Objects

### gui.lootbox_system.base.sound

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lootbox_system/base/sound.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "Enum", 
    "R", 
    "SoundGroups", 
    "TYPE_CHECKING", 
    "WWISE", 
    "_LootBoxesSounds", 
    "_getSound", 
    "_logger", 
    "_playAmbientOff", 
    "_playAmbientOn", 
    "_playSounds", 
    "backport", 
    "enterLootBoxesMultipleRewardState", 
    "enterLootBoxesSoundState", 
    "exitLootBoxesMultipleRewardState", 
    "exitLootBoxesSoundState", 
    "logging", 
    "playInfopageEnterSound", 
    "playInfopageExitSound", 
    "playVideoPauseSound", 
    "playVideoResumeSound", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound.Enum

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.sound.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.sound.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound._LootBoxesSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AMBIENT_OFF", 
    "AMBIENT_ON", 
    "INFOPAGE_ENTER", 
    "INFOPAGE_EXIT", 
    "STATE_GARAGE", 
    "STATE_GROUP", 
    "STATE_LOOTBOXES", 
    "STATE_OVERLAY_GROUP", 
    "STATE_REWARDS_ENTER", 
    "STATE_REWARDS_EXIT", 
    "VIDEO_PAUSE", 
    "VIDEO_RESUME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound._LootBoxesSounds._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.sound._LootBoxesSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound._getSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundName, eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### gui.lootbox_system.base.sound._playAmbientOff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound._playAmbientOn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound._playSounds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundNames, eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound.enterLootBoxesMultipleRewardState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.sound.enterLootBoxesSoundState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound.exitLootBoxesMultipleRewardState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.sound.exitLootBoxesSoundState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound.playInfopageEnterSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound.playInfopageExitSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound.playVideoPauseSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.lootbox_system.base.sound.playVideoResumeSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.lootbox_system.base.sound._LootBoxesSounds - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.lootbox_system.base.sound._LootBoxesSounds - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.lootbox_system.base.sound._LootBoxesSounds - **DECLARES_METHOD** -> gui.lootbox_system.base.sound._LootBoxesSounds._member_type_ (Runtime class dictionary)
- gui.lootbox_system.base.sound - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.lootbox_system.base.sound - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.lootbox_system.base.sound - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.lootbox_system.base.sound - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.lootbox_system.base.sound - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.lootbox_system.base.sound.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.sound.Enum - **DECLARES_METHOD** -> gui.lootbox_system.base.sound.Enum._member_type_ (Runtime class dictionary)
- gui.lootbox_system.base.sound.Enum - **DECLARES_METHOD** -> gui.lootbox_system.base.sound.Enum._convert (Runtime class dictionary)
- gui.lootbox_system.base.sound - **IMPORTS** -> typing (Runtime module namespace reference)