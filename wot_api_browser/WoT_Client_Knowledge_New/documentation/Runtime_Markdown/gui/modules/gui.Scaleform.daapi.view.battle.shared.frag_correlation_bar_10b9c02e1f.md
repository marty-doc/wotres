# gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar
- **Objects:** 107
- **Updated:** 2026-12-02 11:00:46

## Objects

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/frag_correlation_bar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BitmaskHelper", 
    "EVENT_BUS_SCOPE", 
    "FragCorrelationBar", 
    "FragCorrelationBarMeta", 
    "GAME", 
    "GuiTypeViewStateBehaviour", 
    "IBattleFieldListener", 
    "IBattleSessionProvider", 
    "IS_DEVELOPMENT", 
    "ISettingsCore", 
    "ScorePanelStorageKeys", 
    "_DEFAULT_GUI_TYPE", 
    "_FragBarViewState", 
    "_GUI_TYPE_VIEW_STATE_BEHAVIOUR", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "events", 
    "g_eventBus", 
    "namedtuple", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper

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

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_FragCorrelationBar__changeSetting", 
    "_FragCorrelationBar__formatValuesToUserPreferences", 
    "_FragCorrelationBar__getArenaTypeBehaviour", 
    "_FragCorrelationBar__handleBattleLoading", 
    "_FragCorrelationBar__initializeSettings", 
    "_FragCorrelationBar__onSettingsChanged", 
    "_dispose", 
    "_populate", 
    "sessionProvider", 
    "settingsCore", 
    "updateDeadVehicles", 
    "updateTeamHealth", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FragCorrelationBarMeta.FragCorrelationBarMeta", 
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__changeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mask, newValue, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__formatValuesToUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__getArenaTypeBehaviour

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__handleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__initializeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_updateTeamHealthValuesS", 
    "as_updateViewSettingS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta.as_updateTeamHealthValuesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, allyTeamHealth, diffValue, allyTeamHealthPercentage, enemyTeamHealth, enemyTeamHealthPercentage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta.as_updateViewSettingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GuiTypeViewStateBehaviour(allowHPBar, allowHPVal, allowDiff, allowTierGrp, allowVehIcons)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "allowDiff", 
    "allowHPBar", 
    "allowHPVal", 
    "allowTierGrp", 
    "allowVehIcons"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GuiTypeViewStateBehaviour object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GuiTypeViewStateBehaviour object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowDiff

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowHPBar

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowHPVal

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowTierGrp

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowVehIcons

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "updateDeadVehicles", 
    "updateTeamHealth", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateDeadVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ScorePanelStorageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ENABLE_TIER_GROUPING", 
    "SHOW_HP_BAR", 
    "SHOW_HP_DIFFERENCE", 
    "SHOW_HP_VALUES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar._DEFAULT_GUI_TYPE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "allowHPBar", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "allowHPVal", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "allowDiff", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "allowTierGrp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "allowVehIcons", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour"
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar._FragBarViewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "SHOW_HP_BAR", 
    "SHOW_HP_DIFFERENCE", 
    "SHOW_HP_VALUES", 
    "SHOW_TIER_GROUPING", 
    "SHOW_VEHICLES_COUNTER"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleFieldListener.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowTierGrp (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowHPBar (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowDiff (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowHPVal (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour.allowVehIcons (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar._FragBarViewState - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta.as_updateTeamHealthValuesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBarMeta.as_updateViewSettingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.ScorePanelStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.GuiTypeViewStateBehaviour (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **INHERITS** -> gui.Scaleform.daapi.view.meta.FragCorrelationBarMeta.FragCorrelationBarMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **INHERITS** -> gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__changeSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__initializeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__getArenaTypeBehaviour (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__handleBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar.updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.frag_correlation_bar.FragCorrelationBar._FragCorrelationBar__formatValuesToUserPreferences (Runtime class dictionary)