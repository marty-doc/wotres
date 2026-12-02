# gui.impl.lobby.mode_selector.items.epic_mode_selector_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.items.epic_mode_selector_item
- **Objects:** 118
- **Updated:** 2026-12-02 11:12:40

## Objects

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BattlePassState", 
    "EpicModeSelectorItem", 
    "IEpicBattleMetaGameController", 
    "ModeSelectorCardTypes", 
    "ModeSelectorEpicModel", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRewardID", 
    "R", 
    "backport", 
    "dependency", 
    "isRomanNumberForbidden", 
    "setBattlePassState", 
    "showFrontlineInfoWindow", 
    "showHangar", 
    "time_formatters", 
    "time_utils", 
    "toRangeString", 
    "toRomanRangeString"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.BattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NEW", 
    "NONE", 
    "STATIC", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.BattlePassState._member_type_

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
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.BattlePassState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_EpicModeSelectorItem__epicController", 
    "_EpicModeSelectorItem__fillViewModel", 
    "_EpicModeSelectorItem__onEpicUpdate", 
    "_EpicModeSelectorItem__onEventEnded", 
    "_EpicModeSelectorItem__resetViewModel", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_isInfoIconVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable", 
    "isVisible"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__onEpicUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__onEventEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__resetViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.handleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.handleInfoPageClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "DEFAULT", 
    "EPIC_BATTLE", 
    "FUN_RANDOM", 
    "MAPBOX", 
    "RANDOM", 
    "RANKED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getWidgetType", 
    "widget"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel.getWidgetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel.widget

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorRewardID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
    "VEHICLE", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorRewardID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorRewardID"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.isRomanNumberForbidden

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.setBattlePassState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemVM)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.showFrontlineInfoWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (autoscrollSection=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.toRangeString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.toRomanRangeString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel.widget (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel.getWidgetType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.BattlePassState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.BattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.BattlePassState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item - **IMPORTS** -> gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorRewardID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorRewardID - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorRewardID._member_type_ (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__onEventEnded (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__resetViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__onEpicUpdate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.isVisible (Runtime property descriptor)