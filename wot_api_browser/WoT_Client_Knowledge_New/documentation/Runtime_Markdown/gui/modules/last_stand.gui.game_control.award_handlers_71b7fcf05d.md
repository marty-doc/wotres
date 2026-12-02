# last_stand.gui.game_control.award_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.game_control.award_handlers
- **Objects:** 140
- **Updated:** 2026-12-02 11:20:32

## Objects

### last_stand.gui.game_control.award_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/game_control/award_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "DIFFICULTY_LEVEL_TO_TOKEN", 
    "DIFFICULTY_TOKEN_TO_LEVEL", 
    "DifficultyLevel", 
    "DifficultyMissionsSettings", 
    "IDifficultyLevelController", 
    "IGuiLoader", 
    "ILSArtefactsController", 
    "ILSController", 
    "ILSStoryPointController", 
    "ISettingsCore", 
    "LSAwardWindowHandler", 
    "MsgDataCacheKeys", 
    "NotificationPriorityLevel", 
    "OnceOnlyHints", 
    "R", 
    "SM_TYPE", 
    "SYS_MESSAGE_TYPE", 
    "ServiceChannelHandler", 
    "SystemMessages", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "logging", 
    "settings", 
    "showAttachmentRewardWindow", 
    "showDifficultyView", 
    "showLootBoxMainViewInQueue", 
    "showNarrationWindowView", 
    "showStageRewardWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.AccountSettingsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.DifficultyLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.DifficultyLevel._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.DifficultyLevel"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.game_control.award_handlers.DifficultyMissionsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DIFFICULTY_MISSISONS_QUEST_PREFFIX", 
    "DIFFICULTY_MISSISONS_QUEST_TPL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### last_stand.gui.game_control.award_handlers.IDifficultyLevelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.game_control.award_handlers.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.game_control.award_handlers.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.game_control.award_handlers.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### last_stand.gui.game_control.award_handlers.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.game_control.award_handlers.ILSArtefactsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.artefactsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.geArtefactIDFromOpenToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getArtefactIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getArtefactProgressPointsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getArtefactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getAvailableArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getCurrentArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getLackOfPointsForArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getLackOfPointsForArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getLastUnopenedArtefactId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getMainGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getMaxArtefactsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getProgressPointsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.getRareAttachmentsFromArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.isArtefactHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.isArtefactOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.isArtefactReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.isFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.isKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.openArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID, isSkipQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.regularArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.remainNotOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.resetSelectedArtefactID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSArtefactsController.selectedArtefactID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.game_control.award_handlers.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.game_control.award_handlers.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.game_control.award_handlers.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.game_control.award_handlers.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables

### last_stand.gui.game_control.award_handlers.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.game_control.award_handlers.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.game_control.award_handlers.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables

