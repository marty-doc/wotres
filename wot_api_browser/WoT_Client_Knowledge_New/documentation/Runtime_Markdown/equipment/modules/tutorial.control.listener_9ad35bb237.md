# tutorial.control.listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.control.listener
- **Objects:** 28
- **Updated:** 2026-12-02 11:23:07

## Objects

### tutorial.control.listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/control/listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AppLoaderListener", 
    "GuiGlobalSpaceID", 
    "IAppLoader", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.control.listener.AppLoaderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_AppLoaderListener__onGUISpaceBeforeEnter", 
    "_AppLoaderListener__onGUISpaceEntered", 
    "_AppLoaderListener__onGUISpaceLeft", 
    "appLoader", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceBeforeEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.AppLoaderListener"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.AppLoaderListener"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.AppLoaderListener"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.AppLoaderListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.AppLoaderListener"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.AppLoaderListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.AppLoaderListener"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.GuiGlobalSpaceID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Events and Handlers

### tutorial.control.listener.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Events and Handlers

### tutorial.control.listener.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Events and Handlers

### tutorial.control.listener.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers

### tutorial.control.listener.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Events and Handlers

### tutorial.control.listener.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.control.listener.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Events and Handlers

## Relationships

- tutorial.control.listener - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- tutorial.control.listener.AppLoaderListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.listener.AppLoaderListener - **DECLARES_METHOD** -> tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceBeforeEnter (Runtime class dictionary)
- tutorial.control.listener.AppLoaderListener - **DECLARES_METHOD** -> tutorial.control.listener.AppLoaderListener.start (Runtime class dictionary)
- tutorial.control.listener.AppLoaderListener - **DECLARES_METHOD** -> tutorial.control.listener.AppLoaderListener.stop (Runtime class dictionary)
- tutorial.control.listener.AppLoaderListener - **DECLARES_METHOD** -> tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceLeft (Runtime class dictionary)
- tutorial.control.listener.AppLoaderListener - **DECLARES_METHOD** -> tutorial.control.listener.AppLoaderListener._AppLoaderListener__onGUISpaceEntered (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.changeSpace (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.getWaitingWorker (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.createBattle (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.switchAccountEntity (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.attachCursor (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.getAppStateID (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.fini (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.createLobby (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.detachCursor (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.showLobby (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.getSpaceID (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.syncCursor (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.destroyLobby (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.getDefBattleApp (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.init (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.getApp (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.handleKey (Runtime class dictionary)
- tutorial.control.listener.IAppLoader - **DECLARES_METHOD** -> tutorial.control.listener.IAppLoader.destroyBattle (Runtime class dictionary)
- tutorial.control.listener.GuiGlobalSpaceID - **INHERITS** -> __builtin__.object (Runtime class __bases__)