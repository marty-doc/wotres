# grinch_progression.gui.game_control.grinch_progression_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/grinch_progression.gui.game_control.grinch_progression_controller
- **Objects:** 241
- **Updated:** 2026-12-02 11:00:35

## Objects

### grinch_progression.gui.game_control.grinch_progression_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "AccountSyncData", 
    "CLAIMABLE_REWARDS_SEEN_COUNT", 
    "CURRENT_CHAPTER", 
    "CallbackDelayer", 
    "ClaimStats", 
    "Configs", 
    "Event", 
    "GrinchCacheManager", 
    "GrinchProgressionController", 
    "IEventsCache", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IS_FIRST_ENTRY", 
    "ISystemMessages", 
    "OpenStepForChapter", 
    "PDATA_KEY", 
    "POINTS_SEEN_COUNT", 
    "PREVIOUS_POINTS_COUNT", 
    "ProgressionStates", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "g_playerEvents", 
    "getAvailableForClaimingSteps", 
    "getCompletedQuests", 
    "getServerUTCTime", 
    "getSettings", 
    "logging", 
    "namedtuple", 
    "noexcept", 
    "setCompletedQuests", 
    "setSettings", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.CLAIMABLE_REWARDS_SEEN_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

claimable_rewards_seen_count

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.CURRENT_CHAPTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ClaimStats(claimedPoints, claimedCount, nonClaimedPoints, nonClaimedCount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "claimedCount", 
    "claimedPoints", 
    "nonClaimedCount", 
    "nonClaimedPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ClaimStats object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ClaimStats object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.claimedCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.claimedPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.nonClaimedCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.nonClaimedPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GRINCH_PROGRESSION_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.game_control.grinch_progression_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getProgression", 
    "isChapterStepClaimed", 
    "isStepClaimed", 
    "onDisconnected", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.getProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.isChapterStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterDataInt, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "_GrinchProgressionController__anyChapterAvailable", 
    "_GrinchProgressionController__eventsCache", 
    "_GrinchProgressionController__getCurrentSeasonData", 
    "_GrinchProgressionController__grinchCtrl", 
    "_GrinchProgressionController__itemsCache", 
    "_GrinchProgressionController__lobbyContext", 
    "_GrinchProgressionController__onClientUpdated", 
    "_GrinchProgressionController__onServerSettingsChange", 
    "_GrinchProgressionController__onUpdatePrimeTime", 
    "_GrinchProgressionController__resetCompletedQuests", 
    "_GrinchProgressionController__setUpdateTimer", 
    "_GrinchProgressionController__systemMessages", 
    "_GrinchProgressionController__updateGrinchConfig", 
    "claimReward", 
    "enoughForClaimReward", 
    "fini", 
    "getActiveChapters", 
    "getChapterDates", 
    "getClaimStats", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentChapterData", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getMaxPointsForCurChapter", 
    "getNumberOfClaimableRewards", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isAnyRewardAvailable", 
    "isEnabled", 
    "isPostProgression", 
    "isStepClaimed", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "showClaimableRewards", 
    "token"
  ], 
  "bases": [
    "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__anyChapterAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__getCurrentSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onUpdatePrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__resetCompletedQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__setUpdateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Timers and Scheduling

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__updateGrinchConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getActiveChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getClaimStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentChapterData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getMaxPointsForCurChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getNumberOfClaimableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isAnyRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.showClaimableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.IS_FIRST_ENTRY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

is_first_entry

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_OpenStepForChapter__settingsCore", 
    "_OpenStepForChapter__systemMessages", 
    "_errorHandler", 
    "_getItemsForNotification", 
    "_request", 
    "_successHandler", 
    "c11n"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._getItemsForNotification

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinchProgression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.POINTS_SEEN_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

points_seen_count

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.PREVIOUS_POINTS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

previous_points_count

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ProgressionStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "OFF_CHAPTER", 
    "RESUME", 
    "SUSPENDED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.ProgressionStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ProgressionStates"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.getAvailableForClaimingSteps

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (activeChaptersConfig, progression, tokensCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.getCompletedQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.getSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.game_control.grinch_progression_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.setCompletedQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (newSettings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.game_control.grinch_progression_controller.setSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

## Relationships

- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.nonClaimedCount (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._make (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._replace (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._asdict (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.nonClaimedPoints (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.claimedCount (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.claimedPoints (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.waitForSync (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.items (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.update (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.fini (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.init (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.update (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.clear (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._request (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._getItemsForNotification (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._successHandler (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._errorHandler (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getGroups (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.prefetcher (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.fini (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.questsProgress (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getCompensation (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isStarted (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.start (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.waitForSync (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.stop (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.init (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.clear (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getRentAction (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getEvents (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActions (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.update (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getItemAction (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.init (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.proto (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.destroy (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller - **IMPORTS** -> account_helpers.AccountSyncData (Runtime module namespace reference)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.destroy (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **INHERITS** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getClaimStats (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.claimReward (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.fini (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__setUpdateTimer (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentChapterData (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__anyChapterAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__resetCompletedQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getNumberOfClaimableRewards (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onUpdatePrimeTime (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__updateGrinchConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onServerSettingsChange (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getActiveChapters (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onAccountBecomeNonPlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onDisconnected (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isPostProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.showClaimableRewards (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onLobbyInited (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__getCurrentSeasonData (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isAnyRewardAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getMaxPointsForCurChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onClientUpdated (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch_progression.gui.game_control.grinch_progression_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.gui.game_control.grinch_progression_controller.ProgressionStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.ProgressionStates - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.ProgressionStates._member_type_ (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.synchronize (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.onDisconnected (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.isChapterStepClaimed (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.getProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.selectMode (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getEndDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isFrozen (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getStartDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isEnabled (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch_progression.gui.game_control.grinch_progression_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- grinch_progression.gui.game_control.grinch_progression_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.Configs - **DECLARES_METHOD** -> grinch_progression.gui.game_control.grinch_progression_controller.Configs._member_type_ (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller - **IMPORTS** -> Event (Runtime module namespace reference)