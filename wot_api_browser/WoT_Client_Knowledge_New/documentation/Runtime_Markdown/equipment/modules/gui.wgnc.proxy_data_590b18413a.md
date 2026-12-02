# gui.wgnc.proxy_data

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.proxy_data
- **Objects:** 220
- **Updated:** 2026-12-02 11:18:05

## Objects

### gui.wgnc.proxy_data

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/proxy_data.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "BecomeRecruiterItem", 
    "ClanAppAcceptedActionItem", 
    "ClanAppAcceptedItem", 
    "ClanAppDeclinedActionItem", 
    "ClanAppDeclinedItem", 
    "ClanApplicationItem", 
    "ClanInviteAcceptedItem", 
    "ClanInviteDeclinedItem", 
    "ClanInviteItem", 
    "ClanInvitesCreatedItem", 
    "ClanSupplyQuestUpdateMessage", 
    "IBrowserController", 
    "IClanNotificationController", 
    "ILoginManager", 
    "IPromoController", 
    "IPromoLogger", 
    "IReferralProgramController", 
    "ISystemMessages", 
    "MENU", 
    "PaymentMethodChangeItem", 
    "PromoLogActions", 
    "PromoLogSourceType", 
    "ProxyDataHolder", 
    "SCH_CLIENT_MSG_TYPE", 
    "ShowAuctionBelowCompetitiveRateMessage", 
    "ShowAuctionLostRateMessage", 
    "ShowAuctionRateErrorMessage", 
    "ShowInBrowserItem", 
    "ShowMapboxEventEndedMessage", 
    "ShowMapboxEventStartedMessage", 
    "ShowMapboxRewardReceivedMessage", 
    "ShowMapboxSurveyAvailableMessage", 
    "ShowReferralWindowItem", 
    "ShowTeaserItem", 
    "UpdateClanNotificationItem", 
    "UpdateRefferalBubbleItem", 
    "WGNC_DATA_PROXY_TYPE", 
    "WebHandlersContainer", 
    "_ClanApplicationActionItem", 
    "_ClanBaseAooItem", 
    "_ClanInviteActionResultItem", 
    "_ClanPersonalAppItem", 
    "_ProxyDataItem", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "g_wgncEvents", 
    "getAccountDatabaseID", 
    "getReferralProgramURL", 
    "logging", 
    "pushBelowCompetitiveRateMessage", 
    "pushRateErrorMessage", 
    "showPaymentMethodLinkNotification", 
    "showPaymentMethodUnlinkNotification", 
    "showRecruiterAward", 
    "showReferralProgramWindow"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.BecomeRecruiterItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.BecomeRecruiterItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.BecomeRecruiterItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.BecomeRecruiterItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.BecomeRecruiterItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ClanAppAcceptedActionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanApplicationActionItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanAppAcceptedActionItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanAppAcceptedActionItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanAppAcceptedItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanPersonalAppItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanAppAcceptedItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanAppAcceptedItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanAppDeclinedActionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanApplicationActionItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanAppDeclinedActionItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanAppDeclinedActionItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanAppDeclinedItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanPersonalAppItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanAppDeclinedItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanAppDeclinedItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanApplicationItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getAccountID", 
    "getActiveApplicationsCount", 
    "getApplicationID", 
    "getID", 
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanBaseAooItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanApplicationItem.getAccountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanApplicationItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanApplicationItem.getActiveApplicationsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanApplicationItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanApplicationItem.getApplicationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanApplicationItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanApplicationItem.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanApplicationItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanApplicationItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanApplicationItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data.ClanInviteAcceptedItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanInviteActionResultItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteAcceptedItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteAcceptedItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteDeclinedItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanInviteActionResultItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteDeclinedItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteDeclinedItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getAccountDbID", 
    "getActiveInvitesCount", 
    "getClanId", 
    "getClanName", 
    "getClanTag", 
    "getID", 
    "getInviteId", 
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ClanBaseAooItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteItem.getAccountDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteItem.getActiveInvitesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteItem.getClanId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteItem.getClanName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteItem.getClanTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteItem.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteItem.getInviteId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInviteItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInviteItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInvitesCreatedItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getAccountIDs", 
    "getInviteIds", 
    "getNewInvitesCount", 
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInvitesCreatedItem.getAccountIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInvitesCreatedItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInvitesCreatedItem.getInviteIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInvitesCreatedItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInvitesCreatedItem.getNewInvitesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInvitesCreatedItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanInvitesCreatedItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanInvitesCreatedItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getName", 
    "getProgress", 
    "getStatus", 
    "getType"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Missions and Objectives

### gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage"
}

**Additional Topics:** Clans and Team Play, User Interface, Missions and Objectives

### gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage"
}

**Additional Topics:** Clans and Team Play, User Interface, Missions and Objectives

### gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage"
}

**Additional Topics:** Clans and Team Play, User Interface, Missions and Objectives

### gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage"
}

**Additional Topics:** Clans and Team Play, User Interface, Missions and Objectives

### gui.wgnc.proxy_data.IBrowserController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgnc.proxy_data.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IBrowserController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgnc.proxy_data.IClanNotificationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.IClanNotificationController.getCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, User Interface

### gui.wgnc.proxy_data.IClanNotificationController.resetCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, User Interface

### gui.wgnc.proxy_data.IClanNotificationController.setCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, User Interface

### gui.wgnc.proxy_data.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.wgnc.proxy_data.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.proxy_data.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.wgnc.proxy_data.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ILoginManager"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.IPromoController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IPromoController.getPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IPromoController.getUrlWithAuthParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### gui.wgnc.proxy_data.IPromoController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IPromoController.isPromoOpen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IPromoController.isTeaserOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IPromoController.setNewTeaserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IPromoController.setUnreadPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IPromoController.showFieldPost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IPromoController.showLastTeaserPromo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IPromoController.showPromo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IPromoController.subscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgnc.proxy_data.IPromoController.unsubscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgnc.proxy_data.IPromoLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.proxy_data.IPromoLogger.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.proxy_data.IPromoLogger.getLoggingFuture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoLogger"
}

**Additional Topics:** Logging and Diagnostics, User Interface

### gui.wgnc.proxy_data.IPromoLogger.logAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.proxy_data.IPromoLogger.logTeaserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IPromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.proxy_data.IReferralProgramController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getBubbleCount", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onReferralProgramUpdated", 
    "onReferralStateChanged", 
    "setReferralHardDisabled", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IReferralProgramController.getBubbleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IReferralProgramController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IReferralProgramController.isFirstIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IReferralProgramController.isNewReferralSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IReferralProgramController.setReferralHardDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDisabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.IReferralProgramController.updateBubble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.IReferralProgramController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgnc.proxy_data.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.wgnc.proxy_data.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration

