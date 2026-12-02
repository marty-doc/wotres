# messenger.gui.Scaleform.data.message_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.gui.Scaleform.data.message_formatters
- **Objects:** 20
- **Updated:** 2026-12-02 11:21:49

## Objects

### messenger.gui.Scaleform.data.message_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/data/message_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "BaseMessageFormatter", 
    "CommendationsMessageFormatter", 
    "DYN_SQUAD_TYPE", 
    "DynamicSquadMessageFormatter", 
    "ErrorMessageFormatter", 
    "FILL_COLORS", 
    "FairplayWarningMessageFormatter", 
    "WarningMessageFormatter", 
    "_MESSAGE_FORMATTERS_MAP", 
    "absolute_import", 
    "g_settings", 
    "getMessageFormatter"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.ACTION_MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getFillColor", 
    "getFormattedMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter.getFillColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter.getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getFillColor", 
    "getFormattedMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter.getFillColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter.getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.DYN_SQUAD_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALLY", 
    "ENEMY", 
    "OWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FONT_COLOR_GENERAL", 
    "FONT_COLOR_TEAM_SIDE_BASED", 
    "_DYN_SQUAD_IMAGE", 
    "getFillColor", 
    "getFormattedMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter.getFillColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter.getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getFormattedMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter.getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.FILL_COLORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BLACK", 
    "BROWN", 
    "GREEN", 
    "RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getFormattedMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter.getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FONT_COLOR_GENERAL", 
    "getFormattedMessage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter.getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Social Features and Communication

### messenger.gui.Scaleform.data.message_formatters.getMessageFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionMessage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter - **INHERITS** -> messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.message_formatters.FairplayWarningMessageFormatter.getFormattedMessage (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.DYN_SQUAD_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter.getFillColor (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter.getFormattedMessage (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter - **INHERITS** -> messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter.getFillColor (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.message_formatters.DynamicSquadMessageFormatter.getFormattedMessage (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter - **INHERITS** -> messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.message_formatters.ErrorMessageFormatter.getFormattedMessage (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.FILL_COLORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter - **INHERITS** -> messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter.getFillColor (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.message_formatters.CommendationsMessageFormatter.getFormattedMessage (Runtime class dictionary)
- messenger.gui.Scaleform.data.message_formatters.ACTION_MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter - **INHERITS** -> messenger.gui.Scaleform.data.message_formatters.BaseMessageFormatter (Runtime class __bases__)
- messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.message_formatters.WarningMessageFormatter.getFormattedMessage (Runtime class dictionary)