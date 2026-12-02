# gui.impl.lobby.hangar.base.sound_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.impl.lobby.hangar.base.sound_constants
- **Objects:** 6
- **Updated:** 2026-12-02 11:12:05

## Objects

### gui.impl.lobby.hangar.base.sound_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/base/sound_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Enum", 
    "HangarSoundStates", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.sound_constants.Enum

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.sound_constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.sound_constants.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.sound_constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.sound_constants.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.sound_constants.HangarSoundStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ALL_VEHICLES_OFF", 
    "ALL_VEHICLES_ON", 
    "PLACE", 
    "PLACE_GARAGE", 
    "SPACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.sound_constants.HangarSoundStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.sound_constants.HangarSoundStates"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.base.sound_constants.HangarSoundStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.base.sound_constants.HangarSoundStates - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.sound_constants.HangarSoundStates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.base.sound_constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.sound_constants.Enum - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.sound_constants.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.base.sound_constants.Enum - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.sound_constants.Enum._convert (Runtime class dictionary)