### gui.wgnc.proxy_data.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.wgnc.proxy_data.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.proxy_data.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.wgnc.proxy_data.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.wgnc.proxy_data.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.wgnc.proxy_data.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgnc.proxy_data.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgnc.proxy_data.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgnc.proxy_data.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgnc.proxy_data.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgnc.proxy_data.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgnc.proxy_data.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgnc.proxy_data.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgnc.proxy_data.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### gui.wgnc.proxy_data.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.wgnc.proxy_data.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### gui.wgnc.proxy_data.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.wgnc.proxy_data.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.wgnc.proxy_data.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.wgnc.proxy_data.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.wgnc.proxy_data.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.wgnc.proxy_data.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.wgnc.proxy_data.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.wgnc.proxy_data.PaymentMethodChangeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.PaymentMethodChangeItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.PaymentMethodChangeItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.PaymentMethodChangeItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.PaymentMethodChangeItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.PromoLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSED_BY_USER", 
    "GET_MOST_IMPORTANT", 
    "KILLED_BY_SYSTEM", 
    "OPEN_FROM_MENU", 
    "OPEN_FROM_TEASER", 
    "OPEN_IN_OLD", 
    "RECEIVED_WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.PromoLogSourceType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "FIRST_LOGIN", 
    "PRMP", 
    "SSE", 
    "WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ProxyDataHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "all", 
    "getItemByType", 
    "hasItemType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ProxyDataHolder.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ProxyDataHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ProxyDataHolder.getItemByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ProxyDataHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ProxyDataHolder.hasItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ProxyDataHolder"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ShowAuctionBelowCompetitiveRateMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowAuctionLostRateMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShowAuctionLostRateMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowAuctionLostRateMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionLostRateMessage"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowAuctionLostRateMessage.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionLostRateMessage"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowAuctionRateErrorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ShowAuctionRateErrorMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowAuctionRateErrorMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionRateErrorMessage"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowAuctionRateErrorMessage.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowAuctionRateErrorMessage"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowInBrowserItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ShowInBrowserItem__getTitle", 
    "browserCtrl", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem", 
    "gui.wgnc.common.WebHandlersContainer"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowInBrowserItem._ShowInBrowserItem__getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowInBrowserItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowInBrowserItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowInBrowserItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowInBrowserItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowInBrowserItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowMapboxEventEndedMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ShowMapboxEventEndedMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data.ShowMapboxEventEndedMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxEventEndedMessage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data.ShowMapboxEventEndedMessage.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxEventEndedMessage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data.ShowMapboxEventStartedMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ShowMapboxEventStartedMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data.ShowMapboxEventStartedMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxEventStartedMessage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data.ShowMapboxEventStartedMessage.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxEventStartedMessage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShowMapboxRewardReceivedMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShowMapboxSurveyAvailableMessage__systemMessages", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowReferralWindowItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowReferralWindowItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowReferralWindowItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowReferralWindowItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowReferralWindowItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowTeaserItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_loginManager", 
    "_promoCtrl", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowTeaserItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowTeaserItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.ShowTeaserItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.ShowTeaserItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.UpdateClanNotificationItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_notificationCtrl", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.UpdateClanNotificationItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.UpdateClanNotificationItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.UpdateClanNotificationItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.UpdateClanNotificationItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data.UpdateRefferalBubbleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_referralCtrl", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.UpdateRefferalBubbleItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.UpdateRefferalBubbleItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.UpdateRefferalBubbleItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.UpdateRefferalBubbleItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.WGNC_DATA_PROXY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BECOME_RECRUITER", 
    "CLAN_APP", 
    "CLAN_APP_ACCEPTED", 
    "CLAN_APP_ACCEPTED_FOR_MEMBERS", 
    "CLAN_APP_DECLINED", 
    "CLAN_APP_DECLINED_FOR_MEMBERS", 
    "CLAN_INVITE", 
    "CLAN_INVITES_CREATED", 
    "CLAN_INVITE_ACCEPTED", 
    "CLAN_INVITE_DECLINED", 
    "CLAN_SUPPLY_QUEST_UPDATE", 
    "INTEGRATED_AUCTION_RATE_BELOW_COMPETITIVE", 
    "INTEGRATED_AUCTION_RATE_ERROR", 
    "INTEGRATED_AUCTION_RATE_LOST", 
    "MAPBOX_EVENT_ENDED_NOTIFICATION", 
    "MAPBOX_EVENT_STARTED_NOTIFICATION", 
    "MAPBOX_REWARD_RECEIVED_NOTIFICATION", 
    "MAPBOX_SURVEY_AVAILABLE_NOTIFICATION", 
    "PAYMENT_METHOD_CHANGE_NOTIFICATION", 
    "SHOW_IN_BROWSER", 
    "SHOW_PROMO_TEASER", 
    "SHOW_REFERRAL_WINDOW", 
    "UNDEFINED", 
    "UPDATE_CLAN_NOTIFICATION", 
    "UPDATE_REFERRAL_BUBBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.WebHandlersContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_webHandlers", 
    "addWebHandler", 
    "getWebHandler", 
    "removeWebHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data.WebHandlersContainer.addWebHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.WebHandlersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data.WebHandlersContainer.getWebHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.WebHandlersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data.WebHandlersContainer.removeWebHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data.WebHandlersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.proxy_data._ClanApplicationActionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAccountID", 
    "getApplicationID"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data._ClanApplicationActionItem.getAccountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ClanApplicationActionItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data._ClanApplicationActionItem.getApplicationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ClanApplicationActionItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data._ClanBaseAooItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getID"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data._ClanBaseAooItem.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ClanBaseAooItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data._ClanInviteActionResultItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getAccountID", 
    "getID", 
    "getInviteId"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data._ClanInviteActionResultItem.getAccountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ClanInviteActionResultItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data._ClanInviteActionResultItem.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ClanInviteActionResultItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data._ClanInviteActionResultItem.getInviteId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ClanInviteActionResultItem"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgnc.proxy_data._ClanPersonalAppItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getApplicationId", 
    "getClanId", 
    "getClanName", 
    "getClanTag"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data._ClanPersonalAppItem.getApplicationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ClanPersonalAppItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data._ClanPersonalAppItem.getClanId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ClanPersonalAppItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data._ClanPersonalAppItem.getClanName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ClanPersonalAppItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data._ClanPersonalAppItem.getClanTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ClanPersonalAppItem"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgnc.proxy_data._ProxyDataItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getType", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data._ProxyDataItem.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ProxyDataItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data._ProxyDataItem.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.proxy_data._ProxyDataItem"
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.proxy_data.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.wgnc.proxy_data.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.getReferralProgramURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.pushBelowCompetitiveRateMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.pushRateErrorMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.showPaymentMethodLinkNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.proxy_data.showPaymentMethodUnlinkNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.wgnc.proxy_data.showRecruiterAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgnc.proxy_data.showReferralProgramWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.wgnc.proxy_data.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.writePreferences (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_PROPERTY** -> gui.wgnc.proxy_data.ILoginManager.servers (Runtime property descriptor)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.fini (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_PROPERTY** -> gui.wgnc.proxy_data.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_PROPERTY** -> gui.wgnc.proxy_data.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.init (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.stopWgc (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.getPreference (Runtime class dictionary)
- gui.wgnc.proxy_data.ILoginManager - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxEventEndedMessage - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowMapboxEventEndedMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowMapboxEventEndedMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxEventEndedMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowMapboxEventEndedMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.PromoLogSourceType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowReferralWindowItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowReferralWindowItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowReferralWindowItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowReferralWindowItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowReferralWindowItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getStatus (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getProgress (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getName (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanSupplyQuestUpdateMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanAppAcceptedItem - **INHERITS** -> gui.wgnc.proxy_data._ClanPersonalAppItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanAppAcceptedItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanAppAcceptedItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteAcceptedItem - **INHERITS** -> gui.wgnc.proxy_data._ClanInviteActionResultItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanInviteAcceptedItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInviteAcceptedItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.proxy_data.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IBrowserController.load (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IBrowserController.getBrowser (Runtime class dictionary)
- gui.wgnc.proxy_data.IBrowserController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IBrowserController.delBrowser (Runtime class dictionary)
- gui.wgnc.proxy_data.UpdateRefferalBubbleItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.UpdateRefferalBubbleItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.UpdateRefferalBubbleItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.UpdateRefferalBubbleItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.UpdateRefferalBubbleItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.UpdateClanNotificationItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.UpdateClanNotificationItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.UpdateClanNotificationItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.UpdateClanNotificationItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.UpdateClanNotificationItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanAppDeclinedItem - **INHERITS** -> gui.wgnc.proxy_data._ClanPersonalAppItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanAppDeclinedItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanAppDeclinedItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionRateErrorMessage - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowAuctionRateErrorMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowAuctionRateErrorMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionRateErrorMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowAuctionRateErrorMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.IPromoLogger - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoLogger.fini (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoLogger - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoLogger.logTeaserAction (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoLogger - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoLogger.logAction (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoLogger - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteDeclinedItem - **INHERITS** -> gui.wgnc.proxy_data._ClanInviteActionResultItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanInviteDeclinedItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInviteDeclinedItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.wgnc.proxy_data.WebHandlersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.WebHandlersContainer - **DECLARES_METHOD** -> gui.wgnc.proxy_data.WebHandlersContainer.addWebHandler (Runtime class dictionary)
- gui.wgnc.proxy_data.WebHandlersContainer - **DECLARES_METHOD** -> gui.wgnc.proxy_data.WebHandlersContainer.removeWebHandler (Runtime class dictionary)
- gui.wgnc.proxy_data.WebHandlersContainer - **DECLARES_METHOD** -> gui.wgnc.proxy_data.WebHandlersContainer.getWebHandler (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowAuctionBelowCompetitiveRateMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem - **INHERITS** -> gui.wgnc.proxy_data._ClanBaseAooItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanInviteItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInviteItem.getClanName (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInviteItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInviteItem.getActiveInvitesCount (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInviteItem.getClanTag (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInviteItem.getID (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInviteItem.getAccountDbID (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInviteItem.getClanId (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInviteItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInviteItem.getInviteId (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowInBrowserItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowInBrowserItem - **INHERITS** -> gui.wgnc.common.WebHandlersContainer (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowInBrowserItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowInBrowserItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowInBrowserItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowInBrowserItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowInBrowserItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowInBrowserItem._ShowInBrowserItem__getTitle (Runtime class dictionary)
- gui.wgnc.proxy_data - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgnc.proxy_data.ClanAppDeclinedActionItem - **INHERITS** -> gui.wgnc.proxy_data._ClanApplicationActionItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanAppDeclinedActionItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanAppDeclinedActionItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ProxyDataHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.ProxyDataHolder - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ProxyDataHolder.hasItemType (Runtime class dictionary)
- gui.wgnc.proxy_data.ProxyDataHolder - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ProxyDataHolder.getItemByType (Runtime class dictionary)
- gui.wgnc.proxy_data.ProxyDataHolder - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ProxyDataHolder.all (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowMapboxRewardReceivedMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanApplicationItem - **INHERITS** -> gui.wgnc.proxy_data._ClanBaseAooItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanApplicationItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanApplicationItem.getActiveApplicationsCount (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanApplicationItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanApplicationItem.getAccountID (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanApplicationItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanApplicationItem.getID (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanApplicationItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanApplicationItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanApplicationItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanApplicationItem.getApplicationID (Runtime class dictionary)
- gui.wgnc.proxy_data.PromoLogActions - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowMapboxSurveyAvailableMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanBaseAooItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data._ClanBaseAooItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ClanBaseAooItem.getID (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanInviteActionResultItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data._ClanInviteActionResultItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ClanInviteActionResultItem.getID (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanInviteActionResultItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ClanInviteActionResultItem.getAccountID (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanInviteActionResultItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ClanInviteActionResultItem.getInviteId (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowTeaserItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowTeaserItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowTeaserItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowTeaserItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowTeaserItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoController.showPromo (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_PROPERTY** -> gui.wgnc.proxy_data.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoController.isActive (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoController.getPromoCount (Runtime class dictionary)
- gui.wgnc.proxy_data.IPromoController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IPromoController.showFieldPost (Runtime class dictionary)
- gui.wgnc.proxy_data.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data._ProxyDataItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data._ProxyDataItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ProxyDataItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data._ProxyDataItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ProxyDataItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanAppAcceptedActionItem - **INHERITS** -> gui.wgnc.proxy_data._ClanApplicationActionItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanAppAcceptedActionItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanAppAcceptedActionItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.IReferralProgramController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.proxy_data.IReferralProgramController - **DECLARES_PROPERTY** -> gui.wgnc.proxy_data.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- gui.wgnc.proxy_data.IReferralProgramController - **DECLARES_PROPERTY** -> gui.wgnc.proxy_data.IReferralProgramController.isEnabled (Runtime property descriptor)
- gui.wgnc.proxy_data.IReferralProgramController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- gui.wgnc.proxy_data.IReferralProgramController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IReferralProgramController.updateBubble (Runtime class dictionary)
- gui.wgnc.proxy_data.IReferralProgramController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- gui.wgnc.proxy_data.IReferralProgramController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanApplicationActionItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data._ClanApplicationActionItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ClanApplicationActionItem.getApplicationID (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanApplicationActionItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ClanApplicationActionItem.getAccountID (Runtime class dictionary)
- gui.wgnc.proxy_data - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.wgnc.proxy_data.PaymentMethodChangeItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.PaymentMethodChangeItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.PaymentMethodChangeItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.PaymentMethodChangeItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.PaymentMethodChangeItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.header_level (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.browser_customtitle (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.nations (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.tank_params (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.datetime_months_full (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.contextmenu (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.tankmen (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.internetProviderTariff (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.denunciation (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.datetime_months (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.classesShort (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.loading_battletypes (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.internetProviderName (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.levels_roman (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.levels (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.datetime_months_short (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.header_vehicletype (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.wgnc.proxy_data.MENU - **DECLARES_METHOD** -> gui.wgnc.proxy_data.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.wgnc.proxy_data.IClanNotificationController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.proxy_data.IClanNotificationController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IClanNotificationController.getCounters (Runtime class dictionary)
- gui.wgnc.proxy_data.IClanNotificationController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IClanNotificationController.setCounters (Runtime class dictionary)
- gui.wgnc.proxy_data.IClanNotificationController - **DECLARES_METHOD** -> gui.wgnc.proxy_data.IClanNotificationController.resetCounters (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionLostRateMessage - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowAuctionLostRateMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowAuctionLostRateMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowAuctionLostRateMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowAuctionLostRateMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.BecomeRecruiterItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.BecomeRecruiterItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.BecomeRecruiterItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.BecomeRecruiterItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.BecomeRecruiterItem.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInvitesCreatedItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ClanInvitesCreatedItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInvitesCreatedItem.getAccountIDs (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInvitesCreatedItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInvitesCreatedItem.getInviteIds (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInvitesCreatedItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInvitesCreatedItem.getType (Runtime class dictionary)
- gui.wgnc.proxy_data.ClanInvitesCreatedItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ClanInvitesCreatedItem.getNewInvitesCount (Runtime class dictionary)
- gui.wgnc.proxy_data.WGNC_DATA_PROXY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowMapboxEventStartedMessage - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data.ShowMapboxEventStartedMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowMapboxEventStartedMessage.show (Runtime class dictionary)
- gui.wgnc.proxy_data.ShowMapboxEventStartedMessage - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ShowMapboxEventStartedMessage.getType (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanPersonalAppItem - **INHERITS** -> gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.wgnc.proxy_data._ClanPersonalAppItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ClanPersonalAppItem.getClanName (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanPersonalAppItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ClanPersonalAppItem.getClanId (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanPersonalAppItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ClanPersonalAppItem.getClanTag (Runtime class dictionary)
- gui.wgnc.proxy_data._ClanPersonalAppItem - **DECLARES_METHOD** -> gui.wgnc.proxy_data._ClanPersonalAppItem.getApplicationId (Runtime class dictionary)
- gui.wgnc.proxy_data.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.proxy_data.ISystemMessages - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ISystemMessages.init (Runtime class dictionary)
- gui.wgnc.proxy_data.ISystemMessages - **DECLARES_PROPERTY** -> gui.wgnc.proxy_data.ISystemMessages.proto (Runtime property descriptor)
- gui.wgnc.proxy_data.ISystemMessages - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ISystemMessages.destroy (Runtime class dictionary)
- gui.wgnc.proxy_data.ISystemMessages - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.wgnc.proxy_data.ISystemMessages - **DECLARES_METHOD** -> gui.wgnc.proxy_data.ISystemMessages.pushI18nMessage (Runtime class dictionary)