### last_stand.gui.game_control.award_handlers.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.game_control.award_handlers.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSStoryPointController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "FIRST_STORY_POINT_INDEX", 
    "getIndex", 
    "getStoryPointIDByIndex", 
    "getStoryPointsCount", 
    "isStoryPointReceived", 
    "onStoryPointStatusUpdated", 
    "selectedStoryPointID", 
    "storyPoints"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSStoryPointController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storyPointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSStoryPointController.getStoryPointIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSStoryPointController.getStoryPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSStoryPointController.isStoryPointReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storyPointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSStoryPointController.selectedStoryPointID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ILSStoryPointController.storyPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_LSAwardWindowHandler__handleWindowStatus", 
    "_LSAwardWindowHandler__hasAnyNotShownAward", 
    "_LSAwardWindowHandler__onWindowStatusChanged", 
    "_isFinalRewardArtefactToken", 
    "_needToShowAward", 
    "_onEventDisabled", 
    "_onSettingsUpdate", 
    "_show", 
    "_showArtefacts", 
    "_showAttachmentView", 
    "_showAward", 
    "_showDifficulty", 
    "_showDifficultyMissions", 
    "_showNarrationStoryPoint", 
    "difficultyCtrl", 
    "guiLoader", 
    "lsArtifactsCtrl", 
    "lsCtrl", 
    "lsStoryPointCtrl", 
    "settingsCore", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._LSAwardWindowHandler__handleWindowStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._LSAwardWindowHandler__hasAnyNotShownAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._LSAwardWindowHandler__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._isFinalRewardArtefactToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._onEventDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._onSettingsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showAttachmentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showDifficultyMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showNarrationStoryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.LSAwardWindowHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.LSAwardWindowHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.MsgDataCacheKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "ARTEFACTS", 
    "DIFFICULTIES", 
    "DIFFICULTY_MISSISONS", 
    "NARRATIVE_STORY_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.game_control.award_handlers.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.game_control.award_handlers.OnceOnlyHints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.game_control.award_handlers.ServiceChannelHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_needToShowAward", 
    "eventsCache", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.game_control.AwardController.AwardHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ServiceChannelHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ServiceChannelHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.ServiceChannelHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.award_handlers.ServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.game_control.award_handlers._logger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### last_stand.gui.game_control.award_handlers.showAttachmentRewardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### last_stand.gui.game_control.award_handlers.showDifficultyView

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.award_handlers.showLootBoxMainViewInQueue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.game_control.award_handlers.showNarrationWindowView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (useQueue=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.game_control.award_handlers.showStageRewardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

## Relationships

- last_stand.gui.game_control.award_handlers.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.MsgDataCacheKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.DifficultyLevel - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.DifficultyLevel - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.DifficultyLevel._member_type_ (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.game_control.award_handlers.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- last_stand.gui.game_control.award_handlers.ILSStoryPointController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSStoryPointController.getIndex (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSStoryPointController.getStoryPointsCount (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSStoryPointController.getStoryPointIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSStoryPointController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.ILSStoryPointController.selectedStoryPointID (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.ILSStoryPointController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.ILSStoryPointController.storyPoints (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSStoryPointController.isStoryPointReceived (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.DifficultyMissionsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.clearStorages (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.ISettingsCore.isReady (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.revertSettings (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.applySetting (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.fini (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.applyStorages (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.ISettingsCore.interfaceScale (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.packSettings (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.isSettingChanged (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.clear (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.ISettingsCore.serverSettings (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.init (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.previewSetting (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.getSetting (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.getApplyMethod (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.ISettingsCore.storages (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.ISettingsCore.options (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.applySettings (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ISettingsCore - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ISettingsCore.confirmChanges (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showNarrationStoryPoint (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler.stop (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showAward (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showAttachmentView (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showDifficulty (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._isFinalRewardArtefactToken (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._LSAwardWindowHandler__hasAnyNotShownAward (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._onSettingsUpdate (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._show (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._needToShowAward (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler.start (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._LSAwardWindowHandler__handleWindowStatus (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._onEventDisabled (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._LSAwardWindowHandler__onWindowStatusChanged (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showDifficultyMissions (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.LSAwardWindowHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.LSAwardWindowHandler._showArtefacts (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ServiceChannelHandler - **INHERITS** -> gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.ServiceChannelHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ServiceChannelHandler.fini (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ServiceChannelHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ServiceChannelHandler - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ServiceChannelHandler.init (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers - **IMPORTS** -> logging (Runtime module namespace reference)
- last_stand.gui.game_control.award_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.award_handlers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.game_control.award_handlers.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.NotificationPriorityLevel - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.IGuiLoader.entitiesFactory (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.IGuiLoader.scale (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.IGuiLoader.resourceManager (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.IGuiLoader.uiLogger (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.IGuiLoader.formatters (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.IGuiLoader.fini (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **DECLARES_METHOD** -> last_stand.gui.game_control.award_handlers.IGuiLoader.init (Runtime class dictionary)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.IGuiLoader.layoutManager (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.IGuiLoader.windowsManager (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.IGuiLoader.systemLocale (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.game_control.award_handlers.IGuiLoader.tutorial (Runtime property descriptor)
- last_stand.gui.game_control.award_handlers - **IMPORTS** -> last_stand.gui.ls_account_settings (Runtime module namespace reference)