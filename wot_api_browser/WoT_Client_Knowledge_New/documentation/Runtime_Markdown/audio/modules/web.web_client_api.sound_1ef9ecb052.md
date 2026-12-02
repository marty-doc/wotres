# web.web_client_api.sound

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/web.web_client_api.sound
- **Objects:** 44
- **Updated:** 2026-12-02 11:23:46

## Objects

### web.web_client_api.sound

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/sound/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Field", 
    "HangarSoundWebApi", 
    "IAppLoader", 
    "SoundGroups", 
    "SoundStateWebApi", 
    "SoundWebApi", 
    "W2CSchema", 
    "WWISE", 
    "_HangarSoundSchema", 
    "_SoundSchema", 
    "_SoundStateSchema", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "viewitems", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.Field"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.Field"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.HangarSoundWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_hangarSoundFini", 
    "getHandlers", 
    "hangarSound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### web.web_client_api.sound.HangarSoundWebApi._hangarSoundFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.HangarSoundWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### web.web_client_api.sound.HangarSoundWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.HangarSoundWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### web.web_client_api.sound.HangarSoundWebApi.hangarSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.HangarSoundWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### web.web_client_api.sound.IAppLoader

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

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Damage and Destruction

### web.web_client_api.sound.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Damage and Destruction, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Crew and Skills, Entities and Components

### web.web_client_api.sound.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.sound.SoundStateWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ON_EXIT_STATES", 
    "_soundStateFini", 
    "getHandlers", 
    "setSoundState", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.SoundStateWebApi._soundStateFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.SoundStateWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.SoundStateWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.SoundStateWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.sound.SoundStateWebApi.setSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.SoundStateWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.SoundWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ENTER_EXIT_SOUND_MAPPING", 
    "_soundFini", 
    "getHandlers", 
    "sound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.SoundWebApi._soundFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.SoundWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.SoundWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.SoundWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.sound.SoundWebApi.sound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.sound.SoundWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound._HangarSoundSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "mute"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### web.web_client_api.sound._SoundSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "sound_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound._SoundStateSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "state_name", 
    "state_value"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### web.web_client_api.sound.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.sound.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.sound.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- web.web_client_api.sound._HangarSoundSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.sound.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound.Field - **DECLARES_METHOD** -> web.web_client_api.sound.Field.hasType (Runtime class dictionary)
- web.web_client_api.sound.Field - **DECLARES_METHOD** -> web.web_client_api.sound.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.sound.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.sound - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.sound._SoundStateSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.sound.SoundWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound.SoundWebApi - **DECLARES_METHOD** -> web.web_client_api.sound.SoundWebApi.sound (Runtime class dictionary)
- web.web_client_api.sound.SoundWebApi - **DECLARES_METHOD** -> web.web_client_api.sound.SoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.sound.SoundWebApi - **DECLARES_METHOD** -> web.web_client_api.sound.SoundWebApi._soundFini (Runtime class dictionary)
- web.web_client_api.sound.HangarSoundWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound.HangarSoundWebApi - **DECLARES_METHOD** -> web.web_client_api.sound.HangarSoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.sound.HangarSoundWebApi - **DECLARES_METHOD** -> web.web_client_api.sound.HangarSoundWebApi._hangarSoundFini (Runtime class dictionary)
- web.web_client_api.sound.HangarSoundWebApi - **DECLARES_METHOD** -> web.web_client_api.sound.HangarSoundWebApi.hangarSound (Runtime class dictionary)
- web.web_client_api.sound._SoundSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.sound.SoundStateWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound.SoundStateWebApi - **DECLARES_METHOD** -> web.web_client_api.sound.SoundStateWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.sound.SoundStateWebApi - **DECLARES_METHOD** -> web.web_client_api.sound.SoundStateWebApi._soundStateFini (Runtime class dictionary)
- web.web_client_api.sound.SoundStateWebApi - **DECLARES_METHOD** -> web.web_client_api.sound.SoundStateWebApi.setSoundState (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.changeSpace (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.getWaitingWorker (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.createBattle (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.switchAccountEntity (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.attachCursor (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.getAppStateID (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.fini (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.createLobby (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.detachCursor (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.showLobby (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.getSpaceID (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.syncCursor (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.destroyLobby (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.getDefBattleApp (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.init (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.getApp (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.handleKey (Runtime class dictionary)
- web.web_client_api.sound.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.sound.IAppLoader.destroyBattle (Runtime class dictionary)
- web.web_client_api.sound - **IMPORTS** -> WWISE (Runtime module namespace reference)
- web.web_client_api.sound - **IMPORTS** -> SoundGroups (Runtime module namespace reference)