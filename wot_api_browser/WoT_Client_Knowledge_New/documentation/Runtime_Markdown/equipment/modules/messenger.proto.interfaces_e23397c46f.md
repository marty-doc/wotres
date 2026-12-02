# messenger.proto.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.interfaces
- **Objects:** 63
- **Updated:** 2026-12-02 11:21:57

## Objects

### messenger.proto.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "IBattleCommandFactory", 
    "IChatError", 
    "IChatMessage", 
    "IEntityFindCriteria", 
    "IProtoLimits", 
    "IProtoPlugin", 
    "IProtoSettings", 
    "ISearchHandler", 
    "ISearchProcessor", 
    "IUnitCommandFactory", 
    "IUserSearchLimits", 
    "IVOIPChatController", 
    "IVOIPChatProvider", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IBattleCommandFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "create4Reload", 
    "createByBaseIndexAndName", 
    "createByName", 
    "createByNameTarget", 
    "createByObjectiveIndex", 
    "createByPosition", 
    "createCancelReplyByName", 
    "createClearChatCommandsFromTarget", 
    "createReplyByName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.interfaces.IBattleCommandFactory.create4Reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCassetteClip, timeLeft, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.interfaces.IBattleCommandFactory.createByBaseIndexAndName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID, commandName, baseName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.interfaces.IBattleCommandFactory.createByName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.interfaces.IBattleCommandFactory.createByNameTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.interfaces.IBattleCommandFactory.createByObjectiveIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, isAtk, actionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Missions and Objectives, Social Features and Communication

### messenger.proto.interfaces.IBattleCommandFactory.createByPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.interfaces.IBattleCommandFactory.createCancelReplyByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replyID, replyType, replierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.interfaces.IBattleCommandFactory.createClearChatCommandsFromTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.interfaces.IBattleCommandFactory.createReplyByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replyID, replyType, replierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.interfaces.IChatError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getTitle", 
    "isModal"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IChatError.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IChatError"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IChatError.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IChatError"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IChatMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IChatMessage.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IChatMessage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IEntityFindCriteria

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

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.interfaces.IEntityFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IEntityFindCriteria"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.interfaces.IProtoLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMessageMaxLength"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IProtoLimits.getBroadcastCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IProtoLimits.getHistoryMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IProtoLimits.getMessageMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IProtoPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IProtoPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IProtoPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IProtoPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IProtoPlugin.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

**Additional Topics:** Replays and Battle Recording, Social Features and Communication

### messenger.proto.interfaces.IProtoPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IProtoPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IProtoPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IProtoPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.interfaces.IProtoSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "isEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.interfaces.IProtoSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.interfaces.IProtoSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.interfaces.IProtoSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IProtoSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.interfaces.ISearchHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onExcludeFromSearch", 
    "onSearchComplete", 
    "onSearchFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.interfaces.ISearchHandler.onExcludeFromSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.ISearchHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.interfaces.ISearchHandler.onSearchComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.ISearchHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.interfaces.ISearchHandler.onSearchFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.ISearchHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.interfaces.ISearchProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addHandler", 
    "find", 
    "getSearchResultLimit", 
    "removeHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.interfaces.ISearchProcessor.addHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.ISearchProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.interfaces.ISearchProcessor.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.ISearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.interfaces.ISearchProcessor.getSearchResultLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.ISearchProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.interfaces.ISearchProcessor.removeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.ISearchProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.proto.interfaces.IUnitCommandFactory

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

### messenger.proto.interfaces.IUserSearchLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMaxResultSize", 
    "getRequestCooldown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IUserSearchLimits.getMaxResultSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IUserSearchLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IUserSearchLimits.getRequestCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IUserSearchLimits"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### messenger.proto.interfaces.IVOIPChatController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "enableCurrentChannel", 
    "invalidateInitialization", 
    "isCurrentChannelEnabled", 
    "isPlayerSpeaking", 
    "isReady", 
    "isVOIPEnabled", 
    "isVivox", 
    "requestCaptureDevices", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.interfaces.IVOIPChatController.enableCurrentChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.interfaces.IVOIPChatController.invalidateInitialization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Security and Validation

### messenger.proto.interfaces.IVOIPChatController.isCurrentChannelEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.interfaces.IVOIPChatController.isPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.interfaces.IVOIPChatController.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.interfaces.IVOIPChatController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.interfaces.IVOIPChatController.isVivox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.interfaces.IVOIPChatController.requestCaptureDevices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Entities and Components, Missions and Objectives

