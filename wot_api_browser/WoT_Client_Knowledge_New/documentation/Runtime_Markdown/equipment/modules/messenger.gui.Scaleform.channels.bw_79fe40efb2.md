# messenger.gui.Scaleform.channels.bw

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.gui.Scaleform.channels.bw
- **Objects:** 4
- **Updated:** 2026-12-02 11:21:47

## Objects

### messenger.gui.Scaleform.channels.bw

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/channels/bw/__init__.pyc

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

### messenger.gui.Scaleform.channels.bw.LobbyControllersFactory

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

### messenger.gui.Scaleform.channels.bw.LobbyControllersFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.LobbyControllersFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.LobbyControllersFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.LobbyControllersFactory"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

## Relationships

- messenger.gui.Scaleform.channels.bw - **IMPORTS** -> messenger.gui.Scaleform.channels.bw.lobby_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw - **IMPORTS** -> messenger.gui.Scaleform.channels.bw.factories (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw.LobbyControllersFactory - **INHERITS** -> messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.LobbyControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.LobbyControllersFactory - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.LobbyControllersFactory.factory (Runtime class dictionary)