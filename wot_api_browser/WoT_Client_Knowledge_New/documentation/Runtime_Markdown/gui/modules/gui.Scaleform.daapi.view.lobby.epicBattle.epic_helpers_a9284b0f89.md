# gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers
- **Objects:** 185
- **Updated:** 2026-12-02 11:01:17

## Objects

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ALERTMESSAGE_CONSTANTS", 
    "AbilityParam", 
    "AbsPercentNumericTextParam", 
    "AbsPercentValueMixin", 
    "AlertData", 
    "DirectMetersTextParam", 
    "DirectNumericTextParam", 
    "DirectPercentNumericTextParam", 
    "DirectPercentValueMixin", 
    "DirectSecondsTextParam", 
    "DirectValuesMixin", 
    "DisplayValuesMixin", 
    "FRONTLINE_HIDDEN_TAG", 
    "FixedTextParam", 
    "IConnectionManager", 
    "IEpicBattleMetaGameController", 
    "MultiTextParam", 
    "MultiValuesMixin", 
    "MultipleMetersTextParam", 
    "NestedAbsPercentNumbericTextParam", 
    "NestedAbsPercentTupleValueMixin", 
    "NestedDirectPercentNumericTextParam", 
    "NestedDirectPercentValueMixin", 
    "NestedMetersTextParam", 
    "NestedNumericTextParam", 
    "NestedPercentNumericTextParam", 
    "NestedPercentValueMixin", 
    "NestedShellStunSecondsDeltaBarParam", 
    "NestedShellStunValuesMixin", 
    "NestedValuesMixin", 
    "PercentNumericTextParam", 
    "PercentValueMixin", 
    "PrimeTimeStatus", 
    "R", 
    "ReciprocalNumericTextParam", 
    "ReciprocalValuesMixin", 
    "ShellStunSecondsDeltaBarParam", 
    "ShellStunValuesMixin", 
    "SlotCategories", 
    "TextParam", 
    "_EPIC_GAME_PARAMS", 
    "_cutDigits", 
    "_getAlertStatusText", 
    "_getAttrName", 
    "_getFormattedNum", 
    "_getTimeLeftStr", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "checkIfVehicleIsHidden", 
    "createEpicParam", 
    "decimal_round", 
    "dependency", 
    "epicEquipmentParameterFormaters", 
    "first", 
    "getAlertStatusVO", 
    "getFrontLineSkills", 
    "getOfferTokenByGift", 
    "getTimeToEndStr", 
    "getTimeToStartStr", 
    "i18n", 
    "isVehLevelUnlockableInBattle", 
    "logging", 
    "makeTooltip", 
    "round_py2_style", 
    "text_styles", 
    "time_formatters", 
    "time_utils", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ALERTMESSAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALERT_MESSAGE_STATE_DEFAULT", 
    "ALERT_MESSAGE_STATE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "updateParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam.updateParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentNumericTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_PERIOD_TYPES_PRIME_ALERT", 
    "_PERIOD_TYPES_WITH_BUTTON", 
    "_RES_REASON_ROOT", 
    "_RES_ROOT", 
    "_getAlertLabel", 
    "_getAlertLabelParams", 
    "_getTooltip", 
    "additionalText", 
    "alertIcon", 
    "asDict", 
    "bgVisible", 
    "buttonIcon", 
    "buttonLabel", 
    "buttonTooltip", 
    "buttonVisible", 
    "construct", 
    "constructForVehicle", 
    "isSimpleTooltip", 
    "packCallbacks", 
    "popoverAlias", 
    "shadowFilterVisible", 
    "state", 
    "statusText", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getAlertLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo, serverShortName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getAlertLabelParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo, serverShortName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.constructForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.packCallbacks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectMetersTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectNumericTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentNumericTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectSecondsTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FRONTLINE_HIDDEN_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

fr_hidden

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "updateParams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam.updateParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController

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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "updateParams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam.updateParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultipleMetersTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentNumbericTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentNumericTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedMetersTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedNumericTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentNumericTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunSecondsDeltaBarParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getEqParam", 
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin._getEqParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eq, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentNumericTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalNumericTextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunSecondsDeltaBarParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin._getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "updateParams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam.updateParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curEq, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._cutDigits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._getAlertStatusText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._getAttrName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (param)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._getFormattedNum

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._getTimeLeftStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeStamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._logger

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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.checkIfVehicleIsHidden

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.createEpicParam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (curLvlEq, tooltipIdentifier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.getAlertStatusVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.getFrontLineSkills

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.getOfferTokenByGift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.getTimeToEndStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeStamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.getTimeToStartStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeStamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.isVehLevelUnlockableInBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin._getEqParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam.updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam.updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectSecondsTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectSecondsTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunSecondsDeltaBarParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunSecondsDeltaBarParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getAlertLabelParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getAlertLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.construct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.constructForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.packCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedMetersTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedMetersTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ALERTMESSAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam.updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectMetersTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectMetersTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunSecondsDeltaBarParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunSecondsDeltaBarParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultipleMetersTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultipleMetersTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentNumbericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentNumbericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers - **IMPORTS** -> gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectNumericTextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam - **INHERITS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam.updateParams (Runtime class dictionary)