# gui.impl.lobby.currency_reserves

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.currency_reserves
- **Objects:** 13
- **Updated:** 2026-12-02 11:11:40

## Objects

### gui.impl.lobby.currency_reserves

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/currency_reserves/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "FreeXPVehicleObtainedNotification", 
    "GFNotificationTemplates", 
    "R", 
    "absolute_import", 
    "currency_reserves_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "helpers", 
    "notifications", 
    "registerGamefaceNotifications", 
    "states"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_FreeXPVehicleObtainedNotification__onClick", 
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

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Vehicles

### gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._FreeXPVehicleObtainedNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Vehicles

### gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Vehicles

### gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### gui.impl.lobby.currency_reserves.GFNotificationTemplates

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

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.currency_reserves.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.currency_reserves.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.currency_reserves.registerGamefaceNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gamefaceNotifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

## Relationships

- gui.impl.lobby.currency_reserves - **IMPORTS** -> gui.impl.lobby.currency_reserves.states (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves - **IMPORTS** -> gui.impl.lobby.currency_reserves.currency_reserves_view (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves - **IMPORTS** -> gui.impl.lobby.currency_reserves.notifications (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.currency_reserves - **IMPORTS** -> gui.impl.lobby.currency_reserves.helpers (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._FreeXPVehicleObtainedNotification__onClick (Runtime class dictionary)