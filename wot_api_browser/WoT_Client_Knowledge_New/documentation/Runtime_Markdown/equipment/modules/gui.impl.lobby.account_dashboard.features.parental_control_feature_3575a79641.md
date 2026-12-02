# gui.impl.lobby.account_dashboard.features.parental_control_feature

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_dashboard.features.parental_control_feature
- **Objects:** 49
- **Updated:** 2026-12-02 11:10:24

## Objects

### gui.impl.lobby.account_dashboard.features.parental_control_feature

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_dashboard/features/parental_control_feature.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FeatureItem", 
    "IGameSessionController", 
    "IItemsCache", 
    "ParentControlInfoPopoverContent", 
    "ParentalControlFeature", 
    "dependency", 
    "replaceNoneKwargsModel"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.fill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ParentControlInfoPopoverContent__links", 
    "_ParentControlInfoPopoverContent__onLinkClicked", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent._ParentControlInfoPopoverContent__onLinkClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ParentalControlFeature__gameSession", 
    "_ParentalControlFeature__itemsCache", 
    "_ParentalControlFeature__onParentControlNotify", 
    "_ParentalControlFeature__update", 
    "_fillModel", 
    "createPopOverContent", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature._ParentalControlFeature__onParentControlNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature._ParentalControlFeature__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.parental_control_feature.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

## Relationships

- gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent._finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent._ParentControlInfoPopoverContent__onLinkClicked (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentControlInfoPopoverContent._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature._ParentalControlFeature__update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature._ParentalControlFeature__onParentControlNotify (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.parental_control_feature.ParentalControlFeature.createPopOverContent (Runtime class dictionary)