# gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification
- **Objects:** 64
- **Updated:** 2026-12-02 11:11:01

## Objects

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/challenges/notifications/challenges_challenge_completed_notification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AwardsManager", 
    "ChallengesChallengeCompletedModel", 
    "ChallengesChallengeCompletedNotification", 
    "IChallengesController", 
    "NotificationBase", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "getChallengesBonusPacker", 
    "packBonusModelAndTooltipData", 
    "showChallenges"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "composeBonuses", 
    "composeVisibleBonuses", 
    "finalize", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses", 
    "sortVisibleBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.composeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.composeVisibleBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.hideInvisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortMergeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortVisibleBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getAnyMissionsLeft", 
    "getChallengeName", 
    "getRewards", 
    "getRewardsType", 
    "onClick", 
    "setAnyMissionsLeft", 
    "setChallengeName", 
    "setRewards"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getAnyMissionsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getChallengeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setAnyMissionsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setChallengeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification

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

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onChallengesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsData, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.activeChallengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.availableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.challengesAvailableForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getNearestChallengeFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSoonEndingChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSoonEndingChallengesForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSortedChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getTimeToNearestChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getTimeToUpdateAvailableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isChallengeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isEnoughMoneyForRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.iterChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID, isFree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.systemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase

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

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase.linkageData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.createTooltipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.getChallengesBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.showChallenges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (challengeID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.finalize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.composeVisibleBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.init (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.hideInvisible (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortVisibleBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.createToolTip (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onChallengesChanged (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__setRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setChallengeName (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setAnyMissionsLeft (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getAnyMissionsLeft (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getChallengeName (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel._initialize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getRewardsType (Runtime class dictionary)