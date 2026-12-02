# messenger.proto.bw_chat2.unit_chat_cmd

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw_chat2.unit_chat_cmd
- **Objects:** 24
- **Updated:** 2026-12-02 11:21:57

## Objects

### messenger.proto.bw_chat2.unit_chat_cmd

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "IUnitCommandFactory", 
    "OutChatCommand", 
    "PROTO_TYPE", 
    "ReceivedUnitChatCommand", 
    "UNIT_CHAT_COMMANDS", 
    "UNIT_CHAT_COMMANDS_BY_NAMES", 
    "UnitCommandFactory", 
    "_MINIMAP_CMD_ID", 
    "_OutCmdDecorator", 
    "_ReceivedCmdDecorator", 
    "absolute_import", 
    "cmd", 
    "cmdID", 
    "cmdName", 
    "messageArgs"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.unit_chat_cmd.IUnitCommandFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.unit_chat_cmd.OutChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.unit_chat_cmd.PROTO_TYPE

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

### messenger.proto.bw_chat2.unit_chat_cmd.ReceivedUnitChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createByAction", 
    "createByMapPos"
  ], 
  "bases": [
    "messenger.proto.interfaces.IUnitCommandFactory"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory.createByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory.createByMapPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.unit_chat_cmd._MINIMAP_CMD_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

131

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication, Battle Interface and HUD

### messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_name", 
    "getCommand", 
    "getID", 
    "getProtoType"
  ], 
  "bases": [
    "messenger.proto.entities.OutChatCommand"
  ]
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getProtoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_commandID", 
    "getCommandText", 
    "getID", 
    "getMapPosX", 
    "getMapPosY", 
    "getProtoType", 
    "isOnMinimap"
  ], 
  "bases": [
    "messenger.proto.entities.ReceivedUnitChatCommand"
  ]
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getCommandText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Social Features and Communication, Localization and Text, Python API and Object Model

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getMapPosX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getMapPosY

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getProtoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.isOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Social Features and Communication, Battle Interface and HUD, Python API and Object Model

### messenger.proto.bw_chat2.unit_chat_cmd.cmd

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "id", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "cooldownPeriod", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "msgText", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "messenger_common_chat2.UnitChatCommand"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.unit_chat_cmd.cmdID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

131

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.unit_chat_cmd.cmdName

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ATTENTIONTOCELL

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.unit_chat_cmd.messageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.bw_chat2.unit_chat_cmd.IUnitCommandFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd - **EXPOSES_RUNTIME_INSTANCE** -> messenger_common_chat2.UnitChatCommand (Instance found in module global namespace)
- messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator - **INHERITS** -> messenger.proto.entities.OutChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.unit_chat_cmd._OutCmdDecorator.getCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd.OutChatCommand - **INHERITS** -> messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory - **INHERITS** -> messenger.proto.interfaces.IUnitCommandFactory (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory.createByMapPos (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.unit_chat_cmd.UnitCommandFactory.createByAction (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd.ReceivedUnitChatCommand - **INHERITS** -> messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator - **INHERITS** -> messenger.proto.entities.ReceivedUnitChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getCommandText (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.isOnMinimap (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getMapPosX (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getMapPosY (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.unit_chat_cmd._ReceivedCmdDecorator.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.unit_chat_cmd.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)