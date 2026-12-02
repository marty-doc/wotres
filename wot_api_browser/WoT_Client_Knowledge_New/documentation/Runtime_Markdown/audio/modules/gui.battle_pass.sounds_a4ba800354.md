# gui.battle_pass.sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.battle_pass.sounds
- **Objects:** 139
- **Updated:** 2026-12-02 11:04:24

## Objects

### gui.battle_pass.sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTIVATE_CHAPTER_SOUND_SPACE", 
    "BATTLE_PASS_SOUND_SPACE", 
    "BATTLE_PASS_TASKS_SOUND_SPACE", 
    "BattlePassSounds", 
    "BattlePassStates", 
    "CONST_CONTAINER", 
    "CommonSoundSpaceSettings", 
    "IBattlePassController", 
    "R", 
    "States", 
    "StatesGroup", 
    "WWISE", 
    "_getSound", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "getBattlePassEnterSound", 
    "getBattlePassExitSound", 
    "getBattlePassExtraEnterSound", 
    "getBattlePassExtraExitSound", 
    "logging", 
    "replace_none_kwargs", 
    "switchBattlePassSoundFilter", 
    "switchOverlaySoundFilter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.ACTIVATE_CHAPTER_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.BATTLE_PASS_SOUND_SPACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tasks

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.BATTLE_PASS_TASKS_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.BattlePassSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CONFIRM_BUY", 
    "HOLIDAY_REWARD_SCREEN", 
    "HOLIDAY_TASKS_ENTER", 
    "HOLIDAY_TASKS_EXIT", 
    "HOLIDAY_VOICEOVER_STOP", 
    "REGULAR_VOICEOVER_STOP", 
    "REWARD_SCREEN", 
    "SPECIAL_TASKS_ENTER", 
    "SPECIAL_TASKS_EXIT", 
    "TANK_POINTS_CAP", 
    "TASKS_ENTER", 
    "TASKS_EXIT", 
    "VIDEO_PAUSE", 
    "VIDEO_RESUME", 
    "VIDEO_STOP", 
    "VOICEOVER_STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.BattlePassStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_PASS_PLACE_STATE", 
    "BATTLE_PASS_PLACE_STATE_OFF", 
    "BATTLE_PASS_PLACE_STATE_ON", 
    "DIALOG_STATE", 
    "DIALOG_STATE_OFF", 
    "DIALOG_STATE_ON", 
    "HANGAR_PLACE_STATE", 
    "HANGAR_PLACE_STATE_TASKS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.CommonSoundSpaceSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.sounds.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.sounds.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.sounds.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.sounds.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.sounds.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.sounds.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.sounds.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.sounds.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.sounds.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.sounds.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.sounds.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.sounds.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.sounds.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.sounds.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_pass.sounds.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_pass.sounds.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_pass.sounds.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_pass.sounds.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_pass.sounds.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_pass.sounds.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_pass.sounds.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.sounds.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.States

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "HANGAR_FILTERED_OFF", 
    "HANGAR_FILTERED_ON", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VIDEO_OVERLAY_OFF", 
    "VIDEO_OVERLAY_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.StatesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds._getSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundNameTemplate, soundID, defaultSound)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_pass.sounds.getBattlePassEnterSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.getBattlePassExitSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.getBattlePassExtraEnterSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.getBattlePassExtraExitSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.switchBattlePassSoundFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_pass.sounds.switchOverlaySoundFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.battle_pass.sounds.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.sounds.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.sounds.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.sounds.BattlePassSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.sounds - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.battle_pass.sounds.BattlePassStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.sounds - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.battle_pass.sounds.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.battle_pass.sounds.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.battle_pass.sounds.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.battle_pass.sounds.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.battle_pass.sounds.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.battle_pass.sounds.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.battle_pass.sounds.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.battle_pass.sounds.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.battle_pass.sounds.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.battle_pass.sounds.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.battle_pass.sounds.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.battle_pass.sounds.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.battle_pass.sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.battle_pass.sounds.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.battle_pass.sounds - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.battle_pass.sounds - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_pass.sounds.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.sounds.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_pass.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_pass.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_pass.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_pass.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_pass.sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_pass.sounds - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.battle_pass.sounds.StatesGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.sounds.States - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.sounds - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)