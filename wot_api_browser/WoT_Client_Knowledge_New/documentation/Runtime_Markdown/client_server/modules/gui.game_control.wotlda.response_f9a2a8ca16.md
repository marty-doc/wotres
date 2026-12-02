# gui.game_control.wotlda.response

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.game_control.wotlda.response
- **Objects:** 17
- **Updated:** 2026-12-02 11:05:39

## Objects

### gui.game_control.wotlda.response

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wotlda/response.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Dict", 
    "LAST_UPDATE_TIMESTAMP", 
    "Optional", 
    "SupportedWotldaLoadoutType", 
    "TYPE_CHECKING", 
    "WotldaResponse", 
    "absolute_import", 
    "httplib"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.response.Dict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.LAST_UPDATE_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

updated_at

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.SupportedWotldaLoadoutType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CREW", 
    "EASY_TANK_EQUIP", 
    "ONSLAUGHT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.SupportedWotldaLoadoutType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.response.SupportedWotldaLoadoutType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.WotldaResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getData", 
    "getLoadoutsByType", 
    "getTimestamp", 
    "hasRequestFailed", 
    "isNotModified", 
    "isServiceUnavailable", 
    "isSuccess", 
    "setException"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.WotldaResponse.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.WotldaResponse.getLoadoutsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.WotldaResponse.getTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.WotldaResponse.hasRequestFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.response.WotldaResponse.isNotModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.WotldaResponse.isServiceUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.WotldaResponse.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wotlda.response.WotldaResponse.setException

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exception)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- gui.game_control.wotlda.response - **IMPORTS** -> http.client (Runtime module namespace reference)
- gui.game_control.wotlda.response.WotldaResponse - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.response.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.response.WotldaResponse.isServiceUnavailable (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.response.WotldaResponse.getLoadoutsByType (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.response.WotldaResponse.setException (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.response.WotldaResponse.hasRequestFailed (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.response.WotldaResponse.isSuccess (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.response.WotldaResponse.getTimestamp (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.response.WotldaResponse.getData (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.response.WotldaResponse.isNotModified (Runtime class dictionary)
- gui.game_control.wotlda.response.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.wotlda.response.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.game_control.wotlda.response.Dict - **DECLARES_METHOD** -> gui.game_control.wotlda.response.Dict._gorg (Runtime class dictionary)
- gui.game_control.wotlda.response.SupportedWotldaLoadoutType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.response.SupportedWotldaLoadoutType - **DECLARES_METHOD** -> gui.game_control.wotlda.response.SupportedWotldaLoadoutType._member_type_ (Runtime class dictionary)