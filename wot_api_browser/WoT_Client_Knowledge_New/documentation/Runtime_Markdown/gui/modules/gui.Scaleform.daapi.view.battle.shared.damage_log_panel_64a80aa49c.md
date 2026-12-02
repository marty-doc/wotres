# gui.Scaleform.daapi.view.battle.shared.damage_log_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.damage_log_panel
- **Objects:** 304
- **Updated:** 2026-12-02 11:00:45

## Objects

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_LOG_MECHANIC_SHOT", 
    "BATTLE_LOG_SHELL_TYPES", 
    "BOT_DISPLAY_CLASS_NAMES", 
    "BattleDamageLogPanelMeta", 
    "BattleReplay", 
    "BitmaskHelper", 
    "DAMAGE_LOG", 
    "DAMAGE_LOG_SHELL_BG_TYPES", 
    "DamageLogPanel", 
    "EVENT_BUS_SCOPE", 
    "GRAPHICS", 
    "HIDDEN_SHELL", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "INGAME_GUI", 
    "ISettingsCore", 
    "VEHICLE_CLASS_NAME", 
    "_ALL_EVENTS_MASK", 
    "_ActionImgVOBuilder", 
    "_ActionImgVOModel", 
    "_AssistActionImgVOBuilder", 
    "_BET", 
    "_CriticalHitValueVOBuilder", 
    "_CritsShellVOBuilder", 
    "_DAMAGE_VALUE_VO_BUILDER", 
    "_DEFAULT_VEHICLE_VO_BUILDER", 
    "_DISPLAYED_EVENT_TYPES", 
    "_DISPLAYED_EVENT_TYPES_TO_CONTENT_MASK", 
    "_DamageActionImgVOBuilder", 
    "_DamageEfficiencyInfo", 
    "_DamageShellVOBuilder", 
    "_DamageValueVOBuilder", 
    "_EMPTY_SHELL_VO_BUILDER", 
    "_ETYPE", 
    "_ETYPE_TO_RECORD_VO_BUILDER", 
    "_EVENT_POSITIONS", 
    "_EVENT_POSITIONS_TO_CONTENT_MASK", 
    "_EVENT_POSITIONS_TO_RECORD_STYLE", 
    "_EmptyShellVOBuilder", 
    "_EpicDeathZoneVOBuilder", 
    "_FireDamageZoneVOBuilder", 
    "_IMAGES", 
    "_IVOBuilder", 
    "_LOGS_SETTINGS", 
    "_LogRecordVOBuilder", 
    "_LogViewComponent", 
    "_MODE_IMAGES", 
    "_MinefieldZoneVOBuilder", 
    "_NEGATIVE_EVENTS_MASK", 
    "_POSITIVE_EVENTS_MASK", 
    "_RECORD_STYLE", 
    "_ReceivedHitVehicleVOBuilder", 
    "_SHELL_TYPES_TO_STR", 
    "_ShellModeImgVOBuilder", 
    "_ShellModeImgVOModel", 
    "_ShellVOBuilder", 
    "_ShellVOModel", 
    "_StaticDeathZoneVOBuilder", 
    "_TOTAL_DAMAGE_SETTINGS_TO_CONTENT_MASK", 
    "_VEHICLE_CLASS_TAGS_ICONS", 
    "_VIEW_MODE", 
    "_VOModel", 
    "_VOModelProperty", 
    "_ValueVOBuilder", 
    "_ValueVOModel", 
    "_VehicleVOBuilder", 
    "_VehicleVOModel", 
    "_formatTotalValue", 
    "absolute_import", 
    "backport", 
    "defaultdict", 
    "dependency", 
    "gui_events", 
    "i18n", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_MECHANIC_SHOT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BUSTLE_FEED_ACTIVE", 
    "NOT_DEFINED", 
    "SHELL_SWITCHER_CHARGED", 
    "SHELL_SWITCHER_NOT_CHARGED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_MECHANIC_SHOT._member_type_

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
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_MECHANIC_SHOT"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HE_LEGACY_NO_STUN", 
    "HE_LEGACY_STUN", 
    "HE_MODERN", 
    "HOLLOW_CHARGE", 
    "SMOKE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getIndex", 
    "getShellType", 
    "getType"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES._member_type_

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
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shellDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getShellType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shellDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BOT_DISPLAY_CLASS_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AT_SPG_ELITE", 
    "BOSS", 
    "HEAVY_TANK_ELITE", 
    "LIGHT_TANK_ELITE", 
    "MEDIUM_TANK_ELITE", 
    "SPG_ELITE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BOT_DISPLAY_CLASS_NAMES._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BOT_DISPLAY_CLASS_NAMES"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "as_addDetailMessageBottomS", 
    "as_addDetailMessageTopS", 
    "as_detailStatsBottomS", 
    "as_detailStatsTopS", 
    "as_isDownAltButtonS", 
    "as_isDownCtrlButtonS", 
    "as_setSettingsDamageLogComponentS", 
    "as_summaryStatsS", 
    "as_updateSummaryAssistValueS", 
    "as_updateSummaryBlockedValueS", 
    "as_updateSummaryDamageValueS", 
    "as_updateSummaryStunValueS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_addDetailMessageBottomS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_addDetailMessageTopS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_detailStatsBottomS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, isShortMode, messages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_detailStatsTopS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, isShortMode, messages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_isDownAltButtonS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_isDownCtrlButtonS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_setSettingsDamageLogComponentS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_summaryStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, damage, blocked, assist, stun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryAssistValueS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryBlockedValueS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryDamageValueS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryStunValueS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DAMAGE_LOG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "ASSIST_STUN", 
    "BLOCKED_DAMAGE", 
    "EVENT_POSITIONS", 
    "SHOW_DETAILS", 
    "SHOW_EVENT_TYPES", 
    "TOTAL_DAMAGE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DAMAGE_LOG_SHELL_BG_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT", 
    "EMPTY", 
    "GOLD", 
    "SPG", 
    "SPG_HE_NO_STUN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_DamageLogPanel__handleShowFullStats", 
    "_DamageLogPanel__isDamageSettingEnabled", 
    "_DamageLogPanel__onWinnerScreen", 
    "_addToBottomLog", 
    "_addToTopLog", 
    "_dispose", 
    "_handleHideCursor", 
    "_handleShowCursor", 
    "_handleShowExtendedInfo", 
    "_invalidateContent", 
    "_invalidateLogs", 
    "_invalidatePanelVisibility", 
    "_invalidateTotalDamages", 
    "_onEfficiencyReceived", 
    "_onPersonalEfficiencyLogSynced", 
    "_onPostMortemSwitched", 
    "_onSettingsChanged", 
    "_onTotalEfficiencyUpdated", 
    "_onVehicleControlling", 
    "_populate", 
    "_setSettings", 
    "_setTotalValue", 
    "_updateBottomLog", 
    "_updateTopLog", 
    "_updateTotalAssistValue", 
    "_updateTotalBlockedDamageValue", 
    "_updateTotalDamageValue", 
    "_updateTotalStunValue", 
    "isSwitchToVehicle", 
    "lobbyContext", 
    "sessionProvider", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleDamageLogPanelMeta.BattleDamageLogPanelMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__handleShowFullStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__isDamageSettingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__onWinnerScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._addToBottomLog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._addToTopLog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleHideCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleShowCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleShowExtendedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateLogs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidatePanelVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateTotalDamages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onEfficiencyReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onPersonalEfficiencyLogSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onTotalEfficiencyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._setTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, etype, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateBottomLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, isShortMode, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTopLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, isShortMode, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalAssistValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalBlockedDamageValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalDamageValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalStunValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel.isSwitchToVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.HIDDEN_SHELL

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext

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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1095, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_NOCLAN", 
    "DYNAMICSQUAD_ALLY_DISABLED", 
    "DYNAMICSQUAD_ALLY_RECEIVED", 
    "DYNAMICSQUAD_ALLY_WASSENT", 
    "DYNAMICSQUAD_ENEMY_ADD", 
    "DYNAMICSQUAD_ENEMY_DISABLED", 
    "DYNAMICSQUAD_ENEMY_RECEIVED", 
    "DYNAMICSQUAD_ENEMY_WASSENT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYLEFT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYRIGHT", 
    "DYNAMICSQUAD_INVITE", 
    "EFFICIENCYRIBBONS_AIRSTRIKEDMG", 
    "EFFICIENCYRIBBONS_ARMOR", 
    "EFFICIENCYRIBBONS_ARTILLERYDMG", 
    "EFFICIENCYRIBBONS_ASSISTBYABILITY", 
    "EFFICIENCYRIBBONS_ASSISTSPOT", 
    "EFFICIENCYRIBBONS_ASSISTSTUN", 
    "EFFICIENCYRIBBONS_ASSISTTRACK", 
    "EFFICIENCYRIBBONS_BERSERKER", 
    "EFFICIENCYRIBBONS_BONUSRIBBON", 
    "EFFICIENCYRIBBONS_BURN", 
    "EFFICIENCYRIBBONS_CANNONDMG", 
    "EFFICIENCYRIBBONS_CAPTURE", 
    "EFFICIENCYRIBBONS_CRITS", 
    "EFFICIENCYRIBBONS_DAMAGE", 
    "EFFICIENCYRIBBONS_DAMAGEBYBATTLESHIP", 
    "EFFICIENCYRIBBONS_DAMAGEBYDESTROYER", 
    "EFFICIENCYRIBBONS_DAMAGEBYMINEFIELD", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_DEATHZONE", 
    "EFFICIENCYRIBBONS_DEFENCE", 
    "EFFICIENCYRIBBONS_DEFENDERBONUS", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDAMAGED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDESTROYED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLESDEFENDED", 
    "EFFICIENCYRIBBONS_ENEMYSECTORCAPTURED", 
    "EFFICIENCYRIBBONS_ENUM", 
    "EFFICIENCYRIBBONS_FIREDAMAGEZONE", 
    "EFFICIENCYRIBBONS_HEALTHADDED", 
    "EFFICIENCYRIBBONS_HEROCKET", 
    "EFFICIENCYRIBBONS_KILL", 
    "EFFICIENCYRIBBONS_MINEFIELDZONE", 
    "EFFICIENCYRIBBONS_RAM", 
    "EFFICIENCYRIBBONS_RECEIVEDBURN", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_RECEIVEDBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYMINEFIELD", 
    "EFFICIENCYRIBBONS_RECEIVEDBYSMOKE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_RECEIVEDCRITS", 
    "EFFICIENCYRIBBONS_RECEIVEDDAMAGE", 
    "EFFICIENCYRIBBONS_RECEIVEDDMGBYSPAWNEDBOT", 
    "EFFICIENCYRIBBONS_RECEIVEDHEROCKET", 
    "EFFICIENCYRIBBONS_RECEIVEDRAM", 
    "EFFICIENCYRIBBONS_RECEIVEDWORLDCOLLISION", 
    "EFFICIENCYRIBBONS_SPAWNEDBOTDMG", 
    "EFFICIENCYRIBBONS_SPOTTED", 
    "EFFICIENCYRIBBONS_STATICDEATHZONE", 
    "EFFICIENCYRIBBONS_STUN", 
    "EFFICIENCYRIBBONS_VEHICLERECOVERY", 
    "EFFICIENCYRIBBONS_WORLDCOLLISION", 
    "EFFICIENCYRIBBONS_ZONEBLIZZARD", 
    "EFFICIENCYRIBBONS_ZONEFIRE", 
    "EFFICIENCYRIBBONS_ZONEFOG", 
    "EFFICIENCYRIBBONS_ZONERAIN", 
    "EFFICIENCYRIBBONS_ZONESANDSTORM", 
    "EFFICIENCYRIBBONS_ZONESMOKE", 
    "EFFICIENCYRIBBONS_ZONETORNADO", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_NOTE", 
    "FLAGNOTIFICATION_FLAGABSORBED", 
    "FLAGNOTIFICATION_FLAGCAPTURED", 
    "FLAGNOTIFICATION_FLAGDELIVERED", 
    "FLAGNOTIFICATION_FLAGINBASE", 
    "FLAGS_TIMER", 
    "FORTCONSUMABLES_TIMER_POSTFIX", 
    "GRILLE_STATUS_RELOAD", 
    "GRILLE_STATUS_SPEEDLIMIT", 
    "HELPSCREEN_HINT_DESCRIPTION", 
    "HELPSCREEN_HINT_PRESS", 
    "HELPSCREEN_MAPBOX_DESCRIPTION", 
    "HELPSCREEN_MAPBOX_PRESS", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_ENTER", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITPILLBOX", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITSIEGE", 
    "HELPSCREEN_PILLBOX_NOBINDING", 
    "HELPSCREEN_PILLBOX_PRESS", 
    "HINT_NOBINDINGKEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.chat_example

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.chat_shortcuts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.efficiencyribbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowSubHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.siegeModeHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.VEHICLE_CLASS_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ALL_EVENTS_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

