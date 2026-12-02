# messenger.gui.Scaleform.channels.xmpp

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.gui.Scaleform.channels.xmpp
- **Objects:** 4
- **Updated:** 2026-12-02 11:21:48

## Objects

### messenger.gui.Scaleform.channels.xmpp

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/channels/xmpp/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "LobbyControllersFactory", 
    "absolute_import", 
    "factories", 
    "lobby_controllers"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory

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

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

## Relationships

- messenger.gui.Scaleform.channels.xmpp - **IMPORTS** -> messenger.gui.Scaleform.channels.xmpp.lobby_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.xmpp - **IMPORTS** -> messenger.gui.Scaleform.channels.xmpp.factories (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory - **INHERITS** -> messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.xmpp.LobbyControllersFactory.factory (Runtime class dictionary)