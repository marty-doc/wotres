# last_stand.gui.scaleform.daapi.view.battle.damage_log_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.damage_log_panel
- **Objects:** 126
- **Updated:** 2026-12-02 11:21:17

## Objects

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/damage_log_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "ATTACK_REASON", 
    "DamageLogPanel", 
    "IBattleSessionProvider", 
    "LSDamageLogPanel", 
    "LSExtendedDamageActionVOBuilder", 
    "LSExtendedReceivedDamageActionVOBuilder", 
    "LSReceivedHitVehicleVOBuilder", 
    "LSVehicleVOBuilder", 
    "R", 
    "_ActionImgVOBuilder", 
    "_AssistActionImgVOBuilder", 
    "_CriticalHitValueVOBuilder", 
    "_CritsShellVOBuilder", 
    "_DAMAGE_VALUE_VO_BUILDER", 
    "_DamageActionImgVOBuilder", 
    "_DamageShellVOBuilder", 
    "_EMPTY_SHELL_VO_BUILDER", 
    "_ETYPE", 
    "_IMAGES", 
    "_LSLogViewComponent", 
    "_LS_ETYPE_TO_RECORD_VO_BUILDER", 
    "_LS_IMAGES", 
    "_LS_VEHICLE_CLASS_TAGS_ICONS", 
    "_LogRecordVOBuilder", 
    "_LogViewComponent", 
    "_ReceivedHitVehicleVOBuilder", 
    "_ShellModeImgVOBuilder", 
    "_ShellVOBuilder", 
    "_VehicleVOBuilder", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getVehicleRole", 
    "viewvalues"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.ATTACK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ATTACK_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.ATTACK_REASON._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.ATTACK_REASON"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__handleShowFullStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__isDamageSettingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__onWinnerScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._addToBottomLog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._addToTopLog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleHideCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleShowCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleShowExtendedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateLogs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidatePanelVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateTotalDamages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onEfficiencyReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onPersonalEfficiencyLogSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onTotalEfficiencyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._setTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, etype, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateBottomLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, isShortMode, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTopLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, isShortMode, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalAssistValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalBlockedDamageValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalDamageValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalStunValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel.isSwitchToVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_onVehicleControlling"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel._onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT_DAMAGE_ICON", 
    "LS_ATTACK_REASON_TO_ICON", 
    "_getIcon", 
    "_getImage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder._getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder._getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedReceivedDamageActionVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT_DAMAGE_ICON", 
    "LS_ATTACK_REASON_TO_ICON"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_populateVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder._populateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleVO, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder._populateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleVO, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.R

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder._getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder._getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DAMAGE_VALUE_VO_BUILDER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder._getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._EMPTY_SHELL_VO_BUILDER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ETYPE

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._IMAGES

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildLogMessageVO", 
    "sessionProvider", 
    "updateViewMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent._buildLogMessageVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent.updateViewMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LS_IMAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "LS_DAMAGELOG_ALPHA_16X16", 
    "LS_DAMAGELOG_ARCHER_16X16", 
    "LS_DAMAGELOG_BASTION_16X16", 
    "LS_DAMAGELOG_BOMBER_16X16", 
    "LS_DAMAGELOG_BOMBER_ALPHA_16X16", 
    "LS_DAMAGELOG_BOSS_16X16", 
    "LS_DAMAGELOG_CATCHER_16X16", 
    "LS_DAMAGELOG_CHARGER_16X16", 
    "LS_DAMAGELOG_DETONATOR_16X16", 
    "LS_DAMAGELOG_HUNTER_16X16", 
    "LS_DAMAGELOG_OBELISK_16X16", 
    "LS_DAMAGELOG_RIPPER_16X16", 
    "LS_DAMAGELOG_RUNNER_16X16", 
    "LS_DAMAGELOG_SENTRY_16X16", 
    "LS_DAMAGELOG_TURRET_16X16"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent._buildLogMessageVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent._getLogMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contentMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.addToLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setListProxyMethod, addToListProxyMethod, efficiencyCtrl, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.updateLog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder._populateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleVO, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder._getShellModeImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder._getShellTypeBg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder._getShellTypeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder._populateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleVO, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.getVehicleRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder._populateVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder._getShellTypeBg (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder._getShellTypeStr (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder._populateVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel._onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleDamageLogPanelMeta.BattleDamageLogPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._addToTopLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__onWinnerScreen (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onPersonalEfficiencyLogSynced (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTopLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._addToBottomLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleShowCursor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalBlockedDamageValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateTotalDamages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalAssistValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateContent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateLogs (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidatePanelVisibility (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__isDamageSettingEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._setSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onEfficiencyReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleShowExtendedInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__handleShowFullStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalDamageValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalStunValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleHideCursor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onTotalEfficiencyUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._setTotalValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel.isSwitchToVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateBottomLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._IMAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder._getImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder._getImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder._getIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder._populateVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent._buildLogMessageVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent.updateViewMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ETYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder._getValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.ATTACK_REASON - **INHERITS** -> constants.ATTACK_REASON (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.ATTACK_REASON - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.ATTACK_REASON - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.ATTACK_REASON._const_type (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder (Instance found in module global namespace)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.invalidate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent._getLogMessages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent._buildLogMessageVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.addToLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.updateLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.initialize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder (Instance found in module global namespace)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder._getImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedReceivedDamageActionVOBuilder - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder._populateVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder._getShellModeImg (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder._getImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LS_IMAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder.buildVO (Runtime class dictionary)