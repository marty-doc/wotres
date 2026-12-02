# one_time_gift.gui.impl.lobby

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.impl.lobby
- **Objects:** 13
- **Updated:** 2026-12-02 11:22:11

## Objects

### one_time_gift.gui.impl.lobby

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "OTG_REWARD_AVAILABLE_NOTIFICATION", 
    "R", 
    "RewardAvailableNotificationView", 
    "absolute_import", 
    "awards", 
    "branch_selection_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "intro_view", 
    "meta_view", 
    "navigation_presenter", 
    "registerGamefaceNotifications", 
    "reward_available_notification_view", 
    "seniority_awards_vehicles_view", 
    "seniority_reward_award_view", 
    "tooltips", 
    "wdr_seniority_awards_event_banner"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.OTG_REWARD_AVAILABLE_NOTIFICATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

OTGRewardAvailableNotification

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### one_time_gift.gui.impl.lobby.R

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

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_RewardAvailableNotificationView__onClaimReward", 
    "_RewardAvailableNotificationView__onClose", 
    "_RewardAvailableNotificationView__oneTimeGiftController", 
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

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._RewardAvailableNotificationView__onClaimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.RewardAvailableNotificationView"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._RewardAvailableNotificationView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.RewardAvailableNotificationView"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.RewardAvailableNotificationView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.RewardAvailableNotificationView"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.RewardAvailableNotificationView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### one_time_gift.gui.impl.lobby.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### one_time_gift.gui.impl.lobby.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.registerGamefaceNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gamefaceNotifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- one_time_gift.gui.impl.lobby - **IMPORTS** -> one_time_gift.gui.impl.lobby.tooltips (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby - **IMPORTS** -> one_time_gift.gui.impl.lobby.intro_view (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby - **IMPORTS** -> one_time_gift.gui.impl.lobby.branch_selection_view (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby - **IMPORTS** -> one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby - **IMPORTS** -> one_time_gift.gui.impl.lobby.meta_view (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby - **IMPORTS** -> one_time_gift.gui.impl.lobby.navigation_presenter (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby - **IMPORTS** -> one_time_gift.gui.impl.lobby.seniority_reward_award_view (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby - **IMPORTS** -> one_time_gift.gui.impl.lobby.awards (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby - **IMPORTS** -> one_time_gift.gui.impl.lobby.reward_available_notification_view (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby - **IMPORTS** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._RewardAvailableNotificationView__onClose (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.RewardAvailableNotificationView.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._RewardAvailableNotificationView__onClaimReward (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._getEvents (Runtime class dictionary)