63

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getImage", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder._getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "actionTypeImg"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getImage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder._getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ALL", 
    "BASE_CAPTURE_BLOCKED", 
    "BASE_CAPTURE_DROPPED", 
    "BASE_CAPTURE_POINTS", 
    "CRIT", 
    "CRITS_EVENTS", 
    "DAMAGE", 
    "DAMAGE_EVENTS", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DETECTED", 
    "DISCLOSED_ATTACK_REASON_IDS", 
    "ENEMY_SECTOR_CAPTURED", 
    "EQUIPMENT_EVENTS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_IF_TARGET_INVISIBLE", 
    "INSPIRE_ASSIST", 
    "KILL", 
    "LS_GAMEPLAY_ACTION", 
    "MULTI_STUN", 
    "POINTS_EVENTS", 
    "RADIO_ASSIST", 
    "RECEIVED_CRIT", 
    "RECEIVED_DAMAGE", 
    "SMOKE_ASSIST", 
    "SPOTTED", 
    "STUN_ASSIST", 
    "STUN_EVENTS", 
    "TANKING", 
    "TARGET_EVENTS", 
    "TARGET_POINTS_EVENTS", 
    "TARGET_VISIBILITY", 
    "TRACK_ASSIST", 
    "VEHICLE_HEALTH_ADDED", 
    "VISIBILITY_EVENTS", 
    "packCrits", 
    "packDamage", 
    "packVisibility", 
    "unpackAttackReason", 
    "unpackCrits", 
    "unpackDamage", 
    "unpackEntityDamage", 
    "unpackVisibility"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packCrits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isVisible, isDirect, isRoleAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackCrits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedCrits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackEntityDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedVisibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DAMAGE_VALUE_VO_BUILDER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DEFAULT_VEHICLE_VO_BUILDER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ONLY_NEGATIVE", 
    "ONLY_POSITIVE", 
    "_OPTIONS", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.GroupSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_DamageActionImgVOBuilder__airstrikeIcon", 
    "_DamageActionImgVOBuilder__airstrikeZoneIcon", 
    "_DamageActionImgVOBuilder__artilleryIcon", 
    "_DamageActionImgVOBuilder__battleshipIcon", 
    "_DamageActionImgVOBuilder__berserkerIcon", 
    "_DamageActionImgVOBuilder__clingBranderDmgIcon", 
    "_DamageActionImgVOBuilder__corrodingShotDmgIcon", 
    "_DamageActionImgVOBuilder__deathZoneIcon", 
    "_DamageActionImgVOBuilder__destroyerIcon", 
    "_DamageActionImgVOBuilder__fireCircleDmgIcon", 
    "_DamageActionImgVOBuilder__fireIcon", 
    "_DamageActionImgVOBuilder__heRocketIcon", 
    "_DamageActionImgVOBuilder__mineFieldIcon", 
    "_DamageActionImgVOBuilder__ramIcon", 
    "_DamageActionImgVOBuilder__shotIcon", 
    "_DamageActionImgVOBuilder__smokeDmgIcon", 
    "_DamageActionImgVOBuilder__spawnBotDmgIcon", 
    "_DamageActionImgVOBuilder__thunderStrikeIcon", 
    "_DamageActionImgVOBuilder__wcIcon", 
    "_getImage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder._getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_DamageEfficiencyInfo__damage", 
    "getAttackReasonID", 
    "getAttackerMechanicShotMode", 
    "getDamage", 
    "getSecondaryAttackReasonID", 
    "getShellType", 
    "isArtilleryEqDamage", 
    "isBattleshipStrike", 
    "isBerserker", 
    "isBomberEqDamage", 
    "isBombersDamage", 
    "isClingBrander", 
    "isClingBranderRam", 
    "isCorrodingShot", 
    "isDamagingSmoke", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isFire", 
    "isFireCircle", 
    "isFireDamageZone", 
    "isFortArtilleryEqDamage", 
    "isHERocket", 
    "isHidden", 
    "isMineFieldDamage", 
    "isMinefield", 
    "isMinefieldZone", 
    "isProtectionZoneDamage", 
    "isRam", 
    "isShellGold", 
    "isShot", 
    "isSpawnedBotExplosion", 
    "isSpawnedBotRam", 
    "isStaticDeathZone", 
    "isThunderStrike", 
    "isWorldCollision"
  ], 
  "bases": [
    "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getAttackReasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getAttackerMechanicShotMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getSecondaryAttackReasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isArtilleryEqDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBattleshipStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBerserker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBomberEqDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBombersDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isClingBrander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isClingBranderRam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isCorrodingShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDamagingSmoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDestroyerStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFireCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFireDamageZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFortArtilleryEqDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isHERocket

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMineFieldDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMinefield

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMinefieldZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isProtectionZoneDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isRam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isShellGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isSpawnedBotExplosion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isSpawnedBotRam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isStaticDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isThunderStrike

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isWorldCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EMPTY_SHELL_VO_BUILDER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ETYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "BLOCKED_DAMAGE", 
    "DAMAGE", 
    "RECEIVED_CRITICAL_HITS", 
    "RECEIVED_DAMAGE", 
    "STUN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL_BOTTOM", 
    "NEGATIVE_AT_TOP", 
    "_OPTIONS", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.GroupSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder._getShellTypeBg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder._getShellTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder._getShellTypeBg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder._getShellTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder._getShellTypeBg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder._getShellTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IMAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "DAMAGELOG_AIRSTRIKE_ENEMY_16X16", 
    "DAMAGELOG_AIRSTRIKE_EQ_16X16", 
    "DAMAGELOG_AIRSTRIKE_EQ_ENEMY_16X16", 
    "DAMAGELOG_ARTILLERY_16X16", 
    "DAMAGELOG_ARTILLERY_ENEMY_16X16", 
    "DAMAGELOG_ARTILLERY_EQ_16X16", 
    "DAMAGELOG_ARTILLERY_EQ_ENEMY_16X16", 
    "DAMAGELOG_ASSIST_16X16", 
    "DAMAGELOG_BERSERKER_16X16", 
    "DAMAGELOG_BURN_ENEMY_16X16", 
    "DAMAGELOG_BUSTLE_FEED_16X16", 
    "DAMAGELOG_BY_MINE_FIELD_16X16", 
    "DAMAGELOG_CLING_BRANDER_16X16", 
    "DAMAGELOG_CLING_BRANDER_ENEMY_16X16", 
    "DAMAGELOG_COORDINATE_16X16", 
    "DAMAGELOG_CORRODING_SHOT_16X16", 
    "DAMAGELOG_CORRODING_SHOT_ENEMY_16X16", 
    "DAMAGELOG_CORROSION_16X16", 
    "DAMAGELOG_CRITICAL_16X16", 
    "DAMAGELOG_CRITICAL_ENEMY_16X16", 
    "DAMAGELOG_DAMAGE_16X16", 
    "DAMAGELOG_DAMAGE_DETAIL", 
    "DAMAGELOG_DAMAGE_ENEMY_16X16", 
    "DAMAGELOG_DAMAGE_TOTAL", 
    "DAMAGELOG_DISCOVER_16X16", 
    "DAMAGELOG_DMG_BY_SMOKE_16X16", 
    "DAMAGELOG_DMG_BY_SPAWNED_BOT_16X16", 
    "DAMAGELOG_FIRE_16X16", 
    "DAMAGELOG_FIRE_CIRCLE_16X16", 
    "DAMAGELOG_FIRE_CIRCLE_ENEMY_16X16", 
    "DAMAGELOG_FORT_ARTILLERY_16X16", 
    "DAMAGELOG_HE_ROCKET_16X16", 
    "DAMAGELOG_HE_ROCKET_ENEMY_16X16", 
    "DAMAGELOG_ICON_WORLD_COLLISION", 
    "DAMAGELOG_IMMOBILIZED_16X16", 
    "DAMAGELOG_KILL_16X16", 
    "DAMAGELOG_MINE_FIELD_16X16", 
    "DAMAGELOG_RAM_16X16", 
    "DAMAGELOG_RAM_ENEMY_16X16", 
    "DAMAGELOG_REFLECT_16X16", 
    "DAMAGELOG_SHELL_SWITCHER_ALT_16X16", 
    "DAMAGELOG_SHELL_SWITCHER_DEF_16X16", 
    "DAMAGELOG_STATIC_DEATH_ZONE_16X16", 
    "DAMAGELOG_STUN_16X16", 
    "DAMAGELOG_THUNDER_STRIKE_16X16", 
    "DAMAGELOG_THUNDER_STRIKE_ENEMY_16X16", 
    "DAMAGELOG_YOUR_SPAWNED_BOT_DMG_16X16", 
    "DAMAGE_LOG_DETAIL_NO_BORDER", 
    "DAMAGE_LOG_DETAIL_TOP", 
    "WHITE_ICON_AT_SPG_16X16", 
    "WHITE_ICON_AT_SPG_ELITE_16X16", 
    "WHITE_ICON_BOSS_16X16", 
    "WHITE_ICON_BUNKER_16X16", 
    "WHITE_ICON_HEAVYTANK_16X16", 
    "WHITE_ICON_HEAVYTANK_ELITE_16X16", 
    "WHITE_ICON_LIGHTTANK_16X16", 
    "WHITE_ICON_LIGHTTANK_ELITE_16X16", 
    "WHITE_ICON_MEDIUM_TANK_16X16", 
    "WHITE_ICON_MEDIUM_TANK_ELITE_16X16", 
    "WHITE_ICON_SPG_16X16", 
    "WHITE_ICON_SPG_ELITE_16X16"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildVO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_buildLogMessageVO", 
    "_getLogMessages", 
    "addToLog", 
    "clear", 
    "dispose", 
    "initialize", 
    "invalidate", 
    "updateLog"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent._buildLogMessageVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent._getLogMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contentMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.addToLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setListProxyMethod, addToListProxyMethod, efficiencyCtrl, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.updateLog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder._getShellTypeBg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder._getShellTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._NEGATIVE_EVENTS_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

28

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._POSITIVE_EVENTS_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

35

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._RECORD_STYLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FULL", 
    "SHORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_populateVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder._populateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleVO, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getShellModeImg", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder._getShellModeImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "shellModeImg"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder._getShellTypeBg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder._getShellTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "shellTypeBG", 
    "shellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder._getShellTypeBg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder._getShellTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HIDE", 
    "SHOW_ALWAYS", 
    "SHOW_BY_ALT_PRESS", 
    "_OPTIONS", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.GroupSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModelProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_populateVO", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder._populateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleVO, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "vehicleName", 
    "vehicleTypeImg"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._formatTotalValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.defaultdict"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleDamageLogPanelMeta.BattleDamageLogPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._addToTopLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__onWinnerScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onPersonalEfficiencyLogSynced (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTopLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._addToBottomLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleShowCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalBlockedDamageValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateTotalDamages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalAssistValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateLogs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidatePanelVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__isDamageSettingEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onEfficiencyReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleShowExtendedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__handleShowFullStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalDamageValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalStunValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleHideCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onTotalEfficiencyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._setTotalValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel.isSwitchToVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateBottomLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES - **INHERITS** -> account_helpers.settings_core.options.GroupSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BOT_DISPLAY_CLASS_NAMES - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BOT_DISPLAY_CLASS_NAMES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BOT_DISPLAY_CLASS_NAMES._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder._populateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS - **INHERITS** -> account_helpers.settings_core.options.GroupSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packCrits (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackEntityDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackCrits (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackAttackReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IMAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOModel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder._getImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOModel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ETYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOModel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent._getLogMessages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent._buildLogMessageVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.addToLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.updateLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder._getImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder._getImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModelProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE - **INHERITS** -> account_helpers.settings_core.options.GroupSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder._getShellModeImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder._populateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DAMAGE_LOG_SHELL_BG_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_isDownAltButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryBlockedValueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryDamageValueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_addDetailMessageTopS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_setSettingsDamageLogComponentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_addDetailMessageBottomS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryAssistValueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryStunValueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_summaryStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_detailStatsTopS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_detailStatsBottomS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_isDownCtrlButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._RECORD_STYLE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOModel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_MECHANIC_SHOT - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_MECHANIC_SHOT - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_MECHANIC_SHOT._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DAMAGE_LOG - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOModel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **INHERITS** -> gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isCorrodingShot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isProtectionZoneDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getAttackReasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isRam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDeathZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isThunderStrike (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isArtilleryEqDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMinefieldZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isShot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isSpawnedBotExplosion (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDamagingSmoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBattleshipStrike (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBombersDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBerserker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isClingBrander (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMinefield (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFireDamageZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isClingBranderRam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMineFieldDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isStaticDeathZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFire (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getSecondaryAttackReasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDestroyerStrike (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBomberEqDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isWorldCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isSpawnedBotRam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isShellGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFortArtilleryEqDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFireCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isHERocket (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel - **INHERITS** -> __builtin__.dict (Runtime class __bases__)