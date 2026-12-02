# battle_royale.messenger.formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.messenger.formatters
- **Objects:** 7
- **Updated:** 2026-12-02 10:57:48

## Objects

### battle_royale.messenger.formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/messenger/formatters/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BRProgressionSystemMessageFormatter", 
    "SYS_MESSAGE_TYPE", 
    "absolute_import", 
    "registerMessengerServerFormatter", 
    "registerMessengerServerFormatters", 
    "serverFormatters", 
    "service_channel"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BRProgressionSystemMessageFormatter__BATTLE_ROYALE_TEMPLATE", 
    "_BRProgressionSystemMessageFormatter__ST_PATRICK_TEMPLATE", 
    "_BRProgressionSystemMessageFormatter__battleRoyaleController", 
    "_format", 
    "_formatSingleStageCompletion", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy, Social Features and Communication

### battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy, Social Features and Communication

### battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter._formatSingleStageCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, stageInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy, Social Features and Communication

### battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy, Social Features and Communication

### battle_royale.messenger.formatters.registerMessengerServerFormatter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### battle_royale.messenger.formatters.registerMessengerServerFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

## Relationships

- battle_royale.messenger.formatters - **IMPORTS** -> battle_royale.messenger.formatters.service_channel (Runtime module namespace reference)
- battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter - **DECLARES_METHOD** -> battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter.format (Runtime class dictionary)
- battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter - **DECLARES_METHOD** -> battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter._format (Runtime class dictionary)
- battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter - **DECLARES_METHOD** -> battle_royale.messenger.formatters.BRProgressionSystemMessageFormatter._formatSingleStageCompletion (Runtime class dictionary)