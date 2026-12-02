# last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta
- **Objects:** 98
- **Updated:** 2026-12-02 11:21:29

## Objects

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ConsumablesPanelMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ConsumablesPanel", 
    "ConsumablesPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel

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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__genNextIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, full, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__getKeysGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleBWKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onDebuffStarted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onShellsCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, _, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__resetStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__startReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIndex, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__startReloadDelayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIndex, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._R_ARTEFACT_ICON

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addOptionalDeviceSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addShellSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, intCD, descriptor, quantity, gunSettings, isInfinite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._buildEquipmentSlotTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._canApplyingGlowEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._clearAllEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._genKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._generateEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getAmmoIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIdxByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getOptionalDeviceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getPanelSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getToolTipEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._handleEquipmentPressed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._handleEquipmentPressedResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._hideEquipmentGlowCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isAvatarEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isIdxInKeysRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._makeShellTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, gunSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentCooldownInPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, percent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, timeLeft, isBaseTime, isFlash)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldIntCD, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentsCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onGunReloadTimeSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShellCD, state, skipAutoLoader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onGunSettingsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onMappingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onNextShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onOptionalDeviceAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onOptionalDeviceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onShellsAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, descriptor, quantity, _, gunSettings, isInfinite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onShellsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, quantity, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onSlotBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onSlotWaited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetCds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetDelayedReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._setEquipmentKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, bwKey, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._showEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateActivatedSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentGlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentSlotTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateOptionalDeviceSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, optDeviceInBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateShellSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.handleAmmoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onClickedToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyCode, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onPanelHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onPanelShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_addAbilitySlotS", 
    "as_addPassiveAbilitySlotS", 
    "as_resetPassiveAbilitiesS", 
    "as_setPreparedS", 
    "as_updateAbilityCostS", 
    "as_updateAbilityS", 
    "as_updatePassiveAbilityS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_addAbilitySlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, tooltipText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_addPassiveAbilitySlotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, iconPath, state, tooltipText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_resetPassiveAbilitiesS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_setPreparedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updateAbilityCostS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, cost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updateAbilityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, stage, count, timeRemaining, maxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updatePassiveAbilityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, iconPath, state, tooltipText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_addPassiveAbilitySlotS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updatePassiveAbilityS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updateAbilityS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_setPreparedS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updateAbilityCostS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_resetPassiveAbilitiesS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_addAbilitySlotS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **INHERITS** -> gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__resetStorages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentKeyHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIconPath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._removeListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onShellsCleared (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onRespawnBaseMoving (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._buildEquipmentSlotTooltipText (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getAmmoIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentSlotTooltipText (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._hideEquipmentGlowCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onPanelHidden (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetDelayedReload (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onSlotBlocked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onOptionalDeviceAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._genKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._canApplyingGlowEquipment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._handleEquipmentPressedResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addShellSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__startReloadDelayed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetOptDevices (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onShellsUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetEquipments (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetCds (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.handleAmmoKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._makeShellTooltip (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._setEquipmentKeyHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentCooldownTime (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillEquipments (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onSlotWaited (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onNextShellChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIdxByKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getOptionalDeviceIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getPanelSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentReset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onShellsAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addOptionalDeviceSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._handleEquipmentPressed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getToolTipEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onMappingChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillShells (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._R_ARTEFACT_ICON (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__getKeysGenerator (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._clearAllEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isAvatarEquipment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onGunReloadTimeSet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onOptionalDeviceUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentsCleared (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onGunSettingsSet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._showEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__genNextIdx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onPanelShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onDebuffStarted (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._generateEquipmentKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onClickedToSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentCooldownInPercent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isIdxInKeysRange (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.isActive (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__startReload (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetAmmo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleBWKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateShellSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateOptionalDeviceSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateActivatedSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onCurrentShellChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._reset (Runtime class dictionary)