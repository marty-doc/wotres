# gui.impl.lobby.challenges.notifications.challenges_shield_used_notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.challenges.notifications.challenges_shield_used_notification
- **Objects:** 23
- **Updated:** 2026-12-02 11:11:01

## Objects

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/challenges/notifications/challenges_shield_used_notification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ChallengesShieldUsedModel", 
    "ChallengesShieldUsedNotification", 
    "NotificationBase", 
    "absolute_import", 
    "showChallenges"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getAttempts", 
    "getMissionID", 
    "onClick", 
    "setAttempts", 
    "setMissionID"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.getAttempts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.getMissionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.setAttempts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.setMissionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ChallengesShieldUsedNotification__onClick", 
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

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._ChallengesShieldUsedNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase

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

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase.linkageData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.showChallenges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (challengeID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._ChallengesShieldUsedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.setAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel._initialize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.setMissionID (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.getAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.getMissionID (Runtime class dictionary)