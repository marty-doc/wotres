# messenger.gui.Scaleform.channels.bw_chat2

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.gui.Scaleform.channels.bw_chat2
- **Objects:** 7
- **Updated:** 2026-12-02 11:21:47

## Objects

### messenger.gui.Scaleform.channels.bw_chat2

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/channels/bw_chat2/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleControllersFactory", 
    "LobbyControllersFactory", 
    "absolute_import", 
    "battle_controllers", 
    "factories", 
    "lobby_controllers"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "channelsStorage", 
    "factory", 
    "init"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "channelsStorage", 
    "factory", 
    "init"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory"
}

**Additional Topics:** User Interface, Social Features and Communication, Entities and Components

### messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory"
}

**Additional Topics:** User Interface, Social Features and Communication, Entities and Components

## Relationships

- messenger.gui.Scaleform.channels.bw_chat2 - **IMPORTS** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory - **INHERITS** -> messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.BattleControllersFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2 - **IMPORTS** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2 - **IMPORTS** -> messenger.gui.Scaleform.channels.bw_chat2.factories (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory - **INHERITS** -> messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.LobbyControllersFactory.factory (Runtime class dictionary)