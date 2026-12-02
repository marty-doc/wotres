# gui.impl.lobby.challenges.notifications.challenges_fail_notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.challenges.notifications.challenges_fail_notification
- **Objects:** 21
- **Updated:** 2026-12-02 11:11:01

## Objects

### gui.impl.lobby.challenges.notifications.challenges_fail_notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/challenges/notifications/challenges_fail_notification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ChallengesFailModel", 
    "ChallengesFailNotification", 
    "NotificationBase", 
    "absolute_import", 
    "showChallenges"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getChallengeName", 
    "onClick", 
    "setChallengeName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel.getChallengeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel.setChallengeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ChallengesFailNotification__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification._ChallengesFailNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase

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

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase.linkageData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_fail_notification.showChallenges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (challengeID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification._ChallengesFailNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel.setChallengeName (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel.getChallengeName (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_fail_notification.ChallengesFailModel._initialize (Runtime class dictionary)