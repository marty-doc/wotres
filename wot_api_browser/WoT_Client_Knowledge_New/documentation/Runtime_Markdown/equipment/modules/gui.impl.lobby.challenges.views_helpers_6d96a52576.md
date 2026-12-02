# gui.impl.lobby.challenges.views_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.challenges.views_helpers
- **Objects:** 121
- **Updated:** 2026-12-02 11:11:02

## Objects

### gui.impl.lobby.challenges.views_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/challenges/views_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CHALLENGE_MIN_VEHICLE_LEVEL", 
    "ChallengeMissionUIDataPacker", 
    "ChallengeQuestModel", 
    "ChallengeState", 
    "IChallengesController", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "first", 
    "getChallengeState", 
    "getSuitableVehicles", 
    "parseChallengeQuestId", 
    "typing", 
    "updateChallengeModel"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.CHALLENGE_MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusPacker", 
    "_packBonuses", 
    "_packPostBattleConds", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._packPostBattleConds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_initialize", 
    "getAllowedCompletions", 
    "getAttempts", 
    "getChallengeID", 
    "getChallengeName", 
    "getCompletedMissions", 
    "getCompletions", 
    "getCurrencyType", 
    "getExpireTime", 
    "getIsEnoughMoney", 
    "getIsNew", 
    "getMainRewardType", 
    "getMissions", 
    "getMissionsType", 
    "getPriority", 
    "getRemainingAttempts", 
    "getRemainingFreeRestarts", 
    "getRestartCost", 
    "getState", 
    "getTotalMissions", 
    "getType", 
    "setAllowedCompletions", 
    "setAttempts", 
    "setChallengeID", 
    "setChallengeName", 
    "setCompletedMissions", 
    "setCompletions", 
    "setCurrencyType", 
    "setExpireTime", 
    "setIsEnoughMoney", 
    "setIsNew", 
    "setMainRewardType", 
    "setMissions", 
    "setPriority", 
    "setRemainingAttempts", 
    "setRemainingFreeRestarts", 
    "setRestartCost", 
    "setState", 
    "setTotalMissions", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getAllowedCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getAttempts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getChallengeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getChallengeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCompletedMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getIsEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMainRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMissionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRemainingAttempts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRemainingFreeRestarts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRestartCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getTotalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setAllowedCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setAttempts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setChallengeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setChallengeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCompletedMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setIsEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setMainRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRemainingAttempts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRemainingFreeRestarts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRestartCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setTotalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios

### gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.ChallengeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "FAILED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.ChallengeState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.ChallengeState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.IChallengesController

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

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.activeChallengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.availableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.challengesAvailableForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getNearestChallengeFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getSoonEndingChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getSoonEndingChallengesForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getSortedChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getTimeToNearestChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.getTimeToUpdateAvailableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.isChallengeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.isEnoughMoneyForRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.iterChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID, isFree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.challenges.views_helpers.IChallengesController.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components, Graphics and Rendering

### gui.impl.lobby.challenges.views_helpers.IChallengesController.systemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IChallengesController"
}

**Additional Topics:** User Interface, Entities and Components, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.challenges.views_helpers.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.challenges.views_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.views_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Client-Server Communication

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Ballistics and Shells

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.challenges.views_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.getChallengeState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.challenges.views_helpers.getSuitableVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.challenges.views_helpers.parseChallengeQuestId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.challenges.views_helpers.updateChallengeModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

## Relationships

- gui.impl.lobby.challenges.views_helpers.ChallengeState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers.ChallengeState - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRestartCost (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRemainingAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getPriority (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setChallengeID (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setPriority (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getChallengeID (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRestartCost (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCompletedMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setTotalMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getAllowedCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getTotalMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setChallengeName (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setMainRewardType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getRemainingFreeRestarts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRemainingFreeRestarts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCurrencyType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getChallengeName (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setState (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCompletedMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getState (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getIsEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setMissions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setAllowedCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setCurrencyType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setRemainingAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getExpireTime (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMissionsType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setIsEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.getMainRewardType (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeQuestModel.setExpireTime (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._packBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker.pack (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.ChallengeMissionUIDataPacker._packPostBattleConds (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.challenges.views_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.views_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.views_helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.challenges.views_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.challenges.views_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.challenges.views_helpers.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.challenges.views_helpers - **IMPORTS** -> constants (Runtime module namespace reference)