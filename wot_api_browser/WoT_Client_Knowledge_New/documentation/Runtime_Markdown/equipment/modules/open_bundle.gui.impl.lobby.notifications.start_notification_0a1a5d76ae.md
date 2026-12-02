# open_bundle.gui.impl.lobby.notifications.start_notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.gui.impl.lobby.notifications.start_notification
- **Objects:** 46
- **Updated:** 2026-12-02 11:22:20

## Objects

### open_bundle.gui.impl.lobby.notifications.start_notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/start_notification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IOpenBundleController", 
    "NotificationBase", 
    "StartNotification", 
    "StartNotificationModel", 
    "absolute_import", 
    "dependency", 
    "setStartNotificationShown", 
    "showOpenBundleMainView"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_NotificationBase__updatePrebattleControls", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_closeNotificationCenter", 
    "_finalize", 
    "_getEvents", 
    "_getPayload", 
    "_isPopUp", 
    "_linkageData", 
    "_onLoading", 
    "_update", 
    "linkageData"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase.linkageData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_StartNotification__onOpenBundle", 
    "_StartNotification__onSettingsChanged", 
    "_StartNotification__onStatusChanged", 
    "_StartNotification__openBundle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_update", 
    "bundleID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onOpenBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification.bundleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getBundleID", 
    "getBundleType", 
    "getIsButtonDisabled", 
    "onOpenBundle", 
    "setBundleID", 
    "setBundleType", 
    "setIsButtonDisabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getBundleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getBundleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setBundleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setBundleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.setStartNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.impl.lobby.notifications.start_notification.showOpenBundleMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

## Relationships

- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._update (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onStatusChanged (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._canNavigate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onOpenBundle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onSettingsChanged (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification.bundleID (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel._initialize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getIsButtonDisabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getBundleID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setBundleID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setIsButtonDisabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._update (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._canNavigate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase.linkageData (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._getPayload (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)