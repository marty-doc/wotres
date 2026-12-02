# gui.impl.lobby.gf_notifications

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.gf_notifications
- **Objects:** 15
- **Updated:** 2026-12-02 11:12:03

## Objects

### gui.impl.lobby.gf_notifications

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/gf_notifications/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GFNotificationInject", 
    "GFNotificationTemplates", 
    "NotificationBase", 
    "cache", 
    "constants", 
    "gf_notification_inject", 
    "notification_base", 
    "pushGFNotification", 
    "utils"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.GFNotificationInject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.GFNotificationInject._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.GFNotificationInject"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.GFNotificationTemplates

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

### gui.impl.lobby.gf_notifications.NotificationBase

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

### gui.impl.lobby.gf_notifications.NotificationBase._NotificationBase__updatePrebattleControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.NotificationBase._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.NotificationBase._closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.NotificationBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.NotificationBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.NotificationBase._getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.NotificationBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.NotificationBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.NotificationBase.linkageData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.gf_notifications.pushGFNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- gui.impl.lobby.gf_notifications - **IMPORTS** -> gui.impl.lobby.gf_notifications.utils (Runtime module namespace reference)
- gui.impl.lobby.gf_notifications.NotificationBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.NotificationBase - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase - **DECLARES_PROPERTY** -> gui.impl.lobby.gf_notifications.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.gf_notifications.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.gf_notifications - **IMPORTS** -> gui.impl.lobby.gf_notifications.cache (Runtime module namespace reference)
- gui.impl.lobby.gf_notifications.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.gf_notifications - **IMPORTS** -> gui.impl.lobby.gf_notifications.gf_notification_inject (Runtime module namespace reference)
- gui.impl.lobby.gf_notifications - **IMPORTS** -> gui.impl.lobby.gf_notifications.notification_base (Runtime module namespace reference)
- gui.impl.lobby.gf_notifications.GFNotificationInject - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.GFNotificationInject - **DECLARES_METHOD** -> gui.impl.lobby.gf_notifications.GFNotificationInject._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.gf_notifications - **IMPORTS** -> gui.impl.lobby.gf_notifications.constants (Runtime module namespace reference)