# frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel
- **Objects:** 183
- **Updated:** 2026-12-02 10:59:02

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "FL_BATTLE_UPGRADE_PANEL_SOUND_EVENTS", 
    "FrontlineBattleUpgradePanel", 
    "FrontlineBattleUpgradePanelMeta", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IEpicBattleMetaGameController", 
    "R", 
    "UpgradeProhibitionReason", 
    "WWISE", 
    "_AttentionEffectPlayer", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getHotKeyInfoListByIndex", 
    "getReserveIconPath", 
    "i18n", 
    "isPlayerAvatar", 
    "randomReservesEvents", 
    "vehicles"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FL_BATTLE_UPGRADE_PANEL_SOUND_EVENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ON_SELECT", 
    "ON_SELECT_STACK_RESERVE", 
    "UPGRADE_PANEL_HIDE", 
    "UPGRADE_PANEL_SHOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "_FrontlineBattleUpgradePanel__FIRST_OFFER_INDEX", 
    "_FrontlineBattleUpgradePanel__PROHIBITED_CAMERA_MODE", 
    "_FrontlineBattleUpgradePanel__SECOND_OFFER_INDEX", 
    "_FrontlineBattleUpgradePanel__TIME_WAITING_MESSAGE", 
    "_FrontlineBattleUpgradePanel__attentionEffect", 
    "_FrontlineBattleUpgradePanel__canSelect", 
    "_FrontlineBattleUpgradePanel__canShowNextTime", 
    "_FrontlineBattleUpgradePanel__cooldownID", 
    "_FrontlineBattleUpgradePanel__disablePanel", 
    "_FrontlineBattleUpgradePanel__enablePanel", 
    "_FrontlineBattleUpgradePanel__epicController", 
    "_FrontlineBattleUpgradePanel__getDescription", 
    "_FrontlineBattleUpgradePanel__getEquipmentByIntCD", 
    "_FrontlineBattleUpgradePanel__getInstalledEquipments", 
    "_FrontlineBattleUpgradePanel__getNumberName", 
    "_FrontlineBattleUpgradePanel__getR", 
    "_FrontlineBattleUpgradePanel__getReserveInfo", 
    "_FrontlineBattleUpgradePanel__getShortDescription", 
    "_FrontlineBattleUpgradePanel__hasInstalledStackReserve", 
    "_FrontlineBattleUpgradePanel__hasOffer", 
    "_FrontlineBattleUpgradePanel__hidePanel", 
    "_FrontlineBattleUpgradePanel__isInGameMessage", 
    "_FrontlineBattleUpgradePanel__isQueueEmpty", 
    "_FrontlineBattleUpgradePanel__isReserveInstalled", 
    "_FrontlineBattleUpgradePanel__lastStatus", 
    "_FrontlineBattleUpgradePanel__offer", 
    "_FrontlineBattleUpgradePanel__onCameraChanged", 
    "_FrontlineBattleUpgradePanel__onShowReservePanel", 
    "_FrontlineBattleUpgradePanel__onTimeWarpStart", 
    "_FrontlineBattleUpgradePanel__onUpdateReservePanel", 
    "_FrontlineBattleUpgradePanel__selectedReserve", 
    "_FrontlineBattleUpgradePanel__sessionProvider", 
    "_FrontlineBattleUpgradePanel__setCooldown", 
    "_FrontlineBattleUpgradePanel__show", 
    "_FrontlineBattleUpgradePanel__showCooldownID", 
    "_FrontlineBattleUpgradePanel__showPanel", 
    "_FrontlineBattleUpgradePanel__stopPreviousShowTimer", 
    "_FrontlineBattleUpgradePanel__stopPreviousTimer", 
    "_dispose", 
    "_populate", 
    "onSelectItem", 
    "setVisible"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleUpgradePanelMeta.FrontlineBattleUpgradePanelMeta", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__disablePanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__enablePanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstEquipment, secondEquipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getEquipmentByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getInstalledEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getNumberName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getReserveInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment, level, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hasInstalledStackReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hasOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hidePanel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__isQueueEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__isReserveInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onShowReservePanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offer, level, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onTimeWarpStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onUpdateReservePanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldownTime, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__selectedReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__setCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldownTime, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__showPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__stopPreviousShowTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__stopPreviousTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel.onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_hideNotificationAnimS", 
    "as_setDataS", 
    "as_setVisibleS", 
    "as_showNotificationAnimS", 
    "as_showSelectAnimS", 
    "as_toggleAlertStateS", 
    "onSelectItem"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_hideNotificationAnimS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_setVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_showNotificationAnimS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_showSelectAnimS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_toggleAlertStateS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.R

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.UpgradeProhibitionReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMBATING", 
    "DROWNING", 
    "NOT_DROWN", 
    "OVERTURNED", 
    "SETTLING", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_AttentionEffectPlayer__UPGRADE_ATTENTION_TIME", 
    "_AttentionEffectPlayer__callbackID", 
    "_AttentionEffectPlayer__delayTime", 
    "_AttentionEffectPlayer__disposeTimer", 
    "_AttentionEffectPlayer__isPlaying", 
    "_AttentionEffectPlayer__onDelayFinished", 
    "_AttentionEffectPlayer__startTimer", 
    "_AttentionEffectPlayer__stopAnimation", 
    "_AttentionEffectPlayer__stopEffect", 
    "_AttentionEffectPlayer__viewRef", 
    "destroy", 
    "playSound", 
    "setVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__disposeTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__onDelayFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__startTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__stopAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__stopEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.getHotKeyInfoListByIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.getReserveIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (icon)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.randomReservesEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FL_BATTLE_UPGRADE_PANEL_SOUND_EVENTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__startTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.setVisible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__onDelayFinished (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__stopEffect (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.destroy (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.playSound (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__disposeTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__stopAnimation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel - **IMPORTS** -> WWISE (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.UpgradeProhibitionReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **INHERITS** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleUpgradePanelMeta.FrontlineBattleUpgradePanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__selectedReserve (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getR (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getEquipmentByIntCD (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getShortDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__disablePanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getReserveInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__setCooldown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__show (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hasInstalledStackReserve (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__isReserveInstalled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getNumberName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__showPanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__isQueueEmpty (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onTimeWarpStart (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hasOffer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hidePanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onCameraChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel.onSelectItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__enablePanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getInstalledEquipments (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onShowReservePanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__stopPreviousTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onUpdateReservePanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__stopPreviousShowTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel.setVisible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel - **EXPOSES_RUNTIME_INSTANCE** -> ReservesEvents.ReservesEvents (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_hideNotificationAnimS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_showNotificationAnimS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_setVisibleS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_showSelectAnimS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.onSelectItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_toggleAlertStateS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_setDataS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)