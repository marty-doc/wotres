# gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper
- **Objects:** 15
- **Updated:** 2026-12-02 11:01:52

## Objects

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/server_events/token_converter_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "NamedTuple", 
    "TYPE_CHECKING", 
    "TokenConvertionData", 
    "TrackVisitor", 
    "absolute_import", 
    "convertTokens", 
    "convertTokensInBonusData", 
    "deepcopy", 
    "getBonusDataFromOneOfBonuses", 
    "round_py2_style_int", 
    "viewkeys", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.NamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typename, fields)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TokenConvertionData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TokenConvertionData"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onAllOf", 
    "onGroup", 
    "onOneOf"
  ], 
  "bases": [
    "optional_bonuses.NodeVisitor"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onAllOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor"
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor"
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onOneOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor"
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.convertTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token, bonusTokens, convertionData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.convertTokensInBonusData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, bonusData, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.getBonusDataFromOneOfBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor - **INHERITS** -> optional_bonuses.NodeVisitor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onOneOf (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onAllOf (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TokenConvertionData - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TokenConvertionData (Runtime class __bases__)