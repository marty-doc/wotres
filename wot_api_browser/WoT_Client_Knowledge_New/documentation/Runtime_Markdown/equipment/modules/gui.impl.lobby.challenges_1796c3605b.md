# gui.impl.lobby.challenges

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.challenges
- **Objects:** 38
- **Updated:** 2026-12-02 11:11:00

## Objects

### gui.impl.lobby.challenges

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/challenges/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ChallengesChallengeCompletedNotification", 
    "ChallengesFailNotification", 
    "ChallengesMissionCompletedNotification", 
    "ChallengesShieldUsedNotification", 
    "ChallengesStartNotification", 
    "GFNotificationTemplates", 
    "R", 
    "absolute_import", 
    "info_view", 
    "notifications", 
    "registerGamefaceNotifications", 
    "views_helpers"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ChallengesChallengeCompletedNotification__challenges", 
    "_ChallengesChallengeCompletedNotification__onChallengesChanged", 
    "_ChallengesChallengeCompletedNotification__onClick", 
    "_ChallengesChallengeCompletedNotification__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_update", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onChallengesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsData, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesFailNotification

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

### gui.impl.lobby.challenges.ChallengesFailNotification._ChallengesFailNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesFailNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesFailNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesFailNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesFailNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesFailNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesFailNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.ChallengesFailNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ChallengesMissionCompletedNotification__onClick", 
    "_ChallengesMissionCompletedNotification__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_update", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsData, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesShieldUsedNotification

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

### gui.impl.lobby.challenges.ChallengesShieldUsedNotification._ChallengesShieldUsedNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesShieldUsedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesShieldUsedNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesShieldUsedNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesShieldUsedNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesShieldUsedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesShieldUsedNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.ChallengesShieldUsedNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesStartNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ChallengesStartNotification__onClick", 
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

### gui.impl.lobby.challenges.ChallengesStartNotification._ChallengesStartNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesStartNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesStartNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesStartNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesStartNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.ChallengesStartNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.ChallengesStartNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.ChallengesStartNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### gui.impl.lobby.challenges.GFNotificationTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CHALLENGES_CHALLENGE_COMPLETED_NOTIFICATION", 
    "CHALLENGES_FAIL_NOTIFICATION", 
    "CHALLENGES_MISSION_COMPLETED_NOTIFICATION", 
    "CHALLENGES_SHIELD_USED_NOTIFICATION", 
    "CHALLENGES_START_NOTIFICATION", 
    "FREE_XP_VEHICLE_OBTAINED_NOTIFICATION", 
    "SENIORITY_AWARD_MANUAL_CLAIM_NOTIFICATION", 
    "SENIORITY_AWARD_TOKENS_NOTIFICATION", 
    "SENIORITY_AWARD_VEHICLE_SELECTION_NOTIFICATION", 
    "SKILL_TREE_PERK_AVAILABLE_NOTIFICATION", 
    "TEST_GF_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.lobby.challenges.registerGamefaceNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gamefaceNotifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- gui.impl.lobby.challenges.ChallengesShieldUsedNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.ChallengesShieldUsedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesShieldUsedNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesShieldUsedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesShieldUsedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesShieldUsedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesShieldUsedNotification._ChallengesShieldUsedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesShieldUsedNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.ChallengesShieldUsedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges - **IMPORTS** -> gui.impl.lobby.challenges.views_helpers (Runtime module namespace reference)
- gui.impl.lobby.challenges - **IMPORTS** -> gui.impl.lobby.challenges.info_view (Runtime module namespace reference)
- gui.impl.lobby.challenges - **IMPORTS** -> gui.impl.lobby.challenges.notifications (Runtime module namespace reference)
- gui.impl.lobby.challenges.ChallengesStartNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.ChallengesStartNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesStartNotification._ChallengesStartNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesStartNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesStartNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesStartNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesStartNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesStartNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.ChallengesStartNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.createToolTip (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onChallengesChanged (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__setRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesFailNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.ChallengesFailNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesFailNotification._ChallengesFailNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesFailNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesFailNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesFailNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.ChallengesFailNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.ChallengesFailNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesFailNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.createToolTip (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__setRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)