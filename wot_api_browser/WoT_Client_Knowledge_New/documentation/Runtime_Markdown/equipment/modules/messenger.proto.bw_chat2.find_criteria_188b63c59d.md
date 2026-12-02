# messenger.proto.bw_chat2.find_criteria

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw_chat2.find_criteria
- **Objects:** 14
- **Updated:** 2026-12-02 11:21:56

## Objects

### messenger.proto.bw_chat2.find_criteria

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/find_criteria.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_CHANNEL", 
    "BWBattleChannelFindCriteria", 
    "BWChatTypeFindCriteria", 
    "BWPrebattleChannelFindCriteria", 
    "IEntityFindCriteria", 
    "PREBATTLE_TYPE", 
    "PROTO_TYPE", 
    "absolute_import", 
    "channel_num_gen"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.find_criteria.BATTLE_CHANNEL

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

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.find_criteria.BATTLE_CHANNEL._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_ITEM(initFlag, name, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.find_criteria.BATTLE_CHANNEL"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.find_criteria.BATTLE_CHANNEL.isInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.find_criteria.BATTLE_CHANNEL"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.find_criteria.BWBattleChannelFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.find_criteria.BWBattleChannelFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.find_criteria.BWBattleChannelFindCriteria"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.find_criteria.BWChatTypeFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.find_criteria.BWChatTypeFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.find_criteria.BWChatTypeFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.find_criteria.BWPrebattleChannelFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.find_criteria.BWPrebattleChannelFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.find_criteria.BWPrebattleChannelFindCriteria"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.find_criteria.IEntityFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.find_criteria.IEntityFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.find_criteria.IEntityFindCriteria"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.find_criteria.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.find_criteria.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.bw_chat2.find_criteria.BATTLE_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.find_criteria.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.proto.bw_chat2.find_criteria.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.proto.bw_chat2.find_criteria.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.proto.bw_chat2.find_criteria.BATTLE_CHANNEL._ITEM (Runtime class dictionary)
- messenger.proto.bw_chat2.find_criteria.BWBattleChannelFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.bw_chat2.find_criteria.BWBattleChannelFindCriteria - **DECLARES_METHOD** -> messenger.proto.bw_chat2.find_criteria.BWBattleChannelFindCriteria.filter (Runtime class dictionary)
- messenger.proto.bw_chat2.find_criteria.BWPrebattleChannelFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.bw_chat2.find_criteria.BWPrebattleChannelFindCriteria - **DECLARES_METHOD** -> messenger.proto.bw_chat2.find_criteria.BWPrebattleChannelFindCriteria.filter (Runtime class dictionary)
- messenger.proto.bw_chat2.find_criteria.IEntityFindCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.find_criteria.IEntityFindCriteria - **DECLARES_METHOD** -> messenger.proto.bw_chat2.find_criteria.IEntityFindCriteria.filter (Runtime class dictionary)
- messenger.proto.bw_chat2.find_criteria.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.find_criteria - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)
- messenger.proto.bw_chat2.find_criteria.BWChatTypeFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.bw_chat2.find_criteria.BWChatTypeFindCriteria - **DECLARES_METHOD** -> messenger.proto.bw_chat2.find_criteria.BWChatTypeFindCriteria.filter (Runtime class dictionary)