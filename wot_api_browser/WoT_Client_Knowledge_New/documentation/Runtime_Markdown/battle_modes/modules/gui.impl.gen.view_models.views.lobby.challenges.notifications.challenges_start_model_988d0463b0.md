# gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model
- **Objects:** 9
- **Updated:** 2026-12-02 11:07:32

## Objects

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_start_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ChallengesStartModel", 
    "NotificationBaseModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getFirst", 
    "onClick", 
    "setFirst"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel.getFirst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel.setFirst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsPopUp", 
    "setIsPopUp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel.getIsPopUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel.setIsPopUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

## Relationships

- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel.getIsPopUp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel.setIsPopUp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.NotificationBaseModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel.setFirst (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model.ChallengesStartModel.getFirst (Runtime class dictionary)