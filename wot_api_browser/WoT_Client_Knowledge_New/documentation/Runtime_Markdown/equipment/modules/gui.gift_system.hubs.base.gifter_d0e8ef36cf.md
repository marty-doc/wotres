# gui.gift_system.hubs.base.gifter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs.base.gifter
- **Objects:** 59
- **Updated:** 2026-12-02 11:05:48

## Objects

### gui.gift_system.hubs.base.gifter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/base/gifter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseHubSubsystem", 
    "GiftEventBaseGifter", 
    "GiftSystemSendGiftCtx", 
    "GifterResponseState", 
    "IGiftEventGifter", 
    "IWebController", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "isLongDisconnectedFromCenter", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.BaseHubSubsystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_settings", 
    "destroy", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.BaseHubSubsystem.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.BaseHubSubsystem"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.BaseHubSubsystem.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.BaseHubSubsystem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.BaseHubSubsystem.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.BaseHubSubsystem"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_GiftEventBaseGifter__doExternalRequest", 
    "_GiftEventBaseGifter__requestCtx", 
    "_GiftEventBaseGifter__responseCallback", 
    "_GiftEventBaseGifter__webController", 
    "_isRequestsEnabled", 
    "destroy", 
    "getActiveRequest", 
    "getRequestRestriction", 
    "sendGift"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.gifter.IGiftEventGifter"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter._isRequestsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.getActiveRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.getRequestRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.sendGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getEntitlementCode", 
    "getMetaInfo", 
    "getReceiverID", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getEntitlementCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getMetaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getReceiverID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GifterResponseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CENTER_DISCONNECTED", 
    "REQUESTS_DISABLED", 
    "REQUEST_IN_PROGRESS", 
    "WEB_FAILURE", 
    "WEB_SUCCESS", 
    "WGCG_NOT_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.GifterResponseState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.GifterResponseState"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IGiftEventGifter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getActiveRequest", 
    "getRequestRestriction", 
    "sendGift"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IGiftEventGifter.getActiveRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IGiftEventGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.gifter.IGiftEventGifter.getRequestRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IGiftEventGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.gifter.IGiftEventGifter.sendGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IGiftEventGifter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.gifter.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Security and Validation

### gui.gift_system.hubs.base.gifter.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.gifter.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.gifter.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.gifter.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.gifter.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.gift_system.hubs.base.gifter.isLongDisconnectedFromCenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isClanSyncRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getReceiverID (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isCaching (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getMetaInfo (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getRequestType (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getEntitlementCode (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getDataObj (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftSystemSendGiftCtx.getDefDataObj (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.BaseHubSubsystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter.BaseHubSubsystem - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.BaseHubSubsystem.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.BaseHubSubsystem - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.BaseHubSubsystem.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.BaseHubSubsystem - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.BaseHubSubsystem.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GifterResponseState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter.GifterResponseState - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GifterResponseState._member_type_ (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.invalidate (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.addListener (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.getAccountProfile (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.requestUsers (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.getClanCommonData (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.stop (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.getClanDbID (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.isLoggedOn (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.fini (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.sendRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.login (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.removeListener (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.getLimits (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.isAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.getClanDossier (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.resyncLogin (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.getWebRequester (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_PROPERTY** -> gui.gift_system.hubs.base.gifter.IWebController.isStarted (Runtime property descriptor)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.start (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.init (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.changeState (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.getStateID (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.onStateUpdated (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.isEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IWebController - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter - **INHERITS** -> gui.gift_system.hubs.base.gifter.IGiftEventGifter (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftEventBaseGifter._isRequestsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.getActiveRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.sendGift (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.GiftEventBaseGifter.getRequestRestriction (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.gift_system.hubs.base.gifter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.gift_system.hubs.base.gifter.IGiftEventGifter - **INHERITS** -> gui.gift_system.hubs.subsystems.BaseHubSubsystem (Runtime class __bases__)
- gui.gift_system.hubs.base.gifter.IGiftEventGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IGiftEventGifter.getActiveRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IGiftEventGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IGiftEventGifter.getRequestRestriction (Runtime class dictionary)
- gui.gift_system.hubs.base.gifter.IGiftEventGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.gifter.IGiftEventGifter.sendGift (Runtime class dictionary)