### messenger.proto.interfaces.IVOIPChatController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.interfaces.IVOIPChatController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.interfaces.IVOIPChatProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getChannelParams", 
    "logVivoxLogin", 
    "requestCredentials"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IVOIPChatProvider.getChannelParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IVOIPChatProvider.logVivoxLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.interfaces.IVOIPChatProvider.requestCredentials

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.interfaces.IVOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

## Relationships

- messenger.proto.interfaces.IChatMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IChatMessage - **DECLARES_METHOD** -> messenger.proto.interfaces.IChatMessage.getMessage (Runtime class dictionary)
- messenger.proto.interfaces.IUnitCommandFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IUserSearchLimits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IUserSearchLimits - **DECLARES_METHOD** -> messenger.proto.interfaces.IUserSearchLimits.getRequestCooldown (Runtime class dictionary)
- messenger.proto.interfaces.IUserSearchLimits - **DECLARES_METHOD** -> messenger.proto.interfaces.IUserSearchLimits.getMaxResultSize (Runtime class dictionary)
- messenger.proto.interfaces.IChatError - **INHERITS** -> messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- messenger.proto.interfaces.IChatError - **DECLARES_METHOD** -> messenger.proto.interfaces.IChatError.isModal (Runtime class dictionary)
- messenger.proto.interfaces.IChatError - **DECLARES_METHOD** -> messenger.proto.interfaces.IChatError.getTitle (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.interfaces.ISearchHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.ISearchHandler - **DECLARES_METHOD** -> messenger.proto.interfaces.ISearchHandler.onSearchComplete (Runtime class dictionary)
- messenger.proto.interfaces.ISearchHandler - **DECLARES_METHOD** -> messenger.proto.interfaces.ISearchHandler.onExcludeFromSearch (Runtime class dictionary)
- messenger.proto.interfaces.ISearchHandler - **DECLARES_METHOD** -> messenger.proto.interfaces.ISearchHandler.onSearchFailed (Runtime class dictionary)
- messenger.proto.interfaces.ISearchProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.ISearchProcessor - **DECLARES_METHOD** -> messenger.proto.interfaces.ISearchProcessor.removeHandler (Runtime class dictionary)
- messenger.proto.interfaces.ISearchProcessor - **DECLARES_METHOD** -> messenger.proto.interfaces.ISearchProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.interfaces.ISearchProcessor - **DECLARES_METHOD** -> messenger.proto.interfaces.ISearchProcessor.find (Runtime class dictionary)
- messenger.proto.interfaces.ISearchProcessor - **DECLARES_METHOD** -> messenger.proto.interfaces.ISearchProcessor.addHandler (Runtime class dictionary)
- messenger.proto.interfaces.IEntityFindCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IEntityFindCriteria - **DECLARES_METHOD** -> messenger.proto.interfaces.IEntityFindCriteria.filter (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.interfaces.IBattleCommandFactory.createByBaseIndexAndName (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.interfaces.IBattleCommandFactory.createByObjectiveIndex (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.interfaces.IBattleCommandFactory.createClearChatCommandsFromTarget (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.interfaces.IBattleCommandFactory.create4Reload (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.interfaces.IBattleCommandFactory.createReplyByName (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.interfaces.IBattleCommandFactory.createByPosition (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.interfaces.IBattleCommandFactory.createCancelReplyByName (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.interfaces.IBattleCommandFactory.createByName (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.interfaces.IBattleCommandFactory.createByNameTarget (Runtime class dictionary)
- messenger.proto.interfaces.IProtoSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoSettings.clear (Runtime class dictionary)
- messenger.proto.interfaces.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoSettings.isEnabled (Runtime class dictionary)
- messenger.proto.interfaces.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoSettings.update (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IVOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatProvider.requestCredentials (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatProvider.logVivoxLogin (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatProvider.getChannelParams (Runtime class dictionary)
- messenger.proto.interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- messenger.proto.interfaces.IVOIPChatController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatController.isVivox (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatController.stop (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatController.requestCaptureDevices (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatController.invalidateInitialization (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatController.start (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatController.isReady (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatController.isPlayerSpeaking (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatController.isCurrentChannelEnabled (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatController.isVOIPEnabled (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController - **DECLARES_METHOD** -> messenger.proto.interfaces.IVOIPChatController.enableCurrentChannel (Runtime class dictionary)
- messenger.proto.interfaces.IProtoLimits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.interfaces.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.interfaces.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.interfaces.IProtoLimits.getMessageMaxLength (Runtime class dictionary)