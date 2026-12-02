# story_mode.gui.scaleform.daapi.view.battle.consumables_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.scaleform.daapi.view.battle.consumables_panel
- **Objects:** 114
- **Updated:** 2026-12-02 11:23:00

## Objects

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/consumables_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CONSUMABLES_PANEL_SETTINGS", 
    "ConsumablesPanel", 
    "DistractionAbilityItem", 
    "MissionsDifficulty", 
    "ReconAbilityItem", 
    "SMConsumablesPanel", 
    "STAGES", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "missionsSchema"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.CONSUMABLES_PANEL_SETTINGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ROYALE_SETTINGS_ID", 
    "DEFAULT_SETTINGS_ID", 
    "EPIC_BATTLE_SETTINGS_ID", 
    "GLOW_ID_GREEN", 
    "GLOW_ID_GREEN_ESPECIAL", 
    "GLOW_ID_GREEN_ESPECIAL_LARGE", 
    "GLOW_ID_GREEN_ESPECIAL_NO_ANIM", 
    "GLOW_ID_GREEN_SPECIAL", 
    "GLOW_ID_GREEN_UNLOCK", 
    "GLOW_ID_GREEN_UPGRADE", 
    "GLOW_ID_GREEN_USAGE", 
    "GLOW_ID_ORANGE", 
    "GLOW_ID_ORANGE_SPECIAL", 
    "GLOW_ID_ORANGE_UPGRADE", 
    "GLOW_ID_PURPLE_SITUATIONAL", 
    "MAPS_TRAINING_SETTINGS_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 103, 
  "attribute_names": [
    "_AMMO_END_IDX", 
    "_AMMO_START_IDX", 
    "_ConsumablesPanel__clearEquipmentGlow", 
    "_ConsumablesPanel__fillEquipments", 
    "_ConsumablesPanel__fillOptionalDevices", 
    "_ConsumablesPanel__fillShells", 
    "_ConsumablesPanel__genNextIdx", 
    "_ConsumablesPanel__getKeysGenerator", 
    "_ConsumablesPanel__handleAmmoPressed", 
    "_ConsumablesPanel__handleBWKey", 
    "_ConsumablesPanel__handleConsumableChoice", 
    "_ConsumablesPanel__onAmmoStatesUpdated", 
    "_ConsumablesPanel__onCrosshairViewChanged", 
    "_ConsumablesPanel__onDebuffStarted", 
    "_ConsumablesPanel__onOptionalDevicesCleared", 
    "_ConsumablesPanel__onSPGShotsIndicatorStateChanged", 
    "_ConsumablesPanel__onShellsCleared", 
    "_ConsumablesPanel__onVehicleFeedbackReceived", 
    "_ConsumablesPanel__resetStorages", 
    "_ConsumablesPanel__startReload", 
    "_ConsumablesPanel__startReloadDelayed", 
    "_ConsumablesPanel__updateMechanicShellMode", 
    "_EQUIPMENT_END_IDX", 
    "_EQUIPMENT_GLOW_TIME", 
    "_EQUIPMENT_START_IDX", 
    "_OPT_DEVICE_END_IDX", 
    "_OPT_DEVICE_START_IDX", 
    "_ORDERS_END_IDX", 
    "_ORDERS_START_IDX", 
    "_PANEL_MAX_LENGTH", 
    "_R_ARTEFACT_ICON", 
    "_addEquipmentSlot", 
    "_addListeners", 
    "_addOptionalDeviceSlot", 
    "_addShellSlot", 
    "_buildEquipmentSlotTooltipText", 
    "_canApplyingGlowEquipment", 
    "_clearAllEquipmentGlow", 
    "_dispose", 
    "_genKey", 
    "_generateEquipmentKey", 
    "_getAmmoIcon", 
    "_getEquipmentIcon", 
    "_getEquipmentIconPath", 
    "_getEquipmentIdxByKey", 
    "_getEquipmentKeyHandler", 
    "_getOptionalDeviceIcon", 
    "_getPanelSettings", 
    "_getToolTipEquipmentSlot", 
    "_handleEquipmentPressed", 
    "_handleEquipmentPressedResult", 
    "_hideEquipmentGlowCallback", 
    "_isAvatarEquipment", 
    "_isEquipmentSlot", 
    "_isIdxInKeysRange", 
    "_makeShellTooltip", 
    "_onCurrentShellChanged", 
    "_onEquipmentAdded", 
    "_onEquipmentCooldownInPercent", 
    "_onEquipmentCooldownTime", 
    "_onEquipmentReset", 
    "_onEquipmentUpdated", 
    "_onEquipmentsCleared", 
    "_onGunReloadTimeSet", 
    "_onGunSettingsSet", 
    "_onMappingChanged", 
    "_onNextShellChanged", 
    "_onOptionalDeviceAdded", 
    "_onOptionalDeviceUpdated", 
    "_onPostMortemSwitched", 
    "_onRespawnBaseMoving", 
    "_onShellsAdded", 
    "_onShellsUpdated", 
    "_onSlotBlocked", 
    "_onSlotWaited", 
    "_onVehicleStateUpdated", 
    "_populate", 
    "_removeListeners", 
    "_reset", 
    "_resetAmmo", 
    "_resetCds", 
    "_resetDelayedReload", 
    "_resetEquipmentSlot", 
    "_resetEquipments", 
    "_resetOptDevices", 
    "_setEquipmentKeyHandler", 
    "_showEquipmentGlow", 
    "_updateActivatedSlot", 
    "_updateEquipmentGlow", 
    "_updateEquipmentSlot", 
    "_updateEquipmentSlotTooltipText", 
    "_updateOptionalDeviceSlot", 
    "_updateShellSlot", 
    "handleAmmoKey", 
    "isActive", 
    "lobbyContext", 
    "onClickedToSlot", 
    "onPanelHidden", 
    "onPanelShown", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener", 
    "gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__genNextIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, full, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__getKeysGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleBWKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onDebuffStarted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onShellsCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, _, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__resetStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIndex, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReloadDelayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIndex, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._R_ARTEFACT_ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addOptionalDeviceSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addShellSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, intCD, descriptor, quantity, gunSettings, isInfinite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._buildEquipmentSlotTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._canApplyingGlowEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._clearAllEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._genKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._generateEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getAmmoIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIdxByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getOptionalDeviceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getPanelSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getToolTipEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._handleEquipmentPressed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._handleEquipmentPressedResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._hideEquipmentGlowCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isAvatarEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isIdxInKeysRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._makeShellTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, gunSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentCooldownInPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, percent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, timeLeft, isBaseTime, isFlash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldIntCD, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentsCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onGunReloadTimeSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShellCD, state, skipAutoLoader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onGunSettingsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onMappingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onNextShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onOptionalDeviceAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onOptionalDeviceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onShellsAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, descriptor, quantity, _, gunSettings, isInfinite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onShellsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, quantity, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onSlotBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onSlotWaited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetCds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetDelayedReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._setEquipmentKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, bwKey, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._showEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateActivatedSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentSlotTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateOptionalDeviceSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateShellSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.handleAmmoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onClickedToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyCode, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onPanelHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onPanelShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_PREFAB_URL", 
    "update"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.MissionsDifficulty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "HARD", 
    "NORMAL", 
    "UNDEFINED", 
    "VERY_HARD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.MissionsDifficulty._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.MissionsDifficulty"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_PREFAB_URL", 
    "_activateMapCase", 
    "_changeControlMode", 
    "_onSMReconEntityCreated", 
    "_turnOffMapCase", 
    "appLoader", 
    "becomeReady", 
    "canDeactivate", 
    "clear", 
    "getAnimationType", 
    "isInCooldown", 
    "isInPreparing", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._activateMapCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._changeControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (mode, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._onSMReconEntityCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._turnOffMapCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.becomeReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.canDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.getAnimationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.isInPreparing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.updateMapCase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getActiveItemGlowType", 
    "_isNormalDifficultyMission", 
    "_updateEquipmentGlow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._getActiveItemGlowType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._isNormalDifficultyMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._updateEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVATING", 
    "DEACTIVATING", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.EQUIPMENT_STAGES", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

## Relationships

- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.MissionsDifficulty - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.MissionsDifficulty - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.MissionsDifficulty - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.MissionsDifficulty._member_type_ (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.isInPreparing (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._turnOffMapCase (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._changeControlMode (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._activateMapCase (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.clear (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.updateMapCase (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.canDeactivate (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._onSMReconEntityCreated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.isInCooldown (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.getAnimationType (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.becomeReady (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.CONSUMABLES_PANEL_SETTINGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem.update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._getActiveItemGlowType (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._updateEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._isNormalDifficultyMission (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.STAGES - **INHERITS** -> constants.EQUIPMENT_STAGES (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.STAGES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **INHERITS** -> gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__resetStorages (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentKeyHandler (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIconPath (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._removeListeners (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onShellsCleared (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onRespawnBaseMoving (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._buildEquipmentSlotTooltipText (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getAmmoIcon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentSlotTooltipText (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._hideEquipmentGlowCallback (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onPanelHidden (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIcon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetDelayedReload (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onSlotBlocked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onOptionalDeviceAdded (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._genKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._canApplyingGlowEquipment (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._handleEquipmentPressedResult (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addShellSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReloadDelayed (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetOptDevices (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onShellsUpdated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addListeners (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetEquipments (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetCds (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.handleAmmoKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._makeShellTooltip (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._setEquipmentKeyHandler (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentCooldownTime (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillEquipments (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onSlotWaited (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onNextShellChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIdxByKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getOptionalDeviceIcon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getPanelSettings (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentReset (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetEquipmentSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onPostMortemSwitched (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onShellsAdded (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addOptionalDeviceSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._handleEquipmentPressed (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addEquipmentSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getToolTipEquipmentSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onMappingChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillShells (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._R_ARTEFACT_ICON (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__getKeysGenerator (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._clearAllEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isAvatarEquipment (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onGunReloadTimeSet (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onOptionalDeviceUpdated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onVehicleStateUpdated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentsCleared (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onGunSettingsSet (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._showEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__genNextIdx (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._populate (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentAdded (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onPanelShown (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onDebuffStarted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._generateEquipmentKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onClickedToSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentCooldownInPercent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isIdxInKeysRange (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.isActive (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReload (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isEquipmentSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentUpdated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetAmmo (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleBWKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._dispose (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateShellSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateOptionalDeviceSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateActivatedSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onCurrentShellChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._reset (Runtime class dictionary)