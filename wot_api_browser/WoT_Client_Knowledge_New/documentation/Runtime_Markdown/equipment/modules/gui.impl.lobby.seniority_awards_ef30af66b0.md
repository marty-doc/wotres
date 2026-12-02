# gui.impl.lobby.seniority_awards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.seniority_awards
- **Objects:** 23
- **Updated:** 2026-12-02 11:13:13

## Objects

### gui.impl.lobby.seniority_awards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/seniority_awards/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AvailableTokensNotification", 
    "GFNotificationTemplates", 
    "ManualClaimNotification", 
    "R", 
    "VehicleSelectionNotification", 
    "absolute_import", 
    "notifications", 
    "registerGamefaceNotifications", 
    "seniority_awards_bonuses_packers", 
    "seniority_awards_helper", 
    "seniority_awards_sounds", 
    "seniority_awards_vehicles_view", 
    "seniority_reward_award_view", 
    "tooltip"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.AvailableTokensNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AvailableTokensNotification__getTimeLeft", 
    "_AvailableTokensNotification__onClick", 
    "_AvailableTokensNotification__onClose", 
    "_AvailableTokensNotification__seniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.AvailableTokensNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.AvailableTokensNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.AvailableTokensNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### gui.impl.lobby.seniority_awards.GFNotificationTemplates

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

### gui.impl.lobby.seniority_awards.ManualClaimNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ManualClaimNotification__onClick", 
    "_ManualClaimNotification__onClose", 
    "_ManualClaimNotification__seniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.ManualClaimNotification._ManualClaimNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.ManualClaimNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.ManualClaimNotification._ManualClaimNotification__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.ManualClaimNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.ManualClaimNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.ManualClaimNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.ManualClaimNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.ManualClaimNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.ManualClaimNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.ManualClaimNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### gui.impl.lobby.seniority_awards.R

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

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehicleSelectionNotification__onClick", 
    "_VehicleSelectionNotification__onClose", 
    "_VehicleSelectionNotification__seniorityAwardsController", 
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

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification._VehicleSelectionNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.VehicleSelectionNotification"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification._VehicleSelectionNotification__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.VehicleSelectionNotification"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.VehicleSelectionNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.VehicleSelectionNotification"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.VehicleSelectionNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.registerGamefaceNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gamefaceNotifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- gui.impl.lobby.seniority_awards - **IMPORTS** -> gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.VehicleSelectionNotification._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.VehicleSelectionNotification._VehicleSelectionNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.VehicleSelectionNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.VehicleSelectionNotification._VehicleSelectionNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.VehicleSelectionNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.AvailableTokensNotification._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.AvailableTokensNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.AvailableTokensNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards - **IMPORTS** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards - **IMPORTS** -> gui.impl.lobby.seniority_awards.notifications (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards - **IMPORTS** -> gui.impl.lobby.seniority_awards.seniority_awards_helper (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards - **IMPORTS** -> gui.impl.lobby.seniority_awards.seniority_reward_award_view (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards - **IMPORTS** -> gui.impl.lobby.seniority_awards.tooltip (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards - **IMPORTS** -> gui.impl.lobby.seniority_awards.seniority_awards_sounds (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.ManualClaimNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.ManualClaimNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.ManualClaimNotification._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.ManualClaimNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.ManualClaimNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.ManualClaimNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.ManualClaimNotification._ManualClaimNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.ManualClaimNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.ManualClaimNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.ManualClaimNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.ManualClaimNotification._ManualClaimNotification__onClick (Runtime class dictionary)